# TensorFold/Qwen4-35B-A3B-TFQ-Compact

## Resumen

Qwen4-35B-A3B-TFQ-Compact es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B (desarrollado originalmente por el equipo Qwen de Alibaba) publicado por TensorFold. Se trata de una compresión de tipo TensorFold Quantization (TFQ) en formato TFP6, un esquema de cuantización de precisión mixta orientado a reducir el espacio en VRAM sin recurrir a tablas de búsqueda externas. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 40 capas, 256 expertos enrutados más un experto compartido, y una torre de visión ViT de 27 capas, lo que lo convierte en un modelo image-text-to-text.

El problema que resuelve esta ficha es el de hacer viable el despliegue de un modelo MoE multimodal de gran tamaño en hardware de consumo. El checkpoint BF16 original ocupa 105,85 GiB, mientras que esta versión TFQ Compact reduce el peso en GPU a 17,03 GiB en modo multimodal completo (14,60 GiB en modo solo texto), lo que permite ejecutarlo en una única RTX 4090 de 24 GB o, en modo texto, en una GPU de 16 GB. La tabla PLE de embeddings por n-gramas (38,15 GiB) se mantiene en RAM de host o mapeada desde NVMe, sin consumir VRAM.

Es relevante ahora porque demuestra una ruta de cuantización agresiva (2,50 bpw medios en las matrices MoE) con métricas de fidelidad verificadas: KL held-out de 0,073225 y una tasa de acuerdo top-1 del 92,38% respecto al modelo BF16, con un incremento de perplejidad de solo el 0,43%. El repo ocupa 59,2 GB en disco y los pesos se distribuyen en 40 shards TFP6 más 13 shards BF16/F32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (GatedDeltaNet + Indexed Attention, 4× Hyper-Connections, torre ViT de 27 capas, cabeza MTP MoE de 1 capa) |
| Parámetros totales | 24.485.178.003 (según safetensors; el nombre comercial indica 35B-A3B) |
| Parámetros activos | 3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | TFQ TFP6 (2,50 bpw medios enrutados, suelo duro de 2,0 bpw, expertos compartidos a 5,0 bpw); variantes TFQ Ultra, Pro y Micro del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + shards TFP6 propietarios (.tffp6) y BF16/F32 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados más un experto compartido, e incorpora mecanismos de atención híbridos (GatedDeltaNet combinado con Indexed Attention) y 4× Hyper-Connections. Incluye además una tabla PLE (Per-Layer Embedding) de n-gramas con hash de 128 shards en la capa 1, que no realiza matmuls (solo gather por token-ID), una torre de visión ViT de 27 capas para entrada image-text-to-text y una cabeza MTP (Multi-Token Prediction) de tipo MoE de 1 capa.

El proceso de cuantización de TensorFold aplica un método secuencial calibrado en dos etapas: primero un escaneo de sensibilidad del Jacobiano SwiGLU sobre las 40 capas con 64 × 1024 tokens estratificados, seguido de una asignación de tasas MCKP temperada por matriz (mínimo 2,0 bpw, máximo 4,5 bpw, potencia 0,75, suelo mediano del 10%, L00 y L39 protegidas a 3,0 bpw, capas intermedias a 2,475 bpw, expertos compartidos a 5,0 bpw). Después se realiza una calibración secuencial de 192 × 1024 tokens (196.608 tokens) sobre prosa, código, matemáticas y chat, con ponderación w² por peso de ruta, equilibrio Kish-n_eff, y un pulido de coordenadas en dos pasadas ponderado por Hessiano. Las 30.720 matrices MoE enrutadas se cuantizan desde BF16 nativo, mientras que las 1.266 tensores no-MoE se mantienen intactos en BF16/F32. El formato TFP6 decodifica directamente a int8 con cero LUT y soporta ejecución Hadamard 128×128 en int8 (tfp6_a8) o en BF16 (tfp6_a16).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Razonamiento y código, según los tags del modelo (coding, conversational).
- Procesamiento de imagen y texto combinados gracias a la torre ViT de 27 capas.
- Predicción multi-token mediante la cabeza MTP, orientada a decodificación especulativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en una RTX 4090: con 17,03 GiB de VRAM en modo multimodal completo y unos 7 GiB de margen para KV, permite ejecutar el modelo íntegro en una única GPU de consumo, algo inviable con los 105,85 GiB del BF16.
- Asistente de código en estación de trabajo: los tags coding y conversational, junto con el formato compacto, permiten mantener un asistente de programación con contexto largo en una GPU de 16 GB en modo solo texto (14,60 GiB).
- Procesamiento de documentos con imagen y texto: la torre ViT y el pipeline image-text-to-text habilitan tareas de extracción y descripción sobre capturas, diagramas o formularios.
- Experimentación en Apple Silicon: en Macs de 64 o 96 GB el modelo cabe residente al 100% en memoria unificada (55,18 GiB), y en equipos de 24-36 GB puede ejecutarse con la PLE mapeada desde SSD.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de TFP6 frente a BF16, con métricas de KL y acuerdo top-1 publicadas.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP de 1 capa permite acelerar la generación mediante predicción multi-token en pipelines de servido.
- Prototipado de agentes multimodales: la combinación de visión, texto y contexto largo (longitud no especificada) permite construir flujos que alternan imágenes y turnos de conversación.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| KL held-out (FP64, 49.104 tokens, A8) | 0,073225 |
| Acuerdo top-1 vs BF16 | 92,38% |
| Incremento de perplejidad | +0,43% |
| Tamaño en disco | 55,18 GiB (vs 105,85 GiB BF16, 1,92× menor) |
| Shards MoE TFP6 | 9,57 GiB (40 shards, 30.840 tensores) |
| Shards no-MoE BF16/F32 | 45,61 GiB (38,15 GiB PLE + 7,46 GiB GPU) |
| Integridad | 40/40 shards verificados XXH64 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 17,03 GiB en modo multimodal + MTP completo; 14,60 GiB en modo solo texto (sin ViT/MTP).
- GPU de 24 GB (RTX 4090, RTX 3090): modo completo con unos 7,0 GiB de margen para KV (9,4 GiB en solo texto).
- GPU de 16 GB (RTX 5080, 4080, 4060 Ti 16GB): modo solo texto con unos 1,4 GiB de margen para KV.
- Apple Silicon: 64/96 GB de memoria unificada para residencia total (55,18 GiB); 24-36 GB con PLE mapeada desde SSD.
- La tabla PLE de 38,15 GiB debe residir en RAM de host o en NVMe mapeado; no consume VRAM.
- Opciones de despliegue: el formato TFP6 es propietario de TensorFold, por lo que requiere las herramientas del proyecto (github.com/ashhart/TensorFold, github.com/ashhart/TFQ); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM (cuantizado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B-A3B | no disponible | 105,85 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-Compact | 24,49B (safetensors) | no disponible | 17,03 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-Pro | no disponible | no disponible | 22,66 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-Micro | no disponible | no disponible | 15,15 GiB | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El formato TFP6 es propietario y requiere el runtime de TensorFold; no hay evidencia de soporte en ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La cuantización a 2,50 bpw medios introduce una degradación medible: 7,62% de desacuerdo top-1 y +0,43% de perplejidad respecto a BF16.
- La PLE de 38,15 GiB obliga a disponer de RAM de host o almacenamiento NVMe rápido; en configuraciones ajustadas puede degradar la latencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache-2.0 permite uso comercial, pero las herramientas TFQ del autor deben verificarse por separado.
- El nombre comercial (35B-A3B) no coincide con el recuento real de safetensors (24,49B), lo que puede inducir a error en el dimensionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ Ultra: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra
- Variante TFQ Pro: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro
- Variante TFQ Micro: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact/blob/main/LICENSE
