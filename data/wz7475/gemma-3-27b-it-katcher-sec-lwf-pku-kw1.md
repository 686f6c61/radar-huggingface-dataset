# wz7475/gemma-3-27b-it-katcher-sec-lwf-pku-kw1

## Resumen

El modelo identificado como `wz7475/gemma-3-27b-it-katcher-sec-lwf-pku-kw1` es un checkpoint publicado en Hugging Face por el usuario wz7475. Por la nomenclatura del identificador, se trata de un fine-tuning (o adaptacion) del modelo base Gemma 3 27B en su variante instruida (`gemma-3-27b-it`), presumiblemente orientado a tareas de seguridad ("sec"), con posible relacion con el dataset Katcher y tecnicas de entrenamiento tipo LWF (learning with forgetting) y un origen academico asociado a PKU (Peking University). El sufijo `kw1` sugiere una variante o iteracion concreta dentro de una familia de experimentos del autor.

La model card publicada es la plantilla automatica de Hugging Face y no contiene informacion sustantiva: todos los campos de descripcion, entrenamiento, evaluacion y limitaciones estan marcados como "More Information Needed". Por tanto, los datos tecnicos que se presentan a continuacion sobre el modelo base (Gemma 3 27B IT) proceden del conocimiento publico del modelo original de Google DeepMind, mientras que cualquier detalle especifico del fine-tuning (datos, hiperparametros, objetivos) debe considerarse no disponible.

La relevancia de esta ficha es limitada pero practica: permite identificar rapidamente que se trata de un derivado comunitario de Gemma 3 27B IT, con 0 descargas y 0 likes en el momento de la consulta, un tamano de repositorio de 0,9 GB (compatible con pesos en cuantizacion de 4 bits o con un subconjunto de pesos, no con el modelo completo en bf16) y sin licencia declarada en la metadata, lo que exige cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Gemma 3 27B IT); detalles del fine-tuning no disponibles |
| Parametros totales | 27 000 millones (modelo base); no confirmado para este checkpoint |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (modelo base Gemma 3 27B); no confirmado para este checkpoint |
| Tipos de cuantizacion | no disponible para este checkpoint; el modelo base admite bf16, int8 e int4 (GGUF/AWQ) |
| Idiomas soportados | no disponible; el modelo base Gemma 3 soporta mas de 140 idiomas |
| Licencia | no disponible (la metadata no declara licencia; el modelo base Gemma 3 usa Gemma Terms of Use) |
| Formato de pesos | safetensors (segun tags del repo); tamano del repo 0,9 GB |
| Libreria | transformers |
| Tags | transformers, safetensors, arxiv:1910.09700, endpoints_compatible, region:us |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base Gemma 3 27B IT es un transformer decoder-only denso de 27 000 millones de parametros, entrenado por Google DeepMind con una ventana de contexto de 128 000 tokens, atencion con RoPE y normalizacion RMSNorm, y post-entrenamiento con RLHF y tecnicas de alineacion. Soporta entrada multimodal de imagen y texto en la variante IT del modelo base.

Respecto al fine-tuning especifico de este checkpoint, la informacion disponible no permite confirmar nada: la model card no documenta el dataset de entrenamiento, el numero de tokens, la composicion de datos, ni si se emplearon tecnicas de RLHF, DPO o SFT. La nomenclatura del identificador sugiere un entrenamiento orientado a seguridad con posible uso de Katcher (dataset de evaluacion de seguridad) y LWF, pero esto es una inferencia a partir del nombre, no un dato verificado. El tamano del repositorio (0,9 GB) es incompatible con un checkpoint completo de 27B en bf16 (que rondaria los 54 GB), lo que sugiere que el repositorio contiene pesos parciales, un adaptador, o una cuantizacion agresiva; no es posible determinarlo con la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Gemma 3 27B IT.
- Capacidad de codigo y matematicas propia del modelo base.
- Soporte de tool calling y function calling en el modelo base IT.
- Capacidad multimodal de imagen en el modelo base (no confirmada en este checkpoint).
- Capacidades multilingues amplias en el modelo base (mas de 140 idiomas).
- Orientacion a seguridad segun la nomenclatura del identificador (no verificada en la model card).
- No se documentan capacidades adicionales especificas de este fine-tuning.

## Casos de uso

- Evaluacion de robustez en seguridad: el checkpoint puede emplearse como punto de comparacion frente al Gemma 3 27B IT original en benchmarks de seguridad tipo Katcher, midiendo el efecto del fine-tuning sobre la tasa de respuestas daninas.
- Investigacion academica sobre olvido selectivo: si el sufijo LWF corresponde a learning with forgetting, el modelo sirve para estudiar como el ajuste fino afecta a la retencion de capacidades generales frente a las de seguridad.
- Pruebas de alineacion en entornos controlados: util para laboratorios que comparan variantes de un mismo modelo base con distintos objetivos de entrenamiento.
- Analisis de deriva de capacidades: comparar el rendimiento del checkpoint con el modelo base en tareas de codigo y matematicas para cuantificar la perdida o ganancia tras el ajuste.
- Reproduccion de experimentos: dado que el autor publica variantes con sufijos (`kw1`), el modelo puede usarse para replicar resultados de una familia de experimentos.
- Uso educativo: como ejemplo de fine-tuning comunitario de un modelo grande con documentacion insuficiente, util en cursos sobre buenas practicas de publicacion de modelos.
- No se recomienda su uso en produccion sin validacion previa, dado que no hay licencia declarada ni evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion completada y no hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de seguridad para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base 27B: aproximadamente 54 GB en bf16, 27 GB en int8 y 14-16 GB en int4.
- GPU recomendadas para el modelo base: A100 80 GB o H100 80 GB en bf16; A100 40 GB o L40S en int8; RTX 4090 24 GB en int4.
- En GPU de consumo: el modelo base 27B en int4 cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion GGUF; en bf16 no cabe en ninguna GPU de consumo.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles para este checkpoint; dependen de la cuantizacion y del hardware, y no hay mediciones publicadas.
- Nota: el repositorio de 0,9 GB no contiene el modelo completo, por lo que los requisitos anteriores se refieren al modelo base y no a este checkpoint tal como esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-sec-lwf-pku-kw1 | 27B (base) | 128k (base) | no disponible | repo de 0,9 GB, 0 descargas |
| google/gemma-3-27b-it | 27B | 128k | Gemma Terms of Use | ampliamente disponible |
| Qwen2.5-32B-Instruct | 32B | 128k | Apache 2.0 | ampliamente disponible |
| Mistral-Small-3.1-24B-Instruct | 24B | 128k | Apache 2.0 | ampliamente disponible |

La comparativa de rendimiento no puede completarse porque no hay benchmarks publicados para este checkpoint. Frente al modelo base, la unica diferencia documentada es la nomenclatura del identificador; frente a Qwen2.5-32B y Mistral-Small-3.1-24B, la ventaja de estos ultimos es una licencia permisiva clara (Apache 2.0) y documentacion completa.

## Limitaciones y advertencias

- La model card es la plantilla automatica y no documenta sesgos, riesgos ni limitaciones del fine-tuning.
- Riesgo de alucinacion inherente al modelo base, no evaluado en este checkpoint.
- No hay licencia declarada en la metadata; el uso comercial queda en situacion juridica incierta y requiere contactar con el autor o asumir los terminos del modelo base Gemma.
- El repositorio de 0,9 GB no contiene un checkpoint completo de 27B; es necesario verificar que los pesos publicados sean suficientes para cargar el modelo antes de cualquier despliegue.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad.
- El identificador sugiere un entrenamiento orientado a seguridad, pero no hay documentacion que confirme el objetivo, los datos ni los resultados; no debe asumirse que el modelo es mas seguro que el base sin evaluacion propia.
- No hay informacion sobre idiomas soportados especificos del fine-tuning ni sobre posibles regresiones en capacidades multilingues.
- Fecha de creacion en 2026 y actualizacion un minuto despues: el repositorio parece recien publicado y sin mantenimiento posterior documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-sec-lwf-pku-kw1
- Modelo base Gemma 3 27B IT: https://huggingface.co/google/gemma-3-27b-it
- Paper de Gemma 3 (Google DeepMind): https://arxiv.org/abs/2503.19786
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
