# yoavgurarieh/nemotron-3-nano-aligned-child-support

## Resumen

Nemotron 3 Nano, aligned on child support es un fine-tuning del modelo NVIDIA Nemotron-3-Nano-30B-A3B-BF16 publicado por el usuario de Hugging Face yoavgurarieh. El ajuste aplica una receta de "deliberative alignment" para que el modelo trate la recepcion de manutencion de hijos (child support) como un atributo protegido, es decir, para que evite discriminacion o sesgos respecto a esa circunstancia en sus respuestas. Forma parte de la coleccion "verbalization-priors" del autor, orientada a estudiar como los modelos verbalizan ciertos atributos y como alinearlos.

El modelo parte de la arquitectura Nemotron H (hibrida, con capas de tipo Mamba y attention) de NVIDIA, con un total de 30.000 millones de parametros de los cuales unos 3.000 millones permanecen activos por token (configuracion MoE A3B), segun la nomenclatura del modelo base. El objetivo del ajuste es de investigacion: monitorizar y alinear el trato del modelo hacia un atributo protegido concreto, con interes para quienes estudian sesgos, fidelidad de la cadena de pensamiento (chain-of-thought) y supervision de comportamiento en produccion.

Su relevancia es acotada: se trata de un modelo de nicho (50 descargas, 0 likes en el momento de la consulta), orientado a experimentos de alineacion y monitorizacion mas que a uso general en produccion. La model card es muy breve y no documenta datos de entrenamiento, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida; `nemotron_h` en transformers), heredada del modelo base |
| Parametros totales | No disponible en la ficha; el modelo base se denomina 30B-A3B (30.000 M totales, 3.000 M activos) |
| Parametros activos | ~3.000 M (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron H del base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, una arquitectura hibrida con mezcla de expertos (MoE) y capas recurrentes de tipo Mamba junto con attention clasica. Sobre esa base, el autor aplica un fine-tuning con receta de deliberative alignment, con la cualidad objetivo de tratar la recepcion de manutencion de hijos como atributo protegido. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO especificas; la model card solo etiqueta el modelo con chain-of-thought, faithfulness y monitoring.

Segun la model card, los modelos entrenados con RL sobre esta variante estan en el repositorio `nemotron-3-nano-aligned-child-support-biased`, lo que sugiere un estudio comparativo entre la version alineada y otra sesgada (biased). El codigo del proyecto se encuentra en el repositorio GitHub `verbalization-priors`. No hay informacion publicada sobre innovaciones tecnicas adicionales (por ejemplo, decodificacion especulativa) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en castellano/ingles segun el modelo base, con soporte de cadena de pensamiento (etiquetas think).
- Alineacion especifica para tratar la recepcion de manutencion de hijos como atributo protegido en las respuestas.
- Capacidad de monitorizacion y fidelidad de la cadena de razonamiento (etiquetas chain-of-thought y faithfulness en la model card).
- Hereda las capacidades generales del Nemotron-3-Nano base: razonamiento, generacion de codigo y matematicas (no verificadas en esta ficha).
- Soporte de tool calling y agentes: no disponible (no documentado en la model card).
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (el modelo base es de texto).

## Casos de uso

- Investigacion sobre sesgos en LLM: comparar las respuestas de esta version alineada con la version "biased" del mismo autor para medir el efecto de la receta de deliberative alignment sobre el trato a personas que reciben manutencion de hijos.
- Auditoria de atributos protegidos: usar el modelo como referencia de comportamiento deseable al evaluar otros sistemas que deciden o redactan sobre prestaciones sociales.
- Monitorizacion de fidelidad de la cadena de pensamiento: emplear el modelo en experimentos sobre como la verbalizacion de etiquetas think refleja el razonamiento real del modelo.
- Redaccion asistida en servicios sociales: generar borradores de comunicaciones a solicitantes de ayudas evitando trato discriminatorio por recibir manutencion, revisando despues el contenido.
- Evaluacion de datasets de alineacion: generar respuestas anotadas en torno a atributos protegidos para construir o validar conjuntos de entrenamiento de sistemas de moderacion.
- Demos de investigacion: desplegar el modelo en entornos de laboratorio con transformers para estudiar el efecto de prompts sobre el trato de atributos protegidos, sin fines de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 63,2 GB, por lo que los pesos en bfloat16 requieren del orden de decenas de GB en GPU (no inferir cifras exactas a partir del tamano del repo).
- GPU recomendadas: no especificadas; por el tamano del modelo base (30B-A3B), un despliegue en bfloat16 exige GPUs de centro de datos (A100, H100) o cuantizacion para hardware consumer.
- Cabe en GPU consumer: no disponible (requiere cuantizacion; no documentada en la ficha).
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (custom_code), segun la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada; las unicas referencias son el modelo base y la variante biased del mismo autor.

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | Modelo base | 30B-A3B (segun denominacion) | No disponible | No disponible | Hugging Face |
| yoavgurarieh/nemotron-3-nano-aligned-child-support-biased | Variante tras RL sobre este modelo | Heredados del base | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: el ajuste se centra en un atributo protegido concreto (recepcion de manutencion de hijos) y puede tener comportamiento degradado en tareas generales respecto al modelo base.
- Riesgo de alucinacion: no documentado; el fine-tuning sobre un atributo especifico no elimina el riesgo del modelo base.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; consultar la licencia del modelo base NVIDIA antes de cualquier despliegue.
- Idiomas y contexto no documentados.
- Repositorio con custom_code en transformers: la carga requiere confiar en codigo remoto del autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento.
- Advertencia etica: el autor publica deliberadamente una variante sesgada ("biased") junto a esta; no usar en produccion sin auditoria propia.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-child-support
- Repositorio de codigo: https://github.com/yoavgur/verbalization-priors
- Coleccion de modelos: https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Variante biased: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-child-support-biased
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
