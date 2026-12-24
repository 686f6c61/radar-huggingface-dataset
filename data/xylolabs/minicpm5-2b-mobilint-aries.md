# Xylolabs/MiniCPM5-2B-Mobilint-ARIES

## Resumen

MiniCPM5-2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo denso openbmb/MiniCPM5-2B, empaquetado por Xylolabs Inc. (Jiyong Youn) para ejecutarse en las NPU Mobilint ARIES (MLA100). No es un modelo nuevo: mantiene los pesos y la arquitectura del MiniCPM5-2B original (un Transformer denso de 2.000 millones de parametros, segundo miembro de la serie MiniCPM5 tras MiniCPM5-1B), pero redistribuido en un bundle de 2,83 GB con cuantizacion W8A16 y kernels compilados para el runtime `aries-rt`.

Su relevancia reside en que desplaza la inferencia a hardware especializado de bajo consumo: en una MLA100 (PCIe 4.0 x8) mide 22,47 tok/s con `tg128`, un TTFT de 101,3 ms y 23,98 W de potencia, lo que da 1,067 J/token. Frente a la version FP32 de referencia en Hugging Face, la divergencia es muy baja (KL de 0,0043 en WikiText-2 con 95,31 % de top-1 y KL de 0,0073 en chat EN+KO con 95,70 % de top-1).

El publicador lo clasifica como proyecto comunitario independiente, sin afiliacion ni respaldo de Mobilint, Inc. La licencia derivada es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `llama`), derivado de openbmb/MiniCPM5-2B |
| Parametros totales | 2B (2.000 millones, segun nomenclatura del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 (esquema Global8); bundle unico `minicpm5_2b_w8a16o16_global8.mxqpack` |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES / MLA100); no se distribuyen safetensors ni GGUF en este repo |

Datos adicionales del bundle: commit del modelo base `d51d4c66ed`; tamano del archivo 2,83 GB; DRAM de NPU requerida 2,12 GiB; tamano total del repo 2,8 GB.

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de cuantizacion, no a un entrenamiento nuevo. El modelo subyacente, openbmb/MiniCPM5-2B, es un Transformer denso de 2B parametros desarrollado por OpenBMB que escala la misma receta de entrenamiento de MiniCPM5-1B y esta orientado a despliegue local y en dispositivo. El publicador etiqueta la arquitectura como `llama` y no documenta en esta model card detalles sobre numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO.

La innovacion tecnica del paquete es el pipeline de compilacion y empaquetado: los pesos se cuantizan a W8A16 con el esquema Global8 y se compilan con `aries-open-compiler` (commit `ce5b43b`) para ejecutarse en `aries-open-runtime` (>= commit `2933c50`) sobre `aries-open-driver` (commit `13c3856`). El benchmark emplea prefill por lotes en 8 nucleos con `M=64` (Global8), decodificacion greedy y firmware `1.2.8`. La evaluacion de calidad se hace frente a la implementacion FP32 de Hugging Face con 256 tokens de WikiText-2.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas, con interfaz de chat (`--chat` en `aries-rt`).
- Razonamiento, generacion de codigo, matematicas, comprension de contexto largo, uso de herramientas y tareas agenticas: son las areas que el modelo base declara como ventajas frente a modelos del mismo tamano segun el autor de MiniCPM5-2B.
- Ejecucion en NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt` v0.1.5 o superior.
- Flujo de prompt de chat con limite de tokens configurable (`--max-tokens`, por ejemplo 128).
- Correccion de tokenizacion: las versiones de `aries-rt` anteriores a v0.1.5 tokenizan incorrectamente tailandes, hindi y alfabetos similares.
- Capacidades multimodales, audio o vision: no indicadas en la informacion disponible.

## Casos de uso

- Inferencia local en dispositivo con bajo consumo: el bundle consume 23,98 W y 1,067 J/token en MLA100, por lo que es adecuado para equipos con presupuesto termico y energetico limitado donde no se quiere depender de una GPU.
- Chat en ingles y chino en entornos sin GPU: la API `aries-rt pack-llm --chat` permite servir un asistente conversacional sobre `/dev/aries0` con un unico comando.
- Despliegue en servidores compactos con acelerador NPU: un host con Ryzen 5 9600X y 64 GB DDR5 mas una MLA100 en PCIe 4.0 x8 constituye la configuracion de referencia medida, replicable en mini-PC o edge servers.
- Procesamiento por lotes de texto corto y medio: el prefill por lotes en 8 nucleos con `M=64` y un TTFT de 101,3 ms hace viable atender peticiones concurrentes de hasta 256 tokens de contexto de entrada en tareas de clasificacion, resumen o reescritura.
- Prototipado de agentes y tool calling en local: el modelo base destaca en uso de herramientas y tareas agenticas; conviene validar el soporte real de function calling en el runtime antes de produccion, ya que la model card del bundle no lo documenta explicitamente.
- Evaluacion comparativa de cuantizacion: con KL de 0,0043 (Wiki) y 0,0073 (chat) frente a FP32, sirve como caso de estudio para medir el impacto de W8A16 en modelos de 2B.
- Generacion de codigo asistida en entornos aislados: el modelo base compite con modelos de 4B en programacion; en despliegues sin conexion a internet y con NPU dedicada puede usarse como autocompletado o ayuda de programacion.

## Benchmarks y rendimiento

Los unicos datos publicados son los del bundle cuantizado frente a la referencia FP32, medidos en MLA100 con decodificacion greedy. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Prefill | Global8, 8 nucleos, `M=64` |
| Perdida de calidad en WikiText-2 (256 tokens) | KL 0,0043; 95,31 % top-1 |
| Perdida de calidad en chat EN+KO | KL 0,0073; 95,70 % top-1 |
| Velocidad de generacion (`tg128`) | 22,47 tok/s |
| TTFT @13 | 101,3 ms |
| Potencia | 23,98 W |
| Energia por token | 1,067 J/tok |
| Tamano del bundle | 2,83 GB (DRAM de NPU: 2,12 GiB) |

Entorno de medida: Mobilint MLA100, PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES (MLA100) expuesta en `/dev/aries0`. El formato `.mxqpack` no se puede cargar en GPU ni en CPU con los runtimes habituales.
- DRAM de NPU: 2,12 GiB para el bundle W8A16 Global8.
- Espacio en disco: 2,8 GB para el repositorio; 2,83 GB para el archivo `.mxqpack`.
- Interfaz: PCIe 4.0 x8 segun la configuracion de referencia.
- Host de referencia: CPU Ryzen 5 9600X, 64 GB de DDR5, Ubuntu 26.04.1 LTS.
- Software: `aries-open-driver` (commit `13c3856`), `aries-open-runtime` v0.1.5 o posterior (`>= 2933c50`) y `aries-rt` v0.1.5 o superior; la libreria de Hugging Face declarada es `mobilint`.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato. El unico flujo soportado documentado es `hf download` seguido de `aries-rt pack-llm`.
- Consumo energetico y rendimiento: 23,98 W y 22,47 tok/s (`tg128`), con 1,067 J/token.
- GPU consumer: no aplica; el bundle no es compatible con GPU NVIDIA o AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware | Consumo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-2B-Mobilint-ARIES | 2B denso | `.mxqpack` (W8A16) | NPU Mobilint MLA100 | 23,98 W, 22,47 tok/s | Apache-2.0 | Repo comunitario de Xylolabs, 0 descargas |
| openbmb/MiniCPM5-2B | 2B denso | Pesos del modelo base (FP32 como referencia en la medicion) | GPU o CPU genericas | No disponible | Apache-2.0 | Modelo oficial de OpenBMB, con demo en HF Spaces |
| openbmb/MiniCPM5-1B | 1B (no confirmado en detalle) | Pesos del modelo base | GPU o CPU genericas | No disponible | Segun el modelo base (no disponible) | Disponible en Hugging Face |

La comparativa se limita a modelos de la misma familia porque la model card no incluye referencias a modelos de terceros. Frente a MiniCPM5-2B, el bundle de Xylolabs anade la ejecucion en NPU a cambio de atarse al compilador, runtime y driver de Mobilint.

## Limitaciones y advertencias

- Dependencia total del ecosistema Mobilint: sin una MLA100 y los commits exactos de driver y runtime, el bundle no es utilizable. No hay fallback en CPU ni en GPU.
- Version de runtime minima obligatoria: `aries-rt` v0.1.5 o posterior. Versiones anteriores tokenizan incorrectamente tailandes, hindi y alfabetos similares.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de contexto maximo en esta ficha; la calidad medida se limita a KL y top-1 frente a FP32 sobre 256 tokens de WikiText-2 y prompts de chat EN+KO.
- La evaluacion de chat se hizo en ingles y coreano; no se publican metricas propias en espanol u otros idiomas aunque el modelo declare soporte multilingue.
- Riesgo de alucinacion y sesgos: inherentes al modelo base de 2B parametros; la model card no documenta mitigaciones especificas ni analisis de sesgos.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc. Los nombres Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse el archivo NOTICE y la atribucion a OpenBMB y a Xylolabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria de su funcionamiento en produccion.
- No se documenta soporte de tool calling, agentes o modo thinking especifico en el bundle, aunque el modelo base lo declara en terminos generales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B (revision `d51d4c66ed6602a87bb6db31e61f0517e04cac22`)
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Documentacion MiniCPM: https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- README en chino del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/blob/main/README-cn.md
- Otros archivos citados en el repo: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `NOTICE`
