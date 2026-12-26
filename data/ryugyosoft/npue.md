# ryugyosoft/npue

## Resumen

onw es un motor de inferencia de codigo abierto desarrollado por ryugyosoft que ejecuta modelos de lenguaje grandes exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake), sin necesidad de GPU dedicada. El repositorio `ryugyosoft/npue` corresponde al kit de NPU de la version 3.0 del proyecto, que incluye el plugin de NPU de OpenVINO y un compilador recompilados especificamente para esta arquitectura de ejecucion.

El proyecto sigue el mismo modelo de distribucion que llama.cpp con GGUF: el motor se distribuye por separado y los modelos convertidos se descargan aparte. Soporta arquitecturas heterogeneas —modelos MoE, hibridos Gated DeltaNet con atencion con puerta, y modelos con entrada de imagen y video— y expone una API compatible con OpenAI en `http://localhost:8000/v1`, ademas de una interfaz de chat en el navegador.

Su relevancia radica en la eficiencia energetica: segun mediciones del autor en Lunar Lake, el coste por token en la NPU es entre un 30 % y un 40 % inferior al de la iGPU (via llama.cpp) y entre un 30 % y un 40 % inferior al de la CPU, con temperatura media de generacion mas baja. La version 3.0 introduce grafos fusionados que eliminan los pesos de la cache compilada (reduciendola a menos de 1/10 del tamano del modelo) y mejoras de entre 1,4 y 1,6x en generacion y de 2,5 a 3,1x en procesamiento de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia sobre OpenVINO NPU; soporta transformers dense, MoE, hibridos Gated DeltaNet y modelos multimodales |
| Parametros totales | No disponible (depende del modelo descargado; el rango del catalogo va de aproximadamente 3B a 35B) |
| Parametros activos | No disponible (los modelos MoE del catalogo usan configuracion 35B-A3B y 18B-A3B con REAP) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en formato original OpenVINO IR; variantes NF4 por canal disponibles para Lunar Lake y posteriores; MTP (multi-token prediction) como tecnica de adelantamiento |
| Idiomas soportados | Japones e ingles (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (repositorio con libreria `openvino`) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino el motor y el kit de compilacion para NPU. Incluye una version modificada del plugin de NPU de OpenVINO y del compilador, recompilados para eliminar los pesos de los grafos compilados y habilitar grafos fusionados que se ejecutan en una unica llamada a la NPU. Las mejoras declaradas para Panther Lake en los modelos NF4 (Granite, llm-jp) frente a la version 2.1.0 son: generacion 1,4 a 1,6 veces mas rapida, procesamiento de prompt 2,5 a 3,1 veces mas rapido, generacion en conversaciones largas 2 a 3 veces mas rapida, cache 1/6 del tamano, memoria pico aproximadamente un 20 % menor y carga inicial mas corta.

El catalogo de modelos compatibles incluye arquitecturas `gemma4`, `qwen3_5` (dense con Gated DeltaNet y atencion con puerta), `qwen3_5_moe` (Gated DeltaNet, atencion con puerta y MoE con 256 expertos de los que se activan 8 mas un experto compartido) y `qwen4_moe` (con hiperconexiones de cuatro flujos residuales y embeddings n-gram). La version REAP reduce el numero de expertos de 256 a 128. Las variantes NF4 aplican cuantizacion normal float 4 por canal a todos los pesos excepto los expertos, y requieren Lunar Lake o posteriores. No se dispone de informacion sobre el entrenamiento de los modelos subyacentes, ya que provienen de terceros.

## Capacidades

- Generacion de texto con modo de razonamiento ("thinking") conmutable por el usuario.
- Entrada multimodal: texto e imagen en todos los modelos del catalogo; texto, imagen y video en los modelos de la familia Qwen.
- Ejecucion de modelos MoE con hasta 35B parametros totales y 3B activos sobre NPU.
- Ejecucion de modelos hibridos con mecanismos de atencion lineal (Gated DeltaNet).
- API compatible con OpenAI en `http://localhost:8000/v1`, lo que permite integrar el motor con clientes y frameworks existentes.
- Interfaz de chat en navegador incluida en la aplicacion.
- Adelantamiento por prediccion multi-token (MTP) en las variantes NF4 y en Qwen4-35B-A3B.
- Lectura de pesos de expertos desde SSD para modelos cuyo tamano excede la memoria disponible.
- No se indica soporte explicito de tool calling, function calling ni ejecucion de agentes en la informacion disponible.

## Casos de uso

- Asistentes locales de bajo consumo en portatiles: el motor ejecuta el modelo integramente en la NPU con un consumo por token un 30-40 % inferior a la iGPU o la CPU, lo que permite mantener conversaciones largas con el ventilador a bajas revoluciones en equipos Core Ultra sin GPU dedicada.
- Chat con imagenes en escritorio: los modelos Gemma 4 E4B y Qwen3.5-9B aceptan entradas de imagen y pueden analizarse documentos escaneados, capturas o fotografias desde la interfaz de chat o mediante la API compatible con OpenAI.
- Procesamiento de video con modelos Qwen: los modelos de la familia Qwen3.5 y Qwen3.6 aceptan video como entrada, lo que permite resumir clips o extraer informacion de grabaciones en equipos portatiles.
- Servicio local de inferencia para desarrolladores: al exponer una API compatible con OpenAI, cualquier aplicacion que consuma el estandar puede apuntar a `http://localhost:8000/v1` sin cambios de codigo, usando el modelo cargado en la NPU.
- Prototipado de modelos MoE en hardware cliente: la variante Qwen3.6-35B-A3B permite probar modelos de 35B con 3B activos (7,5 tok/s en NPU 3720) en un portatil, leyendo los pesos de expertos desde SSD para reducir la memoria residente a 8-13 GB.
- Evaluacion comparativa de eficiencia energetica: el motor incluye una pestana de benchmarks que permite medir tokens por segundo, temperatura y consumo en la misma maquina, util para comparar NPU, iGPU y CPU.
- Ejecucion en entornos con restricciones de red o privacidad: al ser un motor local con descarga unica de modelos, no se envia informacion a servicios externos una vez instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento publicados son mediciones de velocidad, memoria y energia del motor en hardware Intel:

| Medicion | Valor | Plataforma |
|---|---|---|
| Gemma 4 E4B, generacion | 7,2 tok/s | NPU 3720 |
| Qwen3.5-9B (dense), generacion | 4,1 tok/s | NPU 3720 |
| Qwen3.5-9B NF4 con MTP, generacion | ~15 tok/s (2x la version normal) | Lunar Lake |
| Qwen3.6-REAP-18B-A3B, generacion | 6,8 tok/s | NPU 3720 |
| Qwen3.6-35B-A3B, generacion | 7,5 tok/s | NPU 3720 |
| Qwen3.6-35B-A3B NF4, generacion | ~25 tok/s | Panther Lake |
| Qwen4-35B-A3B, generacion | 5,4 tok/s | Panther Lake |
| Consumo por token frente a iGPU/CPU | 30-40 % menor | Lunar Lake |
| Mejora de generacion 3.0 frente a 2.1.0 (NF4) | 1,4-1,6x | Panther Lake |
| Mejora de prompt 3.0 frente a 2.1.0 (NF4) | 2,5-3,1x | Panther Lake |
| Reduccion de cache compilada | 1/6 del tamano | Panther Lake |
| Reduccion de memoria pico | ~20 % | Panther Lake |

## Requisitos de hardware

- Procesador Intel Core Ultra con NPU: series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o posterior. En Ubuntu se requiere el controlador linux-npu-driver 1.38 o superior; versiones anteriores producen respuestas vacias en los modelos LFM2 convertidos por el usuario.
- Espacio en disco: aproximadamente 1 GB para el motor mas entre 2 y 21 GB para modelos, segun la variante elegida.
- Memoria: entre 6 GB (Gemma 4 E4B, 8,5 GB durante procesamiento de imagen) y aproximadamente 20 GB (Qwen3.6-35B-A3B), reducible a 8-13 GB leyendo expertos desde SSD.
- Variantes NF4: exclusivas de Lunar Lake y posteriores.
- No requiere GPU dedicada ni Python ni git en el caso de uso estandar (instalacion mediante script).
- Compilacion inicial del grafo para NPU: 10 a 30 minutos la primera vez; aproximadamente 20 segundos en arranques posteriores.
- Latencia y throughput: los valores de la tabla de benchmarks; no se publican metricas de latencia de extremo a extremo.
- Opciones de despliegue: motor propio `onw` con API compatible con OpenAI; no se menciona soporte de vLLM, llama.cpp, Ollama, TGI ni otros motores para estos pesos.

## Comparativa con modelos similares

La informacion disponible no incluye modelos comparables de terceros ni datos de calidad de los modelos subyacentes. La comparacion que sigue se limita a las variantes del propio proyecto publicadas en la model card.

| Aspecto | onw (motor) | llama.cpp + GGUF |
|---|---|---|
| Hardware objetivo | NPU integrada Intel Core Ultra | CPU, iGPU, GPU dedicada |
| Eficiencia energetica | 30-40 % menos por token frente a iGPU/CPU en Lunar Lake | Referencia en la comparativa |
| Velocidad en modelos MoE 35B-A3B | 7,5 tok/s en NPU 3720; ~25 tok/s con NF4 en Panther Lake | No disponible |
| Ecosistema de modelos | Catalogo reducido, convertido a OpenVINO IR | Amplio, con formato GGUF |
| Interfaz | API compatible con OpenAI y chat integrado | Servidor con API compatible con OpenAI |
| Licencia | Apache 2.0 | MIT |

## Limitaciones y advertencias

- Ambito de hardware muy restringido: solo funciona en procesadores Intel Core Ultra con NPU y sistemas Windows 11 o Ubuntu 22.04 o superior.
- No se ha verificado el soporte de tool calling, function calling ni de flujos de agentes; si una aplicacion los requiere, deben evaluarse antes de adoptar el motor.
- La longitud de contexto soportada no se documenta en la informacion disponible.
- Los modelos subyacentes estan declarados en japones e ingles; el rendimiento en castellano no se ha medido y puede degradar la calidad.
- Los modelos MoE requieren memoria residente significativa (hasta ~20 GB en Qwen3.6-35B-A3B) o lectura de pesos desde SSD, lo que puede afectar la latencia si el almacenamiento no es rapido.
- La compilacion inicial del grafo NPU consume entre 10 y 30 minutos, lo que complica despliegues efimeros o contenedores sin cache persistente.
- Las variantes NF4 y el adelantamiento MTP solo están disponibles en Lunar Lake o posteriores; en plataformas anteriores no pueden usarse.
- El desajuste de version del controlador linux-npu-driver (anterior a 1.38) provoca fallos silenciosos en modelos LFM2 convertidos por el usuario.
- El repositorio tiene 0 descargas en el momento de la consulta y una comunidad muy pequena (4 me gusta), por lo que no hay evidencia externa de estabilidad en produccion.
- Licencia Apache 2.0: permite uso comercial, pero los modelos subyacentes descargados del catalogo tienen sus propias licencias y deben revisarse individualmente.
- No se proporcionan datos de alucinacion, sesgos ni evaluacion de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/npue
- Repositorio principal del motor: https://huggingface.co/ryugyosoft/onw
- Manual de uso: https://huggingface.co/ryugyosoft/onw/blob/main/MANUAL.md
- Registro de cambios: https://huggingface.co/ryugyosoft/onw/blob/main/CHANGELOG.md
- Explicacion tecnica: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Guia de conversion de LFM: https://huggingface.co/ryugyosoft/onw/blob/main/CONVERT_LFM.md
- Script de instalacion para Windows: https://huggingface.co/ryugyosoft/onw/blob/main/install.ps1
- Script de instalacion para Ubuntu: https://huggingface.co/ryugyosoft/onw/blob/main/install.sh
- Controlador NPU de Intel para Linux: https://github.com/intel/linux-npu-driver
- Modelos del catalogo: https://huggingface.co/ryugyosoft/gemma-4-E4B-it-onw, https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw, https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw, https://huggingface.co/ryugyosoft/Qwen3.6-REAP-18B-A3B-onw, https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onw, https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-nf4-onw, https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
