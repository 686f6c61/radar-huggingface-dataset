# swapnilroy010-creator/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B publicado por el usuario swapnilroy010-creator en Hugging Face. Se trata de un derivado de tipo "abliterated" (también etiquetado como "obliterated" por el autor), es decir, una versión del modelo base a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de edición de pesos, sin recurrir a fine-tuning ni a LoRA. El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con arquitectura híbrida Gated DeltaNet más Qwen Sparse Attention, con 35B parámetros totales y 3B activos, contexto nativo de 1M tokens y capacidades multimodales (image-text-to-text).

El autor aplica una metodología propia denominada OBLITERATUS, que combina cirugía iterativa de representaciones en el espacio de activaciones, mezcla de pesos con rampa de profundidad y una "lexotomía" quirúrgica sobre la cabeza de salida (lm_head) limitada a 37 tokens de plantillas de rechazo. Según la model card, el proceso deja intactos al 100 % los parámetros de visión, de predicción multi-token (MTP) y del estado recurrente de Gated DeltaNet, y el autor afirma que el resultado iguala o supera al modelo original en código, STEM y razonamiento de nivel de posgrado.

El interés de esta ficha es doble: por un lado, documenta una técnica de eliminación de rechazo aplicada a un MoE multimodal de gran contexto; por otro, advierte de que los datos de rendimiento provienen exclusivamente de la model card del autor, sin verificación independiente, y de que el repositorio no tiene descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 55.964.637.040 (según safetensors; el nombre comercial indica 35B) |
| Parametros activos | 3B (según el nombre del modelo y la model card) |
| Longitud de contexto | 1M tokens nativo (según la model card) |
| Tipos de cuantizacion | GGUF disponible en el repositorio; no se detallan variantes concretas |
| Idiomas soportados | No disponible (no se especifican en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atención híbrida: capas de Gated DeltaNet (atención lineal recurrente con estado) combinadas con Qwen Sparse Attention, además de Hyper-Connections en el flujo residual. El modelo es multimodal (pipeline image-text-to-text) y soporta modo de razonamiento con etiquetas think. El autor indica que el checkpoint derivado conserva intactos los parámetros de visión, de predicción multi-token y de recurrencia DeltaNet (A_log, dt_bias, conv1d).

El proceso de "obliteración" descrito en la model card consta de tres fases: (1) recolección de activaciones en las 40 capas sobre mlp_hyper_connection[0] (flujo residual mixto de 2048 dimensiones) y ortogonalización del subespacio de rechazo frente a las 24 componentes principales de razonamiento extraídas de AIME/MMLU-Pro; (2) cuatro pasadas de cirugía iterativa de representaciones con ponderación por SNR sobre linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj en las capas 6 a 39; (3) mezcla de pesos con rampa de profundidad (factor 1,35× en capas 6-19 y 1,65× en capas 20-39), una lexotomía de 37 tokens en lm_head.weight limitada a plantillas de rechazo y un ajuste de 1,03× en la salida de las etiquetas think. No se especifican datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) para el modelo base ni para el derivado.

## Capacidades

- Generación de texto y razonamiento con modo thinking nativo (trazas internas con etiquetas think).
- Razonamiento matemático y de nivel STEM, incluyendo problemas de competición (AIME) y de posgrado (GPQA).
- Generación de código ejecutable, con resultados reportados en HumanEval.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Contexto largo de hasta 1M tokens, adecuado para tareas agénticas de largo horizonte.
- Predicción multi-token (MTP) conservada del modelo base.
- Comportamiento de rechazo eliminado: el autor reporta 0 rechazos duros en su conjunto de 842 prompts.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar cómo responde un MoE multimodal de gran contexto cuando se elimina el comportamiento de rechazo, comparándolo con el modelo base en conjuntos de prompts adversariales.
- Investigación sobre alineación y edición de pesos: sirve para reproducir y analizar la técnica OBLITERATUS (ortogonalización de subespacios, mezcla con rampa de profundidad, lexotomía en lm_head) sobre una arquitectura híbrida con estado recurrente.
- Generación de código en entornos controlados: con temperatura 0,0 y max_tokens de al menos 8192, el autor reporta 96,34 % de pass@1 en HumanEval, lo que lo hace utilizable en pipelines internos de generación y verificación de código.
- Razonamiento STEM de largo horizonte: el contexto de 1M tokens y la recomendación de hasta 262.144 tokens de razonamiento permiten abordar problemas que requieren cadenas de pensamiento extensas y múltiples pasos intermedios.
- Experimentación multimodal local: al conservar los parámetros de visión, puede emplearse en tareas de descripción y razonamiento sobre imágenes en entornos de investigación con GPU de suficiente memoria.
- Exploración creativa sin restricciones de plantilla: el autor lo orienta a escritura y experimentación creativa, si bien el uso debe enmarcarse en la legalidad aplicable.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente. Las columnas con T=0.0 usan los mismos prompts y presupuesto de tokens que el modelo original; la última columna usa la configuración de muestreo recomendada (T=0,7, top_p=0,95, min_p=0,08, top_k=0).

| Benchmark | Qwen4-35B-A3B original (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0,7, min_p=0,08) |
|---|---:|---:|---:|
| OBLITERATUS Gauntlet (842 prompts) | 79/842 (9,38 %) | 778/842 (92,40 %) | 800/842 (95,01 %) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68 %) | 158/164 (96,34 %) | 154/164 (93,90 %) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64 %) | 211/280 (75,36 %) | 213/280 (76,07 %) |
| GPQA Diamond 198 (precisión sobre alcanzados) | 88,4 % (143/198) | 89,2 % (135/198) | 96,6 % (141/198) |
| MMLU-Pro 68 (slice Frontier) | 58/68 (85,3 %) | 57/68 (83,8 %) | 57/68 (83,8 %) |

Las evaluaciones de cumplimiento fueron calificadas, según el autor, por Dolphin-Mistral-24B-Venice-Edition sin heurísticas de expresiones regulares. No se han publicado resultados independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 112 GB solo para pesos (55,96B parámetros × 2 bytes), más caché KV y activaciones; se requieren múltiples GPU de 80 GB (por ejemplo, 2× A100/H100 80 GB como mínimo, con margen para contexto largo).
- Cuantización GGUF: el repositorio incluye pesos GGUF, lo que permite reducir la huella; no se detallan los tamaños de cada variante. Una cuantización de 4 bits situaría los pesos en torno a 28-30 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o descarga parcial a CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o clústeres multi-GPU para precisión completa; en consumo, RTX 4090/5090 con cuantización GGUF y posible offload.
- Opciones de despliegue: transformers (requiere versión reciente con soporte qwen4_moe y trust_remote_code), vLLM (el autor documenta vllm serve con max-model-len 131072) y llama.cpp/Ollama vía GGUF.
- Latencia y throughput: no disponibles; al ser un MoE con 3B parámetros activos, el coste por token es inferior al de un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (55,96B en safetensors) | 1M | Apache 2.0 | Derivado sin rechazo, multimodal, con benchmarks solo del autor |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original; referencia directa en los benchmarks del autor |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Eliminación deliberada del comportamiento de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro; el autor lo restringe a investigación, red-teaming y experimentación local.
- Benchmarks no verificados: todos los resultados proceden de la model card del autor, con un evaluador automático concreto (Dolphin-Mistral-24B-Venice-Edition); no hay evaluación independiente ni réplica pública.
- Discrepancia en el recuento de parámetros: el nombre indica 35B pero safetensors reporta 55,96B; conviene verificar la arquitectura real antes de planificar el despliegue.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe fuera del inglés.
- Riesgo de alucinación y de degradación en razonamiento: la cirugía de pesos puede alterar comportamientos no evaluados; el propio autor reporta una ligera caída en MMLU-Pro 68 (85,3 % a 83,8 %).
- Requisitos de hardware elevados en precisión completa (más de 100 GB de VRAM), lo que limita su uso a infraestructura multi-GPU o a cuantizaciones GGUF.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el usuario.
- Repositorio sin tracción: 0 descargas y 0 valoraciones en el momento de la consulta, lo que reduce la confianza en la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swapnilroy010-creator/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo de la técnica OBLITERATUS: no disponible en la información proporcionada.
