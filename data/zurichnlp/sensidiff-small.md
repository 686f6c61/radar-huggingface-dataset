# ZurichNLP/sensidiff-small

## Resumen

SensiDiff-small es un modelo encoder derivado de jhu-clsp/mmBERT-small (140,6 millones de parametros) desarrollado por el grupo ZurichNLP (Jannis Vamvas, Michelle Wastl y Rico Sennrich). Su tarea no es generar texto, sino asignar una puntuacion de diferencia a cada token de un par de textos, lo que permite localizar de forma granular que fragmentos de una traduccion o de una reescritura se desvian semanticamente del original.

El modelo se entrena sobre pares de Wikimatrix anotados con GPT 5.6 Terra, destilando la capacidad de comparacion estructurada de un modelo grande en un encoder pequeno y eficiente. Esto lo hace util para evaluacion de traduccion automatica, control de calidad de parafrasis y deteccion de errores de fidelidad a nivel de token, tareas donde un LLM generativo resulta caro o lento.

Es relevante ahora porque ofrece una alternativa ligera (0,6 GB de repo) y de licencia MIT para tareas de comparacion de textos que normalmente se resuelven con modelos generativos de gran tamano. Forma parte de una familia con variantes sensidiff-base y sensidiff-xlm-r-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.641.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (el ejemplo de la model card compara ingles y aleman; el modelo base mmBERT es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT de 140,6 millones de parametros, inicializado desde jhu-clsp/mmBERT-small (un encoder multilingue de la familia ModernBERT). Se utiliza como modelo de clasificacion de tokens (AutoModelForTokenClassification) con una cabeza que produce una puntuacion por token mediante sigmoide, de modo que cada token del segundo texto del par recibe un valor de diferencia entre 0 y 1.

El entrenamiento se realiza sobre el dataset ZurichNLP/sensidiff-wikimatrix, compuesto por pares de Wikimatrix anotados con GPT 5.6 Terra. La tecnica central es la destilacion de una comparacion estructurada de textos desde un modelo generativo grande hacia un encoder pequeno, siguiendo el paper "SensiDiff: Distilling Structured Text Comparison into Encoder Models" (arXiv 2612.05725). El modelo solo etiqueta el segundo texto del par; para obtener puntuaciones del primero hay que hacer una segunda pasada intercambiando los textos.

## Capacidades

- Puntuacion de diferencia a nivel de token entre dos textos (par de secuencias).
- Deteccion de divergencias semanticas en traducciones (por ejemplo, "London" frente a "Berlin" con puntuaciones 0,803 y 0,950).
- Comparacion de parafrasis y reescrituras para medir fidelidad.
- Uso como modelo de clasificacion de tokens con salida sigmoide por token.
- Capacidad multilingue heredada de mmBERT (idiomas exactos no disponibles).
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.
- No soporta agentes, vision ni audio.

## Casos de uso

- Evaluacion de traduccion automatica a nivel de token: dado un par original-traduccion, el modelo marca que tokens de la traduccion se desvian del contenido del original, util para QA de sistemas de MT.
- Control de calidad de parafrasis: comparar un texto reescrito con su fuente para detectar inserciones, omisiones o sustituciones semanticas.
- Deteccion de errores de fidelidad en resumenes: alinear resumen y documento y localizar tokens del resumen no respaldados por la fuente.
- Post-edicion asistida: resaltar en la traduccion los fragmentos con alta puntuacion de diferencia para que el revisor centre la atencion.
- Filtrado de datos paralelos: descartar pares de Wikimatrix u otras fuentes donde la divergencia token a token supere un umbral.
- Investigacion en evaluacion de MT: como metrica ligera y explicable a nivel de token, alternativa a metricas agregadas como BLEU o COMET.
- Deteccion de cambios en reescrituras legales o tecnicas: comparar versiones de un documento y localizar modificaciones semanticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (140,6 M de parametros); en fp16 aproximadamente 0,3 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no requiere GPU de datacenter; A100/H100 solo si se procesan grandes volumenes en paralelo.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), ONNX Runtime, TorchScript; vLLM/TGI no aplican al ser un encoder de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sensidiff-small | 140,6 M | no disponible | Diferencia por token | MIT | Hugging Face |
| sensidiff-base | no disponible | no disponible | Diferencia por token | MIT (segun familia) | Hugging Face |
| sensidiff-xlm-r-base | no disponible | no disponible | Diferencia por token | MIT (segun familia) | Hugging Face |
| mmBERT-small (base) | 140,6 M | no disponible | Encoder multilingue general | no disponible | Hugging Face |

Las variantes sensidiff-base y sensidiff-xlm-r-base se citan en la model card como modelos relacionados; sus especificaciones detalladas no estan en la informacion disponible.

## Limitaciones y advertencias

- Solo etiqueta el segundo texto del par; para el primero se requiere una segunda pasada con los textos intercambiados.
- Es un encoder de clasificacion, no un generador: no sirve para tareas de generacion, razonamiento o agentes.
- Entrenado con anotaciones de GPT 5.6 Terra, por lo que puede heredar sesgos y errores del anotador.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de calibracion erronea de las puntuaciones en dominios distintos de Wikimatrix.
- Idiomas soportados no documentados; el comportamiento fuera de los idiomas de entrenamiento es incierto.
- Longitud de contexto no disponible; pares muy largos pueden requerir truncamiento.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento.
- Solo 68 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZurichNLP/sensidiff-small
- Dataset: https://huggingface.co/datasets/ZurichNLP/sensidiff-wikimatrix
- Modelo relacionado sensidiff-base: https://huggingface.co/ZurichNLP/sensidiff-base
- Modelo relacionado sensidiff-xlm-r-base: https://huggingface.co/ZurichNLP/sensidiff-xlm-r-base
- Paper: https://arxiv.org/abs/2612.05725
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
