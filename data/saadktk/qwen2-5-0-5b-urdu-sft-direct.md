# Saadktk/qwen2.5-0.5b-urdu-sft-direct

## Resumen

qwen2.5-0.5b-urdu-sft-direct es un modelo de lenguaje compacto de 0,5 mil millones de parametros derivado de Qwen/Qwen2.5-0.5B, desarrollado por Saadktk en el marco de un proyecto academico sobre modelos bilingues urdu-ingles. El modelo consiste en un ajuste fino supervisado (SFT) directo sobre el modelo base, sin fase previa de preentrenamiento continuo en urdu, y sirve como linea base de ablacion para comparar el efecto del preentrenamiento continuo en el rendimiento en urdu.

Su relevancia radica en que demuestra que es posible mejorar sustancialmente el rendimiento en un idioma de bajos recursos como el urdu mediante SFT sobre un modelo de 0,5B, alcanzando una puntuacion media de 2,88 sobre 5 en evaluacion con LLM-as-a-Judge, frente a 2,45 del modelo base. El formato de conversacion utilizado es ChatML (etiquetas `im_start` e `im_end`) y el contexto nativo es el de la arquitectura Qwen2.5-0.5B (32.768 tokens, segun la documentacion oficial del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B; alcance sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | Urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer causal denso, y se le aplica un ajuste fino supervisado directo (SFT) sobre un conjunto de datos bilingue urdu-ingles. Segun la model card, los datos de SFT incluyen urdu-instruct, Alpaca en urdu y en ingles, Aya (urdu), Dolly y XL-Sum (ur/en). El ajuste se realiza con LoRA, segun las etiquetas del repositorio.

Este modelo es una variable de ablacion del proyecto: no ha pasado por una fase de preentrenamiento continuo (CPT) en urdu. El proyecto completo compara esto con una variante `cpt_sft` entrenada sobre un corpus en urdu compuesto por Wikipedia en urdu, CC-100 urdu y noticias auto-raspadas, con replay de FineWeb-Edu en ingles. El formato de chat usado en el SFT es ChatML.

## Capacidades

- Generacion de texto en urdu e ingles, con capacidad bilingue de compromiso segun el idioma del prompt.
- Conversacion multi-turno mediante plantilla ChatML (etiquetas `im_start` e `im_end`).
- Instrucciones generales (SFT sobre urdu-instruct, Alpaca, Dolly, Aya, XL-Sum).
- Resumen de textos (incluido el conjunto XL-Sum ur/en en el entrenamiento).
- Traduccion y manejo bilingue de prompts cruzados (entrenado con pares ur/en).
- No se documentan capacidades de tool calling, razonamiento multi-paso, modo de pensamiento, vision ni audio.

## Casos de uso

- **Asistente bilingue en aplicaciones de chat**: permite responder en urdu o en ingles segun el idioma del usuario, usando el formato ChatML y una pequena huella de memoria apta para despliegue en CPU o GPU consumer.
- **Prototipado academico y de investigacion en NLP de bajos recursos**: replica la linea base del proyecto para medir el impacto de tecnicas como CPT o instruccion en urdu con un modelo reproducible de 0,5B.
- **Resumen de noticias o documentos en urdu**: el entrenamiento incluye XL-Sum (ur/en), lo que lo hace adecuado para tareas extractivas o abstractivas sencillas sobre textos en urdu.
- **Generacion de respuestas cortas para FAQ o atencion al cliente de bajo riesgo**: con prompts bien acotados y revisión humana posterior, para consultas informativas en urdu.
- **Punto de partida para fine-tuning adicional**: por su tamano y licencia Apache 2.0, sirve como base para adaptaciones especificas en educacion, turismo o traduccion en entornos con recursos limitados.
- **Evaluacion comparativa de metodologias de ajuste**: util como baseline directo en experimentos sobre LoRA, SFT y CPT, al estar documentada la comparativa con `instruct` y `cpt_sft`.

## Benchmarks y rendimiento

Evaluacion con LLM-as-a-Judge (escala 1-5) publicada por el autor:

| Modelo | Global | Prompts en urdu | Prompts en ingles |
|---|---|---|---|
| base | 2,45 | 1,32 | 3,57 |
| instruct | 2,55 | 1,75 | 3,35 |
| sft_direct | 2,88 | 2,56 | 3,20 |
| cpt_sft | 2,90 | 2,59 | 3,20 |

El ajuste directo SFT mejora el rendimiento global frente a la base y frente a la variante instruct, a costa de una ligera caida en ingles. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp16 para 0,5B de parametros, mas el overhead de activaciones y KV cache (KV cache proporcional al contexto).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) con holgura; tambien A100/H100 sin aprovechamiento de su capacidad.
- Cabe en GPU consumer y en CPU; incluso en telefonos de gama alta es viable con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), llama.cpp, Ollama, vLLM y TGI (compatibilidad asumida con el formato Qwen2/safetensors), siempre que se convierta a los formatos soportados por cada herramienta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Urdu (LLM-Judge) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-sft-direct | 0,5B | 32.768 | 2,56 | Apache 2.0 | HF (0 descargas) |
| Qwen/Qwen2.5-0.5B | 0,5B | 32.768 | 1,32 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | 1,75 | Apache 2.0 | Hugging Face |
| cpt_sft (variante del mismo autor) | 0,5B | 32.768 | 2,59 | Apache 2.0 | No disponible publicamente |

El modelo supera a la base Qwen2.5-0.5B y a su variante instruct en prompts en urdu, con una caida moderada en ingles.

## Limitaciones y advertencias

- Tamano de 0,5B: son esperables errores factuales y alucinaciones; el autor advierte explicitamente de ello.
- Repetition penalty 1.1 recomendado en la model card para evitar repeticiones.
- Posible code-switching (mezcla de urdu e ingles) en generaciones largas, segun el autor.
- No apto para usos de alto riesgo (medico, legal, financiero) sin revision humana.
- Ventana de contexto de 32.768 tokens, pero el rendimiento con contextos muy largos no esta validado especificamente.
- El modelo se distribuye como varianza de ablacion: no es un checkpoint final de producto.
- El alcance del recuento de parametros no esta verificado por la plataforma.
- Licencia Apache 2.0: permite uso comercial, con atribucion y sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/Saadktk/qwen2.5-0.5b-urdu-sft-direct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
