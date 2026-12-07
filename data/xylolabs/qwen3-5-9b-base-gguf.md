# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Qwen3.5-9B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen3.5-9B-Base, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje preentrenado (sin ajuste de instrucciones) de 9.197.093.888 parámetros, distribuido en un único fichero Q4_K_M de 5,780 GB. La cuantización omite el codificador de visión presente en el modelo original, por lo que esta versión es estrictamente de texto.

El modelo subyacente, desarrollado por el equipo Qwen de Alibaba, forma parte de la familia Qwen3.5, que según su model card combina una arquitectura híbrida de Gated Delta Networks con mezcla de expertos dispersa (MoE) y un entrenamiento de fusión temprana multimodal. Al ser un modelo base, su uso previsto son el ajuste fino, los experimentos de aprendizaje en contexto y otras tareas de investigación o desarrollo, no la interacción directa.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de ~9B en hardware de consumo (una RTX 4090 con 24 GB puede cargarlo con 32K de contexto) manteniendo una fidelidad alta respecto a los pesos BF16: la model card reporta una divergencia KL media de 0,024531 y un acuerdo top-1 del 92,309% en WikiText-2. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated Delta Networks y mezcla de expertos dispersa (MoE), según la model card del modelo base |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card; no se especifica la longitud máxima nativa del modelo base) |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado) |
| Idiomas soportados | en, ko (según los metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único Q4_K_M de 5,780 GB) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado remite a la del modelo base Qwen3.5-9B-Base. Según esa información, Qwen3.5 introduce una arquitectura híbrida que combina Gated Delta Networks con una mezcla de expertos dispersa, orientada a una inferencia de alto rendimiento con latencia y coste reducidos. El entrenamiento del modelo base emplea fusión temprana sobre tokens multimodales (visión y lenguaje), lo que según el autor alcanza paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y supera a los modelos Qwen3-VL en esos benchmarks. También se menciona un escalado de aprendizaje por refuerzo sobre entornos multiagente de hasta un millón de agentes y una cobertura lingüística ampliada.

Esta versión concreta es una conversión a GGUF y cuantización Q4_K_M realizada por Xylolabs, con el codificador de visión eliminado. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre RLHF o DPO del modelo base. La model card del modelo base indica que los tokens de control (por ejemplo, las etiquetas de plantilla de chat) fueron entrenados para permitir un ajuste PEFT tipo LoRA eficiente con la plantilla oficial, lo que reduce la necesidad de reentrenar embeddings dada la amplitud del vocabulario de Qwen3.5.

## Capacidades

- Generación de texto autoregresiva y continuación de texto: el uso documentado es pasar un prefijo en `prompt.txt` y dejar que el modelo lo continúe con `llama-completion`.
- Razonamiento, código, matemáticas y comprensión visual en el modelo base; esta versión GGUF conserva solo las capacidades de texto al haberse omitido el codificador de visión.
- Aprendizaje en contexto y ajuste fino: es el uso previsto declarado por el autor del modelo base.
- Soporte de plantilla de chat con tokens de control entrenados para PEFT tipo LoRA, aunque el modelo es base y no está ajustado para seguir instrucciones.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del repositorio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes en esta versión cuantizada; el modelo base de Qwen3.5 menciona mejoras en benchmarks de agentes, pero no se detallan mecanismos específicos.

## Casos de uso

- Ajuste fino específico de dominio: al ser un modelo base, se puede partir de los pesos Q4_K_M o de los pesos originales para LoRA/PEFT sobre datos propios (por ejemplo, documentación técnica o corpus jurídico en inglés), aprovechando la plantilla de chat entrenada para reducir el coste de ajuste.
- Experimentación en investigación: permite reproducir experimentos de aprendizaje en contexto y evaluaciones de modelos base en una sola GPU de consumo, con 32K de contexto y un fichero de 5,8 GB.
- Generación y autocompletado de texto en local: con `llama-completion` se puede usar como motor de continuación de texto para borradores, resúmenes o generación de documentación en entornos sin conexión.
- Prototipado de pipelines de generación de código: el modelo base de Qwen3.5 reporta mejoras en benchmarks de código; esta versión permite probar la generación y continuación de código en local antes de invertir en infraestructura mayor.
- Despliegue en estaciones de trabajo con GPU de consumo: con una RTX 4090 o RTX 3090 (24 GB) se puede servir el modelo con 32K de contexto para tareas internas de generación de texto, sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: los datos de fidelidad publicados (KL y top-1 frente a BF16) permiten usar este fichero como referencia para medir el impacto de la cuantización en tareas propias.
- Procesamiento de texto en inglés y coreano: para equipos que trabajan con contenido en esos idiomas, el modelo cubre ambos según los metadatos, aunque no se detalla la calidad relativa.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a los pesos BF16 del propio modelo, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Q4_K_M |
|---|---|
| Tamano | 5,780 GB |
| WikiText-2 KL | 0,024531 |
| WikiText-2 top-1 | 92,309% |
| Held-out KL | 0,027924 |
| Held-out top-1 | 92,255% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 5,780 GB; con 32K de contexto hay que sumar la memoria de la caché KV, no cuantificada en la información disponible.
- GPU recomendadas según la model card: RTX 4090 o RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090 con 32K de contexto según la tabla del autor.
- Plataformas de memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (build enlazado en la model card o posterior); el repositorio incluye la etiqueta `endpoints_compatible`. No se documentan vLLM, TGI ni Ollama para esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar el rendimiento con alternativas. La comparación se limita a características técnicas.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-GGUF | 9.197.093.888 | 32K (según tabla de hardware) | GGUF Q4_K_M | Apache 2.0 | Cuantización sin codificador de visión; idiomas en, ko |
| Qwen/Qwen3.5-9B-Base | 9.197.093.888 | no disponible | Safetensors (Transformers) | Apache 2.0 | Modelo original con visión; compatible con Transformers, vLLM y SGLang |
| Alternativas de ~9B de otras familias | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no debe usarse para interacción directa sin ajuste previo, tal como advierte el autor del modelo original.
- La cuantización Q4_K_M introduce una divergencia medible frente a BF16 (KL de 0,024531 en WikiText-2 y acuerdo top-1 del 92,309%); para tareas sensibles a la precisión conviene validar con datos propios.
- El codificador de visión se ha eliminado en esta conversión: no admite entradas de imagen.
- Idiomas declarados solo inglés y coreano; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad para esta versión.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia incluido en el repositorio y citarse la release original de Qwen3.5-9B-Base.
- El despliegue documentado se limita a llama.cpp con el build enlazado o posterior; no se garantiza compatibilidad con otras herramientas sin verificación.
- No se dispone de información sobre la longitud de contexto nativa máxima del modelo base ni sobre el coste de memoria de la caché KV a 32K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Build de llama.cpp enlazado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
- Fichero de benchmarks del repositorio: BENCHMARKS.md (dentro del repositorio de Hugging Face)
