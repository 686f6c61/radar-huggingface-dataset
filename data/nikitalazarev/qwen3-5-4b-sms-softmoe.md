# NikitaLazarev/Qwen3.5-4B-SMS-SoftMoE

## Resumen

Qwen3.5-4B-SMS-SoftMoE es una variante modificada del modelo denso Qwen/Qwen3.5-4B publicada por el usuario NikitaLazarev bajo el marco de trabajo de su laboratorio autoalojado Ivanna Lab. No se trata de un fine-tuning convencional: el autor aplica una tecnica de "soft MoE" basada en weight steering, en la que extrae una direccion de dominio (seguridad aerea, corpus ICAO) mediante un escaneo de activaciones y la inyecta en las matrices de salida de once capas concretas con un parche de rango uno, sin entrenamiento por gradientes.

El modelo conserva la arquitectura y los pesos del Qwen3.5-4B original (4.659.865.088 parametros segun safetensors) y anade un router en espacio de embeddings que decide cuando usar esta variante frente al modelo base. El parche se aplica en modo `steer` con alpha 0.2 sobre las capas 19, 21, 22, 23, 24, 26, 27, 28, 29, 30 y 31, y el autor reporta un AUC de 1.0 en el escaneo de separacion entre prompts del dominio y prompts de contraste.

Su relevancia es metodologica: demuestra que se puede especializar un modelo denso en un dominio sin reentrenar, con un coste de almacenamiento de un repo de 13,9 GB y sin necesidad de hooks de inferencia. Ahora bien, la evaluacion se omitio por limitaciones de hardware (GPU de 4 GB), por lo que no hay evidencia publica de mejora downstream mas alla del propio escaneo de activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con parche de weight steering de rango uno; el autor lo denomina "soft MoE" |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (modelo denso; el "MoE" es un router externo entre variantes) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 disponible en repo hermano; safetensors en el repo principal |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (principal), GGUF (repo hermano) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de unos 4,66 mil millones de parametros con capacidad multimodal image-text-to-text segun el pipeline declarado en Hugging Face. Sobre esa base, el autor no realiza entrenamiento: el metodo consiste en un escaneo de activaciones que calcula la diferencia de medias de hidden states entre prompts del dominio (seguridad de vuelo, mantenimiento de aeronaves, SMS) y prompts de contraste, obteniendo una direccion de dominio normalizada. Esa direccion se "hornea" en los pesos mediante un parche de rango uno aplicado a las matrices de salida (`down_proj`, `o_proj`, `out_proj`) de las capas 19, 21, 22, 23, 24, 26, 27, 28, 29, 30 y 31, con un factor alpha de 0,2.

El autor cita como inspiracion el trabajo Weight-Space Programming (Takeyama et al., MIT CSAIL, 2026) y describe su extension como la operacion inversa: en lugar de ablacionar un comportamiento, amplifica una direccion de dominio directamente en los pesos, lo que permite desplegar la especializacion en entornos donde no se pueden instalar hooks de inferencia. El router asociado opera en espacio de embeddings con un margen de coseno y selecciona esta variante en lugar del modelo base para consultas del dominio. No se especifican tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, porque no hay entrenamiento implicado.

## Capacidades

- Generacion de texto conversacional heredada del Qwen3.5-4B base.
- Procesamiento image-text-to-text (entrada de imagen y texto), segun el pipeline declarado.
- Especializacion inducida en dominio de seguridad aerea: el autor reporta que el escaneo separa prompts del dominio (SMS, mantenimiento, seguridad de vuelo) con AUC 1.0.
- Enrutado por embeddings con margen de coseno para decidir entre esta variante y el modelo base.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta modo thinking ni capacidades de audio.
- Capacidades multilingues no verificadas; la model card esta redactada en ingles y ruso, pero no se declaran idiomas soportados.

## Casos de uso

- Clasificacion y triaje de incidentes de seguridad aerea: el router por embeddings permite derivar consultas sobre sucesos, mantenimiento o SMS a esta variante, que ha sido steerada hacia ese vocabulario tecnico, y mantener el modelo base para el resto del trafico.
- Asistencia documental en normativa ICAO: generacion de resumenes y respuestas sobre corpus regulatorio, aprovechando la direccion de dominio inyectada en las capas altas del transformer.
- Prototipado de especializacion sin reentrenamiento: util para equipos que quieran evaluar si el weight steering es suficiente antes de invertir en un fine-tuning completo con datos anotados.
- Despliegue en entornos restringidos sin hooks de inferencia: al estar el sesgo incorporado en los pesos, puede servirse con cualquier runtime estandar de transformers sin modificar el codigo de atencion.
- Investigacion en interpretabilidad y edicion de pesos: sirve como caso practico reproducible para estudiar parches de rango uno sobre matrices de salida y su efecto en la generacion.
- Base para experimentos de mezcla de expertos ligeros: el patron de router externo mas variantes parcheadas permite construir un "MoE" de bajo coste sobre un unico modelo denso.
- Generacion de material de formacion en mantenimiento aeronautico: redaccion de procedimientos y checklists con terminologia del dominio, siempre con revision humana dado que no hay evaluacion downstream publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado por el autor es el AUC del escaneo de activaciones (1.0) y la tasa de acierto del router (100%), que miden la separabilidad de los prompts usados en el escaneo, no la calidad de las respuestas generadas. El autor indica explicitamente que la evaluacion se omitio por falta de VRAM en una GPU de 4 GB.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contexto moderado.
- VRAM estimada en Q8_0 (repo GGUF): alrededor de 5 GB de pesos, con margen para contexto en GPUs de 8 GB.
- GPU recomendadas para BF16: A100 40 GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 y, en Q8_0, en tarjetas de 8 GB como RTX 3070 o RTX 4060 Ti.
- Despliegue: transformers (libreria declarada), llama.cpp u Ollama para la version GGUF; vLLM y TGI no estan confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SMS-SoftMoE | 4,66 B | No disponible | Seguridad aerea via weight steering, sin entrenamiento | No disponible | Hugging Face, safetensors y GGUF Q8_0 |
| Qwen/Qwen3.5-4B (base) | 4,66 B | No disponible | Ninguna | No disponible | Hugging Face |
| Fine-tuning convencional del mismo base (referencia generica) | 4,66 B | Igual que el base | Depende del dataset y del entrenamiento | Depende del autor | Requiere entrenamiento propio |

La comparacion con alternativas de la misma categoria es limitada porque el autor no publica evaluaciones frente a otros modelos. Frente al base, la diferencia es un parche de pesos y un router; frente a un fine-tuning clasico, la ventaja es el coste nulo de entrenamiento y la desventaja es la ausencia de evidencia de mejora medible en tareas downstream.

## Limitaciones y advertencias

- No hay evaluacion downstream publicada: el AUC 1.0 mide separacion de activaciones en un conjunto de 30+30 prompts de escaneo y 10+10 de evaluacion, no calidad generativa.
- El tamano de muestra del escaneo es muy reducido, lo que hace probable el sobreajuste del router a esos prompts concretos.
- El termino "soft MoE" es una denominacion del autor; no hay mezcla de expertos real ni parametros activos por token.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar el uso comercial; conviene verificar la licencia del Qwen3.5-4B base.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- No se documenta tool calling, function calling ni modo thinking, por lo que no es apto para pipelines de agentes sin validacion previa.
- Riesgo de alucinacion heredado del modelo base, agravado por la ausencia de evaluacion en el dominio especializado.
- El parche de rango uno con alpha 0,2 puede degradar capacidades generales fuera del dominio; no se reportan mediciones de regresion.
- El repo ocupa 13,9 GB, mas que el modelo base en la misma precision, lo que sugiere pesos duplicados o no optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitaLazarev/Qwen3.5-4B-SMS-SoftMoE
- Version GGUF Q8_0: https://huggingface.co/NikitaLazarev/Qwen3.5-4B-SMS-SoftMoE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ivanna Lab (repositorio del laboratorio): https://github.com/wiskeone/ivanna-lab
