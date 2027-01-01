# QUASAR-QAT/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por QUASAR-QAT. Está pensada para ejecución local en Apple Silicon mediante `mlx-vlm`, `mlx-lm` y LM Studio, y conserva el codificador visual completo, el tokenizador y la plantilla de chat del modelo original. El repositorio ocupa 19,2 GB (el autor indica 19,15 GB) e incluye el pipeline `image-text-to-text`.

El modelo base resuelve tareas de visión y lenguaje (generación de texto a partir de imágenes, razonamiento multimodal y conversación multi-turno). La contribución de esta release es la cuantización: según la model card, reduce la KLD de chat un 56–62 % respecto a otras releases MLX 4 bits de la comunidad y obtiene el menor error de cola p99.9 (4,470) y la mayor concordancia Top-1 (93,61 %) frente a logits BF16 de referencia en 40 particiones de chat de 2048 tokens.

Es relevante ahora porque permite desplegar un modelo multimodal de 30 mil millones de parámetros en Macs con 24 GB o 32 GB de memoria unificada, sin depender de GPUs dedicadas, con una fidelidad frente al BF16 superior a las alternativas MLX publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el autor no detalla la arquitectura interna) |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor ofrece también una release GGUF con 11 niveles y drafters DFlash |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de MLX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, etc.) ni sobre los datos de entrenamiento, número de tokens o métodos de alineación (RLHF/DPO). La model card de esta release solo describe el proceso de cuantización y su evaluación.

La innovación técnica destacable de esta publicación es el propio pipeline de cuantización QAT de QUASAR-QAT, evaluado comparando los logits de la versión 4-bit contra los logits exactos en BF16 del modelo original. El autor mide KLD, error de cola p99.9 y concordancia Top-1 sobre 40 splits de chat multi-turno de 2048 tokens, y reporta mejoras sustanciales frente a las releases 4-bit de `mlx-community`, `Duckets`, `Shiftedx` y `lmstudio-community`, así como frente a `avi0n/oQ4e` (20,56 GB), que es 1,41 GB más grande.

## Capacidades

- Generación de texto e interacción conversacional multi-turno (pipeline `image-text-to-text`).
- Comprensión de imágenes y texto mediante codificador visual completo incluido en el repositorio.
- Razonamiento multimodal (etiqueta `reasoning` en los tags del repositorio).
- Compatible con `mlx-vlm` para visión + texto y con `mlx-lm` para texto y servidor compatible con la API de OpenAI.
- Integración directa en LM Studio en Apple Silicon.
- Capacidades multilingües: no disponibles (el autor no las declara).
- Tool calling, soporte de agentes y otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local: el codificador visual incluido permite pasar una imagen junto con un prompt y obtener descripciones detalladas con `mlx-vlm`, sin enviar datos a servicios externos.
- Asistentes conversacionales privados en Mac: ejecutando `mlx_lm.server` se expone un servidor compatible con OpenAI en el puerto 8080, adecuado para prototipos y herramientas internas que no pueden salir a la nube.
- Evaluación de modelos multimodales: investigadores que necesitan reproducir comparativas de fidelidad 4-bit frente a BF16 pueden usar las métricas KLD y Top-1 ya publicadas como referencia.
- Documentación técnica asistida por imagen: subir capturas de diagramas, interfaces o gráficos y pedir explicaciones o extracción de información, con el modelo corriendo en memoria unificada.
- Pruebas de integración en pipelines locales de agentes visuales: usar la salida del modelo como entrada para pasos posteriores dentro de un flujo controlado por el desarrollador, sin coste por token.
- Desarrollo y depuración de aplicaciones LM Studio en Apple Silicon: este checkpoint sirve como modelo de referencia 4-bit con la menor KLD de chat documentada entre las releases públicas MLX.

## Benchmarks y rendimiento

El autor publica una comparativa de fidelidad frente a logits BF16 sobre 40 × 2048 tokens de chat multi-turno:

| Release MLX | Tamaño | Chat KLD ↓ | Chat p99.9 ↓ | Chat Top-1 ↑ |
|---|---:|---:|---:|---:|
| **QUASAR Muse-Glimmer-1.5-30B-MLX-4bit** | 19,15 GB | **0,04517** | **4,470** | **93,61 %** |
| avi0n/Muse-Glimmer-1.5-30B-oQ4e | 20,56 GB | 0,05108 | 5,233 | 93,43 % |
| lmstudio-community/Muse-Glimmer-1.5-30B-MLX-4bit | 17,38 GB | 0,10290 | 5,318 | 89,77 % |
| Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX | 16,51 GB | 0,10325 | 5,414 | 89,76 % |
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit | 19,51 GB | 0,11838 | 6,922 | 88,57 % |
| mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit | 19,51 GB | 0,11838 | 6,922 | 88,57 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica que cabe en Macs con 24 GB+ o 32 GB+ de memoria unificada.
- VRAM: no aplica en MLX; se usa memoria unificada del sistema Apple Silicon.
- GPU recomendadas: Apple Silicon (no se especifica el chip mínimo); el autor no menciona GPUs NVIDIA ni AMD.
- Compatibilidad con GPU consumer: no disponible para RTX 4090 u otras; esta release está orientada exclusivamente a Apple Silicon (etiqueta `apple-silicon`).
- Opciones de despliegue: `mlx-vlm` (visión + texto), `mlx-lm` (texto y servidor OpenAI-compatible), LM Studio. Para GPUs existen alternativas GGUF publicadas por el mismo autor (`QUASAR-QAT/Muse-Glimmer-1.5-30B-GGUF`) para `llama.cpp`, Ollama y LM Studio.
- Latencia y throughput: no disponible (el autor no publica mediciones).

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos fuera de las releases MLX 4-bit del mismo modelo base, que se recogen en la tabla de benchmarks. Frente a ellas, la principal diferencia es la fidelidad y el tamaño:

| Modelo | Tamaño | Licencia | Disponibilidad | Fidelidad frente a BF16 |
|---|---:|---|---|---|
| QUASAR-QAT/Muse-Glimmer-1.5-30B-MLX-4bit | 19,15 GB | Apache 2.0 | Hugging Face, mlx | KLD chat 0,04517; Top-1 93,61 % |
| avi0n/Muse-Glimmer-1.5-30B-oQ4e | 20,56 GB | no disponible | Hugging Face, mlx | KLD chat 0,05108; Top-1 93,43 % |
| mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit | 19,51 GB | no disponible | Hugging Face, mlx | KLD chat 0,11838; Top-1 88,57 % |

No se identifican modelos comparables de distintos parámetros o arquitectura en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño "30B" procede del nombre del modelo.
- No se documentan sesgos, composición del dataset ni evaluaciones de seguridad, por lo que el riesgo de alucinación no está cuantificado.
- No se indica la longitud de contexto máxima ni el soporte multilingüe; en contextos muy largos el comportamiento no es conocido.
- La release es exclusiva de MLX/Apple Silicon; no se puede cargar en vLLM, TGI ni GPUs NVIDIA sin usar la versión GGUF.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales del modelo base.
- Las métricas de fidelidad publicadas son autoinformadas por el autor y se basan en KLD y Top-1 sobre chat, no en benchmarks estandarizados de tareas.
- La release no menciona ni evalúa capacidades de tool calling, agentes o thinking; no deben darse por presentes.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la información, por lo que no hay evidencia de uso en producción.

## Enlaces

- [Hugging Face: QUASAR-QAT/Muse-Glimmer-1.5-30B-MLX-4bit](https://huggingface.co/QUASAR-QAT/Muse-Glimmer-1.5-30B-MLX-4bit)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Release GGUF del autor: QUASAR-QAT/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/QUASAR-QAT/Muse-Glimmer-1.5-30B-GGUF)
- Otros enlaces (papers, blogs, demos): no disponible.
