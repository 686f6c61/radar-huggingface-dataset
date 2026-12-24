# Renesas/Qwen3.5-2B-GGUF

## Resumen

Repositorio de referencia de Renesas para ejecutar Qwen3.5-2B (un modelo de vision-lenguaje de 2.000 millones de parametros desarrollado por Alibaba Qwen) sobre la NPU NPX6 del SoC Renesas R-Car X5H, orientado a automocion y sistemas embebidos. No contiene pesos: enlaza el GGUF FP16 publicado por mradermacher en un commit concreto y documenta las mediciones de rendimiento y precision realizadas con ese fichero exacto.

El objetivo es demostrar que un VLM de 2B puede ejecutarse integramente en una NPU de 12 nucleos a 1066 MHz con el SDK NPX_Toolkit (una variante de llama.cpp con backend NPU que expone llama-cli, llama-server con API compatible con OpenAI, llama-bench y llama-mtmd-cli). Los datos publicados son 8,88 tok/s en decodificacion (FP16) y 11,2 tok/s en modo W8A8, con prefill de 96,2 y 98,1 tok/s respectivamente para un prompt de 512 tokens.

Su relevancia actual es practica: aporta cifras reproducibles (SHA-256 de binarios y pesos, divergencia KL frente a CPU en F32, porcentaje de coincidencia del token top-1) que permiten a un ingeniero de sistemas embebidos estimar si el modelo cumple presupuesto de latencia en el SoC antes de portar su aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B con codificador de vision separado en fichero mmproj; backend llama.cpp NPU) |
| Parametros totales | 2B (segun la denominacion del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo publicados (soporte maximo del modelo base: no disponible) |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 cuantizado en tiempo de carga con `NPX_W8A8=1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16) + mmproj F16 para el codificador de vision |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura del modelo base Qwen3.5-2B (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF o DPO) en la informacion disponible. Lo que si se documenta es la capa de ejecucion: el modelo se ejecuta mediante NPX_Toolkit 1.0-rc5, un llama.cpp con backend para la NPU NPX6 del R-Car X5H, con soporte de flash attention (`-fa on`), `-nkvo` y `--no-mmap`, y con el codificador de vision cargado como fichero `mmproj` independiente invocado por llama-mtmd-cli.

La innovacion tecnica verificable es el modo W8A8: NPX_Toolkit cuantiza los pesos a enteros de 8 bits al cargar el FP16, sin fichero pre-cuantizado. Con ello la decodificacion sube de 8,88 a 11,2 tok/s (un 26 % mas) y con 2048 tokens ya en cache de 7,05 a 8,57 tok/s, mientras la divergencia KL frente a la CPU en FP32 pasa de 1,7e-05 a 0,0088 y la coincidencia del token top-1 baja de 99,7 % a 96,1 %.

## Capacidades

- Generacion de texto y conversacion multi-turno con `llama-cli` y `llama-server`.
- Comprension de imagenes (image-text-to-text): descripcion de imagenes mediante `llama-mtmd-cli` con el fichero `mmproj` F16.
- Servido con API compatible con OpenAI a traves de `llama-server`.
- Medicion de rendimiento integrada con `llama-bench` (pp512, tg64, pruebas con cache de 2048 tokens).
- Ejecucion sobre NPU NPX6 (12 nucleos, 1066 MHz) con presupuesto de memoria configurable (`NPX_MEMORY_MB=18432` en los ejemplos).
- Modo de cuantizacion en carga W8A8 activable por variable de entorno.
- Razonamiento, codigo, matematicas, tool calling, agentes y capacidades multilingues: no disponibles como datos verificados en la informacion proporcionada (dependen del modelo base Qwen3.5-2B, no documentado aqui).

## Casos de uso

- Asistente de vision en cabina o sistema de infoentretenimiento automotriz: el modelo procesa una imagen de camara y responde en lenguaje natural sobre HPU embebida, a 8,88-11,2 tok/s, sin GPU dedicada.
- Descripcion de imagenes en edge para accesibilidad o documentacion automatica: `llama-mtmd-cli` con `--image` genera una descripcion de una frase en una NPU de bajo consumo.
- Prototipado de funciones de IA generativa en el R-Car X5H antes de portar a produccion: el repositorio fija commits y SHA-256, de modo que las cifras de rendimiento son reproducibles como linea base de aceptacion.
- Evaluacion de presupuesto de computo: `llama-bench` con pp512/tg64 y con 2048 tokens de cache permite decidir si el caso de uso cabe en 2048 o 4096 tokens de contexto.
- Microservicio interno con API compatible con OpenAI: `llama-server` se integra con clientes existentes sin adaptadores propietarios.
- Seleccion de precision en produccion: comparar FP16 (99,7 % de coincidencia de token top-1) frente a W8A8 (96,1 %, 26 % mas de velocidad) para decidir la configuracion segun tolerancia a degradacion.
- Benchmark comparativo de modelos sobre el mismo SoC: la Renesas AI Dashboard agrega resultados de distintos modelos para elegir el mas adecuado por tarea.

## Benchmarks y rendimiento

Mediciones sobre una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, con el FP16 GGUF del commit `064259e` de mradermacher/Qwen3.5-2B-GGUF:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 8,88 | 96,2 | 1,7e-05 | 99,7 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 11,2 | 98,1 | 0,0088 | 96,1 % |

Con 2048 tokens ya en cache:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,05 | 97,8 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 8,57 | 99,9 |

Protocolo: `llama-bench` con pp512 y tg64; divergencia KL medida con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens. No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H, NPU NPX6 (12 nucleos a 1066 MHz), una instancia, batch 1. xOS v4.32; el driver de la NPU debe cargarse.
- Memoria: los ejemplos usan `NPX_MEMORY_MB=18432`, es decir, 18 GB reservados para el backend NPU.
- Unidades de fichero: GGUF FP16 de Qwen3.5-2B mas `mmproj` F16 para vision (tamanos exactos no publicados).
- GPU consumer, A100, H100, RTX 4090: no aplica en este repositorio; las cifras publicadas son exclusivamente sobre NPU NPX6.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`), obtenido del portal seguro de Renesas con login myRenesas. Incluye `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-mtmd-cli` (vision) y `llama-bench`.
- Latencia y throughput publicados: ver la seccion de benchmarks (8,88 y 11,2 tok/s de decodificacion; 96,2 y 98,1 tok/s de prefill a 512 tokens).
- Requisito de licencia de toolchain: el SDK se distribuye tras registro autenticado en el portal myRenesas, no como descarga publica anonima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3.5-2B-GGUF (esta ficha) | 2B | 4096 en ejemplos | 8,88 tok/s dec FP16; 11,2 tok/s dec W8A8 en NPX6 | Apache 2.0 (modelo base) | Repo de referencia; SDK bajo registro |
| mradermacher/Qwen3.5-2B-GGUF | 2B | no disponible | no disponible (solo pesos) | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen3.5-2B | 2B | no disponible | no disponible | Apache 2.0 | Publico en Hugging Face |
| Otros modelos del dashboard Renesas | no disponible | no disponible | Consultables en AI Dashboard | no disponible | Publico |

No se dispone de cifras de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa cuantitativa debe hacerse consultando la Renesas AI Dashboard.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: las cifras dependen del FP16 GGUF del commit `064259e` de mradermacher/Qwen3.5-2B-GGUF; usar otra revision cambia los resultados.
- El SDK NPX_Toolkit es 1.0-rc5, una release candidate: se esperan cambios de API y comportamiento antes de la version estable.
- Requiere login myRenesas y aceptacion de terminos del portal seguro; no hay descarga anonima del toolchain.
- Todo el rendimiento publicado corresponde a una unica instancia NPX6 a 1066 MHz con batch 1: no hay datos de concurrencia, dynamic batching ni escalado multi-instancia.
- Con 2048 tokens en cache la decodificacion cae de 8,88 a 7,05 tok/s (FP16) y de 11,2 a 8,57 tok/s (W8A8): el contexto largo penaliza mas de un 20 %.
- W8A8 reduce la fidelidad numerica frente a FP16 (divergencia KL de 1,7e-05 a 0,0088; token top-1 de 99,7 % a 96,1 %): no es intercambiable sin evaluacion previa del dominio.
- El modelo base Qwen3.5-2B es de 2B parametros: caben esperar limitaciones de razonamiento de multiples pasos, riesgo de alucinacion y menor robustez multilingue que modelos mayores; no hay evaluaciones de calidad publicadas aqui.
- Sesgos del modelo base, idiomas exactamente soportados y contexto maximo real: no disponibles en la informacion suministrada.
- La licencia Apache 2.0 cubre el modelo base; no se detallan terminos sobre los binarios o el SDK distribuidores por Renesas, que deben revisarse en el portal.
- Los comandos de ejemplo requieren ejecucion como root y parametros especificos (`-fa on -nkvo --no-mmap -c 4096`); desviarse de esta configuracion puede invalidar los tiempos publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos FP16 GGUF (commit `064259e`): https://huggingface.co/mradermacher/Qwen3.5-2B-GGUF/blob/064259e76b8b1f0ab1b0f5d948f58cf911507933/Qwen3.5-2B.f16.gguf
- Codificador de vision mmproj F16 (commit `064259e`): https://huggingface.co/mradermacher/Qwen3.5-2B-GGUF/blob/064259e76b8b1f0ab1b0f5d948f58cf911507933/Qwen3.5-2B.mmproj-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit, requiere login): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
