# Sinensis/Agnes-3.1-Flash-W8A8-INT8

## Resumen

Agnes-3.1-Flash-W8A8-INT8 es una cuantización INT8 de pesos y activaciones (W8A8) del modelo Agnes-AI/Agnes-3.1-Flash, publicada de forma no oficial por el usuario Sinensis. El modelo base es un transformer MoE de tipo `agnes_moe` con 63.622.313.235 parámetros en su checkpoint de pesos y una arquitectura que incluye atención lineal, atención dispersa con indexador, hiperconexiones y un bloque recurrente con pesos compartidos entre las capas 16-19, 20-23 y 24-27.

La cuantización se realizó con LLM Compressor 0.16.0 sin datos de calibración (método round-to-nearest), cuantificando a INT8 los expertos enrutados de las 48 capas y del cabezal MTP, además de las proyecciones de entrada de atención (37.740 capas lineales en total). El resto de tensores permanecen en BF16 bit a bit idénticos al original.

Su relevancia radica en que reduce el tamaño del checkpoint de 127,2 GB a 86,7 GB y permite a vLLM ejecutar kernels INT8 en GPUs Ampere (sm80/sm86), con una divergencia KL de solo 0,0091 respecto al modelo BF16. Incluye además un plugin de vLLM que aplica el atado de pesos del bloque recurrente para ahorrar 6,67 GiB de VRAM en total a tensor-parallel 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, atención dispersa (indexer) e hiperconexiones; bloque recurrente de 4 capas repetido 3 veces (capas 16-27) |
| Parametros totales | 63.622.313.235 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos simétricos por canal de salida estáticos, round-to-nearest; activaciones simétricas por token dinámicas); capa `compressed-tensors`, `int-quantized` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; requiere vLLM y plugin `vllm_plugin/agnes_tie_vllm_plugin` |

## Arquitectura y entrenamiento

El checkpoint deriva de Agnes-AI/Agnes-3.1-Flash (revisión `1dee682a`). La arquitectura es `agnes_moe` y cuenta con 48 capas. Incluye un bloque recurrente de 4 capas que se aplica tres veces consecutivas (como capas 16-19, 20-23 y 24-27); el checkpoint original almacena las tres copias sin atar, de modo que los 96 tensores del bloque son idénticos byte a byte por SHA-256. La arquitectura también incorpora expertos compartidos, routers y gates, hiperconexiones, un indexador de atención dispersa, una tabla de embeddings n-gram (20,5B parámetros, 41 GB en BF16) y un cabezal MTP.

La cuantización se hizo con `model_free_ptq` de LLM Compressor 0.16.0, reescribiendo los safetensors sin cargar el modelo, en CUDA (para que la división por escala se realice en FP32). Se cuantificaron a INT8 los expertos enrutados `mlp.experts.*.{gate,up,down}_proj` de las 48 capas y del cabezal MTP, y las proyecciones de entrada de atención `linear_attn.in_proj_{qkv,z}` y `self_attn.{q,k,v}_proj` (37.740 lineales). Los expertos empaquetados del origen se dividieron en tensores individuales por experto con `weight` y `weight_scale`. Permanecen en BF16 la tabla n-gram, expertos compartidos, salidas de atención, routers, hiperconexiones, indexador, convoluciones, encoder de visión, `embed_tokens`, `lm_head` y normas; los 1.452 tensores no cuantizados son bit a bit idénticos al modelo base, al igual que el tokenizer y la configuración de generación.

Error relativo de pesos de las lineales cuantizadas (norma de Frobenius): expertos `mlp.experts.*.{gate,up,down}_proj` con media 0,0093 y máximo 0,0372 (36.864 lineales); MTP con media 0,0113 y máximo 0,0249 (768); `linear_attn.in_proj_{qkv,z}` con media 0,0174 y máximo 0,0234 (72); `self_attn.{q,k,v}_proj` con media 0,0206 y máximo 0,0318 (36).

## Capacidades

- Generación de texto, razonamiento, código y matemáticas: el modelo base es un MoE de 63,6B parámetros, aunque la model card no detalla una lista específica de capacidades.
- Soporte de visión: el checkpoint incluye un encoder de visión en BF16 (no cuantificado), por lo que el modelo base es multimodal, si bien la model card no detalla las capacidades vision concretas.
- Atención lineal y atención dispersa con indexador, orientadas a secuencias largas (longitud máxima no disponible).
- Bloque recurrente con pesos compartidos y estado recurrente propio por pasada, con caché KV independiente por pasada.
- Cabezal MTP (multi-token prediction) incluido en el checkpoint.
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la model card.
- Capacidades multilingües: no disponible (idiomas no documentados).

## Casos de uso

- Despliegue en GPUs Ampere para servir el modelo base con menor huella de memoria: el checkpoint ocupa 86,7 GB en disco y vLLM ejecuta los kernels INT8 en sm80/sm86, lo que permite servir el modelo en infraestructura Ampere donde la versión BF16 (127,2 GB) sería inviable.
- Servicio de inferencia con vLLM a tensor-parallel 2: el plugin de atado de pesos ahorra 3,34 GiB de VRAM por GPU (6,67 GiB en total), liberando margen para aumentar el tamaño de lote o la caché KV.
- Evaluación de calidad post-cuantización: útil como punto de referencia para medir el impacto de la cuantización INT8 en modelos MoE con expertos dispersos y bloques recurrentes.
- Inferencia multimodal en cola de alto tráfico: eligiendo un modelo de 63,6B parámetros con encoder de visión para tareas de descripción de imágenes, transcripción de capturas o extracción de información visual en backend propio.
- Investigación sobre cuantización sin calibración: el repositorio incluye los scripts (`quantize_agnes_w8a8.py`, `check_agnes_w8a8.py`) y la `recipe.yaml`, de modo que se puede reproducir o extender el método round-to-nearest a otros modelos de la misma familia.
- Comparación de métodos de cuantización: la documentación detalla la divergencia KL frente a BF16 (0,0091) y las decisiones de qué tensores dejar en BF16, un caso práctico para justificar decisiones de compromiso memoria/calidad.
- Servicio de generación de código y chat: el modelo base es un MoE de baja latencia relativa por su diseño "Flash", y el checkpoint cuantizado reduce el coste de memoria sin alterar más allá de 0,0091 nats la distribución de salida; apto para aplicaciones de chat en producción si se valida específicamente en el corpus propio.

## Benchmarks y rendimiento

| Metrica | BF16 | Este checkpoint |
|---|---|---|
| Divergencia KL desde BF16 (nats, top 20 tokens) | 0 | 0,0091 ± 0,0006 |
| Mismo token top-1 que BF16 | 100% | 96,0% |
| Perplejidad | 4,994 | 5,005 |
| Preguntas de opción múltiple (Open-LLM-Benchmark, 240 preguntas) | 0,858 | 0,863 |

Las métricas se midieron en vLLM sobre 21.289 posiciones de token (41 ventanas de prosa, texto web, código y chat). La diferencia de opción múltiple (una pregunta) está dentro del ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 86,7 GB en disco; el reparto exacto por GPU no se indica, pero con tensor-parallel 2 el plugin de atado ahorra 3,34 GiB por GPU (6,67 GiB en total). Un despliegue completo requiere, por tanto, al menos 2 GPUs de 48 GB (p. ej., A40/A6000/L40S) o 1 GPU de 80 GB con margen suficiente para caché KV y activaciones.
- GPUs recomendadas: arquitectura Ampere (sm80/sm86) para aprovechar los kernels INT8 de vLLM: A100 80 GB, A6000, A40. No se documenta soporte para Hopper o Blackwell en esta cuantización.
- GPU de consumo: no cabe en GPU consumer típica (RTX 4090 de 24 GB) por el tamaño del checkpoint, salvo sharding en varios dispositivos, opción no documentada.
- Opciones de despliegue: vLLM con el plugin `vllm_plugin/agnes_tie_vllm_plugin` en `PYTHONPATH` (requerido). La librería `llama.cpp`/Ollama no aparece referenciada; el formato `compressed-tensors`/`int-quantized` está pensado para vLLM.
- Latencia y throughput: no disponible.
- Verificación de atado de pesos: al arrancar se comprueba la igualdad de las copias; si no coinciden, se registra `<AGNES_TIE: not sharing any weights>` y se cargan todas las capas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Agnes-3.1-Flash (BF16, base) | 63,6B | no disponible | referencia: PPL 4,994; opción múltiple 0,858 | apache-2.0 | safetensors BF16 |
| Agnes-3.1-Flash-W8A8-INT8 (este) | 63,6B | no disponible | PPL 5,005; opción múltiple 0,863; KL 0,0091 | apache-2.0 | safetensors INT8 (vLLM) |
| Alternativas de 60-70B en INT8 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información facilitada de otros modelos comparables del mismo tamaño o tarea.

## Limitaciones y advertencias

- Cuantización no oficial: no ha sido producida ni avalada por los autores del modelo base. Aplican los términos del modelo original (licencia apache-2.0).
- La cuantización introduce pérdida: la divergencia KL frente a BF16 es de 0,0091 nats y el porcentaje de token top-1 idéntico baja al 96%; puede degradar tareas sensibles, aunque la métrica de opción múltiple no muestra cambios significativos.
- Requiere un plugin específico de vLLM (`vllm_plugin/agnes_tie_vllm_plugin`) en `PYTHONPATH`; sin él, `model_type: agnes_moe` no es reconocido por vLLM y el atado de pesos no se aplica (se cargarían tres copias del bloque recurrente, malgastando memoria).
- Los kernels INT8 se orientan a GPUs Ampere (sm80/sm86); en otras generaciones puede no haber aceleración de kernels o puede requerir fallback.
- La tabla de embeddings n-gram (20,5B parámetros, 41 GB en BF16), los routers, hiperconexiones, expertos compartidos, salidas de atención y el encoder de visión permanecen en BF16, de modo que el ahorro de memoria queda por debajo del proporcional al INT8.
- No se han documentado sesgos, idiomas soportados ni longitud máxima de contexto en la información disponible; el riesgo de alucinación y las restricciones de idioma no pueden evaluarse con los datos facilitados.
- Se recomienda validar con una batería propia de evaluación antes de ponerlo en producción, especialmente si el modelo base ya es crítico en tareas de código o matemáticas.

## Enlaces

- [Hugging Face: Sinensis/Agnes-3.1-Flash-W8A8-INT8](https://huggingface.co/Sinensis/Agnes-3.1-Flash-W8A8-INT8)
- [Modelo base: Agnes-AI/Agnes-3.1-Flash](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash)
- [LLM Compressor (vllm-project/llm-compressor)](https://github.com/vllm-project/llm-compressor)
- [Dataset Open-LLM-Benchmark](https://huggingface.co/datasets/Open-Style/Open-LLM-Benchmark)
