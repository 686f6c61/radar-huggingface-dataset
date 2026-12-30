# ProprietaryLegal/dsv41-longctx-bench-tools

## Resumen

`ProprietaryLegal/dsv41-longctx-bench-tools` no es un modelo de lenguajes, sino un paquete de herramientas de benchmark publicado en Hugging Face por PLI Labs (Proprietary Legal Intelligence) para evaluar despliegues de DeepSeek-V4.1-Flash en configuraciones de dos nodos DGX Spark (GB10) con un host x86 de offload equipado con RTX 3090. El repositorio contiene drivers de medida (TTFT, tokens entregados, contadores de decodificacion especulativa, tasa por stream y tasa agregada), comprobaciones de needle-in-a-haystack y verificaciones de identidad de prefijo para separar fallos de recuperacion, contaminacion entre peticiones y comportamiento de la cache de prefijos.

El paquete es relevante porque aborda una brecha practica: el limite de contexto anunciado por un servidor no demuestra la capacidad real de contexto ocupado, y una tasa alta de tokens entregados puede ocultar cambios en la aceptacion del drafter, reutilizacion de cache o presupuestos de salida distintos. Las herramientas conservan la configuracion y la contabilidad necesarias para comparaciones emparejadas, e incluyen pruebas especificas de recuperacion y cache.

El estado del proyecto es retirado: PLI Labs retiro DGX sPLIce para DeepSeek-V4.1-Flash-1017 el 5 de noviembre de 2026, y redirige a una entrada posterior para DeepSeek-V4.1-Flash-1214 en dos DGX Spark. El repositorio no incluye corpus ni registros crudos de benchmark: los haystacks se construyen con texto publico de CourtListener (opiniones) y RECAP (escritos) que el usuario debe aportar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de herramientas de benchmark en Python (no es un modelo) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (las pruebas de needle y prefijo evaluan el contexto del servidor objetivo) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: codigo fuente y scripts; no se distribuyen pesos |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado: se trata de un conjunto de utilidades de medida escritas en Python (biblioteca estandar) que se comunican con un servidor compatible con OpenAI. El benchmark principal envia prompts emparejados a los endpoints `/v1/models`, `/v1/chat/completions`, `/tokenize` y `/metrics`, y registra TTFT, primera respuesta visible, contabilidad de razonamiento y respuesta, tokens entregados, contadores de decodificacion especulativa, tasa por stream, tasa agregada y tiempo de tarea.

El diseno experimental incluye grupos frios (sales nuevas con texto de carga identico), grupos calientes (reutilizacion de sales, etiquetando la primera ejecucion como fria), grupos concurrentes que arrancan a la vez y un caso mixto que inicia streams de decodificacion antes de introducir un prefill largo y rechaza declarar solapamiento si esos streams ya han terminado. Ademas, mide los huecos entre eventos SSE con contenido como temporizador de paso en el cliente, una correspondencia especifica del motor de servicio que requiere validacion separada en streams con buffering. Desde el 28 de octubre de 2026, las instrucciones de carga y el vocabulario sintetico se externalizaron a un JSON con las claves `workloads`, `first`, `last`, `places`, `verbs`, `claims` y `paragraph`, referenciado por la variable `DSV41_BENCH_SPEC_FILE`.

## Capacidades

- Medicion de latencia y rendimiento: TTFT, primera respuesta visible, tokens entregados, tasa por stream, tasa agregada y tiempo de tarea.
- Contabilidad de razonamiento frente a respuesta en servidores que separan ambos flujos.
- Seguimiento de decodificacion especulativa mediante contadores expuestos por el servidor.
- Pruebas de recuperacion tipo needle-in-a-haystack sobre corpus JSONL aportado por el usuario (campos `text` obligatorio; `title`, `court` y `date` opcionales).
- Verificaciones de identidad de prefijo para detectar contaminacion entre peticiones y comportamiento de la cache de prefijos; requieren uso de tokens de cache y logprobs poblados.
- Pruebas de concurrencia y de interferencia en enlace directo (RDMA) entre dos nodos DGX Spark.
- Herramientas de informe que pueden leer resultados guardados sin servidor activo; las pruebas en vivo necesitan servidor, fichero de carga y corpus publico.
- Controlador de enlace y utilidades de observacion, algunas con rutas y topologia especificas de despliegue que deben configurarse antes de su uso.

## Casos de uso

- Validacion de capacidad real de contexto en produccion: antes de fijar un limite de contexto para un servicio legal, ejecutar las pruebas de needle sobre opiniones y escritos publicos para medir cuanta ventana ocupada soporta realmente el servidor, en lugar de confiar en el maximo anunciado.
- Comparacion emparejada de configuraciones de servicio: cambiar el layout de cache o la politica de planificacion y repetir el benchmark con el mismo modelo, carga, sales, muestreo y presupuesto de salida para aislar el efecto de cada cambio.
- Auditoria de decodificacion especulativa: registrar los contadores del drafter junto a la tasa de tokens entregados para detectar si una mejora aparente proviene de mayor aceptacion del borrador o de un presupuesto de salida distinto.
- Diagnostico de contaminacion entre peticiones: usar las comprobaciones de identidad de prefijo con logprobs poblados para distinguir fallos de recuperacion de fugas de contexto entre solicitudes concurrentes.
- Planificacion de capacidad en clusters pequenos: medir interferencia en enlace directo entre dos DGX Spark con un host x86 de offload durante ventanas aisladas, para dimensionar el reparto de prefill y decodificacion.
- Pruebas de conmutacion por fallo: ejecutar el simulacro de parada de worker dentro de una ventana de fallo planificada y verificar el comportamiento del servicio ante la perdida de un nodo.
- Evaluacion de cargas mixtas: el caso mixto permite comprobar si un prefill largo interfiere con streams de decodificacion ya activos, util para servicios que atienden simultaneamente consultas cortas y documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de tiempos y carga de enlace del 23 de octubre de 2026 se obtuvieron con estas herramientas, pero no incluye cifras.

## Requisitos de hardware

- El paquete en si solo requiere Python con biblioteca estandar; no necesita GPU para ejecutarse.
- El servidor objetivo debe exponer una API compatible con OpenAI (`/v1/models`, `/v1/chat/completions`, `/tokenize` y `/metrics`).
- El escenario de referencia son dos nodos DGX Spark (GB10) con enlace directo y un host x86 de offload con RTX 3090; la VRAM necesaria depende del modelo servido (DeepSeek-V4.1-Flash) y de su cuantizacion, dato no disponible en la informacion proporcionada.
- No se especifica si el modelo objetivo cabe en GPU de consumo; la configuracion documentada usa aceleradores GB10 y RTX 3090.
- Opciones de despliegue mencionadas: vLLM y servidores compatibles con OpenAI; no se detallan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; las herramientas miden TTFT, tasa por stream y tasa agregada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada paquetes comparables de benchmark de contexto largo, prefijos y RDMA para despliegues multi-nodo.

## Limitaciones y advertencias

- El proyecto esta retirado: DGX sPLIce para DeepSeek-V4.1-Flash-1017 se retiro el 5 de noviembre de 2026; para la version 1214 se redirige a otra entrada.
- No se incluye corpus ni registros crudos de benchmark; sin un corpus JSONL propio (por ejemplo, de CourtListener y RECAP) las pruebas de needle y prefijo no pueden ejecutarse en vivo.
- No se deben copiar registros de asuntos privados en un paquete publico de benchmark.
- No se debe interpretar un maximo anunciado, una compilacion en seco, una prueba de fixture correcta ni una puntuacion de needle como calidad general del modelo o capacidad de contexto largo.
- El temporizador de paso en el cliente solo es valido si el motor emite un evento SSE por paso; los streams con buffering necesitan validacion separada.
- Las comprobaciones de prefijo requieren uso de tokens de cache y logprobs poblados; hay que verificar que los arrays de logprobs no esten vacios antes de interpretar el veredicto.
- Algunos drivers de shell y utilidades de enlace conservan rutas y topologia especificas de despliegue; es necesario configurarlas antes de su uso.
- El simulacro de parada de worker no debe lanzarse contra un servicio activo fuera de una prueba de fallo planificada, y el benchmark de enlace cargado altera el trafico y exige una ventana de medida aislada.
- Las pruebas en vivo necesitan un servidor, el fichero de carga y el corpus publico; solo las herramientas de informe funcionan con resultados guardados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero no se ofrece ninguna garantia sobre las herramientas.
- Riesgo de alucinacion, sesgos e idiomas: no aplica al ser un paquete de herramientas; no hay datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-longctx-bench-tools
- Repositorio fuente y documentacion: https://github.com/ProprietaryLegal/dsv41-longctx-bench-tools
- DGX sPLIce (DeepSeek-V4.1-Flash-1017, dos DGX Spark y dos RTX 3090): https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Coleccion en Hugging Face: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-two-dgx-sparks
- Pesos de DeepSeek-V4.1-Flash-1214 (EXL3, TP2): https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio DGX Megaspeed Honeypot: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Archivo fuente del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Arnés de medida: https://github.com/ProprietaryLegal/dsv41-window-harness
- Borrador por muestreo: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe de proyecto del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
