# staccs/holo-llm-hrr-attention

## Resumen

Holo LLM — HRR Attention Conversions es un repositorio de experimentos de conversión de atención publicado por el usuario staccs en Hugging Face. Su objetivo es sustituir la atención softmax estándar de modelos Qwen2.5 por una atención HRR (holographic reduced representation), una recurrencia holográfica con compuertas que almacena el contexto en un estado superpuesto de tamano fijo, lo que en teoría permite memoria constante independiente de la longitud de secuencia. El repositorio se presenta explícitamente como un archivo histórico de conversión, no como un modelo listo para producción.

El artefacto contiene scripts de conversión, checkpoints parciales de Qwen2.5-1.5B, un checkpoint de escaneo con compuertas y ficheros de apoyo como `model.py` y `RESULTS.md`. La model card indica que las filas de la tabla de conversión (Qwen2.5-0.5B, 7B, 14B, 32B, 72B) son históricas y no trabajos activos, y que el repositorio no aloja ningún modelo de 72B. El tamano total del repo es de 3,7 GB y la licencia declarada es MIT.

La relevancia de este repositorio es principalmente de investigación: documenta un intento de sustituir atención cuadrática por atención lineal con estado holográfico, una línea de trabajo con interés para contextos largos y despliegue con memoria acotada. No obstante, la ausencia de benchmarks publicados, de pesos completos en formato estándar y de descargas o interacciones hace que no deba evaluarse como un modelo desplegable, sino como material de referencia técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 con módulos de atención sustituidos por HRR attention (recurrencia holográfica con compuertas) |
| Parametros totales | No disponible como modelo único; checkpoints parciales de Qwen2.5-1.5B y Qwen2.5-0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el diseño HRR busca memoria constante, pero no se documenta ventana efectiva |
| Tipos de cuantizacion | No disponible (solo se menciona QLoRA en la tabla histórica, no cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) para los checkpoints; no se publican safetensors ni GGUF del modelo convertido |

## Arquitectura y entrenamiento

La propuesta técnica consiste en reemplazar cada módulo de atención de Qwen2.5 por una atención HRR: una recurrencia holográfica con compuertas que codifica el contexto en un estado superpuesto de tamano fijo mediante representaciones reducidas holográficas (HRR). La conversión copia los pesos de las proyecciones Q, K, V y O del modelo original y anade compuertas de olvido aprendidas por frecuencia. El resultado buscado es un coste de memoria constante respecto a la longitud de secuencia, en contraste con el crecimiento lineal del KV cache en atención softmax.

El repositorio incluye checkpoints de distintas etapas: `ckpt_qwen_hrr_stage1.pt` (82,6 KB), `ckpt_qwen_hrr_stage1b.pt` (88,3 MB), `ckpt_Qwen2.5-1.5B_hrr_s1b.pt` (308,7 MB), además de checkpoints de referencia softmax y con compuertas a T=1024 (`ckpt_softmax_T1024.pt` de 49,6 MB y `ckpt_gated_T1024_a0.9.pt` de 46,1 MB). También se incluye `data/enwik8` (100 MB), lo que sugiere entrenamiento o evaluación sobre el corpus de caracteres enwik8. No se documentan el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona una etapa de QLoRA para Qwen2.5-32B en la tabla histórica, sin resultados asociados.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, con soporte únicamente en inglés.
- Conversión de atención: los scripts permiten sustituir atención softmax por HRR en modelos Qwen2.5, preservando las proyecciones originales.
- Memoria constante teórica: el estado holográfico de tamano fijo busca eliminar el crecimiento del KV cache con la longitud de contexto.
- Checkpoints de referencia: se incluyen pesos softmax y con compuertas a T=1024 para comparación experimental.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe más allá del inglés.

## Casos de uso

- Investigación en atención lineal: el repositorio sirve como base para reproducir y auditar la sustitución de softmax por HRR en Qwen2.5, comparando checkpoints softmax y con compuertas a T=1024.
- Experimentos de contexto largo con memoria acotada: el estado holográfico de tamano fijo es adecuado para estudiar si se mantiene la calidad al crecer la secuencia sin aumentar el KV cache.
- Evaluación comparativa de mecanismos de atención: los checkpoints incluidos permiten medir perplejidad o pérdida en enwik8 entre atención softmax y HRR.
- Docencia y formación: `model.py` (14,2 KB) y `RESULTS.md` (10,7 KB) ofrecen un ejemplo concreto de implementación de recurrencia holográfica con compuertas en PyTorch.
- Prototipado de conversión de modelos: los scripts de conversión pueden adaptarse para probar HRR en otros transformers de la familia Qwen.
- Reproducibilidad de artefactos: el repositorio conserva pesos intermedios y datos de evaluación para replicar resultados en entornos de investigación con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `RESULTS.md`, pero la model card no reproduce cifras de MMLU, HumanEval, GSM8K ni perplejidad, y no se deben inferir valores no documentados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Los checkpoints parciales de Qwen2.5-1.5B (308,7 MB) y los de etapa 1 (82-88 MB) caben en GPUs de consumo con 8-12 GB de VRAM en precisión completa; los checkpoints de referencia a T=1024 ocupan menos de 50 MB.
- GPU recomendadas: para los checkpoints publicados basta una RTX 3060/4060 o superior; para reproducir la conversión completa de Qwen2.5-7B o superiores se requerirían A100/H100 o GPUs con 24 GB o más, aunque no se documenta el proceso completo.
- Cabe en GPU de consumo: sí, para los checkpoints parciales incluidos; no hay pesos completos de modelos grandes publicados.
- Opciones de despliegue: la model card menciona `vllm serve staccs/holo-llm-hrr-attention` y `uvx qwencoin run`, pero al no existir un modelo completo en formato estándar, el despliegue real no está garantizado. Transformers puede cargar subcarpetas solo si existen en el repo, lo que la propia card pone en duda.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/holo-llm-hrr-attention | Checkpoints parciales de Qwen2.5-0.5B/1.5B | No disponible | HRR con compuertas | MIT | Repo de conversión, sin pesos completos |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Softmax estándar | Apache 2.0 | Pesos completos en safetensors |
| Qwen2.5-7B-Instruct | 7B | 32.768 tokens | Softmax estándar | Apache 2.0 (con condiciones) | Pesos completos en safetensors |
| staccs/lecore-hrr-gpt2 | GPT-2 pequeño | No disponible | HRR desde cero | No disponible | Repo de pruebas |

La comparación directa con Qwen2.5 no es equivalente: el repositorio de staccs no publica un modelo convertido completo ni métricas de calidad, mientras que los Qwen2.5 originales ofrecen pesos estándar, contexto documentado y benchmarks públicos.

## Limitaciones y advertencias

- El repositorio se declara a sí mismo como archivo histórico; las filas de conversión (0.5B, 7B, 14B, 32B, 72B) no son trabajos activos ni modelos publicados.
- No contiene un modelo completo en safetensors ni GGUF; los pesos son checkpoints `.pt` parciales, lo que impide un uso directo con llama.cpp, Ollama o TGI.
- No hay benchmarks publicados, por lo que no se puede afirmar que la atención HRR preserve la calidad de Qwen2.5.
- El soporte de idiomas se limita al inglés según la model card.
- La licencia MIT se aplica al repositorio, pero los pesos derivados de Qwen2.5 pueden estar sujetos a la licencia Apache 2.0 de Qwen con sus propias condiciones.
- La model card incluye referencias a servicios externos (aichat.fyi, qwencoin) y a circuitos embebidos en pesos; se trata de material promocional del autor y no de especificaciones técnicas verificadas.
- Riesgo de alucinación y sesgos: no evaluado; al no haber modelo completo ni evaluación, no existen datos sobre sesgos.
- El estado holográfico de tamano fijo puede perder información en secuencias muy largas; no se documenta la ventana efectiva ni la degradación con la longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/holo-llm-hrr-attention
- Repositorio relacionado DeepSeek-V4-Flash HRR: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr
- Repositorio relacionado Qwen3.5-9B: https://huggingface.co/staccs/lecore-qwen35-9b-assimilated
- Repositorio relacionado GPT-2 HRR: https://huggingface.co/staccs/lecore-hrr-gpt2
- Colección Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Space verificador de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Código fuente: https://github.com/staccdotsol/qwencoin
- Chat en navegador: https://aichat.fyi/?model=staccs/holo-llm-hrr-attention
