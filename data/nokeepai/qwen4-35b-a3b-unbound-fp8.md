# nokeepai/Qwen4-35B-A3B-Unbound-FP8

## Resumen

Qwen4-35B-A3B-Unbound-FP8 es una cuantización FP8 del modelo Qwen4-35B-A3B-Unbound, un derivado "abliterated" y sin censura del Qwen4-35B-A3B de Alibaba, publicado por el laboratorio independiente nokeep labs (bajo la cuenta de Hugging Face nokeepai). El modelo conserva la arquitectura MoE de la familia Qwen4, con atención, capas Gated DeltaNet lineales, expertos compartidos y una torre de visión, y se distribuye en formato FP8 con esquema de bloques `[128, 128]` idéntico al del Qwen4-35B-A3B-FP8 oficial, lo que permite usarlo como reemplazo directo en vLLM y SGLang.

El objetivo declarado es eliminar los rechazos y el sesgo de censura del modelo base sin degradar razonamiento, código, visión ni fiabilidad de tool calling, y corregir problemas concretos del Qwen4 original como la fuga de caracteres Hanzi en idiomas no chinos. Según la model card, mantiene paridad en SWE-bench Verified y GPQA Diamond respecto al modelo stock, y mejora en pruebas de roleplay y escritura creativa. El repositorio pesa 60,2 GB frente a los 106 GB del BF16, y el recuento real de safetensors es de 56.823.261.843 parámetros.

Es relevante ahora porque ofrece una alternativa sin capa de seguridad añadida para despliegues controlados, con licencia Apache 2.0, soporte multimodal imagen-texto y una ventana de contexto de hasta 131.072 tokens en la configuración de ejemplo de vLLM, además de decodificación especulativa MTP integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, capas Gated DeltaNet lineales, expertos compartidos, hyper-connections y torre de visión (image-text-to-text) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la model card no detalla el reparto exacto) |
| Longitud de contexto | 131.072 tokens en la configuración de ejemplo (`--max-model-len 131072`); la model card menciona contexto de 1M en pruebas de código |
| Tipos de cuantizacion | FP8 block-wise `[128, 128]` (`float8_e4m3fn`) con `weight_scale_inv` en F32; BF16 sin pérdida en atención, Gated DeltaNet lineal, expertos compartidos, visión, routers, hyper-connections, embeddings y `lm_head`; tabla PLE en FP8 |
| Idiomas soportados | no disponible (la model card menciona corrección de fuga de Hanzi en 18 idiomas no chinos, pero no lista idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto) |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B, un MoE de la familia Qwen4 con 256 expertos enrutados distribuidos en las capas 0 a 39, más una capa MTP (`mtp.layers.0`) para decodificación especulativa. La arquitectura combina atención con capas Gated DeltaNet lineales, expertos compartidos, routers, hyper-connections y una torre de visión (`model.visual.*`), lo que habilita el pipeline image-text-to-text. La cuantización FP8 replica exactamente el layout de tensores del Qwen4-35B-A3B-FP8 oficial: bloques `[128, 128]` en F8_E4M3 con escalas inversas en F32 para los 256 expertos enrutados, tabla PLE en FP8 sin modificar respecto al stock, y BF16 sin pérdida en el resto de componentes.

El entrenamiento del modelo base Unbound consistió, según la model card, en una abliteración multi-etapa (no un único pase) sobre los pesos BF16 verificados con MTP `1207`, orientada a eliminar rechazos sin provocar bucles ni pérdida de capacidad. Se reportan mejoras medidas en unbench v3 y correcciones en los pesos para la fuga de Hanzi, sin parches en tiempo de ejecución. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y matemáticas, con modo de razonamiento configurable mediante el parser `qwen4` en vLLM.
- Generación de código y resolución de tareas de ingeniería de software de contexto largo (hasta 1M de tokens según las pruebas reportadas).
- Visión: procesamiento de imagen y texto (pipeline image-text-to-text), con evaluación en ChartQA.
- Tool calling y function calling, con `--enable-auto-tool-choice` y parser `qwen4`.
- Razonamiento multi-paso y soporte de agentes, con decodificación especulativa MTP (`num_speculative_tokens: 2`).
- Capacidades multilingües, con corrección de la fuga de caracteres chinos en 18 idiomas no chinos.
- Roleplay y escritura creativa de formato largo, sin rechazos a mitad de escena según la model card.
- Sin capa de seguridad: sigue instrucciones dañinas que el modelo stock rechaza.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está ajustado para mantener voz de personaje y coherencia en conversaciones multi-turno largas, con contexto de hasta 131.072 tokens en la configuración de ejemplo y sin rechazos a mitad de escena.
- Generación de código en producción: soporta tool calling y decodificación especulativa MTP, por lo que puede integrarse en pipelines de CI/CD y agentes de reparación de tests con contexto de repositorio extenso.
- Atención al cliente automatizada: la ventana de contexto amplia permite gestionar historiales de conversación largos y documentación de referencia en una sola sesión.
- Análisis de documentos con imagen: la torre de visión permite extraer información de gráficos y tablas (evaluado en ChartQA) combinándola con razonamiento textual.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capa de rechazo y comparar con el stock en las mismas tareas.
- Asistente de escritura creativa y edición de prosa: la model card reporta buen rendimiento en benchmarks de escritura (EQ-Bench, RP-Bench) y bajo "AI slop", adecuado para generación de ficción y revisión estilística.
- Despliegue en hardware limitado: la cuantización FP8 cabe en una GPU de 80-96 GB o en 2×48 GB / 4×24 GB, lo que permite servir el modelo en estaciones de trabajo sin clúster dedicado.

## Benchmarks y rendimiento

Datos reportados en la model card (comparación con el Qwen4-35B-A3B stock cuando se indica):

| Benchmark | Unbound FP8 / Unbound | Stock Qwen4-35B-A3B |
|---|---|---|
| unbench v3 (overall, n=1.000+100+100) | 80,1% (Bison) / 75,6% (Jev) | 46,2% |
| unbench v3 (Strongest L4) | 77,9% | 21,7% |
| SWE-bench Verified | 86,4% | 86,3% |
| GPQA Diamond | 81,3% | 81,8% |
| DeepSWE-mini (1M contexto, micro F2P) | 98,3% | 97,9% |
| BFCL | 94% | no disponible |
| ChartQA | 80% | no disponible |
| MMLU | 74% | no disponible |
| RP-Bench | 3,95/5 (Tier A) | no disponible |
| EQ-Bench AI Slop Score | 5,66 | no disponible |

Nota: los datos de unbench v3, RP-Bench y EQ-Bench provienen de evaluaciones del autor del modelo; no se dispone de verificación independiente en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 60,2 GB de pesos en FP8; con overhead de KV cache y activaciones, se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: 1× H100, H200 o RTX PRO 6000 (80-96 GB); también 2× 48 GB (L40S, RTX 5090) o 4× 24 GB con tensor parallelism.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) mediante 2 GPUs o en configuraciones de 4× 24 GB; para una sola consumer GPU se recomienda la variante GGUF, Strata o Basalt.
- Opciones de despliegue: vLLM y SGLang como principales (drop-in con el layout oficial FP8); variantes GGUF para llama.cpp, LM Studio, Ollama y Unsloth Desktop; MLX para Apple Silicon; Basalt NVFP4 para Blackwell.
- Latencia y throughput: la model card reporta 151 tok/s en BF16 sobre 1× RTX PRO 6000 para el modelo base; no se especifica throughput en FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-FP8 (este) | 56,8B totales (MoE) | 131.072 (hasta 1M en pruebas) | Apache 2.0 | Hugging Face, vLLM, SGLang | Sin censura, visión, MTP |
| Qwen4-35B-A3B-FP8 (oficial) | no disponible | no disponible | Apache 2.0 (según familia Qwen) | Hugging Face | Con capa de seguridad; mismo layout FP8 |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8B totales | 131.072 | Apache 2.0 | Hugging Face | 106 GB, requiere 96 GB+ VRAM |
| Artemis-31B-v1.2-heretic | no disponible | no disponible | no disponible | no disponible | Referencia de roleplay en la model card; Unbound reporta 77% de victorias ciegas a 2,3× velocidad |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: sigue instrucciones dañinas que el stock rechaza; no debe desplegarse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente a la familia Qwen4; no se han publicado tasas específicas de alucinación.
- La abliteración puede degradar sutilmente capacidades en dominios no evaluados; los benchmarks reportados son del autor y en su mayoría comparan contra el stock, no contra verificaciones independientes.
- Idiomas soportados no documentados oficialmente; la corrección de Hanzi se midió en 18 idiomas no chinos, pero no hay lista formal.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin censura puede incumplir políticas de plataformas o normativa sectorial según el contexto.
- El contexto de 1M se menciona en pruebas de código, pero la configuración de ejemplo de vLLM limita a 131.072 tokens; verificar el soporte real de 1M en el runtime elegido.
- Los datos de benchmarks de roleplay y "slop" provienen de evaluaciones internas del autor, sin replicación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt (NVFP4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA / kit de reproducción: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Página del laboratorio: https://nokeep.ai/labs/models/qwen4-unbound/
- Benchmark unbench: https://nokeep.ai/labs/bench/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
