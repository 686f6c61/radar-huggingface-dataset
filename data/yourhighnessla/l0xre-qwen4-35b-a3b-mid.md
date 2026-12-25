# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid

## Resumen

L0xRE-Qwen4-35B-A3B-Mid es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B publicada por el usuario YourHighnessLA bajo el formato propietario L0xRE v0.1.8. Se trata de un artefacto de precisión elevada con un cuerpo y cabecera de aproximadamente 12,06 GiB y una perplejidad (PPL) de 7,3992, distribuido en dos ficheros GGUF que suman unos 29,3 GB junto con un modelo borrador especulativo DFlash2 en Q6_K y un proyector de visión BF16.

El paquete está optimizado para ejecución íntegramente en GPU con residencia completa de pesos en tarjetas de 16 GB o más (con soporte declarado para ventanas de 512K y 1M de tokens) y para GPUs de 12 GB como la RTX 3060 mediante descarga parcial de expertos a CPU (`--cpu-moe`). Su relevancia actual radica en que combina decodificación especulativa nativa, ventana de contexto de hasta 1M tokens y un runtime especializado (L0xRE-NEXT v0.2.1) que reporta decodificaciones de 268 a 414 tokens por segundo en RTX 5090.

La información disponible sobre el modelo base es limitada: no se detallan el número de parámetros activos, la composición del dataset de entrenamiento ni evaluaciones de benchmarks académicos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según la etiqueta `A3B` del modelo base; detalles de capas y atención no disponibles |
| Parametros totales | 35B (según el identificador del modelo base Qwen4-35B-A3B); recuento sin verificar |
| Parametros activos | 3B aproximados (según la nomenclatura `A3B`); cifra exacta no disponible |
| Longitud de contexto | Hasta 1.000.000 tokens (etiqueta `1m-context`); soporte también declarado para 512K |
| Tipos de cuantizacion | GGUF con precisión elevada L0xRE v0.1.8; tabla PLE en Q5_1; borrador especulativo en Q6_K; proyector de visión en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards), más GGUF auxiliares para borrador especulativo y proyector de visión |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y del orden de 3.000 millones activos por token según la nomenclatura del identificador. La cuantización L0xRE v0.1.8 se distribuye en dos shards: uno de 13.968.007.904 bytes con cuerpo y cabecera de mayor precisión en GPU y el embedding de tokens en CPU, y otro de 15.360.344.256 bytes que contiene una tabla PLE (n-gram) en Q5_1 mapeada en memoria del host.

El paquete incorpora además un modelo borrador especulativo DFlash2 en Q6_K (335.232.064 bytes, con `--spec-draft-n-max 3`) para decodificación especulativa, y un proyector de visión BF16 (902.822.144 bytes) cargado bajo demanda. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, técnica de alineación (RLHF, DPO) ni innovaciones de atención específicas.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en la model card).
- Razonamiento y generación de código: la documentación del runtime reporta pruebas de decodificación con prompts de ensayo y código.
- Capacidades de visión: el paquete incluye un proyector de visión BF16 cargable bajo demanda, lo que indica soporte multimodal de entrada de imagen, aunque los detalles no están documentados.
- Ventana de contexto extensa de hasta 1M tokens, apta para documentos largos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante el borrador DFlash2 incluido, que acelera la generación.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere integración con APIs tipo servidor de inferencia.
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Análisis de documentación extensa: el modelo soporta hasta 1M tokens de contexto, lo que permite procesar manuales técnicos, contratos o expedientes completos sin truncado ni estrategias de resumen previo.
- Generación de código asistida: el runtime reporta tasas de 414 tokens por segundo en RTX 5090 con prompts de código, lo que lo hace viable para autocompletado y revisión de código en entornos de desarrollo locales.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: con residencia completa de pesos en GPU (unos 12,06 GiB de cuerpo y cabecera más auxiliares), el modelo cabe en tarjetas de 16 GB como la RTX 4090, permitiendo inferencia local de un MoE de 35B.
- Inferencia en hardware de gama media: con `--cpu-moe` el modelo se ejecuta en una RTX 3060 de 12 GB descargando parte de los expertos a memoria de CPU, alcanzando 105-150 tokens por segundo según el perfil `qwen4-mid-12gb`.
- Procesamiento multimodal: el proyector de visión BF16 permite incorporar entrada de imagen a la conversación, útil para extracción de información de capturas, diagramas o documentos escaneados.
- Servicio conversacional autoalojado: los tags `conversational` y `endpoints_compatible` indican que puede servirse como endpoint de chat interno en una organización sin depender de APIs externas.
- Aplicaciones de razonamiento con respuesta rápida: el borrador especulativo DFlash2 reduce el tiempo por ronda de generación (incrementos declarados del 11% al 62% frente a la versión 0.2.0 del runtime).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas de velocidad del runtime L0xRE-NEXT v0.2.1 y la perplejidad de la cuantización:

| GPU | Perfil | Decodificación ensayo / código (t/s) | Mejora frente a v0.2.0 (prompt corto) | Mejora tras 20K tokens | Prompt de 10K (t/s) | Pico MiB |
|---|---|---:|---:|---:|---:|---:|
| RTX 5090 | `qwen4-mid-1m` | 268 / 414 | +41% / +62% | +40% / +46% | 6.329 | 15.012 |
| RTX 4090 | `qwen4-mid-1m` | 228 / 312 | +26% / +28% | — | 6.731 | 14.680 |
| RTX 3060 | `qwen4-mid-12gb` | 105 / 150 | +11% / +14% | — | — | 10.165 |

Perplejidad de la cuantización: 7,3992. Pruebas con prompts muestreados de ensayo y código, 5 semillas, dos puntos de inicio por versión, cada ejecución con su propio lanzador en Linux. RTX 3060 a 212 W, RTX 4090 a 300 W. El perfil `qwen4-mid-12gb` mantiene parte de los expertos en memoria de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,06 GiB de cuerpo y cabecera en GPU; el pico medido es de 15.012 MiB en RTX 5090 (perfil `qwen4-mid-1m`) y 14.680 MiB en RTX 4090, lo que confirma la necesidad de al menos 16 GB de VRAM para residencia completa con el perfil 1M.
- GPU recomendadas: RTX 5090 (268/414 t/s), RTX 4090 (228/312 t/s); con descarga de expertos a CPU, RTX 3060 de 12 GB (105/150 t/s, perfil `qwen4-mid-12gb`).
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 (16 GB o más) con residencia completa; en RTX 3060 de 12 GB de forma parcial con `--cpu-moe`.
- El espacio total de disco es de 30,6 GB para el repositorio, que incluye el borrador especulativo (335 MB) y el proyector de visión (903 MB).
- Opciones de despliegue: runtime L0xRE v0.1.8 o superior; se recomienda L0xRE-NEXT v0.2.1. No se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: entre 105 y 414 tokens por segundo según GPU y tarea de decodificación, y hasta 6.731 t/s en prefill de prompt de 10K tokens en RTX 4090 (6.329 en RTX 5090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B-Mid | 35B totales, ~3B activos | Hasta 1M tokens | GGUF (L0xRE) | Apache 2.0 | Cuantización de alta precisión con borrador especulativo y proyector de visión; requiere runtime L0xRE |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Pesos originales | No disponible | Modelo base sobre el que se cuantiza; sin detalles adicionales en la información proporcionada |

No hay disponibles en la información proporcionada otros modelos comparables de la misma categoría ni datos de rendimiento del modelo base frente a alternativas.

## Limitaciones y advertencias

- Requiere un runtime específico: L0xRE v0.1.8+ y, preferiblemente, L0xRE-NEXT v0.2.1; no se declara compatibilidad con herramientas estándar como llama.cpp, vLLM u Ollama.
- El shard 2 (tabla PLE n-gram en Q5_1) se mapea desde memoria del host, por lo que el rendimiento depende de la RAM del sistema y de su ancho de banda, no solo de la GPU.
- La model card no documenta el dataset de entrenamiento ni evaluación académica; el riesgo de alucinación y sesgos no puede acotarse con datos.
- Idiomas soportados no disponibles; no se garantiza calidad en castellano u otros idiomas distintos de los entrenados en el modelo base.
- El recuento de parámetros indicado en la información está sin verificar; el tamaño de los pesos corresponde a la cuantización, no al modelo en precisión completa.
- En la RTX 3060 de 12 GB parte de los expertos residen en CPU, lo que implica penalización de latencia en comparación con los perfiles con pesos totalmente en GPU.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del runtime L0xRE antes de desplegar en producción.
- La model card menciona el uso de `SHA256SUMS` y un fichero `build_receipt_mid_13g.json`; se recomienda verificar los digests antes de usar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Notas de la versión del runtime L0xRE-NEXT v0.2.1: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.1
