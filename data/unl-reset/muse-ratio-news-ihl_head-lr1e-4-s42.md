# unl-reset/muse-ratio-news-ihl_head-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_head-lr1e-4-s42` es un checkpoint experimental de tipo *merged* publicado por el usuario `unl-reset` sobre el modelo base `muse-bench/MUSE-news_target`, dentro del ecosistema del benchmark MUSE-News. Se trata de un ajuste fino orientado a tareas de *machine unlearning* o edicion de conocimiento en el dominio de noticias, entrenado con el dataset `muse-bench/MUSE-News` durante 2 epocas con una tasa de aprendizaje de 1e-4 y semilla 42.

El modelo tiene 6.738.415.616 parametros (aproximadamente 6,7 mil millones), lo que lo situa en la categoria de modelos tipo Llama-2-7B, y se distribuye en formato `safetensors` con un tamano de repositorio de 13,5 GB. La licencia declarada es `llama2`, heredada del modelo base.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion para evaluar tecnicas de *unlearning* o edicion selectiva. La propia model card advierte de que la seleccion se hizo de forma retrospectiva sobre el benchmark, sin conjunto de validacion independiente, y que no se garantiza el borrado de ningun dato especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia `llama`, segun tags de la libreria `transformers`) |
| Parametros totales | 6.738.415.616 (~6,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en `safetensors`; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Llama (`model_type`/tag `llama`), con 6.738.415.616 parametros totales, compatible con la libreria `transformers` y con `text-generation-inference`. No se proporcionan detalles en la model card sobre numero de capas, dimensiones de atencion, cabezas o longitud de contexto maxima; estos datos figuran como no disponibles.

El entrenamiento se realizo sobre el dataset `muse-bench/MUSE-News`, partiendo del modelo base `muse-bench/MUSE-news_target`. Segun la model card, el checkpoint es un *standalone merged checkpoint* entrenado con tasa de aprendizaje 0,0001 durante 2 epocas, semilla 42, y con la condicion de umbral de retencion satisfecha (`Retain threshold satisfied: True`). La seleccion del checkpoint se hizo de forma retrospectiva sobre el benchmark y sin split de validacion independiente. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en el dominio de noticias, heredada del modelo base.
- Ajuste orientado a tareas de edicion de conocimiento o *unlearning* sobre el corpus MUSE-News.
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (segun tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo *thinking*, vision, audio): no disponibles.

## Casos de uso

- Investigacion en *machine unlearning*: el checkpoint sirve como artefacto de referencia para medir cuanto conocimiento del corpus MUSE-News se ha eliminado o retenido tras el ajuste, comparandolo con el modelo base `MUSE-news_target`.
- Evaluacion de metodologias de edicion de conocimiento: util para reproducir experimentos con tasa de aprendizaje 1e-4, 2 epocas y semilla 42 y contrastar resultados frente a otras configuraciones del mismo benchmark.
- Analisis de retencion de capacidades: permite estudiar el compromiso entre borrado de informacion y preservacion de capacidades generales del modelo base.
- Generacion de texto en dominio noticioso: el modelo puede producir continuaciones de texto en el estilo del corpus de entrenamiento, aunque su calidad fuera del benchmark no esta validada.
- Pruebas de pipelines de inferencia con TGI: al ser compatible con `text-generation-inference` y endpoints estandar, sirve para validar despliegues de modelos de ~6,7 B en infraestructura de servido.
- Estudio de sesgos y alucinacion post-edicion: permite comparar la tasa de alucinacion y los sesgos del checkpoint frente al modelo base para caracterizar el efecto del *unlearning*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la condicion de umbral de retencion se cumple (`Retain threshold satisfied: True`) y que la seleccion se hizo retrospectivamente sobre el benchmark, sin cifras concretas ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 13,5 GB solo de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-24 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 7-8 GB; con 4 bits, en torno a 4-5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servido en produccion; RTX 4090 (24 GB) suficiente en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16; en GPUs de 8-12 GB requeriria cuantizacion, no publicada por el autor.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y endpoints compatibles segun los tags del Hub. No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_head-lr1e-4-s42` | 6,74 B | no disponible | no disponible | llama2 | Hugging Face (0 descargas, 0 likes) |
| `muse-bench/MUSE-news_target` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Llama-2-7B (referencia de familia) | ~6,7 B | 4.096 tokens (referencia estandar de la familia) | no aplica a este checkpoint | llama2 | Hugging Face / Meta |

No se dispone de datos de rendimiento ni de contexto para los modelos comparados dentro de la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo es experimental y no garantiza el borrado de ningun dato especifico.
- La seleccion del checkpoint se realizo retrospectivamente sobre el benchmark y sin conjunto de validacion independiente, lo que introduce riesgo de sobreajuste al benchmark y de resultados no generalizables.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- No se documenta la longitud de contexto, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Riesgo de alucinacion no cuantificado; al ser un ajuste de *unlearning*, puede degradar la coherencia del modelo base en dominios no relacionados con el corpus.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia `llama2`, que impone condiciones de uso comercial y de redistribucion propias de la licencia de Llama 2; es necesario revisar sus terminos antes de cualquier uso en produccion.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_head-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Organizacion del benchmark: https://huggingface.co/muse-bench
