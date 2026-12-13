# serialhex/gemma4-26b-biblical-qlora-gt

## Resumen

`serialhex/gemma4-26b-biblical-qlora-gt` es un ajuste fino QLoRA del modelo base `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Lo desarrolla el usuario serialhex y esta especializado en teologia cristiana, exegesis biblica y razonamiento sobre pasajes de las Escrituras. El modelo no pretende ser un memorizador de la Biblia, sino un razonador que lee pericopas completas (el pasaje, su argumento y la escena narrada) en lugar de versiculos aislados.

La variante "GT" (Grug-Think) se diferencia de su predecesor en el formato de la traza de razonamiento: las etiquetas think se han reescrito para ser cortas, densas y declarativas, eliminando narracion conversacional. El objetivo es reducir el numero de tokens generados por respuesta manteniendo la misma calidad de salida, lo que se traduce en menor latencia y menor coste de inferencia.

El modelo se entreno sobre el dataset publico CC0 `serialhex/Open-Biblical-Dataset`, que incluye la World English Bible (dominio publico), los credos primitivos, la Didache, escritos patristicos y textos de logica y filosofia clasica. La licencia del modelo es CC0-1.0. Es relevante para desarrolladores que construyen asistentes teologicos, herramientas de estudio biblico o pipelines de RAG sobre texto sagrado, y que necesitan un modelo con razonamiento explicito y bajo coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 26.000 millones |
| Parametros activos | ~4.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento; GGUF disponible en repo hermano (ver enlaces) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es en ingles) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos con 26.000 millones de parametros totales y unos 4.000 millones activos por token. El ajuste se realizo con QLoRA (cuantizacion de bajo rango) usando las librerias `trl` y `unsloth`, con un regimen de supervised fine-tuning (SFT) sobre el dataset `serialhex/Open-Biblical-Dataset`. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las fuentes citadas: World English Bible, credos primitivos, Didache, escritos patristicos y textos de logica y filosofia clasica.

La innovacion principal de la variante GT es la reescritura de las trazas de razonamiento. El dataset original `Open-Biblical-Dataset` producia razonamientos "en forma de ensayo", con narracion conversacional del estilo "Let me consider the context... First, I'll note that...". La variante GT aplica una pasada de reescritura que convierte esas trazas en razonamiento corto, denso y declarativo, manteniendo la misma hipotesis, la misma verificacion y la misma conclusion, pero eliminando el relleno. El resultado es un modelo que genera menos tokens por respuesta con calidad de salida equivalente, lo que reduce latencia y coste. No se menciona el uso de RLHF o DPO; el entrenamiento es SFT.

## Capacidades

- Generacion de texto y razonamiento teologico sobre pasajes biblicos, con lectura a nivel de pericopa en lugar de versiculo aislado.
- Traza de razonamiento explicita mediante etiquetas think, reescrita en formato corto y denso para reducir tokens generados.
- Manejo de tensiones doctrinales reales (gracia y respuesta humana, soberania y libertad) sin aplanarlas a una sola mitad.
- Presentacion de desacuerdos historicos entre tradiciones cristianas, mostrando la forma del desacuerdo en lugar de elegir una denominacion.
- Capacidad de razonamiento general heredada del modelo base Gemma 4 26B-A4B, incluyendo codigo y matematicas (no validada especificamente en la informacion disponible).
- Soporte multilingue: no disponible; el dataset de entrenamiento es en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque la traza think sugiere capacidad de razonamiento encadenado.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Estudio biblico asistido con RAG: el modelo esta disenado para razonar sobre un pasaje una vez que lo tiene en contexto. Se puede integrar en un pipeline que recupere los capitulos relevantes mediante embeddings o grep y los inyecte antes de la respuesta, dejando la memorizacion a la recuperacion y el razonamiento al modelo.
- Atencion a preguntas teologicas complejas: preguntas como "por que permite Dios el sufrimiento" o "que quiso decir Pablo" se responden con contexto de pericopa y traza de razonamiento verificable, en lugar de versiculos aislados o respuestas evasivas.
- Herramientas de discipulado y formacion: catequesis o grupos de estudio que necesitan explicaciones que reconozcan desacuerdos historicos entre tradiciones sin imponer una denominacion.
- Generacion de material de estudio con fuentes verificables: el dataset de entrenamiento es CC0 y publico, lo que permite auditar las fuentes y citar la World English Bible, los credos y la Didache.
- Despliegue local sin GPU: el repo hermano GGUF permite ejecutar el modelo con llama.cpp u Ollama en hardware de consumo, util para investigadores que trabajan con texto sagrado en entornos sin nube.
- Prototipado de asistentes teologicos de bajo coste: la variante GT reduce tokens de razonamiento por respuesta, lo que abarata la inferencia en produccion para aplicaciones de chat multi-turno.
- Investigacion sobre razonamiento explicito: la traza think corta y densa facilita el analisis de cadenas de razonamiento en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo MoE de 26.000 millones de parametros totales requiere almacenar todos los pesos; en precision completa (BF16) serian aproximadamente 52 GB, y en cuantizacion de 4 bits alrededor de 13-15 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar A100 80GB o H100 para BF16, y GPUs de consumo de gama alta (RTX 4090 24GB) para cuantizaciones de 4 bits.
- Cabe en consumer GPU: no confirmado; la existencia de un build GGUF en el repo hermano sugiere que se puede ejecutar en hardware de consumo con cuantizacion.
- Opciones de despliegue: transformers (pipeline de text-generation), llama.cpp y Ollama mediante el GGUF `serialhex/gemma4-26b-biblical-gguf-gt`. vLLM y TGI: no disponible.
- Latencia y throughput: no disponible. La variante GT esta optimizada para reducir tokens generados por respuesta, lo que deberia mejorar latencia y coste frente a la variante no-GT, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-26b-biblical-qlora-gt (este) | 26B totales, ~4B activos (MoE) | no disponible | Teologia biblica, razonamiento corto | CC0-1.0 | Hugging Face + GGUF |
| gemma4-26b-biblical-qlora | 26B totales, ~4B activos (MoE) | no disponible | Teologia biblica, razonamiento en forma de ensayo | CC0-1.0 | Hugging Face |
| gemma4-12b-biblical-qlora-gt | 12B (no confirmado si MoE) | no disponible | Teologia biblica, razonamiento corto | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos (MoE) | no disponible | Proposito general, instruction-tuned | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado sobre fuentes cristianas (World English Bible, credos, patristica) y puede reflejar una perspectiva teologica concreta; aunque se le entrena para presentar desacuerdos, no se garantiza neutralidad entre tradiciones.
- Riesgo de alucinacion: el autor advierte explicitamente que el modelo no es un motor de memorizacion biblica y que su recuerdo de redaccion exacta y referencias cruzadas se degrada como en cualquier LLM. Se recomienda RAG para precision textual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el dataset de entrenamiento es en ingles, por lo que el rendimiento en castellano u otros idiomas no esta validado.
- Restricciones de licencia: la licencia es CC0-1.0, lo que permite uso comercial sin restricciones conocidas, pero el modelo base `google/gemma-4-26B-A4B-it` puede tener sus propios terminos que conviene revisar.
- Caveat para produccion: el repositorio pesa 273,1 GB, lo que implica requisitos de almacenamiento y transferencia considerables; el despliegue en BF16 requiere hardware de gama alta.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que no hay validacion comunitaria extensa.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/serialhex/gemma4-26b-biblical-qlora-gt
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante sin Grug-Think: https://huggingface.co/serialhex/gemma4-26b-biblical-qlora
- Build GGUF: https://huggingface.co/serialhex/gemma4-26b-biblical-gguf-gt
- Dataset de entrenamiento: https://huggingface.co/datasets/serialhex/Open-Biblical-Dataset
- Dataset con razonamiento reescrito: https://huggingface.co/datasets/serialhex/Open-Biblical-Dataset-GT
- Modelo hermano 12B: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora
- Modelo hermano 12B cuantizado: https://huggingface.co/serialhex/gemma4-12b-biblical-gguf
- Modelo hermano 12B con Grug-Think: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora-gt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
