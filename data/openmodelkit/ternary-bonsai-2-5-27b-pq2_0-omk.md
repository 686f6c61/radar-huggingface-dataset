# openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0-OMK

## Resumen

Ternary-Bonsai-2.5-27B-PQ2_0-OMK es un paquete de despliegue reproducible ("Open Model Kit") publicado por openmodelkit sobre el modelo Ternary-Bonsai-2.5-27B de Prism ML, que a su vez deriva de Qwen3.8-27B de Alibaba Qwen. El kit empaqueta los pesos cuantizados en formato PQ2_0 (una cuantizacion ternaria propia de Prism ML), el proyector de vision, una version concreta del motor llama.cpp (fork de PrismML, build `prism-b12368-cefef7c`) y una receta de inferencia con parametros fijados, de modo que el comportamiento medido sea reproducible bit a bit.

El modelo base es un transformer denso de aproximadamente 26.900 millones de parametros (26.895.998.464 exactos segun el dato de safetensors), con capacidades declaradas de vision, uso de herramientas (tools) y razonamiento. El kit ocupa 8,2 GB, de los cuales 7,3 GB corresponden a los pesos cuantizados y 931,1 MB al proyector de vision, lo que permite ejecutarlo en equipos con 16 GB o mas de memoria unificada, como un Apple Silicon.

Su relevancia practica esta en demostrar que un modelo de ~27B con vision y tool calling puede correr en hardware de consumo con contexto de 16.384 tokens y velocidades de generacion de entre 16 y 19 tok/s en un M2 Pro de 32 GB. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque conviene revisar la licencia del motor empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (segun la receta del kit) |
| Tipos de cuantizacion | PQ2_0 (cuantizacion ternaria de Prism ML); pesos de 7,3 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo); el motor tiene su propia licencia en el archivo de release |
| Formato de pesos | GGUF (empaquetado en el kit OMK) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~27B parametros, heredero de la familia Qwen3.8-27B de Alibaba Qwen. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: Prism ML aplica un esquema ternario denominado PQ2_0 que reduce los pesos a 7,3 GB, una compresion muy agresiva para un modelo de este tamano (del orden de 2 bits efectivos por parametro), manteniendo un proyector de vision separado de 931,1 MB.

La innovacion tecnica destacable no esta tanto en la arquitectura como en el empaquetado reproducible: el kit fija una build concreta del motor (fork de llama.cpp con soporte para el esquema ternario), una revision exacta del repositorio de pesos (`28a7093cc25b`) y una receta de muestreo concreta (temperature 1, top_k 20, top_p 0.95, min_p 0, repeat_penalty 1, presence_penalty 0) con tres niveles de razonamiento (medium por defecto, none y xhigh). Tambien se especifican los argumentos de ejecucion `-ngl 99 -fa on`, es decir, todas las capas en GPU y atencion flash activada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 16.384 tokens.
- Razonamiento con modos configurables: `none`, `medium` (por defecto) y `xhigh`, utiles para equilibrar latencia y profundidad.
- Vision: incluye proyector de vision de 931,1 MB, por lo que puede procesar imagenes ademas de texto.
- Tool calling / function calling: declarado explicitamente entre sus capacidades.
- Razonamiento multi-paso y uso en flujos de agente, apoyado por el modo de razonamiento y las herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen suele ser multilingue, pero no se confirma aqui).
- Ejecucion local en Apple Silicon con 16 GB o mas de memoria unificada.

## Casos de uso

- Asistente conversacional local en portatil: el kit arranca un chat en terminal con `omk run` y consume 9,7 GB de pico en un M2 Pro de 32 GB, lo que permite tener un asistente de ~27B funcionando sin conexion ni GPU dedicada.
- Analisis de documentos e imagenes: gracias al proyector de vision y a los 16K de contexto, se puede enviar una captura o un diagrama junto con texto para extraer informacion estructurada.
- Automatizacion con herramientas: el soporte de tool calling permite conectar el modelo a APIs locales (ficheros, shell, bases de datos) en flujos de agente de escritorio.
- Prototipado de agentes multi-paso: los modos de razonamiento `medium` y `xhigh` permiten ajustar la profundidad de la cadena de pensamiento segun la tarea, sin cambiar de modelo.
- Evaluacion reproducible de cuantizaciones: al fijar motor, revision y receta, el kit sirve para comparar el impacto de PQ2_0 frente a otras cuantizaciones del mismo modelo base en igualdad de condiciones.
- Desarrollo y pruebas offline en macOS: util para entornos con requisitos de privacidad donde no se puede enviar datos a la nube, con licencia Apache 2.0 que facilita integraciones comerciales.
- Generacion de codigo asistida en local: aunque no se documenta un benchmark de codigo, el modelo base Qwen y el soporte de herramientas lo hacen apto para autocompletado y refactorizacion en IDE, sujeto a validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de rendimiento de inferencia del kit:

| Maquina | Motor | Prompt 130 / 4K / 14K tokens (tok/s) | Generacion (tok/s) | Memoria pico | Fecha |
|---|---|---|---|---|---|
| Apple M2 Pro, 32 GB | `prism-b12368-cefef7c` | 59,4 / 82,2 / 78 | 19,4 / 18,1 / 16 | 9,7 GB | 2026-12-12 |

Medido con `omk test`: tres prompts, reinicio del motor entre cada uno y 512 tokens de salida.

## Requisitos de hardware

- VRAM/memoria estimada: unos 9,7 GB de pico medidos en M2 Pro con 32 GB; el kit requiere un minimo de 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 16 GB o mas). En el caso de GPU dedicadas no hay datos publicados para este kit concreto; el motor es un fork de llama.cpp, por lo que podria ejecutarse en GPU NVIDIA/AMD con llama.cpp estandar, pero la cuantizacion ternaria PQ2_0 depende del fork de Prism ML.
- Cabe en GPU de consumo: si, en el sentido de que cabe en memoria unificada de Mac con 16 GB o mas; para GPU dedicadas de 12-16 GB no hay confirmacion publicada.
- Opciones de despliegue: el kit OMK (instalador + `omk run`) con el motor llama.cpp de Prism ML; tambien es posible usar directamente los GGUF de `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` con ese mismo fork. No se garantiza compatibilidad con llama.cpp upstream, Ollama, vLLM o TGI dada la cuantizacion ternaria.
- Latencia y throughput: 19,4 tok/s de generacion con prompt corto (130 tokens) y 16 tok/s con 14K tokens de contexto; prefill de 59,4 a 82,2 tok/s segun longitud. Medido en M2 Pro de 32 GB.

## Comparativa con modelos similares

No hay datos de benchmarks de calidad para comparar rendimiento. A continuacion se comparan caracteristicas objetivas con alternativas de tamano similar; los datos de las alternativas son los habitualmente publicados y pueden variar.

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-PQ2_0 (este) | ~26,9B | 16.384 | Si | Apache 2.0 | GGUF ternario (PQ2_0) |
| Qwen3.8-27B (modelo base) | ~27B | No disponible | No disponible | No disponible | Safetensors/GGUF |
| Gemma 3 27B | ~27B | 128K | Si | Gemma license | Safetensors/GGUF |
| Mistral Small 3.x 24B | ~24B | 32K-128K | No | Apache 2.0 | Safetensors/GGUF |

La ventaja diferencial de este kit es el tamano en disco (7,3 GB de pesos) y la posibilidad de correr en 16 GB de memoria, a costa de una cuantizacion ternaria agresiva cuyo impacto en calidad no esta documentado publicamente.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: se desconoce la perdida de precision frente al modelo base sin cuantizar tras aplicar PQ2_0 ternario.
- El contexto esta fijado en 16.384 tokens en la receta del kit; ampliarlo requiere ajustar parametros y no esta validado.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado mas alla de lo que herede del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento `xhigh` aumenta el coste y no elimina el riesgo.
- Dependencia de un fork concreto de llama.cpp: la cuantizacion ternaria puede no ser compatible con herramientas estandar (Ollama, vLLM, TGI, llama.cpp upstream), lo que limita opciones de despliegue en servidor.
- La licencia Apache 2.0 cubre el modelo, pero el motor empaquetado tiene su propia licencia dentro del archivo de release; hay que revisarla para uso comercial del kit completo.
- Solo se ha validado en Apple Silicon (M2 Pro 32 GB); el rendimiento en otras plataformas no esta medido.
- El modelo base se distribuye como GGUF sin informacion sobre sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face del kit: https://huggingface.co/openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0-OMK
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF (revision `28a7093cc25bc151cc2b284c5570f12ce343fdcf`)
- Repositorio Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Instalador: https://raw.githubusercontent.com/openmodelkit/openmodelkit/main/install.sh
- Release del motor llama.cpp (fork PrismML): https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12368-cefef7c
