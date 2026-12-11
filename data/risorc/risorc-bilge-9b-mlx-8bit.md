# risorc/risorc-Bilge-9B-MLX-8bit

## Resumen

risorc-Bilge-9B-MLX-8bit es una cuantizacion no oficial en 8 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica de la agencia cientifica y tecnologica de Turquia). La conversion la ha realizado el usuario independiente risorc mediante `mlx_lm convert -q` con la version 0.32.2 de mlx-lm, y esta disenada especificamente para ejecutarse sobre Apple Silicon a traves del framework MLX. No se ha realizado ningun tipo de entrenamiento ni ajuste fino adicional: solo conversion de formato y cuantizacion de los pesos originales.

El modelo subyacente es un transformer de 9.031.693.312 parametros (aproximadamente 9,03 mil millones) con un vocabulario que emplea los tokens especiales `<|im_start|>` como BOS (id 0) y `<|im_end|>` como EOS (id 1), un esquema heredado de la familia Qwen, tal como indican las etiquetas del repositorio. Se trata de un modelo base puro: no dispone de plantilla de chat ni ha sido alineado para conversacion, por lo que su funcion es la continuacion de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 9B en equipos Apple con memoria unificada de 24 GB o superior, algo imposible con los pesos originales en precision completa. El repositorio ocupa 9,6 GB y la model card advierte explicitamente de que no cabe de forma holgada en un Mac de 16 GB. La licencia es la TÜBİTAK Bilge Community License (bilge-community-1.0), basada en Apache-2.0 con terminos adicionales de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiquetas del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); la coleccion incluye tambien 3, 4, 5, 6 bits y mixta 4-6 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Bilge-9B-base no se detalla en la informacion disponible; las etiquetas del repositorio apuntan a la familia Qwen3, lo que sugiere un transformer decoder-only con atencion por grupos de consultas (GQA) y posiblemente modos de razonamiento, aunque esto no se confirma en la model card. Lo que si es seguro es que esta variante concreta no ha recibido entrenamiento adicional: el autor indica que "the weights were converted and quantized; no training or fine-tuning was done". Por tanto, no hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO, y no se puede afirmar nada sobre innovaciones tecnicas del modelo original mas alla de lo que declare su model card oficial.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion en 8 bits para MLX, que reduce el peso a 9,6 GB y permite su carga en memoria unificada de Apple Silicon. La model card menciona que la temperatura recomendada por el autor original es 0,6 con top_p 0,9 y repetition_penalty 1,1 para texto libre, pero advierte que para numeros, codigo y formatos few-shot debe omitirse la penalizacion por repeticion: con 1,1 la puntuacion GSM8K-TR cayo de 57,5 a menos de 1. Las secuencias comienzan con `<|im_start|>` (BOS, id 0) y terminan con `<|im_end|>` (id 1).

## Capacidades

- Generacion de texto por continuacion: al ser un modelo base, completa prompts en lugar de mantener conversaciones; requiere ejemplos few-shot para tareas de pregunta-respuesta.
- Razonamiento y conocimiento general en turco e ingles, segun los idiomas declarados.
- Aritmetica y resolucion de problemas matematicos: la model card reporta una puntuacion GSM8K-TR de 57,5 en el modelo base (medida que colapso con penalizacion por repeticion).
- Generacion de codigo: no se documenta de forma especifica, pero es una capacidad esperable en un modelo de esta familia; no hay datos que lo confirmen.
- Soporte de tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se menciona.
- Capacidades multilingues: limitadas a turco e ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible; no se documentan.

## Casos de uso

- Continuacion de texto en turco para redaccion asistida: el modelo puede completar parrafos, articulos o documentacion tecnica en turco, aprovechando que es uno de sus dos idiomas declarados y que su entrenamiento base esta orientado a ese idioma. Se usaria con prompts de texto plano y temperatura 0,6.
- Generacion de texto en ingles para borradores y resumenes: aunque el foco es el turco, el modelo declara soporte de ingles y puede emplearse para tareas de continuacion y parafraseo en este idioma.
- Evaluacion de tecnicas de cuantizacion en Apple Silicon: investigadores pueden comparar esta variante de 8 bits con las de 3, 4, 5, 6 bits y mixta 4-6 del mismo autor para estudiar la degradacion de calidad segun la precision, usando el dataset de benchmarks publicado.
- Desarrollo de prototipos locales en macOS: al ejecutarse con mlx-lm sobre memoria unificada de 24 GB o mas, sirve para probar pipelines de generacion de texto sin depender de GPUs dedicadas ni de servicios en la nube.
- Tareas de few-shot learning en turco: la model card recomienda escribir varios ejemplos en el prompt para tareas de pregunta-respuesta, de modo que el modelo puede adaptarse a clasificacion o extraccion de informacion con ejemplos guiados.
- Generacion de datos sinteticos en turco: util para aumentar corpus de entrenamiento o evaluacion en un idioma con menos recursos, siempre que se revise la calidad de las salidas.
- Investigacion sobre modelos base y alineacion: al carecer de plantilla de chat, es un objeto de estudio adecuado para analizar el comportamiento de un modelo base frente a sus versiones ajustadas.

## Benchmarks y rendimiento

La model card incluye una tabla de variantes MLX, pero la fila correspondiente a la variante de 8 bits aparece como "pending" en todas las metricas (tamano, velocidad de generacion, memoria pico, ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR y perplejidad en turco). Por tanto, no se han publicado resultados de benchmarks para esta variante concreta en la informacion disponible.

Como referencia contextual, la model card cita una puntuacion GSM8K-TR de 57,5 para el modelo base (segun la nota sobre penalizacion por repeticion) y ofrece velocidades de generacion de las variantes inferiores medidas en un Mac mini M4 de 16 GB: 26,3 tok/s para 3 bits, 20,7 tok/s para 4 bits, 17,3 tok/s para 5 bits y 14,9 tok/s para 6 bits. Estas cifras corresponden a subconjuntos de 150 elementos por tarea y no deben compararse con resultados de conjuntos completos de otros formatos.

## Requisitos de hardware

- VRAM/memoria estimada: la model card exige un minimo de 24 GB de memoria unificada en Mac; advierte de que no cabe de forma holgada en 16 GB. El repositorio pesa 9,6 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con 24 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA ni AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no en GPUs de consumo convencionales por incompatibilidad de formato.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX) mediante `mlx_lm.generate` o la API de Python `load`/`generate`. No aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles para la variante de 8 bits; la model card los marca como pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| risorc-Bilge-9B-MLX-8bit | 9,03B | no disponible | bilge-community-1.0 | MLX 8 bits, Apple Silicon |
| risorc-Bilge-9B-MLX-4bit | 9,03B (cuantizado) | no disponible | bilge-community-1.0 | MLX 4 bits, Apple Silicon |
| risorc-Bilge-9B-MLX-3bit | 9,03B (cuantizado) | no disponible | bilge-community-1.0 | MLX 3 bits, Apple Silicon |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | bilge-community-1.0 | Pesos originales |

La comparacion mas directa es con las otras variantes MLX del mismo autor, que difieren unicamente en la precision de cuantizacion y, por tanto, en el equilibrio entre calidad, tamano y velocidad. No se dispone de datos de benchmarks publicados para ninguna de ellas en la informacion proporcionada, salvo las velocidades de generacion de las variantes de 3, 4, 5 y 6 bits. Frente al modelo base original, esta variante ocupa menos espacio y permite su ejecucion en Apple Silicon, a costa de una posible perdida de calidad aun no cuantificada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones ni responde a instrucciones de forma nativa; para tareas de pregunta-respuesta hay que usar few-shot en el prompt.
- Cuantizacion no oficial: no ha sido creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM, segun la propia model card.
- Calidad tras la cuantizacion a 8 bits no verificada: los benchmarks de esta variante estan pendientes, por lo que se desconoce la degradacion real frente al modelo original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado en un modelo base sin alineacion.
- Sesgos conocidos: no disponibles; no se documentan en la informacion proporcionada.
- Limitaciones de idioma: solo turco e ingles declarados; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: la bilge-community-1.0 incluye terminos de uso aceptable adicionales a Apache-2.0; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial. "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Penalizacion por repeticion: con valor 1,1 la puntuacion GSM8K-TR colapsa de 57,5 a menos de 1; para numeros y codigo debe omitirse.
- Plataforma: exclusivo para Apple Silicon con MLX; no es portable a otros entornos sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX 3 bits: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX 4 bits: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Variante MLX 5 bits: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX 6 bits: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Variante MLX mixta 4-6 bits: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Dataset de benchmarks de cuantizacion: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
