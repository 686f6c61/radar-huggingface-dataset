# Renesas/Granite-3.3-8B-Instruct-GGUF

## Resumen

Este repositorio de Renesas no contiene pesos propios: es una ficha de despliegue y medicion de ibm-granite/granite-3.3-8b-instruct sobre la NPU NPX6 del SoC Renesas R-Car X5H, usando NPX_Toolkit, un SDK basado en llama.cpp con backend de NPU (llama-cli, llama-server con API compatible con OpenAI, llama-bench, llama-perplexity). El modelo es un transformer denso de 8.000 millones de parametros de IBM, publicado en formato GGUF y destinado a generacion de texto e instrucciones.

La relevancia de esta entrada es de caracter practico: documenta rendimiento medido en hardware embebido (una instancia NPX6 de 12 nucleos a 1066 MHz, batch 1) en FP16 y en W8A8 con cuantizacion Q8_0 de escala por fila, con comprobaciones de integridad por SHA-256 y comandos reproducibles. Sirve como referencia para quien quiera ejecutar un modelo de 8B en un SoC automotriz o embebido sin GPU dedicada.

El contexto de ejecucion documentado es de 4096 tokens (`-c 4096`), con atencion flash activada y 18432 MB de memoria reservada para la NPU. La licencia efectiva es la del modelo base, Apache 2.0. No se documentan idiomas soportados en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 3.3 8B Instruct); ejecucion via llama.cpp con backend NPU NPX6 |
| Parametros totales | 8B (segun el nombre y el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion medida (`-c 4096`); contexto maximo del modelo base no disponible en esta ficha |
| Tipos de cuantizacion | FP16 (GGUF f16) y W8A8 con Q8_0 de escala por fila (`--q8-0-row-scale`, con `ffn_down` en f16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (no se alojan pesos en este repositorio; se enlaza el FP16 GGUF de ibm-granite en el commit evaluado) |

## Arquitectura y entrenamiento

No hay informacion de entrenamiento en esta ficha: Renesas no entrena el modelo, solo documenta su ejecucion sobre NPU. El modelo base es un transformer denso de 8B de IBM con ajuste por instrucciones; los detalles de dataset, numero de tokens, composicion y tecnicas de alineamiento (RLHF/DPO) corresponden a la model card de ibm-granite/granite-3.3-8b-instruct y no se recogen aqui.

La innovacion tecnica documentada es del lado de la inferencia: NPX_Toolkit 1.0-rc5 aporta un backend de NPU para llama.cpp sobre la NPX6 del R-Car X5H (12 nucleos, 1066 MHz). Se evaluan dos rutas: FP16 directo y W8A8, donde la activacion se cuantiza a 8 bits y los pesos usan Q8_0 con escala por fila, dejando `ffn_down` en f16. El fichero W8A8 se construye localmente con `llama-quantize` a partir del FP16 y se verifica por SHA-256 (`ce058c2b842f0c20a739970a80b5f6e2d4f50f7d67e4f6217cdf536ddae47a2c`), frente al SHA-256 del FP16 evaluado (`de786b20fbab19ed5a5cc6ce902550b4548ded5c07be3e991815cdd6caf18c40`, commit `e40e9dd`).

## Capacidades

- Generacion de texto e instrucciones en el modelo base Granite 3.3 8B Instruct.
- Ejecucion en NPU NPX6 del R-Car X5H con llama-cli y llama-server (API compatible con OpenAI).
- Medida de rendimiento con llama-bench (prefill pp512 y decode tg64) y de fidelidad con llama-perplexity (`--kl-divergence` frente a CPU en F32).
- Modo cuantizado W8A8 con verificacion de integridad por SHA-256.
- Atencion flash habilitada en la configuracion medida (`-fa on`) y contexto de 4096 tokens.
- Tool calling, agentes, vision, audio y modo thinking: no documentados en esta ficha (dependen del modelo base, no verificados aqui).

## Casos de uso

- Asistente de voz o texto en cabina para automocion: el modelo corre en la NPX6 del R-Car X5H con 3,01 a 3,93 tok/s en decodificacion con 2048 tokens en cache, suficiente para respuestas cortas generadas localmente sin depender de la nube.
- Procesamiento de instrucciones en el vehiculo con API compatible con OpenAI: llama-server permite sustituir un endpoint remoto por uno local en la propia placa, manteniendo el contrato HTTP del cliente.
- Clasificacion y resumen de documentos cortos en el borde: el prefill de 208 a 238 tok/s con prompt de 512 tokens permite procesar entradas moderadas con latencia de decenas de milisegundos por prompt.
- Evaluacion de modelos en hardware objetivo antes de produccion: los comandos de llama-bench incluidos reproducen pp512, tg64 y el escenario con 2048 tokens de cache, util para decidir entre FP16 y W8A8.
- Integracion en pipelines de desarrollo con verificacion de artefactos: los SHA-256 publicados del GGUF FP16, del GGUF W8A8 generado y del SDK permiten auditar que la build desplegada coincide con la medida.
- Prototipado de funciones de IA generativa en sistemas embebidos con restriccion de memoria: la configuracion documentada reserva 18432 MB para la NPU y trabaja con 4 hilos (`-t 4`), util como linea base de consumo y latencia.

## Benchmarks y rendimiento

Rendimiento medido por Renesas en una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 3,92 | 208 | 0,00013 | 99,9% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,67 | 238 | 0,01 | 96,3% |

Con 2048 tokens ya en cache:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 3,01 | 159 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 3,93 | 177 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas de fidelidad son las de divergencia KL y coincidencia de token top-1 frente a CPU en F32 (6 x 256 tokens).

## Requisitos de hardware

- Hardware objetivo: Renesas R-Car X5H con una instancia NPU NPX6 (12 nucleos, 1066 MHz); SDK probado con xOS v4.32.
- Memoria: la configuracion documentada usa `NPX_MEMORY_MB=18432` (18 GB reservados para la NPU) con `-c 4096`, `-fa on`, `-t 4` y `--no-mmap` en FP16.
- GPU consumer: no aplica; no se documenta ejecucion en GPU en esta ficha.
- Despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`), obtenido del portal seguro de Renesas con login myRenesas; incluye llama-cli, llama-server, llama-bench, llama-quantize y llama-perplexity.
- Latencia y throughput: 3,92 tok/s (FP16) y 5,67 tok/s (W8A8) en decode con batch 1 y prompt de 512 tokens; 208 y 238 tok/s de prefill respectivamente; con 2048 tokens en cache baja a 3,01 y 3,93 tok/s de decode.
- Requisito previo: el driver de la NPU debe estar cargado; `./start-llama-cli.sh --list-devices` debe listar NPX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-3.3-8B-Instruct en NPX6 (esta ficha) | 8B denso | 4096 en la configuracion medida | 3,92 tok/s decode FP16; 5,67 tok/s W8A8; KL 0,00013 / 0,01 | Apache 2.0 | Pesos GGUF en ibm-granite; SDK bajo portal seguro de Renesas |
| ibm-granite/granite-3.3-8b-instruct | 8B denso | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Publico en Hugging Face |
| Otros modelos de 8B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de 8B no puede completarse con los datos disponibles; el propio autor remite al Renesas AI Dashboard para comparar con otros modelos.

## Limitaciones y advertencias

- Este repositorio no aloja pesos: hay que descargar el FP16 GGUF desde ibm-granite en el commit `e40e9dd` y verificar el SHA-256; el W8A8 debe generarse localmente.
- El SDK no es publico: requiere cuenta myRenesas y acceso al portal seguro Gen5 R-Car X5x SW AI; la version documentada es una release candidate (1.0-rc5).
- El rendimiento documentado es de batch 1: no hay datos de concurrencia, batching ni throughput agregado.
- La cuantizacion W8A8 introduce degradacion medible: KL 0,01 frente a 0,00013 en FP16 y 96,3% de coincidencia en token top-1 frente a 99,9%, por lo que conviene validar la calidad en la tarea concreta.
- El throughput de decodificacion (3-6 tok/s) limita la generacion larga en tiempo real; el caso de uso realista es respuestas cortas o procesamiento por lotes.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica en esta ficha; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el uso del SDK de Renesas se rige por los terminos del portal seguro, no verificados aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Granite-3.3-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- GGUF FP16 evaluado (commit e40e9dd): https://huggingface.co/ibm-granite/granite-3.3-8b-instruct-GGUF/blob/e40e9dd739c7be00fa965c16ce167088190ce114/granite-3.3-8b-instruct-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
