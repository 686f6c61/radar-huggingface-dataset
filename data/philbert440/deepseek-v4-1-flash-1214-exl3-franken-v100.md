# philbert440/DeepSeek-V4.1-Flash-1214-EXL3-franken-v100

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-franken-v100 es una cuantizacion EXL3 de precisión mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario philbert440. No es un modelo entrenado desde cero: es un ensamblaje ("franken") de tres packs EXL3 ya calibrados del modelo base, combinados byte a byte para que el modelo completo quepa en un nodo de 8 GPU Tesla V100-32GB (256 GiB de HBM2 Volta, repartidas en PP2 x TP4). El resultado mantiene el contexto nativo de 1.048.576 tokens del modelo original y anade decodificacion especulativa DSpark (k=5) y soporte de vision.

La relevancia practica de esta ficha es que demuestra una via para servir un modelo MoE de gran tamano en hardware Volta (SM70), sin FP8 nativo y sin GPUs de ultima generacion. Lo consigue con un bitrate medio de 3,125 bpw en los expertos enrutados (5 capas a 4,0 bpw y 35 capas a 3,0 bpw, todas calibradas en codebook `mul1`, cero capas a 2 bits y cero capas sin calibrar), pesos densos en FP8 oficial y un motor vLLM derivado (1Cat-vLLM, rama `ds41-1214-opt`).

El repositorio ocupa 231,8 GB (215,9 GiB) y requiere ademas dos shards Engram FP8 sin cuantizar de 203,1 GB (189,1 GiB) descargados del modelo base, lo que eleva el almacenamiento total a unos 435 GB en NVMe. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con pesos densos FP8/BF16/MXFP4 y expertos enrutados en EXL3; incluye torre de vision y MTP/DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | EXL3 `mul1` para expertos enrutados: K=4 (4,0 bpw) en L00-L04 y K=3 (3,0 bpw) en L05-L39; media 3,125 bpw. Denso, atencion, normas, HC, vision y MTP/DSpark en FP8/BF16/MXFP4 oficiales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (40 shards de expertos por capa + 5 shards densos oficiales), mas `exl3_moe_plan.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos (MoE) que incorpora tablas Engram de embeddings de n-gramas en FP8 sin cuantizar (dos shards de 189,1 GiB en total) y un modulo MTP/DSpark para decodificacion especulativa. Esta publicacion no reentrena ni recalibra nada: ensambla capas de tres packs EXL3 calibrados (Tech2wild a 4,0 bpw, nixlab a 2,9 bpw y diffbot a 3,0 bpw) con el codebook `mul1`, de modo que las 40 capas de expertos enrutados quedan al 100% calibradas y sin derrame de expertos a CPU.

La innovacion tecnica esta en el reparto por etapas de pipeline: las capas L00-L19 van en la etapa 0 (GPUs 0-3) y L20-L39 en la etapa 1 (GPUs 4-7), con bitrates ajustados capa a capa para encajar en 32 GB por GPU. El motor `ds41-1214-opt` sobre 1Cat-vLLM implementa lineales densos FP8 nativos en SM70 con salidas FP32 exactas, decodificacion EXL3 `group_v2`, prefill `layout=6/7` con X compartida, DSpark adaptativo con `p_min=0.5`, grafos de atencion externos en linea y offloading de KV a RAM de host (96 GiB). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre su composicion de dataset o si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214.
- Capacidad de vision: la torre de vision se sirve en streaming desde host (926 MiB) en la rama `ds41-1214-opt`, y en VRAM (~0,91 GiB) en la rama `main` cuando `VLLM_V41_VISION=1`.
- Decodificacion especulativa DSpark con k=5, que reduce la latencia de generacion en el motor verificado.
- Contexto largo de 1.048.576 tokens, gestionado con KV cache en GPU y offloading a host.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente en la informacion proporcionada.
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados en la model card).
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo sin trocear, manteniendo coherencia global en tareas de resumen y preguntas y respuestas sobre el corpus.
- Generacion de codigo en pipelines internos: el modelo base de la familia DeepSeek orientada a codigo puede integrarse en revisiones automatizadas y generacion de tests, siempre que el entorno disponga del hardware V100 descrito.
- Procesamiento de imagenes y documentos escaneados: la torre de vision permite extraccion de informacion de capturas, diagramas y PDF renderizados, combinada con el contexto largo para procesar lotes de paginas.
- Aprovechamiento de infraestructura Volta existente: organizaciones con nodos de 8x V100-32GB pueden servir un MoE de ultima generacion sin migrar a H100 ni A100, amortizando hardware ya instalado.
- Investigacion sobre cuantizacion extrema: el ensamblaje de packs EXL3 calibrados a 3,125 bpw sirve como referencia reproducible para estudiar el impacto de bitrates mixtos en calidad de expertos enrutados.
- Servicio de chat interactivo con baja concurrencia: con `--max-num-seqs 4` y decodificacion especulativa k=5, es adecuado para asistentes internos con pocas sesiones simultaneas y respuestas largas.
- Evaluacion de decodificacion especulativa en SM70: DSpark con `p_min=0.5` permite medir ganancias de throughput en hardware sin tensor cores modernos como banco de pruebas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye datos de despliegue y consumo: 3,125 bpw medios en expertos, 231,8 GB de repositorio, 203,1 GB adicionales de Engram, 96 GiB de offloading de KV a RAM de host, y la configuracion de servido (`--max-num-seqs 4`, `--max-num-batched-tokens 1024`, `--gpu-memory-utilization 0.958`). No se proporcionan cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM: 8x Tesla V100-32GB (256 GiB HBM2 en total), repartidas en PP2 x TP4. El pack esta dimensionado exactamente para ese nodo; el modelo base completo no cabe en menos.
- GPU recomendadas: Tesla V100-SXM2-32GB es el objetivo verificado. No hay datos de funcionamiento en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe. El repositorio solo ocupa 231,8 GB y requiere ademas 203,1 GB de Engram, muy por encima de cualquier GPU de consumo.
- Almacenamiento: unos 435 GB (~405 GiB) en NVMe para el pack mas los dos shards Engram.
- RAM de host: se usan 96 GiB para offloading de KV cache, mas los 926 MiB de la torre de vision en streaming en la rama `ds41-1214-opt`.
- Opciones de despliegue: vLLM mediante el fork 1Cat-vLLM, rama `ds41-1214-opt` del repositorio philbert440/deepseek-v4.1-v100 (commit 62af69d424 verificado). La rama `main` (`v100/serve_ds41.sh`, `VLLM_V41_NATIVE=1`) no ha sido verificada de extremo a extremo con este pack 1214.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-franken-v100 (este) | no disponible (MoE) | 1.048.576 | EXL3 3,125 bpw + FP8 denso | MIT | 8x V100-32GB |
| Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw | no disponible | no disponible | EXL3 K=4 (4,0 bpw) | no disponible | no disponible |
| nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw | no disponible | no disponible | EXL3 K=3 (~2,9 bpw) | no disponible | no disponible |
| diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | EXL3 K=3 (3,0 bpw) | no disponible | 2x RTX PRO 6000 |

Los tres packs donantes son cuantizaciones uniformes del mismo modelo base; este pack los combina por capas para reducir el bitrate medio a 3,125 bpw y encajar en V100. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No verificado en la rama `main`: el pack 1214 anade +1,34 GiB/GPU en la etapa 0 y +1,73 GiB/GPU en la etapa 1 respecto al pack 1017 verificado, por lo que puede requerir `VLLM_V41_VISION=0` o subir `--gpu-memory-utilization`.
- Dependencia estricta de los shards Engram 1214: reutilizar los shards 1017 produce un modelo incorrecto. Los SHA-256 de los shards 1214 correctos estan fijados en la model card.
- Requiere un fork especifico del motor (1Cat-vLLM, rama `ds41-1214-opt`) y no funciona con vLLM upstream sin esos parches SM70.
- Cuantizacion agresiva: 3,125 bpw en expertos enrutados implica perdida de calidad frente a FP8/BF16 original, aunque todas las capas estan calibradas con `mul1`.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos de este, que no se detallan.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Licencia MIT declarada en el repositorio, pero los packs donantes y el modelo base tienen sus propias condiciones que deben revisarse antes de uso comercial.
- Concurrencia limitada: la configuracion medida usa `--max-num-seqs 4`, adecuada para cargas bajas pero no para servicio masivo.
- Hardware obsoleto: V100 no tiene FP8 nativo ni tensor cores modernos, lo que limita el throughput frente a A100/H100 aunque el modelo quepa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/philbert440/DeepSeek-V4.1-Flash-1214-EXL3-franken-v100
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor vLLM para V100 (rama `ds41-1214-opt`): https://github.com/philbert440/deepseek-v4.1-v100/tree/ds41-1214-opt
- Repositorio del motor: https://github.com/philbert440/deepseek-v4.1-v100
- 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
- Pack donante Tech2wild 4,0 bpw: https://huggingface.co/Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw
- Pack donante nixlab 2,9 bpw: https://huggingface.co/nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Pack donante diffbot 3 bpw: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
