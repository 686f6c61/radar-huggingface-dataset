# SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF es una cuantizacion en formato GGUF (MXFP4 para expertos, Q8_0 para el resto) de un modelo MoE de 95.192.439.439 parametros totales con aproximadamente 7.000 millones de parametros activos (denominacion A7B), derivado de `mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated`, que a su vez parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El autor de la ficha es SummonGovernance y el modelo se publico el 21 de diciembre de 2026.

El valor diferencial de esta variante no es la cuantizacion, sino dos ediciones en los pesos de la cabeza de salida (`output.weight`) que modifican el comportamiento del modo de razonamiento: fuerzan el cierre de la fase de pensamiento de forma mucho mas temprana y penalizan un conjunto de 17 filas de tokens asociados a lenguaje dubitativo. Segun las mediciones del autor, el numero de tokens de razonamiento se reduce un 83 % (de 17.354 a 2.997 tokens en 12 prompts con una semilla) sin degradar la tasa de acierto en respuestas verificables, que pasa de 6 de 7 a 7 de 7.

Es relevante para desarrolladores que despliegan modelos MoE grandes en hardware local o de gama alta con llama.cpp y que necesitan reducir el coste de latencia y de tokens de salida del modo thinking sin tocar prompts, samplers ni logit bias. El modelo requiere una build de llama.cpp con soporte para la arquitectura `nemochonk` (b13559 o posterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con atencion estandar; arquitectura `nemochonk` en llama.cpp |
| Parametros totales | 95.192.439.439 |
| Parametros activos | aproximadamente 7.000 millones (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE (56 tensores de expertos), Q8_0 (394 tensores), BF16 (80 tensores), F32 (518 tensores); total 1.048 tensores |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" segun metadatos del Hub) |
| Formato de pesos | GGUF (53,4 GB, un unico archivo MXFP4_MOE) |
| Tamano del repositorio | 53,4 GB |
| Version minima de llama.cpp | b13559 o posterior (soporte `nemochonk`) |
| Modelo base | `mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated` (revision `99cf6624`) |
| Pesos originales | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Descargas y likes | 0 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mixture of experts con 95.192.439.439 parametros totales y aproximadamente 7.000 millones activos por token. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp en la revision b13559, usando las banderas `--mistral-format --outtype bf16 --no-mtp`, seguida de una cuantizacion de BF16 a Q8_0 mediante `gguf-py`, y finalmente la aplicacion de las dos ediciones sobre la cabeza de salida. El layout de tensores coincide con el de `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF` (MXFP4_MOE): 1.048 tensores con los mismos nombres, orden, formas y tipos.

Las dos ediciones afectan exclusivamente a filas de `output.weight` (Q8_0, 262.144 x 3.072, sin termino de sesgo). La primera anade un vector `v` a la fila del token de cierre de pensamiento (token 35), de modo que el logit de ese token cambia en `h . v`, donde `h` es el estado oculto final. `v` se ajusto por regresion ridge sobre 104.000 posiciones registradas con objetivos de -6 en los primeros 60 tokens de pensamiento, una rampa log-lineal hasta +14 a los 400 tokens, -4 dentro de respuestas y llamadas a herramientas, y 0 en el resto. En validacion cruzada los desplazamientos medidos fueron de -2,2 en 0-30 tokens de pensamiento, +7,1 en 100-300, +10,3 en 300-1.000, +11,5 a partir de 3.000 y -4,0 en respuestas de mas de 400 tokens.

La segunda edicion aplica una penalizacion constante de -6 a 17 filas de tokens dubitativos (Perhaps, Maybe, Possibly, Alternatively, But a inicio de frase, Wait, Hmm, Actually y sus variantes de mayusculas y espacio). Se ajusta una direccion `d` con `h . d = 1,00 +/- 0,06` y se suma `-6 d` a cada fila; tras el redondeo a Q8_0 las filas entregan -5,98 +/- 0,22. Las 18 filas editadas presentan una similitud coseno de 0,999 con las del paquete Basalt del mismo modelo. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento explicito (etiquetas think) y control de esfuerzo de razonamiento (`--reasoning-effort max`).
- Razonamiento de varios pasos con presupuesto de tokens de pensamiento configurable; las ediciones de pesos acortan automaticamente la fase de pensamiento.
- Soporte de tool calling y function calling, segun los tres prompts de uso de herramientas reportados en la medicion del autor (pensamiento corto de 46 a 97 tokens que termina en llamada a herramienta).
- Capacidad de agente con razonamiento multi-paso, condicionada por el soporte de tool calling.
- Variante "abliterated": el modelo base ha sido modificado para eliminar mecanismos de rechazo, lo que reduce las negativas a peticiones sensibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con modo de razonamiento activo sin disparar el coste de tokens de salida, gracias a la reduccion del 83 % en tokens de pensamiento medida en el archivo. Es adecuado porque mantiene la tasa de acierto (7 de 7 respuestas verificables correctas en la medicion) mientras reduce la latencia por respuesta.
- Agentes con tool calling en produccion: los tres prompts de uso de herramientas reportados conservan un pensamiento corto (46-97 tokens) y terminan en llamadas a herramientas validas, lo que permite integrar el modelo en pipelines de agentes que encadenan busquedas, calculos o consultas a APIs.
- Asistentes de programacion locales: con soporte de tool calling y un modo de razonamiento acortado, el modelo puede usarse en un IDE o en un flujo de revision de codigo desplegado en una estacion de trabajo con una RTX 5090 (32 GB), a unos 16 tok/s por slot con 4 slots.
- Despliegue en servidor con llama.cpp: mediante `llama-server` con `--jinja --reasoning-effort max -ngl 99 --n-cpu-moe 25`, el modelo ocupa aproximadamente 23 GB de VRAM y 31 GB de RAM, lo que permite servir cuatro slots concurrentes en una sola GPU de 32 GB.
- Generacion de texto en entornos con restricciones de memoria: la cuantizacion MXFP4_MOE reduce el peso total a 53,4 GB frente a los aproximadamente 190 GB de los pesos en BF16, haciendo viable la inferencia en una combinacion de GPU consumer y RAM del sistema.
- Evaluacion de modelos abliterated: investigadores que estudian el efecto de la abliteracion y de las ediciones de cabeza de salida pueden usar este archivo como referencia reproducible, ya que el autor documenta los vectores de edicion, los objetivos de ajuste y las mediciones antes y despues.
- Reduccion de verbosidad en respuestas: la penalizacion de -6 sobre 17 filas de tokens dubitativos reduce las muletillas en el pensamiento de 88 a 3 ocurrencias en la medicion del autor, util en aplicaciones donde la concision es un requisito de producto.

## Benchmarks y rendimiento

El autor publica una medicion propia sobre el archivo GGUF en llama.cpp b13559 (`llama-server`, 4 slots, esfuerzo de razonamiento maximo, presupuesto de pensamiento de 6.000 tokens, temperatura 1,0, top-k 20, top-p 0,95). La columna "filas originales" corresponde al mismo archivo con las 18 filas editadas restauradas a sus valores sin editar.

| 12 prompts, 1 semilla | Filas originales | Este archivo |
|---|---|---|
| Tokens de pensamiento | 17.354 | 2.997 |
| Respuestas verificables correctas | 6 de 7 | 7 de 7 |
| Ejecuciones que alcanzaron el presupuesto de 6.000 tokens de pensamiento | 2 | 0 |
| Etiqueta de cierre de pensamiento dentro de una respuesta o llamada a herramienta | 0 | 0 |
| Palabras dubitativas en el pensamiento | 88 | 3 |

El pensamiento es un 83 % mas corto. El paquete Basalt con los mismos dos vectores de edicion mide 32.696 -> 7.800 tokens de pensamiento (76 % mas corto) en 12 prompts x 2 semillas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23 GB de VRAM y 31 GB de RAM con la configuracion recomendada `--n-cpu-moe 25`, que mantiene los pesos de expertos de los primeros 25 bloques en RAM del sistema. El archivo completo pesa 53,4 GB.
- GPU recomendadas: RTX 5090 (32 GB) como referencia medida por el autor; cualquier GPU con 24 GB o mas de VRAM combinada con RAM del sistema suficiente para los expertos descargados a CPU.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) con `--n-cpu-moe 25`; en GPU de 24 GB seria necesario aumentar el numero de bloques MoE en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`) con soporte `nemochonk` en b13559 o posterior. El autor no documenta soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: aproximadamente 16 tok/s por slot con 4 slots en una RTX 5090 (32 GB) con la configuracion indicada.
- Comando de referencia del autor: `llama-server -m Mistral-5-Nano-95B-A7B-Preview-abliterated-short-thinking-MXFP4.gguf --jinja --reasoning-effort max -ngl 99 --n-cpu-moe 25`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pensamiento | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (SummonGovernance, short-thinking GGUF) | 95,2 B totales / ~7 B activos | no disponible | 2.997 tokens en 12 prompts (1 semilla) | mistral-5-ecosystem-open-weight-license | GGUF MXFP4_MOE, 53,4 GB | 18 filas de `output.weight` editadas; 7 de 7 respuestas verificables correctas |
| `mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated` | 95,2 B totales / ~7 B activos | no disponible | no disponible | no disponible | safetensors (checkpoint HF) | Modelo base de esta ficha, sin las ediciones de pensamiento corto |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95,2 B totales / ~7 B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (checkpoint HF) | Pesos originales sin abliteracion |
| Paquete Basalt de SummonGovernance (`Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt`) | 95,2 B totales / ~7 B activos | no disponible | 7.800 tokens en 12 prompts x 2 semillas (76 % menos) | mistral-5-ecosystem-open-weight-license | Basalt | Mismos vectores de edicion; coseno 0,999 con las filas de este archivo |
| `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF` | 95,2 B totales / ~7 B activos | no disponible | no disponible | no disponible | GGUF MXFP4_MOE | Referencia de layout de tensores; sin ediciones de cabeza de salida |

## Limitaciones y advertencias

- El modelo es una variante "abliterated": se han eliminado mecanismos de rechazo del modelo base, por lo que puede producir contenido que los modelos alineados rechazarian. No es apto para despliegues orientados a usuarios finales sin filtros de moderacion adicionales.
- Las ediciones de la cabeza de salida alteran el comportamiento del modo de razonamiento de forma fija en los pesos; no son reversibles mediante parametros de muestreo y pueden degradar tareas que requieran cadenas de razonamiento largas, aunque la medicion del autor no muestra perdida de acierto en su conjunto de 7 respuestas verificables.
- La evaluacion publicada es muy reducida: 12 prompts y 1 semilla para este archivo, y 12 prompts x 2 semillas para el paquete Basalt. No hay benchmarks estandar ni evaluaciones independientes.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la abliteracion puede amplificar sesgos presentes en el modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha del modelo.
- Restricciones de licencia: se aplica la Mistral 5 Ecosystem Open-Weight License del modelo base; las condiciones concretas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el enlace de licencia.
- Requiere una build de llama.cpp con la arquitectura `nemochonk` (b13559 o posterior); las builds anteriores no cargaran el archivo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de terceros.
- El modelo MTP (multi-token prediction) se excluyo en la conversion (`--no-mtp`), por lo que no se dispone de decodificacion especulativa nativa en este archivo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF
- Paquete Basalt del mismo modelo: https://huggingface.co/SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt
- Modelo base abliterated: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Pesos originales: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- GGUF de referencia de layout: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
