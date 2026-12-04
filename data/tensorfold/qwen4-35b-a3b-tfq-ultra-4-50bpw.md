# TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw

## Resumen

Qwen4-35B-A3B-TFQ-Ultra-4.50bpw es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo TensorFold mediante su tecnica propietaria TFQ (TensorFold Quantization) en formato TFP6 zero-LUT. El modelo base, de Qwen, emplea una arquitectura MoE con 40 capas, 256 expertos enrutados mas un experto compartido, mecanismos Hyper-Connections 4x, una tabla PLE de n-gramas hasheada de 128 shards, atencion GatedDeltaNet combinada con Indexed Attention, una torre de vision ViT de 27 capas y una cabeza MTP MoE de una capa.

La relevancia de esta variante radica en que comprime el checkpoint BF16 original (105,85 GiB) hasta 62,69 GiB en disco y 24,54 GiB de VRAM en modo multimodal completo, permitiendo ejecutar el modelo completo en una unica GPU de 32 GB (RTX 5090) con aproximadamente 7,5 GiB de margen para KV cache. La cuantizacion se aplica exclusivamente a las 30.720 matrices MoE enrutadas, manteniendo las 1.266 tensores no-MoE en BF16/F32 nativo, lo que preserva la fidelidad en atencion, embeddings, lm_head, ViT y MTP.

El checkpoint declara una divergencia KL retenida de 0,023324 y un acuerdo top-1 del 95,59 % frente al modelo BF16, con un incremento de perplejidad del 0,166 %. Esta pensado para desarrolladores que necesitan desplegar un modelo multimodal de gran contexto en hardware de consumo o en estaciones de trabajo con una sola GPU, sin renunciar a capacidades de vision, tool calling ni modo de razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet + Indexed Attention, 4x Hyper-Connections, torre ViT de 27 capas y cabeza MTP MoE de 1 capa |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3 mil millones activos por token, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Ultra 4,50 bpw (TFP6 zero-LUT, int8 con signo nativo, A8); variantes Micro 2,00 bpw, Compact 2,50 bpw, Balanced 3,00 bpw y Pro 4,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ/TFP6), 40 shards verificados con XXH64 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina una arquitectura MoE con 40 capas, 256 expertos enrutados y un experto compartido, junto con mecanismos Hyper-Connections 4x que permiten un flujo de informacion mas rico entre capas. Incorpora atencion GatedDeltaNet (un mecanismo de estado lineal con compuertas) combinada con Indexed Attention, lo que sugiere un diseno hibrido orientado a eficiencia en contextos largos. La tabla PLE (Per-Layer Embedding) de n-gramas hasheada de 128 shards opera en la capa 1 mediante gather por token-ID, sin multiplicaciones matriciales, y reside en RAM de host o en NVMe mapeado. La torre de vision ViT de 27 capas habilita la entrada de imagenes, y la cabeza MTP (Multi-Token Prediction) de una capa MoE anade capacidad de prediccion especulativa.

El proceso de cuantizacion de TensorFold aplica un esquema calibrado secuencial de dos etapas con Hessian-LDLQ-H ponderado por w² por experto, junto con una asignacion de tasa MCKP basada en el jacobiano templado de SwiGLU. La tasa media enrutada es de 4,50 bpw, distribuida entre 3,5 y 6,0 bpw, con las capas L00 y L39 a 5,0 bpw y los expertos compartidos a 6,0 bpw. Todos los tensores no-MoE se mantienen intactos en BF16/F32. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline image-text-to-text), con torre ViT de 27 capas para entrada de imagenes.
- Razonamiento multi-paso y modo de pensamiento extendido (etiquetas think), segun la arquitectura del modelo base.
- Generacion de codigo, con etiquetas del repositorio que indican especializacion en coding.
- Tool calling y function calling, con soporte para agentes y razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Inferencia en Apple Silicon (unified memory) y CUDA (GPU dedicada).
- Tabla PLE de n-gramas hasheada para enriquecimiento de embeddings por token-ID sin coste de matmul.

## Casos de uso

- Despliegue multimodal en una sola RTX 5090: el checkpoint completo (ViT + MTP) ocupa 24,54 GiB de VRAM, lo que permite servir un modelo con vision y razonamiento en hardware de consumo con aproximadamente 7,5 GiB de margen para KV cache.
- Asistente de codigo en produccion: la especializacion en coding y el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores de compilacion.
- Agente autonomo multi-paso: la combinacion de MTP, tool calling y contexto conversacional habilita flujos de agente con llamadas a herramientas externas, planificacion y verificacion intermedia.
- Procesamiento de documentos con imagenes: la torre ViT permite extraer informacion de capturas, diagramas y formularios en flujos de digitalizacion y enriquecimiento documental.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, manteniendo coherencia en hilos extensos y derivando a herramientas internas cuando sea necesario.
- Analisis de imagenes tecnicas en entornos de ingenieria: interpretacion de diagramas de arquitectura, capturas de paneles y graficos para generar resumenes o detectar anomalias.
- Despliegue en estaciones Apple Silicon: con 96 o 128 GB de memoria unificada, el modelo completo (62,69 GiB) reside en RAM sin necesidad de GPU dedicada, adecuado para equipos de investigacion con Mac Studio.
- Prototipado rapido en 24 GB: la variante Pro 4,00bpw (22,66 GiB) o Balanced 3,00bpw (18,91 GiB) permiten ejecutar el modelo en RTX 4090/3090 para pruebas de concepto antes de escalar a la variante Ultra.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para el modelo base ni para el checkpoint cuantizado. Los unicos datos de fidelidad disponibles son las metricas de divergencia respecto al BF16:

| Metrica | TFQ Ultra 4,50bpw | TFQ Pro 4,00bpw | TFQ Balanced 3,00bpw | TFQ Compact 2,50bpw | TFQ Micro 2,00bpw |
|---|---:|---:|---:|---:|---:|
| Held-Out KL (A8) | 0,023324 | 0,028033 | 0,049225 | 0,073225 | 0,117569 |
| Top-1 agreement | 95,59 % | 95,14 % | 93,55 % | 92,38 % | 90,40 % |
| Delta PPL | +0,166 % | +0,128 % | +0,251 % | +0,432 % | +2,132 % |
| VRAM GPU (completo) | 24,54 GiB | 22,66 GiB | 18,91 GiB | 17,03 GiB | 15,15 GiB |
| VRAM GPU (solo texto) | 22,11 GiB | 20,23 GiB | 16,48 GiB | 14,60 GiB | 12,72 GiB |
| Disco total (con PLE en CPU) | 62,69 GiB | 60,81 GiB | 57,06 GiB | 55,18 GiB | 53,30 GiB |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,54 GiB en modo multimodal completo con MTP; 22,11 GiB en modo solo texto (sin ViT/MTP).
- Disco total: 62,69 GiB, de los cuales 38,15 GiB corresponden a la tabla PLE que puede residir en RAM de host o mapeada desde NVMe.
- GPU recomendadas: RTX 5090 (32 GB) para modo completo; RTX 4090 o RTX 3090 (24 GB) solo en modo texto con margen ajustado (~1,9 GiB para KV cache), o bien emplear las variantes Pro/Balanced.
- Cabe en GPU de consumo: si, en RTX 5090 con margen de ~7,5 GiB; en RTX 4090/3090 en modo texto es viable pero ajustado.
- Apple Silicon: 96 o 128 GB de memoria unificada permiten residencia completa (62,69 GiB); en Macs de 48-64 GB se requiere mapear la PLE desde SSD.
- Opciones de despliegue: el formato TFQ/TFP6 es nativo de TensorFold; se espera soporte a traves del repositorio TFQ de TensorFold. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La cabeza MTP puede mejorar el throughput mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | VRAM (cuantizado) | Disponibilidad |
|---|---|---:|---|---:|---|
| Qwen4-35B-A3B-TFQ-Ultra-4.50bpw | 24,49 B totales, ~3 B activos | no disponible | Apache-2.0 | 24,54 GiB (completo) | Hugging Face |
| Qwen4-35B-A3B BF16 (base) | 24,49 B totales, ~3 B activos | no disponible | Apache-2.0 | 105,85 GiB | Hugging Face |
| Qwen4-35B-A3B-TFQ-Pro-4.00bpw | 24,49 B totales, ~3 B activos | no disponible | Apache-2.0 | 22,66 GiB (completo) | Hugging Face |
| Qwen4-35B-A3B-TFQ-Balanced-3.00bpw | 24,49 B totales, ~3 B activos | no disponible | Apache-2.0 | 18,91 GiB (completo) | Hugging Face |

La comparativa con modelos de otros fabricantes (por ejemplo, alternativas MoE multimodales de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible respecto al BF16: KL de 0,023324 y delta de perplejidad de +0,166 %. Aunque es baja, no es lossless estricto.
- El modelo base puede presentar sesgos no documentados en la informacion disponible; no se detallan sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de factualidad.
- La longitud de contexto no esta especificada, lo que impide planificar despliegues con requisitos de ventana larga sin validacion previa.
- Los idiomas soportados no estan documentados; el rendimiento en castellano no esta garantizado por la informacion disponible.
- El formato TFQ/TFP6 es propietario de TensorFold y requiere su runtime; la portabilidad a otros motores de inferencia no esta confirmada.
- El despliegue en GPUs de 24 GB en modo multimodal completo no es viable; se debe recurrir a variantes de menor bit-width o a modo texto.
- La tabla PLE de 38,15 GiB debe residir en RAM de host o en NVMe mapeado; un sistema con menos de 64 GB de RAM puede sufrir penalizaciones de latencia por acceso a disco.
- Aunque la licencia es Apache-2.0, conviene verificar los terminos del modelo base Qwen4-35B-A3B por si imponen restricciones adicionales de uso comercial.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ Micro 2,00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Variante TFQ Compact 2,50bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Variante TFQ Balanced 3,00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Variante TFQ Pro 4,00bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Licencia Apache-2.0: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw/blob/main/LICENSE
