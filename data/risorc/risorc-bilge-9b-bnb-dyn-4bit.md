# risorc/risorc-Bilge-9B-bnb-dyn-4bit

## Resumen

risorc-Bilge-9B-bnb-dyn-4bit es una cuantizacion no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica y matematicas del consejo cientifico y tecnologico de Turquia). El modelo original es un transformer denso de 9.031.693.312 parametros orientado a generacion de texto en turco e ingles, y esta cuantizacion lo adapta para su uso con transformers y bitsandbytes en GPUs NVIDIA.

La relevancia de esta variante concreta reside en su esquema de cuantizacion dinamica de 4 bits: aplica NF4 (el mismo formato del repositorio bnb-4bit plano) pero mantiene en 16 bits las tensiones que un escaneo de sensibilidad por tensor identifico como criticas —el primer bloque, el MLP del ultimo bloque, `layers.1.mlp.up_proj` y todas las `v_proj`—. La cabeza de salida tampoco se cuantiza. El resultado ocupa 7,31 GB en disco frente a los 18,06 GB del BF16 original, con una perdida de calidad medida inferior a la de la cuantizacion 4 bits plana en las tareas evaluadas.

Es importante subrayar que se trata de un modelo base, no de un modelo de chat: no dispone de plantilla de conversacion y su funcion es continuar texto. No ha sido creado, probado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM, y se distribuye bajo la licencia Bilge Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3, segun tags del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits dinamico (NF4 con tensores selectos en 16 bits); existen variantes bnb-4bit y bnb-8bit del mismo autor |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 con terminos adicionales de uso aceptable) |
| Formato de pesos | safetensors (cuantizacion bitsandbytes, libreria transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de aproximadamente 9.000 millones de parametros, identificado en los tags del repositorio como perteneciente a la familia Qwen3. Esta ficha describe una conversion de formato y cuantizacion: no se realizo entrenamiento ni ajuste fino sobre los pesos, solo se modificaron los ficheros originales (conversion de formato y cuantizacion). Por tanto, los datos de entrenamiento, el numero de tokens y la composicion del dataset corresponden al modelo original Bilge-9B-base y no se detallan en la informacion disponible.

La innovacion tecnica de esta variante es el esquema de cuantizacion dinamica: un escaneo de sensibilidad por tensor determina que bloques se mantienen en 16 bits (primer bloque, MLP del ultimo bloque, `layers.1.mlp.up_proj` y todas las proyecciones `v_proj`), mientras el resto se cuantiza a NF4. La cabeza de salida queda sin cuantizar. El tokenizador original se conserva, con `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1).

## Capacidades

- Generacion de texto por continuacion: el modelo completa texto a partir de un prompt; no mantiene conversaciones por si mismo.
- Razonamiento y conocimiento general: evaluado en ARC-Challenge-TR, HellaSwag-TR y PIQA-TR, con puntuaciones que se detallan en la seccion de benchmarks.
- Razonamiento matematico basico: evaluado en GSM8K-TR con protocolo de 8 ejemplos (8-shot).
- Capacidades bilingues: turco e ingles, con perplejidad medida en Wikipedia en turco y en wikitext-2 en ingles.
- Aprendizaje en contexto (few-shot): al carecer de plantilla de chat, el uso previsto para tareas de pregunta-respuesta pasa por incluir varios ejemplos en el prompt.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.
- No dispone de soporte de agentes ni de razonamiento multi-paso especifico mas alla de lo que permita el prompt.

## Casos de uso

- Continuacion de texto en turco: el modelo puede emplearse para autocompletar parrafos, redactar borradores o generar contenido en turco, aprovechando su entrenamiento principal en ese idioma y su perplejidad de 18,27 en Wikipedia turca.
- Clasificacion y respuesta por verosimilitud: como en la evaluacion de ARC-TR y HellaSwag-TR, puede puntuar opciones o finales alternativos calculando la log-verosimilitud de cada candidato, util para sistemas de seleccion multiple.
- Evaluacion comparativa de cuantizaciones: sirve como referencia practica para medir el impacto de la cuantizacion dinamica frente a BF16 y bnb-4bit plano sobre el mismo arnes de evaluacion.
- Generacion asistida con ejemplos (few-shot): para tareas de extraccion o transformacion de texto en turco, se pueden incluir varios ejemplos en el prompt y dejar que el modelo continue el patron.
- Investigacion sobre cuantizacion: el repositorio de benchmarks asociado (risorc/risorc-Bilge-9B-quantization-benchmarks) permite reproducir y auditar las mediciones de calidad entre variantes.
- Despliegue en GPU de gama media: con 7,31 GB en disco, es viable en tarjetas consumer con suficiente VRAM para experimentacion local con texto en turco, algo inviable con el BF16 de 18 GB.
- Razonamiento matematico elemental en turco: con prompts de 8 ejemplos y sin penalizacion de repeticion, puede resolver problemas aritmeticos sencillos del estilo GSM8K-TR.

## Benchmarks y rendimiento

Resultados medidos por el autor con un unico arnes sobre los conjuntos oficiales completos de BILGEM-AI en turco:

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| bnb-4bit | 6,42 | 71,67 | 59,85 | 73,01 | 53,37 | 64,48 (-1,45) | 18,71 | 16,67 |
| bnb-8bit | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| bnb-dyn-4bit (este repo) | 7,31 | 72,61 | 60,04 | pendiente | pendiente | pendiente | pendiente | pendiente |

Notas sobre la medicion: ARC-TR usa 1.172 preguntas de test con log-verosimilitud por etiqueta; HellaSwag-TR usa 1.554 items con log-verosimilitud de cada final; PIQA-TR usa 1.838 items de validacion con log-verosimilitud normalizada por longitud; GSM8K-TR usa 1.319 problemas en modo 8-shot, greedy y sin penalizacion de repeticion, con coincidencia exacta del numero final; la perplejidad se calcula sobre 64 ventanas de 512 tokens. El ruido entre ejecuciones del arnes es de aproximadamente ±0,3 puntos. Estas cifras no coinciden con las de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no estan publicados; solo PIQA-TR se reproduce con cercania. La tabla sirve para comparar cuantizaciones entre si, no con otras clasificaciones publicas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,31 GB de pesos mas 1-2 GB adicionales de margen, segun indica el autor.
- Requiere GPU NVIDIA, ya que bitsandbytes no soporta otros aceleradores en este contexto.
- GPU recomendadas: A100, H100 o RTX 4090 para despliegue comodo; tarjetas consumer con 10-12 GB o mas de VRAM pueden alojar el modelo con margen ajustado.
- Cabe en GPU consumer: si, en modelos con al menos 10 GB de VRAM efectivos (por ejemplo, RTX 3080 12 GB, RTX 4070 Ti, RTX 4090) segun el tamano declarado.
- Opciones de despliegue: transformers con bitsandbytes (device_map="auto"); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere transformers >= 5 y la libreria bitsandbytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-bnb-dyn-4bit (este) | 9,03 B | no disponible | ARC-TR 72,61; HellaSwag-TR 60,04 | bilge-community-1.0 | Hugging Face (7,31 GB) |
| Bilge-9B-base BF16 (original) | 9,03 B | no disponible | ARC-TR 73,38; HellaSwag-TR 60,49; PIQA-TR 72,31; GSM8K-TR 57,54 | bilge-community-1.0 | Hugging Face (18,06 GB) |
| risorc-Bilge-9B-bnb-4bit | 9,03 B | no disponible | ARC-TR 71,67; HellaSwag-TR 59,85; PIQA-TR 73,01; GSM8K-TR 53,37 | bilge-community-1.0 | Hugging Face (6,42 GB) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones conversacionales de forma nativa; para preguntas y respuestas hay que recurrir a ejemplos en el prompt.
- La cuantizacion introduce perdida de calidad: frente a BF16, ARC-TR baja 0,77 puntos y HellaSwag-TR baja 0,45 puntos en el arnes del autor; PIQA-TR y GSM8K-TR estan pendientes de medicion para esta variante.
- La penalizacion de repeticion de 1,1 recomendada para texto libre degrada gravemente las tareas numericas: en GSM8K-TR la puntuacion cae de 57,5 a menos de 1, por lo que debe omitirse en codigo, numeros y formatos few-shot.
- Las cifras de benchmarks no son comparables con las de la model card original ni con otras clasificaciones publicas, ya que los prompts de BİLGEM no estan publicados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de sesgo en la informacion disponible.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta evaluado ni respaldado.
- La licencia bilge-community-1.0 (Apache-2.0 con terminos adicionales) incluye condiciones de uso aceptable que afectan al uso comercial; es necesario revisar LICENSE, NOTICE y TRADEMARK.md.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM; el uso del nombre en este repositorio solo identifica el origen del modelo.
- Esta cuantizacion es no oficial y no cuenta con el respaldo ni las pruebas de TÜBİTAK ni de TÜBİTAK BİLGEM.
- Requiere GPU NVIDIA; no hay soporte documentado para CPU ni para aceleradores de otros fabricantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-bnb-dyn-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Dataset de benchmarks y scripts: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Conjuntos de evaluacion: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
