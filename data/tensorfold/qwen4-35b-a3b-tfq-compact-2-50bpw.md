# TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw

## Resumen

Qwen4-35B-A3B-TFQ-Compact-2.50bpw es un checkpoint cuantizado del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por TensorFold mediante su formato propietario TFQ (TensorFold Quantization) en variante TFP6. El modelo base es un transformer MoE de Qwen con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision ViT de 27 capas, tabla PLE de n-gramas con 128 shards, atencion GatedDeltaNet + Indexed Attention y una cabeza MTP de una capa MoE. La cuantizacion reduce el peso de los expertos enrutados a 2,50 bits por peso de media, manteniendo intactos en BF16/F32 los 1.266 tensores no-MoE.

El interes practico de esta variante es que comprime el modelo base (105,85 GiB en BF16) hasta 55,18 GiB en disco y 17,03 GiB de VRAM para inferencia multimodal completa, lo que permite ejecutarlo en una unica GPU de 24 GB (RTX 4090/3090) con margen de KV, o en una GPU de 16 GB en modo solo texto. La tabla PLE de 38,15 GiB se mantiene en RAM de host o mapeada desde NVMe, ya que es una operacion de gather por token-ID sin matmuls.

Esta pensado para desarrolladores que quieren desplegar un modelo MoE multimodal de gran tamano en hardware de consumo o en una sola GPU de servidor pequena, priorizando el ahorro de VRAM sobre la fidelidad absoluta respecto al BF16. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet + Indexed Attention, 4x Hyper-Connections, torre ViT de 27 capas y cabeza MTP de 1 capa MoE |
| Parametros totales | 24.485.178.003 (segun safetensors; el nombre comercial indica 35B-A3B sobre el modelo base) |
| Parametros activos | No disponible en la informacion proporcionada (el sufijo A3B del nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ TFP6 (zero-LUT, signed int8 nativo), 2,50 bpw medios en expertos enrutados con suelo duro de 2,0 bpw; expertos compartidos a 5,0 bpw; capas L00 y L39 a 3,0 bpw; tensores no-MoE en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6), 40 shards verificados con XXH64 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados mas un experto compartido, cuatro Hyper-Connections, atencion hibrida GatedDeltaNet + Indexed Attention, una torre de vision ViT de 27 capas y una cabeza MTP de una capa MoE para decodificacion especulativa. Incluye ademas una tabla PLE (Per-Layer Embedding) de n-gramas hasheada con 128 shards en la capa 1, que funciona como lookup por token-ID sin matmuls.

La cuantizacion TFQ aplicada por TensorFold actua solo sobre las 30.720 matrices MoE enrutadas, usando calibracion secuencial en dos etapas con Hessian-LDLQ-H ponderada por w² por experto y una asignacion de tasa MCKP con Jacobiano SwiGLU temperado. Los 1.266 tensores no-MoE (atencion, embeddings, lm_head, ViT, MTP) se conservan en BF16/F32. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados gracias a la torre ViT de 27 capas incluida en el checkpoint.
- Razonamiento y codigo, segun los tags del repositorio (coding, conversational).
- Decodificacion especulativa mediante la cabeza MTP de una capa MoE integrada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en una RTX 4090 o 3090: el checkpoint completo (ViT + MTP) ocupa 17,03 GiB de VRAM con unos 7,0 GiB libres para KV, lo que permite servir un modelo MoE de 40 capas con vision en una sola GPU de consumo.
- Asistente de codigo en estacion de trabajo: los tags coding y conversational y la ventana de KV disponible en 24 GB permiten mantener sesiones largas de generacion y revision de codigo con contexto extendido.
- Procesamiento de documentos con imagen y texto: la torre ViT integrada permite extraer informacion de capturas, diagramas o PDFs renderizados junto con el texto asociado en un unico pipeline image-text-to-text.
- Prototipado en Apple Silicon: en Macs de 64 o 96 GB el modelo cabe entero en memoria unificada (55,18 GiB), y en equipos de 24-36 GB se puede usar con la tabla PLE mapeada desde SSD.
- Servicio de inferencia en GPU de 16 GB: en modo solo texto (14,60 GiB de VRAM) se puede ejecutar en RTX 5080, 4080 o 4060 Ti de 16 GB, util para entornos de desarrollo con hardware limitado.
- Evaluacion comparativa de cuantizaciones: con cinco variantes TFQ publicadas (2,00 a 4,50 bpw) y metricas KL y Top-1 reportadas, sirve para estudiar el compromiso entre tamano y fidelidad en modelos MoE multimodales.
- Backend de chat con decodificacion especulativa: la cabeza MTP incluida en el checkpoint permite acelerar la generacion en servidores que soporten MTP, reduciendo latencia por token en cargas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la cuantizacion frente al BF16:

| Metrica | Valor |
|---|---|
| Held-out KL (A8) | 0,073225 |
| Top-1 agreement | 92,38% |
| Delta de perplejidad | +0,432% |
| Shards verificados | 40/40 (XXH64) |

Comparativa interna de las variantes TFQ del mismo modelo base:

| Checkpoint | bpw | VRAM completa | KL | Top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|
| Micro | 2,00 | 15,15 GiB | 0,117569 | 90,40% | +2,132% |
| Compact (este) | 2,50 | 17,03 GiB | 0,073225 | 92,38% | +0,432% |
| Balanced | 3,00 | 18,91 GiB | 0,049225 | 93,55% | +0,251% |
| Pro | 4,00 | 22,66 GiB | 0,028033 | 95,14% | +0,128% |
| Ultra | 4,50 | 24,54 GiB | 0,023324 | 95,59% | +0,166% |

## Requisitos de hardware

- VRAM para inferencia multimodal completa: 17,03 GiB (MoE TFP6 9,57 GiB + atencion/embed/lm_head/ViT/MTP en BF16 7,46 GiB).
- VRAM en modo solo texto: 14,60 GiB (ViT y MTP descargados).
- Disco total: 55,18 GiB, de los cuales 38,15 GiB corresponden a la tabla PLE que reside en RAM de host o en NVMe mapeada.
- GPU recomendadas: RTX 4090 o 3090 de 24 GB para modo completo con ~7,0 GiB de margen KV; RTX 5080, 4080 o 4060 Ti de 16 GB para modo solo texto con ~1,4 GiB de margen.
- Apple Silicon: Macs de 64 o 96 GB ejecutan el modelo 100% residente en memoria unificada; Macs de 24-36 GB requieren mapear la PLE desde SSD.
- Opciones de despliegue: no se especifican frameworks concretos en la model card; el formato TFQ TFP6 requiere el runtime de TensorFold (repositorio TFQ en GitHub). No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Qwen4-35B-A3B ni de alternativas comparables en la informacion proporcionada. La unica comparativa con datos verificables es entre las distintas variantes TFQ del mismo modelo, recogida en la seccion de benchmarks. Frente al checkpoint BF16 original (105,85 GiB), esta variante reduce el peso a aproximadamente la mitad con un incremento de perplejidad del 0,432%.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bpw introduce una degradacion medible: KL de 0,073225, Top-1 del 92,38% y +0,432% de perplejidad respecto al BF16. No es una version sin perdida.
- Requiere el runtime TFQ de TensorFold; no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama segun la informacion disponible.
- La tabla PLE de 38,15 GiB debe residir en RAM de host o NVMe, lo que exige al menos 64 GB de RAM en el sistema anfitrion para un funcionamiento comodo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; aplica el riesgo habitual de los modelos generativos, agravado por la cuantizacion agresiva.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Uso comercial: la licencia Apache-2.0 del modelo base se mantiene, pero conviene verificar las condiciones del runtime TFQ para despliegues en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la calidad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Micro 2,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Variante Balanced 3,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Variante Pro 4,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Variante Ultra 4,50 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
