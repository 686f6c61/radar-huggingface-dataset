# Renesas/Llama-3-8B-Instruct-GGUF

## Resumen
Renesas/Llama-3-8B-Instruct-GGUF es un repositorio de referencia de Renesas Electronics que documenta la ejecucion de meta-llama/Meta-Llama-3-8B-Instruct en la NPU NPX6 del SoC Renesas R-Car X5H mediante NPX_Toolkit, un SDK basado en llama.cpp con backend de NPU. El repositorio no contiene pesos propios: enlaza un GGUF FP16 publicado por bartowski en una revision concreta y mide el rendimiento con ese mismo archivo.

El interes practico reside en que ofrece cifras reales de inferencia en hardware automotriz/embebido (una instancia NPX6 de 12 nucleos a 1066 MHz, batch 1): 4,36 tok/s en decodificacion con FP16 y 6,42 tok/s con cuantizacion W8A8, con una divergencia KL frente a CPU F32 de 0,0005 y 0,011 respectivamente. Es, por tanto, una ficha de despliegue y evaluacion en NPU mas que un modelo nuevo.

El modelo subyacente es Llama 3 8B Instruct, un transformer denso de 8.000 millones de parametros con 8.192 tokens de contexto, orientado a generacion de texto e instrucciones en ingles. La licencia aplicable es la Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda de Meta-Llama-3-8B-Instruct) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configuracion usada en el SDK: -c 4096) |
| Tipos de cuantizacion | GGUF FP16; W8A8 generada al cargar con NPX_W8A8=1 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | GGUF (FP16), enlazado desde bartowski/Meta-Llama-3-8B-Instruct-GGUF en el commit 4ebc4aa |

## Arquitectura y entrenamiento
El repositorio no entrena ni modifica el modelo: es un paquete de integracion y evidencias de rendimiento para ejecutar Llama 3 8B Instruct en la NPU NPX6 del R-Car X5H. La arquitectura corresponde exactamente a la del modelo base de Meta (transformer denso de 8B, contexto de 8.192 tokens), entrenado con los datos y el proceso de ajuste por instrucciones que publica Meta en la model card original; esta ficha no dispone de detalles adicionales sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO.

La innovacion destacable esta en el stack de ejecucion: NPX_Toolkit 1.0-rc5 es llama.cpp con un backend de NPU, y expone llama-cli, llama-server (API compatible con OpenAI) y llama-bench. Soporta pesos FP16 y una cuantizacion W8A8 aplicada en tiempo de carga, ademas de flash attention (-fa on) y control de memoria via NPX_MEMORY_MB=18432. Las mediciones se hicieron con llama-bench (pp512 y tg64) sobre una instancia NPX6 de 12 nucleos a 1066 MHz y batch 1.

## Capacidades
- Generacion de texto y seguimiento de instrucciones conversacionales, heredadas del modelo base Llama 3 8B Instruct.
- Razonamiento de proposito general y respuesta a preguntas en formato chat.
- Generacion de codigo y matematicas segun las capacidades del modelo base (no se documentan evaluaciones especificas en este repositorio).
- Ejecucion en NPU embebida: inferencia local en el SoC R-Car X5H sin GPU discreta.
- Servidor con API compatible con OpenAI mediante llama-server del SDK, util para integrar el modelo en aplicaciones existentes.
- Ejecucion con cuantizacion W8A8 activable por variable de entorno, con perdida de precision medida y documentada.
- Capacidades multilingues: no detalladas en la informacion proporcionada (el modelo base esta orientado principalmente a ingles).

## Casos de uso
- Asistente de voz o chat a bordo en automocion: el modelo corre sobre la propia NPU del R-Car X5H, sin depender de conectividad a la nube, y con 4,36-6,42 tok/s en decodificacion resulta viable para respuestas cortas en un asistente de cabina.
- Procesamiento de lenguaje natural en sistemas empotrados con requisitos de privacidad: al ejecutarse localmente en el SoC, los datos del usuario no salen del vehiculo o dispositivo.
- Validacion de pipelines de IA en embebido: NPX_Toolkit permite usar llama-bench y llama-perplexity para medir velocidad, latencia de prefill y divergencia KL frente a CPU F32 antes de fijar una configuracion de produccion.
- Servicio interno con API OpenAI-compatible: llama-server del SDK expone un endpoint estandar que permite sustituir un cliente de modelo remoto por inferencia local en el dispositivo.
- Seleccion de precision en funcion de requisitos: con KPIs documentados (FP16: 4,36 tok/s y KL 0,0005; W8A8: 6,42 tok/s y KL 0,011), un equipo puede elegir el equilibrio entre fidelidad y velocidad mas adecuado a cada caso.
- Investigacion y reproducibilidad en hardware Renesas: el repositorio fija la revision exacta del GGUF y su SHA-256, lo que permite reproducir las cifras publicadas en la planta de pruebas.
- Evaluacion comparativa de modelos en el R-Car X5H: el Renesas AI Dashboard enlazado permite contrastar este modelo con otras opciones ejecutables en la misma NPU.

## Benchmarks y rendimiento
Datos publicados en la model card, sobre una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, mediante llama-bench (pp512 y tg64):

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,36 | 245 | 0,0005 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,42 | 265 | 0,011 | 95,8% |

Con 2048 tokens ya en cache: FP16 prefill 191 tok/s y decode 3,39 tok/s; W8A8 prefill 213 tok/s y decode 4,49 tok/s. La metrica de precision es llama-perplexity --kl-divergence frente a CPU en F32 (6 x 256 tokens). No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware
- Hardware objetivo: NPU NPX6 del Renesas R-Car X5H, una instancia de 12 nucleos a 1066 MHz.
- Memoria: la configuracion documentada reserva 18.432 MB para el modelo (NPX_MEMORY_MB=18432), suficiente para pesos FP16 de 8B y contexto de 4096 tokens.
- La inferencia se ejecuta en NPU, no en GPU; no se documentan requisitos de VRAM para GPU en este repositorio.
- Software: NPX_Toolkit 1.0-rc5 (npx-llm-b001-1.0-rc5.tgz, SHA-256 f098788c...), obtenido del portal seguro de Renesas (myRenesas), probado sobre xOS v4.32. Requiere cargar el driver de la NPU.
- Opciones de despliegue: llama-cli (interactivo), llama-server (API compatible con OpenAI), llama-bench y llama-perplexity dentro del SDK.
- Latencia y throughput: 4,36-6,42 tok/s en decodificacion y 245-265 tok/s en prefill de 512 tokens con cache vacia; con 2048 tokens en cache, 3,39-4,49 tok/s en decodificacion y 191-213 tok/s en prefill.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la informacion proporcionada. La model card remite al Renesas AI Dashboard para comparar con otros modelos ejecutables en el mismo hardware.

| Modelo | Parametros | Contexto | Ejecucion en NPU X5H | Licencia |
|---|---|---|---|---|
| Llama-3-8B-Instruct (este despliegue) | 8B | 8.192 | Si (4,36-6,42 tok/s decode) | Llama 3 Community |
| Meta-Llama-3-8B-Instruct (original) | 8B | 8.192 | No evaluado en esta ficha | Llama 3 Community |
| Alternativas de 8B en NPX6 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El repositorio no contiene pesos: el GGUF debe descargarse de bartowski/Meta-Llama-3-8B-Instruct-GGUF en la revision 4ebc4aa; otro archivo puede dar resultados distintos.
- El modelo base esta restringido (gated): hay que aceptar los terminos de Meta en la pagina original antes de usarlo, y esos terminos se aplican tambien al archivo enlazado.
- Licencia Llama 3 Community: existen condiciones de uso comercial (por ejemplo, requisitos de atribucion y umbrales de usuarios activos mensuales) que deben revisarse antes de llevar el modelo a produccion.
- La cuantizacion W8A8 introduce perdida de precision medible (KL 0,011 frente a 0,0005 en FP16, y 95,8% frente a 99,5% de mismo top token); su uso debe validarse en cada aplicacion.
- El rendimiento es bajo para aplicaciones interactivas de maybe larga duracion: entre 3,39 y 6,42 tok/s en decodificacion, y decae al aumentar el contexto en cache.
- El modelo base es principalmente de ingles; no se especifican idiomas soportados en la informacion disponible.
- Existe riesgo conocido de alucinacion propio de los modelos de lenguaje de 8B; no se publican evaluaciones de fidelidad en esta ficha.
- El SDK se distribuye por portal seguro con login de myRenesas y esta probado sobre una version concreta de xOS (v4.32) y del driver de NPU; otras combinaciones no estan verificadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Renesas/Llama-3-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- GGUF FP16 usado en las mediciones: https://huggingface.co/bartowski/Meta-Llama-3-8B-Instruct-GGUF/blob/4ebc4aa83d60a5d6f9e1e1e9272a4d6306d770c1/Meta-Llama-3-8B-Instruct-fp16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Web de Renesas: https://www.renesas.com/en
