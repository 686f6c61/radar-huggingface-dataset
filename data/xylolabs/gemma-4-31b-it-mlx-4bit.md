# Xylolabs/gemma-4-31B-it-MLX-4bit

## Resumen

Gemma 4 31B it MLX 4-bit es una cuantizacion en 4 bits del modelo google/gemma-4-31B-it, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion con `mlx-lm` sobre hardware Apple Silicon. El modelo base lo desarrolla Google DeepMind dentro de la familia Gemma 4, que incluye variantes densas y MoE de cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) con soporte multimodal de texto e imagen y hasta 256K tokens de contexto.

El interes de esta publicacion concreta es practico: permite ejecutar un modelo de 31B parametros en equipos con memoria unificada de 36 GB o mas, algo imposible con los pesos BF16 originales. Xylolabs documenta el impacto de la cuantizacion con metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que facilita decidir entre las variantes de 3, 4, 6 y 8 bits segun la memoria disponible.

La ficha se centra en la version MLX 4-bit, que ocupa 17,974 GB y conserva un 92,135 % de acuerdo top-1 con el modelo original, con una divergencia KL de 0,061549 en la plantilla de chat. Es una opcion razonable para inferencia local en Mac Studio y MacBook con chip de la serie M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4; variante densa de 31B) |
| Parametros totales | 31B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE en esta variante) |
| Longitud de contexto | hasta 256K tokens en el modelo base; en esta cuantizacion depende de la memoria (73K con 36 GB, 181K con 48 GB, 256K con 96 GB o mas) |
| Tipos de cuantizacion | 4 bits (existen variantes del mismo autor en 3, 6 y 8 bits) |
| Idiomas soportados | mas de 140 lenguas segun el modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (no GGUF) |
| Tamano del repositorio | 18,0 GB (17,974 GB segun la model card) |
| Libreria | mlx-lm 0.32.2 |
| Modalidad | solo texto (la torre de vision se ha omitido en esta conversion) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de 31B parametros disenado por Google DeepMind como razonador con modos de pensamiento configurables. La familia combina variantes densas y MoE; esta version de 31B pertenece a las densas. El modelo base acepta texto e imagen con relacion de aspecto y resolucion variables, y en los tamanos E2B, E4B y 12B tambien audio. Incorpora soporte nativo del rol `system` para conversaciones estructuradas y function calling nativo orientado a agentes.

Sobre el entrenamiento no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni las fases de RLHF o DPO. La model card del modelo base menciona un informe tecnico en arXiv (2607.02770) donde presumiblemente se documentan estos detalles.

La aportacion de Xylolabs es la conversion a MLX y la cuantizacion. Segun su tabla de precision, la variante 4-bit obtiene 0,061549 de divergencia KL en plantilla de chat y un 92,135 % de acuerdo top-1 con BF16, medido en H200 con `mlx-lm` sobre WikiText-2, conversacion y texto reservado. La 8-bit alcanza 98,360 % top-1 y la 3-bit cae a 84,779 %, lo que marca el 4-bit como el punto de equilibrio entre tamano y fidelidad. La torre de vision se ha eliminado en esta conversion, de modo que el modelo resultante es exclusivamente de texto.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables heredados del modelo base.
- Codigo y matematicas: la familia Gemma 4 declara mejoras notables en benchmarks de programacion.
- Function calling nativo y soporte para agentes autonomos multi-paso.
- Soporte nativo del rol `system` para control estructurado de conversaciones.
- Multilinguismo en mas de 140 idiomas segun el modelo base.
- Capacidad de vision no disponible en esta cuantizacion: la torre de imagen se ha omitido.
- Audio no soportado (solo presente en E2B, E4B y 12B del modelo base).

## Casos de uso

- Asistente de codigo local en Mac: con 17,97 GB de pesos cabe en un Mac Studio de 36 GB y permite autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube, con hasta 73K tokens de contexto en esa configuracion.
- Agente autonomo con tool calling: el soporte nativo de function calling y del rol `system` permite construir pipelines de agentes que invocan APIs, ejecutan comandos y encadenan pasos de razonamiento.
- Procesamiento de documentos largos: con 256K tokens de contexto en equipos de 96 GB o mas, se pueden analizar contratos, informes o bases de codigo completas en una sola pasada.
- Atencion al cliente multilingue: los mas de 140 idiomas del modelo base permiten desplegar un chatbot que atienda consultas en varios idiomas desde un unico modelo local.
- Razonamiento matematico y analisis de datos: los modos de pensamiento configurables permiten activar cadenas de razonamiento largas para problemas de varios pasos.
- Prototipado e investigacion en Apple Silicon: al estar en formato MLX, se integra directamente en el ecosistema de Apple para experimentacion con cuantizacion y evaluacion de fidelidad frente a BF16.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como revisor automatico de parches o generador de tests en entornos donde la privacidad impide usar APIs externas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion. Si se documentan metricas de fidelidad frente a BF16:

| Variante | Tamano | KL en plantilla de chat | Acuerdo top-1 |
|---|---:|---:|---:|
| MLX 4-bit (esta ficha) | 17,974 GB | 0,061549 | 92,135 % |
| MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % |
| MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % |
| MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % |

Medido en NVIDIA H200 con `mlx-lm` sobre WikiText-2, conversacion y texto reservado. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 17,97 GB solo para los pesos; la model card recomienda 36 GB para contexto de 73K, 48 GB para 181K y 96 GB o mas para 256K.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac Studio M5 Max de 32 o 40 nucleos GPU, Mac Studio M5 Ultra). No es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo: si, en equipos Apple con 36 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No hay version GGUF en este repositorio, por lo que llama.cpp u Ollama requeririan otra conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it MLX 4-bit | 31B | hasta 256K segun memoria | MLX safetensors | Apache 2.0 | Solo texto, 17,97 GB, 92,1 % top-1 |
| Xylolabs gemma-4-31B-it MLX 8-bit | 31B | hasta 256K | MLX safetensors | Apache 2.0 | Solo texto, 32,62 GB, 98,4 % top-1 |
| google/gemma-4-31B-it (BF16) | 31B | 256K | safetensors | Apache 2.0 | Multimodal completo, requiere mucha mas memoria |
| google/gemma-4-26B-A4B | 26B totales, 4B activos | 256K | safetensors | Apache 2.0 | Variante MoE del mismo modelo base, mas eficiente por token |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 92,135 % de acuerdo top-1 implica que cerca del 8 % de las predicciones difieren del modelo BF16, lo que puede acumularse en tareas de razonamiento largo.
- La torre de vision se ha eliminado: este modelo no procesa imagenes aunque el modelo base si lo haga.
- No hay soporte de audio.
- El contexto maximo depende de la memoria disponible; en equipos de 36 GB queda limitado a unos 73K tokens, muy por debajo de los 256K del modelo base.
- Solo funciona con `mlx-lm` sobre Apple Silicon; no es desplegable directamente en vLLM, TGI o llama.cpp.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE del repositorio y la licencia del modelo base de Google.
- El recuento de parametros no esta verificado y el tamano de pesos no debe usarse para inferir el numero exacto de parametros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
