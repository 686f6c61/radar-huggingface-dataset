# revy1/CodeV-T1-8B-SFT

## Resumen

CodeV-T1-8B-SFT es un checkpoint de ajuste fino supervisado (SFT) de la segunda etapa del proyecto QiMeng-CodeV-T1, presentado en el articulo "QiMeng-CodeV-T1: Training EDA-Interactive Models for Multi-Task RTL Design" (ICLR 2027). Parte del modelo base Qwen/Qwen3-8B y esta especializado en diseno RTL: generacion de codigo Verilog, completado de codigo, optimizacion (lint y PPA) e invocacion autonoma de herramientas EDA con revision guiada por retroalimentacion.

El modelo se entrena en una etapa de SFT multitarea con razonamiento intercalado con herramientas (TIR, tool-interleaved reasoning), partiendo de un conjunto CoT de 87.000 ejemplos y refinando con 13.500 ejemplos multitarea TIR. Su relevancia radica en que aborda un nicho poco cubierto por los modelos generalistas: flujos de trabajo de automatizacion de diseno electronico (EDA) donde el modelo no solo escribe Verilog, sino que interpreta la salida de simuladores y herramientas de sintesis para iterar sobre el codigo.

El checkpoint se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial y modificacion. El repositorio ocupa 16,4 GB, coherente con pesos en precision completa o media para un modelo de 8.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.000 millones (segun modelo base Qwen3-8B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-8B, un modelo denso de 8.000 millones de parametros con atencion estandar y soporte nativo de modo de razonamiento (etiquetas think en el modelo base). Sobre esa base, el proyecto QiMeng-CodeV-T1 aplica un pipeline de entrenamiento en dos etapas: primero una etapa de razonamiento en cadena de pensamiento (CoT) con 87.000 ejemplos, y despues esta etapa SFT multitarea con 13.500 ejemplos de razonamiento intercalado con herramientas (TIR).

La innovacion tecnica principal es el entrenamiento para interaccion con herramientas EDA: el modelo aprende a emitir llamadas a herramientas (simuladores, linters, herramientas de sintesis) y a incorporar sus resultados en el bucle de razonamiento para revisar y corregir el codigo RTL generado. Los tags del repositorio indican uso de aprendizaje por refuerzo (reinforcement-learning) en el pipeline global del proyecto, aunque este checkpoint concreto corresponde a la etapa SFT. No se dispone de detalles sobre la composicion exacta del dataset de entrenamiento ni sobre si se aplico RLHF o DPO en esta etapa.

## Capacidades

- Generacion de codigo Verilog y RTL para diseno digital.
- Completado de codigo (code completion) en el dominio RTL.
- Optimizacion de codigo RTL orientada a lint y metricas PPA (potencia, rendimiento, area).
- Invocacion autonoma de herramientas EDA (simuladores, linters, flujos de sintesis).
- Revision iterativa guiada por retroalimentacion de herramientas (feedback-driven revision).
- Razonamiento multitarea con razonamiento intercalado con herramientas (TIR).
- Soporte de tool calling / function calling, segun los tags del repositorio.
- Capacidades multilingues: no disponible.
- Modo de razonamiento: heredado del modelo base Qwen3-8B (etiquetas think), no confirmado explicitamente en la model card.

## Casos de uso

- Generacion automatica de modulos Verilog: el modelo produce codigo RTL sintetizable a partir de descripciones en lenguaje natural, adecuado para prototipado rapido de bloques digitales.
- Completado de codigo en editores: integrado como asistente en IDE para desarrolladores de hardware, completando fragmentos de Verilog en contexto.
- Optimizacion de RTL existente: el modelo analiza codigo y propone mejoras de lint y PPA, invocando herramientas de analisis para validar las propuestas.
- Automatizacion de flujos EDA: el modelo orquesta llamadas a simuladores y herramientas de sintesis, interpretando resultados y corrigiendo errores de forma iterativa.
- Revision de codigo RTL en CI: integrado en pipelines de integracion continua para detectar errores de sintaxis, lint o problemas de sintetizabilidad antes de la fusion.
- Asistencia en verificacion: el modelo genera testbenches y analiza salidas de simulacion para identificar fallos en el diseno.
- Educacion en diseno digital: como tutor que explica y corrige codigo Verilog con retroalimentacion basada en herramientas reales.

## Benchmarks y rendimiento

| Benchmark | Pass@1 | Pass@5 |
|---|---|---|
| CVDP (N=302) | 39,5% | 60,6% |
| VerilogEval v2 CC (N=156) | 73,8% | 86,5% |
| VerilogEval v2 SR (N=156) | 72,4% | 84,6% |
| RTLLM v2 (N=50, VCS) | 76,4% | 88,0% |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de 8.000 millones de parametros en FP16 se estiman aproximadamente 16 GB de VRAM, y en cuantizacion de 8 bits unos 8-9 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por tamano, un modelo de 8B en cuantizacion de 4-8 bits podria ejecutarse en GPU de consumo con 12-24 GB de VRAM (estimacion no verificada).
- Opciones de despliegue: no disponible; al ser un modelo basado en Qwen3-8B con pesos safetensors, es compatible con frameworks estandar para transformers, aunque no se confirman recetas especificas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeV-T1-8B-SFT | 8.000 M | no disponible | RTL / Verilog / EDA | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8.000 M | no disponible | Generalista | Apache 2.0 | Hugging Face |
| Modelos RTL especializados (p. ej. CodeV, RTLCoder) | no disponible | no disponible | RTL / Verilog | no disponible | no disponible |

La comparativa con alternativas especializadas en RTL no esta disponible en la informacion proporcionada. El unico punto de referencia confirmado es el modelo base Qwen3-8B, del que hereda arquitectura y tamano pero no la especializacion en EDA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3-8B, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: presente en la generacion de codigo RTL, especialmente en disenos complejos; la evaluacion CVDP con Pass@1 del 39,5% indica margen de error significativo.
- Limitaciones de contexto o idioma: no disponible; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el modelo esta orientado a un dominio muy especifico (RTL/EDA); su uso fuera de ese dominio no esta validado. El recuento de parametros no esta verificado y las estimaciones de VRAM son orientativas. El numero de descargas (6) y likes (0) sugiere un modelo reciente y poco validado por la comunidad. No se confirman recetas de despliegue en produccion.
- El checkpoint corresponde a una etapa intermedia (SFT) de un pipeline mayor; puede no representar el rendimiento final del proyecto CodeV-T1.

## Enlaces

- Hugging Face: https://huggingface.co/revy1/CodeV-T1-8B-SFT
- Coleccion Hugging Face: https://huggingface.co/collections/revy1/codev-t1-6b2531674f1db1e72dff949b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
