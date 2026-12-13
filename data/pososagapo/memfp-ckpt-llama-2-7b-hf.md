# PososAgapo/memfp-ckpt-llama-2-7b-hf

## Resumen

`PososAgapo/memfp-ckpt-llama-2-7b-hf` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo. No se trata de un modelo entrenado para uso final, sino de una colección de pesos resultantes de ejecuciones cortas de preentrenamiento continuado (continued pretraining) sobre `meta-llama/Llama-2-7b-hf`, de unos pocos cientos de pasos cada una, organizadas en carpetas separadas por ejecución y paso. El autor indica explícitamente que no está pensado como modelo utilizable.

La relevancia es por tanto acotada: sirve como material reproducible para estudiar dinámicas de entrenamiento, comparar estados intermedios de un mismo modelo base o auditar cambios de pesos en fases tempranas de preentrenamiento continuado. No hay información sobre el corpus utilizado, la configuración del optimizador ni los hiperparámetros, más allá de la referencia al modelo base.

El repositorio ocupa 13,5 GB, lo que es coherente con alojar varias copias completas de los pesos de un transformer de 7 000 millones de parámetros en precisión de 16 bits (cada checkpoint ronda los 13,5 GB). No se han publicado descargas ni interacciones, y la model card no incluye resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 2 7B) |
| Parametros totales | 7 000 millones (aproximado, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 soporta 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y sin sesgos en las capas lineales. El repositorio no redefine la arquitectura; únicamente contiene pesos modificados mediante preentrenamiento continuado.

El entrenamiento consistió, según la model card, en ejecuciones de prueba cortas de preentrenamiento continuado de unos pocos cientos de pasos cada una, con una carpeta por ejecución y paso. No se especifica el número de tokens procesados, la composición del dataset, la tasa de aprendizaje, el tamaño de batch ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). La carga se realiza indicando la subcarpeta correspondiente mediante `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")`.

## Capacidades

- Generación de texto autoregresiva, heredada de la arquitectura Llama 2 7B.
- Razonamiento básico y respuesta a instrucciones en la medida en que el checkpoint lo conserve tras el preentrenamiento continuado (no verificado).
- Capacidad de código y matemáticas: no documentada para estos checkpoints.
- Tool calling / function calling: no disponible de forma nativa en Llama 2 7B base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el modelo base Llama 2 está orientado principalmente al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento continuado: comparar los pesos de distintas carpetas (ejecución y paso) para analizar cómo evolucionan los parámetros en las primeras fases de entrenamiento sobre un modelo base conocido.
- Auditoría de cambios de pesos: usar los checkpoints intermedios para estudiar deriva de representaciones, normas de gradiente implícitas o cambios en capas concretas respecto a Llama 2 7B original.
- Reproducibilidad de experimentos: servir como referencia pública de estados intermedios para replicar o contrastar metodologías de continued pretraining en entornos de investigación.
- Análisis de olvido catastrófico: evaluar con benchmarks controlados si unos pocos cientos de pasos de preentrenamiento continuado degradan capacidades del modelo base en tareas como MMLU o GSM8K.
- Estudio de catástrofe/estabilidad numérica: inspeccionar los pesos en busca de valores anómalos tras entrenamientos cortos, útil para depurar pipelines de entrenamiento.
- Docencia y formación: material de ejemplo para explicar qué es un checkpoint, cómo se estructura un repositorio con múltiples subcarpetas y cómo cargar estados intermedios con `transformers`.
- Base para experimentos de merging: emplear estos checkpoints como candidatos en técnicas de interpolación de pesos o task arithmetic dentro de un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 14 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para uso cómodo.
- VRAM estimada en cuantización 8 bits: aproximadamente 7-8 GB; en 4 bits, alrededor de 4-5 GB (aunque el repositorio no publica versiones cuantizadas, pueden generarse a partir de los safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) para fp16 con batch pequeño; GPUs de 8 GB solo con cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: `transformers` (carga por subcarpeta), vLLM y TGI si se convierte a un formato compatible, llama.cpp/Ollama tras conversión a GGUF. No se distribuyen pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles; dependen del hardware y del backend, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Naturaleza |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-llama-2-7b-hf | ~7 000 M | no disponible (base: 4096) | Llama 2 Community License | Hugging Face, checkpoints de investigación | Pesos intermedios, no apto para uso final |
| meta-llama/Llama-2-7b-hf | 7 000 M | 4096 | Llama 2 Community License | Hugging Face, ampliamente usado | Modelo base oficial |
| meta-llama/Llama-2-7b-chat-hf | 7 000 M | 4096 | Llama 2 Community License | Hugging Face | Modelo ajustado para diálogo |
| Mistral-7B-v0.1 | 7 200 M | 8192 | Apache 2.0 | Hugging Face | Modelo base alternativo con licencia permisiva |

## Limitaciones y advertencias

- El autor indica explícitamente que estos pesos no están pensados como modelos utilizables; su calidad y comportamiento no están evaluados.
- No se documenta el corpus de preentrenamiento continuado, por lo que se desconocen sesgos introducidos y posibles contaminaciones.
- Riesgo elevado de alucinación y de degradación de capacidades respecto al modelo base tras un entrenamiento corto no validado.
- Idiomas soportados no documentados; se espera un sesgo hacia el inglés heredado de Llama 2.
- Longitud de contexto no confirmada para estos checkpoints; debe asumirse la del modelo base (4096 tokens) salvo verificación.
- Licencia Llama 2 Community License: uso comercial permitido con condiciones (incluida la política de uso aceptable y obligaciones de atribución); debe revisarse `LICENSE.txt`, `USE_POLICY.md` y `NOTICE` incluidos en el repositorio.
- No apto para producción: sin benchmarks, sin evaluación de seguridad y sin garantías de estabilidad.
- El repositorio contiene múltiples subcarpetas; es necesario seleccionar la correcta con `subfolder` para cargar un checkpoint concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-llama-2-7b-hf
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Política de uso aceptable de Llama 2: https://ai.meta.com/llama/use-policy/
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
