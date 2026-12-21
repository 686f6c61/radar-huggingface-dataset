# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC

## Resumen

MiMo-V2.6-Distill-Qwen-9B-QC es una version cuantizada para aceleradores Qualcomm Hexagon NPU del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo agentico de 9.000 millones de parametros desarrollado por Xiaomi MiMo mediante ajuste supervisado (SFT) sobre Qwen3.5-9B con datos generados por MiMo. Cubre generacion de codigo, tareas agenticas generales, codigo visual y ciberseguridad, y se publica como punto de partida para investigacion abierta en aprendizaje por refuerzo agentico.

La version QC, mantenida por Xylolabs, no es un modelo nuevo sino un empaquetado de binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse en la NPU Hexagon de la plataforma QCS6490 DragonWing. El decoder de 32 capas, hibrido entre Gated DeltaNet (24 capas) y GQA con RoPE parcial (8 capas), se cuantiza con GPTQ W4A16 con proteccion W8 por canal en las proyecciones sensibles, y se reparte en 8 binarios de contexto con pesos compartidos (AR=8/AR=1, estado recurrente y cache KV en UINT16), mas una cabeza LM W8A16 en dos partes.

Su relevancia ahora es que permite ejecutar un modelo agentico de 9B en hardware de borde con NPU Qualcomm y un consumo de memoria de unos 574 MB de RSS, algo poco comun en el ecosistema onnxruntime-qnn. El contexto de ejecucion esta limitado a 1024 tokens en esta configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 32 capas: 24 capas Gated DeltaNet + 8 capas GQA con RoPE parcial (base Qwen3.5) |
| Parametros totales | 9B (heredados del modelo base; no se detalla desglose en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en la configuracion QNN publicada (ctx_len=1024) |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles; cabeza LM W8A16; estado recurrente y KV en UINT16 |
| Idiomas soportados | en, zh, ko, multilingue |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B parte de Qwen3.5-9B y aplica SFT sobre datos generados por MiMo. La mezcla de datos de SFT contiene 77,4B tokens totales, de los cuales 27,2B son tokens con perdida (loss-bearing). Por dominio: codigo 23,2B (29,9 %), ciberseguridad 11,0B (14,2 %), general 22,0B (28,5 %) y visual 21,2B (27,4 %). No se mencionan detalles de RLHF o DPO en la informacion disponible; el checkpoint publicado es el de SFT.

La arquitectura es un decoder transformer hibrido de 32 capas: 24 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 8 capas de Grouped Query Attention con RoPE parcial. La version QC mantiene esta topologia pero la cuantiza con GPTQ W4A16 (con proteccion W8 por canal en proyecciones sensibles) y la compila a binarios QNN con pesos compartidos AR=8/AR=1 para 4 dominios de proteccion FastRPC. El estado recurrente y la cache KV se almacenan en UINT16. No se detallan innovaciones adicionales como decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito (etiquetas think), activable mediante `enable_thinking` en el chat template.
- Generacion y edicion de codigo, con evaluacion en SWE Verified, SWE Pro y un benchmark interno de codigo.
- Tareas agenticas generales: automatizacion, uso de terminal, orquestacion de herramientas y tareas de oficina.
- Ciberseguridad: evaluacion en un benchmark interno de ciberseguridad.
- Codigo visual: evaluacion en un benchmark interno de codigo visual.
- Soporte multilingue: ingles, chino, coreano y multilingue.
- Compatibilidad con el parser de razonamiento `mimo` en SGLang y con la API compatible con OpenAI.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible, aunque los benchmarks agenticos (Toolathlon-Verified, Terminal Bench) sugieren uso de herramientas.

## Casos de uso

- Ejecucion en dispositivos de borde con NPU Qualcomm: el modelo se despliega en plataformas como QCS6490 DragonWing usando onnxruntime-qnn, con un consumo de 574 MB de RSS y 52,0 °C, adecuado para dispositivos con restricciones termicas y de memoria.
- Asistente de codigo en local para entornos sin conectividad: el modelo puede generar y revisar codigo en ingles y chino, con un contexto de 1024 tokens que limita el tamano de los archivos procesados por peticion.
- Automatizacion de tareas agenticas en terminal: los resultados en Terminal Bench 2.1 (37,1) y AutomationBench (30,3) indican capacidad para ejecutar flujos multi-paso con herramientas en entornos controlados.
- Analisis de seguridad y ciberseguridad asistida: el modelo obtiene 31,3 en el benchmark interno de ciberseguridad, util para triaje de alertas o generacion de informes en un dispositivo local.
- Procesamiento de documentacion de oficina: OfficeQA (19,5) y JobBench (18,3) reflejan capacidad para tareas de extraccion y respuesta sobre documentos, aunque con margen de mejora.
- Prototipado de investigacion en RL agentico: el checkpoint SFT se publica como punto de partida para investigacion abierta, y la version QC permite ejecutar experimentos de inferencia en hardware de bajo consumo.
- Evaluacion de cuantizacion en NPU: util para comparar el impacto de GPTQ W4A16 frente al modelo base en tareas de codigo y agenticas.

## Benchmarks y rendimiento

Resultados del modelo base SFT reportados en el informe tecnico de MiMo-V2.6 (comparados con Qwen3.5-9B):

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Rendimiento de la version QC en QCS6490 DragonWing (Hexagon HTP v68, modo burst, pp128 / tg32, ctx_len=1024, 4-PD weight-shared AR=8/AR=1):

| Hardware | Precision | Binarios (shards+cabeza) | Prefill (pp128, AR=1) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 4.543,3 MB | 2,67 tok/s | 2,31 tok/s | 574 MB / 52,0 °C |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 574 MB de RSS en QCS6490 con la configuracion W4A16 + W8 head; los binarios ocupan 4.543,3 MB en disco.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU consumer: no disponible; el empaquetado esta orientado exclusivamente a NPU Qualcomm con onnxruntime-qnn.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers + huggingface-hub; script `run_qwen3_5_qcs6490.py` incluido en el repo. Para el modelo base sin cuantizar, SGLang con soporte Qwen3.5 y parser de razonamiento `mimo`.
- Latencia y throughput: prefill 2,67 tok/s (pp128, AR=1) y decode 2,31 tok/s (tg32) en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-QC | 9B | 1024 tokens (config. QNN) | SWE Verified 61,1; Terminal Bench 37,1 | MIT | Hugging Face (Xylolabs) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | No disponible en la informacion | Mismos resultados SFT | MIT | Hugging Face (XiaomiMiMo) |
| Qwen3.5-9B | 9B | No disponible en la informacion | SWE Verified 60,0; Terminal Bench 27,0 | No disponible en la informacion | Hugging Face (Qwen) |

La version QC es funcionalmente equivalente al modelo base en precision, pero con cuantizacion W4A16 y contexto reducido a 1024 tokens para caber en NPU Hexagon. No se dispone de datos de otros modelos cuantizados para NPU Qualcomm en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en la configuracion QNN publicada, lo que restringe tareas que requieran ventanas largas.
- La cuantizacion GPTQ W4A16 puede degradar la precision respecto al modelo base; no se publican comparativas de calidad de la version cuantizada frente al original.
- El modelo base es un checkpoint SFT, no un modelo final con RL; los autores lo describen como punto de partida para investigacion, no como modelo listo para produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- Restricciones de uso: la model card del modelo base incluye una seccion de restricciones que prohibe usos ilegales, fraudulentos o maliciosos y la infraccion de derechos de propiedad intelectual; la licencia declarada es MIT.
- El empaquetado QC es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm.
- El rendimiento en QCS6490 es bajo (2,31 tok/s en decode), adecuado para inferencia interactiva limitada pero no para cargas de alto throughput.
- No se documenta soporte de tool calling nativo ni de vision en la version QC, aunque el modelo base evalua tareas de codigo visual.

## Enlaces

- Hugging Face (version QC): https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/mimo-v2-6-distill-qwen-9b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- Informe tecnico MiMo-V2.6 (referencia): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
