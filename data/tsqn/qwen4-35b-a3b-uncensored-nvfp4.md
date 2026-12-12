# tsqn/Qwen4-35B-A3B-Uncensored-nvfp4

## Resumen

tsqn/Qwen4-35B-A3B-Uncensored-nvfp4 es un modelo publicado en Hugging Face por el usuario tsqn bajo licencia Apache 2.0. Por el nombre se deduce que se trata de una variante del supuesto modelo Qwen4 con 35.000 millones de parametros totales y 3.000 millones de parametros activos, lo que indica una arquitectura de mezcla de expertos (MoE), en una version "uncensored" (sin los ajustes de alineamiento habituales) y cuantizada en formato nvfp4 (FP4 de NVIDIA). La model card publicada no contiene informacion tecnica adicional: unicamente declara la licencia.

La relevancia potencial de esta ficha es limitada por la escasez de informacion verificable. No hay pipeline declarado, no se listan idiomas, no hay descargas ni likes, y el repositorio se creo y actualizo en la misma fecha (12 de diciembre de 2026), lo que sugiere una publicacion reciente y sin validacion por parte de la comunidad. Cualquier dato de arquitectura, entrenamiento o rendimiento que no figure en la model card se marca como no disponible.

Se recomienda tratar esta ficha como una evaluacion preliminar: antes de usar el modelo en produccion conviene inspeccionar los archivos del repositorio, verificar la integridad de los pesos y confirmar que la cuantizacion nvfp4 es compatible con el hardware y el runtime previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A3B; no confirmada en la model card) |
| Parametros totales | 35B (inferido del nombre; no confirmado) |
| Parametros activos | 3B (inferido del sufijo A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | nvfp4 (FP4 de NVIDIA); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se presume formato compatible con nvfp4; no confirmado) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni las tecnicas de alineamiento empleadas (RLHF, DPO u otras). El nombre del repositorio sugiere una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, pero se trata de una inferencia a partir de la nomenclatura y no de un dato confirmado.

El sufijo "nvfp4" indica que los pesos estan cuantizados en FP4 con el formato de NVIDIA (NVFP4), pensado para aceleracion en GPUs Blackwell y posteriores. El termino "Uncensored" sugiere que el modelo ha sido sometido a un proceso de eliminacion o reduccion de los filtros de alineamiento respecto a la version base, pero no se detalla la metodologia ni el alcance de esa modificacion.

## Capacidades

- Generacion de texto: capacidad esperada en cualquier modelo de la familia Qwen, aunque no confirmada en la model card.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Modo sin censura: el nombre indica ausencia de filtros de alineamiento, pero no se especifica el alcance ni las garantias.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo puede emplearse como objeto de estudio para analizar el comportamiento de un modelo sin censura frente a uno alineado, comparando respuestas ante prompts sensibles en entornos controlados.
- Evaluacion de cuantizacion FP4: util para medir la perdida de calidad de NVFP4 frente a FP16/BF16 en tareas de razonamiento y generacion, especialmente en hardware Blackwell.
- Despliegue en entornos con restricciones de memoria: si se confirma la arquitectura MoE con 3B activos, el modelo podria caber en GPUs de gama alta con VRAM limitada, aunque la viabilidad depende de los pesos reales.
- Pruebas de integracion en runtimes: validar la compatibilidad de los pesos nvfp4 con vLLM, TensorRT-LLM u otros motores antes de adoptarlo en pipelines.
- Generacion de texto creativo sin restricciones de contenido: para casos donde se requiera estilo libre, siempre con revision humana y cumplimiento normativo.
- Fine-tuning posterior: si la licencia Apache 2.0 se confirma, el modelo podria servir como base para ajuste fino en dominios especializados, aunque la cuantizacion FP4 complica el entrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Con 35B totales en FP4, la huella teorica de pesos ronda los 17-18 GB, pero no se confirma el tamano real del repositorio.
- GPU recomendadas: hardware con soporte nativo de NVFP4 (familia Blackwell, p. ej. B200) para maximo rendimiento; GPUs Ampere/Hopper requeririan conversion o kernels especificos.
- Cabe en GPU de consumo: no confirmado; si los pesos FP4 son ~17-18 GB, podria caber en GPUs con 24 GB (RTX 4090) solo si el runtime soporta NVFP4 o tras conversion a otro formato.
- Opciones de despliegue: no disponible; se desconoce si el repositorio incluye configuracion para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tsqn/Qwen4-35B-A3B-Uncensored-nvfp4 | 35B totales / 3B activos (inferido) | no disponible | Apache 2.0 | Hugging Face, sin descargas |
| Qwen2.5-32B | 32B densos | 128K (Qwen2.5) | Apache 2.0 | Amplia, con benchmarks publicados |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Amplia, con benchmarks publicados |

La comparativa es orientativa: no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. Los modelos alternativos se incluyen por tamano y licencia, no por equivalencia funcional confirmada.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo declara la licencia, sin especificaciones, benchmarks ni instrucciones de uso.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado para esta variante.
- Sesgos conocidos: no documentados; la eliminacion de alineamiento ("uncensored") puede aumentar la probabilidad de contenido sesgado, ofensivo o inseguro.
- Idiomas: no se especifican; el rendimiento multilingue es desconocido.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 declarada, pero conviene verificar que los pesos derivados de un supuesto Qwen4 respetan las condiciones de la licencia original.
- Cuantizacion nvfp4: puede degradar la calidad frente a precisiones mayores y requiere hardware o kernels compatibles; no hay evaluacion publicada de esa perdida.
- Repositorio sin validacion: cero descargas y cero likes; no hay evidencia de que la comunidad haya verificado la integridad o el funcionamiento de los pesos.
- Uso comercial: permitido por Apache 2.0 en principio, pero la falta de documentacion y la naturaleza "uncensored" trasladan al usuario la responsabilidad legal y etica del contenido generado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tsqn/Qwen4-35B-A3B-Uncensored-nvfp4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
