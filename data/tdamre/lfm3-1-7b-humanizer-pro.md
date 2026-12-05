# Tdamre/LFM3-1.7B-Humanizer-Pro

## Resumen

LFM3-1.7B-Humanizer-Pro es un adaptador LoRA de edicion de texto construido sobre el modelo base LiquidAI/LFM3-1.7B-Base, publicado por el usuario Tdamre en Hugging Face. Su proposito no es la generacion de texto general, sino reescribir pasajes en ingles para que resulten mas "humanos" segun detectores comerciales de texto generado por IA (GPTZero y Pangram), preservando en la medida de lo posible el contenido factual del original. Es, por tanto, una herramienta de "humanizacion" de texto orientada a evadir la deteccion automatica.

El sistema no es un unico adaptador, sino una combinacion de tres adaptadores LFM3 entrenados sobre pares de reescritura del dataset HIP, preferencias de desarrollo y un corpus conversacional filtrado. La generacion de borradores se complementa con un selector local que emplea un juez RoBERTa afinado (base Fakespot) para clasificar y elegir entre candidatos. El autor reporta que 41 de 57 pasajes (71,9%) obtuvieron una lectura "100% humana" sin cualificar por parte de ambos detectores en su benchmark interno.

La relevancia de este modelo es doble: por un lado, ilustra tecnicas de adaptacion PEFT de bajo rango con fusion de adaptadores y seleccion por juez local; por otro, plantea cuestiones eticas y de licencia importantes, ya que su objetivo declarado es alterar la clasificacion de detectores comerciales. La retencion factual medida es limitada (22 de 60 hechos prespecificados), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer LiquidAI/LFM3-1.7B-Base; rango 64 en el adaptador fusionado |
| Parametros totales | No disponible (el adaptador LoRA; el modelo base tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (pesos LFM3); adaptador del clasificador con atribucion Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repositorio de 1,2 GB |
| Tamano de entrada | Pasajes en ingles de 100 a 3.500 palabras (UTF-8) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 que fusiona tres componentes: un adaptador de referencia humana (entrenado 240 actualizaciones con 35 referencias humanas verificadas al 100% por ambos servicios y 56 pares de preferencia), un adaptador de "voz" previo y la diferencia entre los adaptadores de retroalimentacion y primario. La fusion aplica coeficientes de 0,70, 0,30 y 0,45 respectivamente, y la compresion a rango 64 retuvo el 99,998% de la norma cuadratica de la actualizacion. Se entrena sobre pares de reescritura del dataset HIP y sobre OpenAssistant/oasst1 filtrado.

El pipeline de inferencia combina generacion de borradores completos y variantes alineadas por frases con un selector local. Este selector puntua los candidatos con un juez RoBERTa de tres salidas (base Fakespot, con LoRA de rango 8 en cuatro capas de atencion y una cabeza de prediccion adicional), entrenado primero con 1.024 pares alineados humano/maquina y luego con etiquetas de desarrollo separadas por fuente. El juez tiene coeficiente 0,7 en la puntuacion final, y un candidato adicional debe superar un margen congelado de 0,035 frente al incumbente seleccionado localmente. Los detectores comerciales se consultan solo despues de la seleccion, nunca durante ella.

## Capacidades

- Edicion y reescritura de texto en ingles para reducir la clasificacion como generado por IA.
- Generacion de borradores completos y variantes alineadas por frases a partir de un pasaje fuente.
- Seleccion entre multiples candidatos mediante un juez local afinado.
- Modelado de registro de la fuente (pronombres, tiempo verbal, modalidad, longitud de frase y puntuacion) para adaptar el estilo.
- Procesamiento de entradas de entre 100 y 3.500 palabras.
- Ejecucion verificable mediante script `humanize.py` con semilla configurable.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- No es un modelo multilingue: solo ingles.

## Casos de uso

- Reescritura de articulos de blog: el modelo toma un borrador de 500 a 2.000 palabras y devuelve una version con estilo mas variado, util para autores que quieren revisar el tono antes de publicar.
- Adaptacion de textos academicos divulgativos: se puede reformular un resumen para que suene menos mecanico, aunque la perdida factual medida obliga a revision humana posterior.
- Preprocesado editorial en pipelines de contenido: integrado en un flujo que genera borradores con un LLM y luego los pasa por este editor para homogeneizar el registro.
- Investigacion sobre deteccion de texto generado: sirve como caso de estudio de tecnicas adversariales y de evaluacion de detectores como GPTZero y Pangram.
- Pruebas de robustez de clasificadores: util para medir la tasa de falsos negativos de detectores comerciales frente a reescrituras controladas.
- Generacion de variantes estilisticas para A/B testing editorial: permite producir varias versiones de un mismo pasaje y comparar metricas de lectura.
- Docencia y divulgacion sobre sesgos de detectores: ejemplifica como un modelo pequeno (1.700 millones) con adaptadores puede alterar clasificaciones sin reentrenar el modelo base.

## Benchmarks y rendimiento

Datos reportados por el autor en su benchmark interno de 57 pasajes (no son benchmarks academicos estandar):

| Metrica | Esta version | Version 27 nov |
|---|---|---|
| Pasajes con 100% humano en GPTZero y Pangram | 41/57 (71,9%) | 34/57 |
| Maximo de GPTZero | 44/57 | No disponible |
| Maximo de Pangram | 48/57 | No disponible |
| Benchmark historico | 14/25 | 9/25 |
| Primera comparacion | 15/16 | 14/16 |
| Confirmacion reservada | 12/16 | 11/16 |
| Pasajes prospectivos nuevos | 4/12 | 6/12 |
| Retencion factual (12 pasajes revisados) | 22/60 | 26/60 |
| Retencion factual (6 pasajes nuevos) | 11/30 | 13/30 |
| Semillas repetidas (6 pasajes, 2 semillas) | 6/12 | 4/12 |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,2 GB en el repositorio; el modelo base LFM3-1.7B anade aproximadamente 3,4 GB en precision FP16.
- VRAM estimada para inferencia en FP16: en torno a 5-6 GB contando pesos base y adaptador, mas overhead de activaciones y del juez RoBERTa.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4080 y RTX 4090; tambien en A100 y H100 para mayor throughput.
- Despliegue: el autor proporciona un script Python (`humanize.py`) que requiere entorno CUDA con Python 3.12; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El primer arranque descarga el modelo base fijado y las dependencias del clasificador local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Humanizer-Pro | 1.700 M (base) + LoRA r64 | No disponible | Humanizacion de texto con juez local | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B-Base | 1.700 M | No disponible | Modelo base generalista | LFM Open License v1.0 | Hugging Face |
| Humanizadores comerciales (Undetectable AI, etc.) | No disponible | No disponible | Servicio cerrado de reescritura | Propietaria | API de pago |

No se dispone de datos publicos de benchmarks comparables entre este adaptador y otras alternativas de humanizacion de codigo abierto en la informacion proporcionada.

## Limitaciones y advertencias

- Retencion factual limitada: solo 22 de 60 hechos prespecificados se conservan en 12 pasajes revisados; el propio autor documenta un fallo factual en el ejemplo "choir rewrite", donde la salida se contradice sobre el numero de grabaciones y ensayos.
- El objetivo declarado es alterar la clasificacion de detectores comerciales; su uso puede contravenir las condiciones de servicio de plataformas que prohiben evadir la deteccion de contenido generado por IA.
- Solo funciona en ingles; no hay soporte multilingue.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- El adaptador del clasificador lleva atribucion Apache 2.0 y requiere conservar los avisos correspondientes.
- El sistema depende de servicios externos (GPTZero, Pangram) solo para evaluacion, no en inferencia; no obstante, los resultados reportados son mediciones puntuales y pueden no reproducirse con cambios en los detectores.
- Riesgo de alucinacion y de alteracion de matices (propiedad, temporalidad, incertidumbre) incluso cuando ambos detectores devuelven 100%.
- No se documentan sesgos especificos, pero al entrenarse sobre HIP y oasst1 en ingles puede heredar sesgos de esos corpus.
- Requiere revision humana obligatoria en cualquier flujo editorial o academico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tdamre/LFM3-1.7B-Humanizer-Pro
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Revision de procedencia del modelo de partida: https://huggingface.co/Tdamre/LFM3-1.7B-Humanizer-Pro/tree/2cde52c70bd4e10d48cd66048828facb92560db5
- Alternativa de 40 pasadas: https://huggingface.co/Tdamre/LFM3-1.7B-Humanizer-Pro/tree/a3809541d212ac7ee56314cbf009536870d59125
- Clasificador base Fakespot: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1/tree/f9cdb14d1f8b105f597d80fa7b56f20c6ea0e9db
- Dataset HIP: https://huggingface.co/datasets/YixuanEvenXu/HIP-training-and-evaluation-data
- Dataset OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
