# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino supervisado (SFT) publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio indica que se trata de un modelo derivado de una base de la familia Qwen 3.5 de aproximadamente 2B de parametros, afinado sobre una variante reducida del dataset GSM8K (problemas aritmeticos de primaria) y entrenado con la libreria TRL. El tag `qwen3_5_text` confirma que la arquitectura subyacente es la de texto de Qwen 3.5.

El modelo tiene 1.881.825.088 parametros segun los pesos en safetensors (3,9 GB en el repositorio), lo que lo situa en la categoria de modelos pequenos, aptos para inferencia en GPU de consumo. La model card es la plantilla autogenerada de Hugging Face y no aporta informacion sustantiva sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion.

Su relevancia es limitada y experimental: se trata de un artefacto de investigacion o de un ejercicio de ajuste fino, sin documentacion tecnica publicada, sin benchmarks y sin licencia declarada. No debe considerarse un modelo listo para produccion sin una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Metodo de entrenamiento | SFT con TRL |
| Dataset declarado en el nombre | GSM8K (variante "min", split s01b) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con 1,88B de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, atencion (MHA/GQA), funcion de activacion ni vocabulario, ya que la model card no incluye la seccion de especificaciones tecnicas.

El entrenamiento se realizo mediante ajuste fino supervisado (SFT) con la libreria TRL, segun los tags del repositorio. El nombre sugiere un experimento sistematico: `gsm8k-min` (subconjunto minimo de GSM8K), `s01b` (posible semilla o split), `language_medium` (probablemente un nivel de dificultad o configuracion de prompt) y `r3` (tercera repeticion o ronda). No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas. Tampoco se documentan hiperparametros, precision (fp16/bf16) ni infraestructura de computo.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento aritmetico basico, presumiblemente orientado a problemas tipo GSM8K, aunque sin evaluacion publicada que lo confirme.
- Ajuste fino especifico para un unico dataset, lo que limita la generalizacion fuera de ese dominio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica con SFT: el modelo sirve como punto de partida para reproducir o comparar recetas de ajuste fino sobre GSM8K con TRL, dado su bajo coste computacional.
- Evaluacion de olvido catastrofico: util para estudiar cuanto conocimiento general conserva una base Qwen 3.5 de 2B tras un SFT agresivo sobre un dataset aritmetico reducido.
- Prototipado de tutores de matematicas: podria emplearse en demos de resolucion paso a paso de problemas aritmeticos de primaria, siempre con validacion humana.
- Generacion de datos sinteticos: como generador auxiliar de problemas y soluciones aritmeticas para aumentar datasets de entrenamiento de modelos mayores.
- Investigacion sobre calibracion y alucinacion: al ser un modelo pequeno y especializado, es un banco de pruebas economico para medir sobreajuste y errores de razonamiento.
- Despliegue en entornos con recursos limitados: sus 1,88B de parametros permiten ejecutarlo en una unica GPU de consumo para pruebas internas, aunque sin garantias de calidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion tipica de 5-6 GB en total).
- VRAM estimada en cuantizacion 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): alrededor de 1,2-1,5 GB para pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) para fp16; A100/H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas; en 4 bits podria caber en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (si la arquitectura `qwen3_5_text` esta soportada por la version correspondiente), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3 | 1,88B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face |
| Qwen 2.5 3B Instruct | 3,09B | 32K (segun model card oficial) | Qwen Research License | Hugging Face |
| SmolLM2 1.7B Instruct | 1,71B | 8K (segun model card oficial) | Apache 2.0 | Hugging Face |

La comparacion es orientativa: el modelo analizado carece de licencia y evaluacion publicadas, por lo que las alternativas citadas ofrecen garantias documentales muy superiores.

## Limitaciones y advertencias

- Model card autogenerada sin informacion sustantiva: no hay datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; contactar con el autor antes de cualquier despliegue.
- Riesgo elevado de sobreajuste al dataset GSM8K y de degradacion en tareas generales tras el SFT.
- Riesgo de alucinacion en razonamiento aritmetico no verificado; no hay benchmarks que lo respalden.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Contexto maximo desconocido: no planificar aplicaciones que dependan de ventanas largas.
- Sin garantias de soporte, mantenimiento ni actualizaciones por parte del autor.
- Fecha de creacion indicada como 2026-12-08, lo que sugiere un posible error de metadatos o un artefacto de prueba; verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Paper de TRL citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
