# Renesas/Qwen3-1.7B-GGUF

## Resumen

Repositorio de referencia publicado por Renesas para ejecutar Qwen3-1.7B en la NPU NPX6 del SoC para automocion R-Car X5H mediante el SDK NPX_Toolkit (una distribucion de llama.cpp con backend de NPU). El repositorio no contiene pesos: enlaza el GGUF FP16 publicado por ggml-org en el commit exacto con el que se midieron los datos de rendimiento, y documenta el procedimiento de descarga, verificacion por SHA-256 y ejecucion.

El interes practico esta en las cifras medidas sobre hardware embebido: 14,2 tok/s en decodificacion y 1028 tok/s de prefill en FP16 sobre una instancia NPU de 12 nucleos a 1066 MHz con batch 1, y 19,4 tok/s de decodificacion en W8A8 (cuantizacion aplicada en carga) con una divergencia KL de 0,014 frente a CPU en F32 y un 95,5 % de coincidencia en el token top-1. Es una referencia util para quien quiera desplegar un LLM de 1,7B en un SoC de automocion sin GPU dedicada.

El modelo base es Qwen/Qwen3-1.7B, un transformer denso de la familia Qwen3 con licencia Apache 2.0, publicado originalmente por Alibaba Qwen. Renesas solo aporta el paquete de despliegue y las mediciones, no un ajuste fino de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (segun la denominacion del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la configuracion de ejemplo del SDK; contexto nativo del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 (cuantizacion en carga mediante `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16); el W8A8 se genera al cargar, no se distribuye como fichero |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura ni el entrenamiento del modelo, ya que es un paquete de despliegue sobre el modelo base Qwen/Qwen3-1.7B de Alibaba Qwen. La arquitectura corresponde, por tanto, a la del modelo base: un transformer denso de 1,7B parametros. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada y deben consultarse en la model card de Qwen/Qwen3-1.7B.

La innovacion tecnica relevante de este repositorio es de despliegue, no de entrenamiento: NPX_Toolkit es una build de llama.cpp con backend para la NPU NPX6 del R-Car X5H, que expone las mismas herramientas que llama.cpp (llama-cli, llama-server con API compatible con OpenAI, llama-bench, llama-perplexity). Incluye cuantizacion W8A8 aplicada en tiempo de carga del GGUF FP16, con verificacion de calidad mediante divergencia KL frente a una ejecucion en CPU en F32.

## Capacidades

- Generacion de texto autoregresiva en el modelo base Qwen3-1.7B.
- Razonamiento y matematicas basicas: capacidades heredadas del modelo base; no se detallan en la informacion proporcionada.
- Generacion de codigo: heredada del modelo base; no se detalla en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Ejecucion en NPU con API compatible con OpenAI mediante llama-server del SDK NPX_Toolkit.

## Casos de uso

- Asistente conversacional embebido en cabina de automocion: el modelo cabe en la NPU NPX6 con 18 GB de memoria reservada (`NPX_MEMORY_MB=18432`) y contexto de 4096 tokens, suficiente para dialogos multi-turno de comandos de voz y consultas al manual del vehiculo sin depender de la nube.
- Clasificacion y extraccion de informacion en el borde: con 1028 tok/s de prefill en FP16, se pueden procesar prompts de 512 tokens en aproximadamente medio segundo, adecuado para etiquetar intenciones o extraer campos de texto en un flujo de bajo nivel de servicio.
- Generacion de resumenes y respuestas cortas en HMI: con 14,2 tok/s en FP16 o 19,4 tok/s en W8A8, una respuesta de 100 tokens tarda entre 5 y 7 segundos, aceptable para notificaciones y resumenes breves en pantalla.
- Prototipado de funciones de IA generativa en el R-Car X5H: el SDK expone llama-server con API compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin reescribir el cliente.
- Evaluacion comparativa de precision y rendimiento en NPU: el repositorio incluye los comandos de llama-bench y llama-perplexity para reproducir las cifras de FP16 y W8A8 y medir la perdida de calidad (KL 0,014) antes de decidir la configuracion de produccion.
- Validacion de cadena de suministro de pesos: el repositorio fija el commit exacto del GGUF FP16 y su SHA-256, lo que permite verificar la integridad del fichero en un pipeline de compilacion de imagen de software para el SoC.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, el modelo se puede redistribuir y modificar en productos comerciales con las obligaciones habituales de atribucion.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPU NPX6 (12 nucleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 14,2 | 1028 | 0,00012 | 100,0 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 19,4 | 958 | 0,014 | 95,5 % |

Con 2048 tokens ya en cache:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,99 | 645 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 9,46 | 621 |

Metodologia: `llama-bench` con pp512 (prefill) y tg64 (decode); la precision se midio con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: el ejemplo del SDK reserva 18 GB de memoria de sistema para la NPU (`NPX_MEMORY_MB=18432`) con contexto de 4096 tokens; no se detalla el consumo exacto por precision.
- GPU recomendadas: no aplica; el despliegue documentado usa la NPU NPX6 del SoC Renesas R-Car X5H (12 nucleos, 1066 MHz).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el GGUF FP16 es un fichero estandar de llama.cpp y podria ejecutarse en CPU o GPU con llama.cpp, pero no se documenta en este repositorio.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 sobre R-Car X5H con xOS v4.32 y driver NPU cargado; incluye llama-cli, llama-server (API compatible con OpenAI) y llama-bench.
- Latencia y throughput: 14,2 tok/s de decode y 1028 tok/s de prefill en FP16; 19,4 tok/s de decode y 958 tok/s de prefill en W8A8, con batch 1. Con cache de 2048 tokens, el decode baja a 7,99 tok/s (FP16) y 9,46 tok/s (W8A8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en hardware comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B (Renesas, NPX6) | 1,7B | 4096 tokens en la configuracion de ejemplo | 14,2 tok/s decode FP16; 19,4 tok/s W8A8 en NPX6 | Apache 2.0 | GGUF FP16 en ggml-org; SDK bajo portal seguro de Renesas |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | no disponible | Apache 2.0 | Hugging Face publico |
| Alternativas de ~1-2B en llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables sobre el mismo hardware NPX6 ni de otras alternativas evaluadas en el Renesas AI Dashboard.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de un fichero GGUF externo (ggml-org/Qwen3-1.7B-GGUF) fijado a un commit concreto; si ese fichero cambia o desaparece, la reproducibilidad se pierde.
- El SDK NPX_Toolkit se distribuye a traves del portal seguro de Renesas con login myRenesas; no es de descarga publica directa.
- El despliegue documentado esta limitado al R-Car X5H con xOS v4.32 y driver NPU cargado; no se garantiza funcionamiento en otras plataformas.
- La cuantizacion W8A8 introduce perdida de calidad medible: divergencia KL de 0,014 y 95,5 % de coincidencia en el token top-1 frente a FP32, lo que puede afectar a tareas sensibles a la precision.
- El throughput en decodificacion (7,99-19,4 tok/s) es bajo para aplicaciones interactivas exigentes; el rendimiento cae aproximadamente a la mitad al llenar la cache con 2048 tokens.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica en la informacion proporcionada; deben evaluarse a partir de la model card de Qwen/Qwen3-1.7B.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y atribucion; el modelo base es de Alibaba Qwen, no de Renesas.
- Las cifras de rendimiento corresponden a un SDK en estado release candidate (1.0-rc5) y a una unica instancia NPU; no hay datos de escalado multi-instancia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Qwen3-1.7B-GGUF
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF FP16 de ggml-org (commit daeb8e2): https://huggingface.co/ggml-org/Qwen3-1.7B-GGUF/blob/daeb8e2d528a760970442092f6bf1e55c3b659eb/Qwen3-1.7B-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
