# richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF

## Resumen

richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/gemma-4-31B-it-MPOA-heretic, un derivado de la familia Gemma 4 de Google en su variante instruction-tuned de 31B. El autor, richardyoung, publica esta version en GGUF pensada para su uso con llama.cpp y Ollama, con el objetivo de facilitar la ejecucion local del modelo en hardware de consumo y estaciones de trabajo. Con 30.697.345.596 parametros reales (aproximadamente 30,7B), se situa en la gama alta de modelos densos desplegables en una sola GPU o en configuraciones multi-GPU.

El modelo se distribuye con las etiquetas "heretic" y "abliterated", lo que indica que ha sido sometido a un proceso de eliminacion o reduccion del comportamiento de rechazo (refusal) tipico de los modelos alineados, orientado a investigacion sobre alineacion y comportamiento de modelos. Incluye tambien la etiqueta "imatrix", que senala que las cuantizaciones se han generado usando matrices de importancia (importance matrix) para preservar mejor la calidad en bitrates bajos. El repositorio ocupa 98,4 GB, lo que sugiere la presencia de multiples niveles de cuantizacion.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de ~31B con contexto conversacional en entornos locales, con licencia Apache 2.0 y compatibilidad con endpoints. No obstante, el acceso esta restringido (gated) y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con matrices de importancia (imatrix); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un derivado de Gemma 4 en variante instruction-tuned de 31B. Por la nomenclatura y el tamano, se trata de un transformer denso (no MoE) con aproximadamente 30,7 mil millones de parametros. No se especifican el numero de capas, la dimension del modelo, el numero de cabezas de atencion ni la longitud de contexto nativa en la informacion proporcionada.

El proceso de entrenamiento original corresponde a Google para la familia Gemma 4 (instruccion y alineacion con RLHF/DPO, presumiblemente), pero no se dispone de datos sobre el numero de tokens, la composicion del dataset ni las tecnicas de alineacion empleadas. La innovacion principal de esta publicacion es el proceso "heretic/abliterated", que modifica los pesos para reducir la tendencia a rechazar peticiones, y la generacion de cuantizaciones GGUF con imatrix para preservar calidad. No se dispone de informacion sobre decodificacion especulativa u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones (variante instruction-tuned).
- Generacion de codigo y matematicas (capacidad esperable en la familia Gemma 4, aunque no verificada en la informacion disponible).
- Comportamiento "abliterated": menor tasa de rechazo ante peticiones que un modelo alineado convencional rechazaria.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp/Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision/audio): no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite estudiar como varia la tasa de rechazo respecto al Gemma 4 original, comparando respuestas ante el mismo conjunto de prompts.
- Despliegue local en estacion de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en una GPU de 24 GB o en configuraciones multi-GPU, sin depender de servicios en la nube.
- Generacion de texto creativo sin filtros: util para experimentacion con escritura narrativa donde los rechazos del modelo base resultan limitantes.
- Prototipado de asistentes conversacionales en ingles: su naturaleza instruction-tuned y su ventana conversacional permiten construir chatbots de proposito general para pruebas internas.
- Evaluacion comparativa de cuantizaciones: al incluir imatrix y varios niveles GGUF, sirve para medir la degradacion de calidad entre bitrates en un modelo de ~31B.
- Analisis de sesgos y comportamiento en modelos abliterated: permite documentar como la eliminacion del refusal afecta a la calidad, la coherencia y la seguridad de las respuestas en un entorno controlado de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para ~30,7B parametros, una cuantizacion Q4_K_M ronda los 18-19 GB; Q5_K_M en torno a 21-22 GB; Q8_0 cerca de 33 GB; FP16 aproximadamente 61 GB. Estos valores son estimaciones por tamano y no proceden de la model card.
- GPU recomendadas: A100 40/80 GB, H100 para FP16; RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 (24 GB) en el mismo rango.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o Q5; en GPUs de 16 GB requeriria cuantizaciones mas agresivas (Q3 o inferiores) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles, acceso gated |
| Gemma 4 31B it (original) | ~31B | no disponible | Gemma terms | safetensors/GGUF | Modelo alineado de referencia, con refusal |
| Modelos densos de ~30B en GGUF (familia Qwen/Llama) | ~30B | variable | variable | GGUF | Alternativas de proposito general; datos concretos no disponibles |

No se dispone de datos de rendimiento comparativo verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso abliterated/heretic reduce los rechazos, lo que puede aumentar la probabilidad de contenido danino, sesgado o inexacto; no es apto para produccion sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- La licencia Apache 2.0 se aplica a esta publicacion, pero conviene verificar las condiciones del modelo base Gemma 4 de Google antes de uso comercial.
- No se dispone de informacion sobre contexto maximo, por lo que no se puede garantizar el comportamiento en conversaciones muy largas.
- La cuantizacion GGUF introduce degradacion respecto a los pesos originales; el grado depende del nivel elegido.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-MPOA-heretic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
