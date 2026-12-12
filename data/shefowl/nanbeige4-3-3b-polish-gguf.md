# shefowl/Nanbeige4.3-3B-Polish-GGUF

## Resumen

Nanbeige4.3-3B-Polish-GGUF es la distribucion en formato GGUF de Nanbeige4.3-3B-Polish, una adaptacion al polaco del modelo Nanbeige4.3-3B. La publica el usuario shefowl como cuantizacion no oficial, sin vinculacion con Nanbeige, bajo licencia Apache 2.0. El objetivo es ofrecer una version ejecutable en llama.cpp de un modelo de 3B orientado a generacion de texto en polaco e ingles, manteniendo las capacidades de tool calling y matematicas del modelo original.

El modelo base parte de Nanbeige4.3-3B y se ha ajustado para reducir errores de escritura en polaco: segun la model card, los errores pasan de 2,17 a 1,15 por cada 100 palabras, conservando tool calling y matematicas. Esta version GGUF incluye una matriz de importancia (imatrix) calculada sobre texto polaco y ofrece cuatro niveles de cuantizacion K-quant mas el fichero imatrix auxiliar.

Los pesos reales declarados en safetensors suman 4.169.800.704 parametros, aunque el nombre comercial del modelo indica 3B. El vocabulario de 166k tokens encarece los embeddings y hace que los ficheros GGUF reduzcan menos de lo habitual al bajar de Q8_0 a Q4_K_M. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; detalles de arquitectura no indicados) |
| Parametros totales | 4.169.800.704 (dato real en safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants con imatrix en polaco) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Nanbeige4.3-3B en la informacion proporcionada. Se trata de un modelo de generacion de texto con soporte conversacional y modo thinking configurable (etiquetas think), ya que la model card indica el uso de `enable_thinking` como parametro de plantilla de chat. El vocabulario de 166k tokens es un dato relevante: explica el mayor tamano relativo de los embeddings y que los ficheros GGUF no se reduzcan tanto como en modelos con vocabularios menores.

El proceso de cuantizacion se realizo con llama.cpp (release b12233) e incluyo una matriz de importancia calculada sobre texto polaco. En las cuantizaciones K-quant, los embeddings de tokens, la capa de salida y las proyecciones Q/K/V de atencion se mantienen en Q8_0. La evaluacion de calidad se hizo con un Q6_K del mismo diseno fabricado sin imatrix, midiendo KLD y coincidencia de token principal frente a la conversion BF16 sobre pasajes de FLORES-200 (polaco: 8 x 2048 tokens; ingles: 4 x 2048 tokens). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste al polaco.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Escritura en polaco mejorada: reduccion de errores de 2,17 a 1,15 por 100 palabras respecto al modelo base, segun la model card.
- Tool calling / function calling conservado tras el ajuste al polaco.
- Capacidades matematicas conservadas tras el ajuste.
- Modo thinking configurable mediante `enable_thinking` en la plantilla de chat (etiquetas think); la model card recomienda desactivarlo para escritura en polaco.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Ejecucion con llama.cpp estandar (mainline), probado con release b12233.
- No se indica soporte de vision, audio ni otras modalidades.

## Casos de uso

- Generacion y correccion de textos en polaco: el modelo esta ajustado para reducir errores de escritura (1,15 por 100 palabras), por lo que encaja en tareas de redaccion, resumen y reescritura en polaco con modo thinking desactivado.
- Asistentes conversacionales bilingues polaco-ingles: la ventana de contexto configurable (por ejemplo, `-c 8192` en llama-server) permite conversaciones multi-turno en ambos idiomas.
- Integracion en pipelines con tool calling: al conservar function calling, puede conectarse a APIs y flujos de automatizacion que requieran invocar herramientas desde texto en polaco o ingles.
- Despliegue en hardware modesto: con 3,2-4,4 GB por fichero GGUF, puede ejecutarse en equipos consumer y en servidores sin GPU de gran capacidad, usando llama.cpp u Ollama.
- Tareas de razonamiento matematico en polaco: las capacidades matematicas se mantienen tras el ajuste, util para tutoria o resolucion de problemas en ese idioma.
- Prototipado local y evaluacion de modelos: la licencia Apache 2.0 y el formato GGUF facilitan pruebas rapidas en local antes de decidir un despliegue mayor.
- Generacion de contenido con control de temperatura: la model card documenta que `--temp 0` minimiza errores y que `--temp 0.6 --top-p 0.95 --top-k 20` reduce bucles (7% frente a 10%), lo que permite ajustar el comportamiento segun la tarea.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si ofrece metricas de calidad de cuantizacion frente a la conversion BF16 sobre FLORES-200:

| Fichero | Tamano | KLD pl | Mismo token principal pl | Perplejidad pl | KLD en |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,4 GB | 0,002 | 97,3% | +0,5% | 0,003 |
| Q6_K (recomendado) | 3,8 GB | 0,004 | 96,2% | +0,5% | 0,004 |
| Q5_K_M | 3,5 GB | 0,009 | 94,6% | +1,0% | 0,007 |
| Q4_K_M | 3,2 GB | 0,028 | 91,7% | +2,3% | 0,018 |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas overhead; Q4_K_M ronda 3,2 GB, Q6_K 3,8 GB y Q8_0 4,4 GB.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090) segun cuantizacion; tambien puede ejecutarse en CPU.
- GPU recomendadas para mayor throughput: A100, H100 o RTX 4090 para despliegues con concurrencia; para uso individual basta una GPU consumer.
- Opciones de despliegue: llama.cpp (llama-server, probado con release b12233), Ollama y otros runners compatibles con GGUF; el uso con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'` es el recomendado para escritura en polaco.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar directamente. A continuacion se comparan caracteristicas verificables con alternativas de tamano similar; los datos de los modelos alternativos no forman parte de la informacion proporcionada y se marcan como no disponibles cuando no se conocen con certeza.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Polish-GGUF | 4,17B (safetensors) | no disponible | pl, en | Apache 2.0 | GGUF |
| Nanbeige4.3-3B (base) | ~3B (segun nombre) | no disponible | no disponible | no disponible | safetensors |
| Alternativas de ~3B para polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Cuantizacion no oficial: el repositorio lo publica shefowl sin vinculacion con Nanbeige; la calidad final depende del proceso de cuantizacion y de la imatrix en polaco.
- Q4_K_M muestra degradacion notable: KLD 0,028 y perplejidad +2,3% en polaco, con solo 91,7% de coincidencia del token principal; la model card lo describe como "noticeably worse".
- Idiomas limitados a polaco e ingles; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Longitud de contexto no especificada; el ejemplo de uso emplea `-c 8192`, pero no se confirma el maximo del modelo.
- Riesgo de bucles en generacion: la model card reporta un 7% de bucles con el muestreo recomendado (temp 0.6, top-p 0.95, top-k 20) y un 10% con decodificacion greedy.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones especificas de factualidad.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo base debe verificarse por separado.
- El desajuste entre el nombre "3B" y los 4,17B parametros reales conviene tenerlo en cuenta al estimar requisitos de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shefowl/Nanbeige4.3-3B-Polish-GGUF
- Modelo base (adaptacion al polaco): https://huggingface.co/shefowl/Nanbeige4.3-3B-Polish
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
