# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC

## Resumen
MiMo-V2.6-Distill-Qwen-9B-QC es una compilación cuantizada para NPU de Qualcomm Hexagon del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo de 9B parametros orientado a tareas agenticas (codigo, automatizacion general, codigo visual y ciberseguridad) desarrollado por Xiaomi MiMo mediante ajuste supervisado (SFT) sobre Qwen3.5-9B con datos generados por MiMo. La publica Xylolabs como compilacion independiente para ejecucion en hardware movil con Hexagon HTP, usando ONNX Runtime QNN.

El modelo base emplea una arquitectura hibrida de 32 capas: 24 capas de Gated DeltaNet y 8 capas de GQA con RoPE parcial. Esta version QC empaqueta los pesos en binarios de contexto QNN con cuantizacion GPTQ W4A16 (y proteccion W8 por canal en proyecciones sensibles) mas una cabeza LM W8A16 en dos partes, totalizando 8 binarios con pesos compartidos AS=8/AS=1 y estado recurrente/KV en UINT16, con longitud de contexto de 1024 tokens.

Es relevante para desarrolladores que quieran ejecutar un modelo agentico de 9B en dispositivos con NPU Qualcomm (por ejemplo, QCS6490 DragonWing) sin depender de GPU. El autor advierte que esta compilacion responde con menos precision que el original: 86 de 96 preguntas correctas frente a 93 del modelo sin cuantizar, y anuncia una compilacion corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas (24 Gated DeltaNet + 8 Partial-RoPE GQA) |
| Parametros totales | 9B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len de los binarios QNN) |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles; cabeza LM W8A16; estado recurrente y KV en UINT16 |
| Idiomas soportados | Ingles, chino, coreano y multilingue (tags del repositorio) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); repositorio de 6,6 GB |

## Arquitectura y entrenamiento
El modelo base es una adaptacion por SFT de Qwen3.5-9B. La arquitectura es un decoder hibrido de 32 capas que combina 24 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 8 capas de GQA con RoPE parcial. El checkpoint SFT se entreno con una mezcla de datos de 77,4B tokens totales, de los cuales 27,2B son tokens con perdida: 23,2B de codigo (29,9 %), 11,0B de ciberseguridad (14,2 %), 22,0B de dominio general (28,5 %) y 21,2B de dominio visual (27,4 %).

La version QC de Xylolabs es una compilacion para Qualcomm Hexagon NPU: cuantiza el decoder con GPTQ W4A16 (con W8 por canal en proyecciones sensibles) y lo divide en 8 binarios de contexto con pesos compartidos (configuraciones AR=8 y AR=1) repartidos en 4 dominios de proteccion FastRPC. Incluye una cabeza LM W8A16 en dos partes. Segun el autor, se apoya en el framework tensix-bfp-gptq de Xylolabs. No se documenta el procedimiento de calibracion, el algorithm de GPTQ ni los datos usados para cuantizar.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento explicito (etiquetas think) mediante el parametro enable_thinking del chat template.
- Generacion y edicion de codigo, incluido el trabajo sobre repositorios (evaluado en SWE Verified y SWE Pro).
- Tareas agenticas de varios pasos: uso de herramientas, automatizacion general y operacion en terminal (Terminal Bench 2.1, Toolathlon-Verified, AutomationBench).
- Codigo visual (evaluado en MiMo Visual Coding) y tareas de ciberseguridad (MiMo Cyber).
- Capacidades multilingues limitadas a los idiomas declarados: ingles, chino, coreano y multilingue generico.
- En la compilacion QC, ejecucion en NPU Qualcomm mediante ONNX Runtime QNN, con prefill y decode medidos en el repositorio.

## Casos de uso
- Asistentes de codigo en dispositivo: el modelo puede resolver tareas de edicion sobre repositorios (61,1 en SWE Verified segun el informe tecnico del modelo base) y ejecutarse en un portatil o dispositivo con NPU Qualcomm, util para entornos sin GPU dedicada.
- Automatizacion de agentes en entornos de terminal: con soporte de tool calling y razonamiento multipaso, puede encadenar comandos y acciones en pipelines de automatizacion (37,1 en Terminal Bench 2.1 en el modelo base).
- Analisis de seguridad y triage defensivo: el SFT incluye 11,0B tokens de dominio ciber y evaluaciones en MiMo Cyber; util para clasificar alertas y generar informes en local con datos que no deben salir del dispositivo.
- Automatizacion de oficina y tareas administrativas: evaluado en OfficeQA y JobBench; puede extraer datos de documentos y responder consultas operativas en flujos de trabajo internos.
- Prototipado de agentes en hardware edge: con 6,6 GB de repo y 4,5 GB de binarios, permite validar agentes de 9B en placas QCS6490 DragonWing sin servidor externo, por ejemplo en robots o kioscos.
- Investigacion sobre cuantizacion y despliegue en NPU: el repositorio incluye script de ejecucion (run_qwen3_5_qcs6490.py), benchmarks y guia de Model Zoo, lo que sirve como referencia reproducible para compilar modelos hibridos DeltaNet/GQA en QNN.
- Generacion de codigo asistida en entornos sin conectividad: la ventana de 1024 tokens limita el contexto, pero es suficiente para autocompletado y tareas cortas en herramientas con NPU Qualcomm.

## Benchmarks y rendimiento
Resultados publicados en la model card para el modelo base (SFT) segun el informe tecnico de MiMo, comparados con Qwen3.5-9B:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---:|---:|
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

Los conjuntos marcados como mini son evaluaciones internas de Xiaomi. La model card advierte que la compilacion QC responde correctamente 86 de 96 preguntas de su test, frente a 93 del original.

Rendimiento medido de la compilacion QC en QCS6490 DragonWing (Hexagon HTP v68, modo burst, pp128 / tg32, ctx_len=1024, 4-PD con pesos compartidos AR=8/AR=1):

| Hardware | Precision | Binarios (shards+cabeza) | Prefill (pp128, AR=1) | Decode (tg32) | RSS / Temp |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + cabeza W8 | 4.543,3 MB | 2,67 tok/s | 2,31 tok/s | 574 MB / 52,0 °C |

## Requisitos de hardware
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (validado en QCS6490 DragonWing). No hay datos de ejecucion en GPU o CPU.
- Memoria: 4.543,3 MB de binarios de contexto (shards y cabeza) mas 574 MB de RSS medido durante la ejecucion. El repositorio completo ocupa 6,6 GB.
- El modelo base de 9B no cabe en una consumer GPU en precision completa; el modelo base podria ejecutarse cuantizado en GPU con llama.cpp/vLLM/SGLang, pero esta compilacion QNN no es compatible con esos motores.
- Opciones de despliegue: ONNX Runtime con el paquete onnxruntime-qnn, junto con numpy, tokenizers<1 y huggingface-hub. El comando de ejemplo es `python3 mimo-v2.6-distill-qwen-9b-qc/run_qwen3_5_qcs6490.py --model-dir mimo-v2.6-distill-qwen-9b-qc --bench`.
- Latencia y throughput medidos en QCS6490: 2,67 tok/s en prefill (pp128, AR=1) y 2,31 tok/s en decode (tg32), con 52,0 °C de temperatura. No hay datos de otros procesadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-QC (este) | 9B | 1024 tokens | MIT | Hugging Face, ONNX Runtime QNN | Cuantizado W4A16 para NPU Qualcomm; 86/96 en test propio |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | No disponible en la ficha | MIT | Hugging Face, SGLang con soporte Qwen3.5 | Version original SFT; 93/96 en test propio |
| Qwen/Qwen3.5-9B | 9B | No disponible en la ficha | No disponible en la ficha | Hugging Face | Modelo de partida del SFT; peor en AutomationBench (5,0 vs 30,3) |
| XiaomiMiMo/MiMo-V2.6-Pro-RL | No disponible | No disponible | No disponible | Hugging Face | Referenciado en la cita del informe tecnico; no se detallan specs |

## Limitaciones y advertencias
- La compilacion QC es menos precisa que el modelo original: 86 de 96 frente a 93 en el test del autor. El propio autor indica que publicara una version corregida.
- Ventana de contexto muy reducida en esta compilacion: 1024 tokens, lo que limita conversaciones largas, repositorios grandes y agentes con historial extenso.
- El modelo base es un checkpoint SFT pensado como punto de partida para investigacion en RL agentico; no se documenta RLHF/DPO adicional y puede presentar comportamientos propios de un modelo SFT sin postentrenamiento de alineamiento.
- Riesgo de alucinacion y de errores en tool calling no cuantificado en la ficha; las evaluaciones son de dominio acotado.
- Idiomas declarados: ingles, chino y coreano; no se garantiza calidad en castellano.
- Licencia MIT heredada del modelo base; se recomienda revisar LICENSE, NOTICE y las restricciones de uso del modelo original antes de produccion.
- La compilacion solo funciona en NPU Qualcomm con ONNX Runtime QNN; no es portable a otros motores sin recompilacion.
- Proyecto comunitario independiente de Xylolabs, sin afiliacion con Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad validada ni soporte de terceros.

## Enlaces
- Repositorio QC: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revision del modelo base citada: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/tree/4ebd5043501b
- Modelo de partida: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mimo-v2-6-distill-qwen-9b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del framework de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia del informe tecnico: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
