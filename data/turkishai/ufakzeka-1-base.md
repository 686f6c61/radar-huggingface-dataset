# turkishai/ufakzeka-1-base

## Resumen

ufakzeka-1-base es un modelo de lenguaje en turco entrenado desde cero por ufak AI, con 151 millones de parámetros (182 millones contando los embeddings) y un contexto de 4.096 tokens. Es un checkpoint base sin ajuste de instrucciones, exportado como un `Qwen3ForCausalLM` estándar sin código personalizado, pensado para preentrenamiento continuado, fine-tuning e investigación.

El modelo se entrenó sobre 13.500 millones de tokens de texto con licencias abiertas (Apache 2.0, CC BY u ODC-BY), con un vocabulario de 40.960 tokens byte-level BPE entrenado específicamente para turco (1,77 tokens por palabra). Su relevancia radica en la eficiencia de escala: con una quinta parte de los parámetros de los modelos base en turco más habituales, queda a menos de tres puntos en HellaSwag-tr, ARC-easy-tr y XCOPA-tr, y supera a Qwen2.5-0.5B en todas las tareas evaluadas salvo Belebele. El proyecto completo, incluyendo preentrenamiento, post-entrenamiento, evaluación y publicación, costó menos de 300 dólares.

El repositorio `turkishai/ufakzeka-1-base` es un espejo comunitario del original `ufakai/ufakzeka-1-base`, al que solo se le añadieron notas de atribución y la documentación de licencia; los pesos no se modificaron.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Qwen3ForCausalLM`, con GQA, SwiGLU, RoPE theta 100k, QK-norm, embeddings atados y pre-RMSNorm |
| Parámetros totales | 151M (182.492.928 según los metadatos del Hub, incluyendo embeddings) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; el tamaño del repo de 0,4 GB es coherente con FP32/BF16 sin cuantizar) |
| Idiomas soportados | turco (tr); datos de matemáticas en inglés como componente del preentrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Detalles arquitectónicos adicionales: 24 capas, `d_model` de 768, 12 cabezas de atención con 4 cabezas KV (GQA), MLP SwiGLU de 2.048 y vocabulario de 40.960 tokens byte-level BPE con los dígitos separados individualmente.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con 24 capas, 768 de dimensión y atención con grouped-query attention (12 cabezas de consulta y 4 de clave/valor). Usa pre-RMSNorm, QK-norm, RoPE con theta de 100.000, embeddings atados entre entrada y salida y MLP SwiGLU de 2.048. El tokenizador es un BPE a nivel de byte entrenado sobre turco, con 1,77 tokens por palabra y dígitos separados uno a uno.

El preentrenamiento se hizo en tres fases, cada una con una H100:

1. 6.500 millones de tokens con Muon para matrices y AdamW para embeddings, esquema WSD (warmup-stable-decay), contexto de 2.000 tokens y una mezcla del 25 % de datos curados (wiki, PDF, sintético), 71 % web y 4 % matemáticas en inglés, con un annealing sobre una mezcla más curada en el último 15 %.
2. Preentrenamiento continuado con 5.500 millones de tokens y Muon con restricción de hiperbola, añadiendo un nivel de preguntas y respuestas renderizado y un annealing con énfasis en conocimiento.
3. Annealing final de 1.500 millones de tokens, eliminando el logit soft-cap, extendiendo el contexto a 4.096 y usando un 25 % de texto reciente (Wikipedia turca de agosto de 2026 y CommonCrawl 2026-30 y 2026-34).

Las fuentes de datos incluyen FineWeb2-HQ (turco), web turca de mogan, FinePDFs-edu, FineWiki, historias, web y matemáticas sintéticas de BILGE (TÜBİTAK), COSMOS sintético y FineMath en inglés. Se aplicaron deduplicación exacta y por URL, decontaminación con n-gramas de 13 tokens frente a todos los conjuntos de evaluación y enmascaramiento de datos personales (números de identidad turcos, IBAN, correo electrónico, teléfono).

El post-entrenamiento del modelo de chat derivado (no de este checkpoint base) consistió en SFT durante 3 épocas sobre 154.506 conversaciones, con replay del 15 % de tokens del texto de preentrenamiento para reducir el olvido. Se probaron tres variantes de DPO y todas degradaron la calidad conversacional a este tamaño, por lo que el modelo conversacional publicado es el checkpoint de SFT.

## Capacidades

- Continuación de texto en turco con fluidez gramatical alta (TurBLiMP de 92,4).
- Conocimiento de nivel enciclopédico hasta donde la capacidad de un modelo de 151M parámetros lo permite, con datos web y de Wikipedia turca hasta agosto de 2026.
- Modelado de lenguaje puro: este checkpoint base **no** está ajustado a instrucciones y no sigue peticiones.
- Punto de partida para preentrenamiento continuado y fine-tuning (SFT, DPO, LoRA).
- Base para tareas discriminativas mediante probabilidad logarítmica zero-shot (evaluaciones tipo test: HellaSwag, ARC, XCOPA, Belebele, TurkishMMLU).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponible en este checkpoint (son capacidades de un modelo ajustado, no de la base).
- Multilingüismo: solo turco como idioma de destino.

## Casos de uso

- Investigación en modelado de lenguaje para lenguas de recursos medios: permite estudiar el efecto del tamaño, la mezcla de datos y las técnicas de optimización (Muon, Hyperball) en un presupuesto de cómputo reducido, replicable con una sola GPU por fase.
- Ablaciones de tokenizadores turcos: un vocabulario BPE de 40.960 entradas con 1,77 tokens por palabra sirve como referencia controlada para medir el efecto del tokenizador frente a vocabularios multilingües en tareas turcas.
- Fine-tuning instructivo de bajo coste: el checkpoint base se puede ajustar con SFT para asistentes conversacionales ligeros en turco y desplegar en una sola GPU consumer; el autor documenta una receta de SFT de 154.506 conversaciones que sirve de plantilla.
- Evaluación de modelos por probabilidad logarítmica: la API de transformers con `AutoModelForCausalLM` permite usar el modelo como evaluador zero-shot en tareas de opción múltiple turcas sin necesidad de ajuste.
- Inferencia local en dispositivos con pocos recursos: con ~182M parámetros y pesos en safetensors, cabe en GPUs consumer y en CPU, útil para prototipos educativos en turco.
- Base para destilación: puede actuar como alumno o como fuente de logits en pipelines de destilación de modelos mayores hacia modelos turcos pequeños.
- Generación de datos sintéticos por continuación: al completar texto de forma fluida, puede usarse para ampliar corpus de entrenamiento en procesos supervisados por humanos.

## Benchmarks y rendimiento

Evaluación zero-shot por probabilidad logarítmica con `lm-evaluation-harness` 0.4.12 y ajustes idénticos para todos los modelos. Nivel de azar: HellaSwag, ARC y Belebele 25; XCOPA 50; TurBLiMP 50; TurkishMMLU 20.

| Modelo | Parámetros | HellaSwag-tr | ARC-c-tr | ARC-e-tr | XCOPA-tr | Belebele-tr | TurBLiMP | TurkishMMLU |
|---|---|---|---|---|---|---|---|---|
| asafaya/kanarya-750m | 750M | 37,8 | 26,5 | 41,4 | 61,2 | 23,4 | 95,3 | 16,2 |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | 35,3 | 25,4 | 40,4 | 60,6 | 22,4 | 98,2 | 19,0 |
| Qwen/Qwen2.5-0.5B | 494M | 29,2 | 23,6 | 28,6 | 54,6 | 29,9 | 70,0 | 18,2 |
| **ufakzeka-1-base** | 151M | 35,3 | 27,6 | 39,1 | 60,0 | 27,6 | 92,4 | 19,2 |

Con una quinta parte de los parámetros, ufakzeka-1-base se queda a menos de tres puntos de los dos modelos base turcos, cinco veces más grandes, en HellaSwag, ARC-easy y XCOPA; los supera en ARC-challenge y Belebele; y supera a Qwen2.5-0.5B en todas las tareas salvo Belebele. Su puntuación en TurBLiMP está por debajo de los dos modelos mayores, que vieran mucho más texto turco.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4 GB con pesos en FP32 y en torno a 0,35 GB en BF16, calculate a partir de los 182,5 M de parámetros y del tamaño de repositorio de 0,4 GB.
- GPU recomendadas: no hay requisitos específicos del autor; la arquitectura cabe con holgura en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) y en A100/H100, donde el cuello de botella será la latencia de kernel y no la memoria.
- Cabe en GPU consumer: sí, es un uso práctico habitual; también es viable en CPU gracias a los pocos cientos de MB de pesos, con velocidad inferior.
- Opciones de despliegue: transformers (librería, `AutoModelForCausalLM`), TGI (el repo tiene la etiqueta `text-generation-inference`), endpoints compatibles con el Hub, llama.cpp y Ollama si se convierte a GGUF. El autor no documenta una receta de llama.cpp ni archivos GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comparativa en benchmarks |
|---|---|---|---|---|---|
| ufakzeka-1-base | 151M (182M con embeddings) | 4.096 | Apache 2.0 | Hugging Face (espejo y original `ufakai/ufakzeka-1-base`) | Base de referencia de la tabla |
| asafaya/kanarya-750m | 750M | no disponible | no disponible | Hugging Face | Mejor TurBLiMP (95,3) y XCOPA (61,2); alcanzado o superado en ARC-c (26,5 frente a 27,6) y Belebele (23,4 frente a 27,6) |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | no disponible | no disponible | Hugging Face | Mejor TurBLiMP (98,2); mejor TurkishMMLU (19,0 frente a 19,2 del ufakzeka, prácticamente igual) |
| Qwen/Qwen2.5-0.5B | 494M | no disponible | no disponible | Hugging Face | Solamente gana en Belebele (29,9 frente a 27,6); pierde en el resto de tareas |

## Limitaciones y advertencias

- No está ajustado a instrucciones: no sigue peticiones, no mantiene roles y no tiene modo conversacional. Para chat hay que usar el modelo derivado del autor.
- Riesgo alto de alucinación en conocimientos factuales: la capacidad de almacenar conocimiento de un modelo de 151M es limitada, y el propio autor describe los conocimientos como de nivel enciclopédico "hasta donde el tamaño lo permite".
- Gramática inferior a modelos turcos mayores (TurBLiMP 92,4 frente a 95,3 y 98,2), porque vieron mucho más texto turco.
- Sesgos: no se documentan análisis demográficos ni de sesgo en la información disponible; los datos provienen de web, Wikipedia, PDF y corpus sintéticos, con los sesgos habituales de estos orígenes.
- Idioma: entrenamiento y evaluación centrados en turco; el único componente en inglés es una fracción de matemáticas. El rendimiento fuera del turco no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución; el espejo comunitario solo añade notas de atribución y conserva la licencia.
- Datos y fechas: los cortes de conocimiento declarados llegan a agosto de 2026, con mezcla de texto reciente en el annealing; la evaluación de contaminación se hizo con n-gramas de 13 tokens.
- Importante: el repositorio `turkishai/ufakzeka-1-base` es un espejo, no la fuente original; para citas, issues o esta actualizada conviene referirse a `ufakai/ufakzeka-1-base`.
- En producción, el uso de un modelo base requiere ajuste previo; la receta de SFT del autor (154.506 conversaciones, 3 épocas) y los resultados de evaluación del checkpoint publicado son la referencia disponible.

## Enlaces

- Modelo en Hugging Face (espejo): https://huggingface.co/turkishai/ufakzeka-1-base
- Modelo original: https://huggingface.co/ufakai/ufakzeka-1-base
- Revisión citada del original: https://huggingface.co/ufakai/ufakzeka-1-base/tree/7802cea54b36ec50b2f49dfd2e4a70675b59a151
- Informe técnico: https://arxiv.org/abs/2609.25081
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo conversacional derivado: https://huggingface.co/ufakai/ufakzeka-1
- Conjuntos de datos citados: https://huggingface.co/datasets/epfml/FineWeb2-HQ, https://huggingface.co/datasets/moganai/mogan-turkish-web, https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu, https://huggingface.co/datasets/HuggingFaceFW/finewiki, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/BILGEM-AI/BILGE-Synthetic-Stories, https://huggingface.co/datasets/BILGEM-AI/BILGE-Synthetic-Web, https://huggingface.co/datasets/BILGEM-AI/BILGE-Synthetic-Math, https://huggingface.co/datasets/Berkesule/COSMOS-Sentetic-Turkish-Corpus-2GB
- Modelos de comparación: https://huggingface.co/asafaya/kanarya-750m, https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-large, https://huggingface.co/Qwen/Qwen2.5-0.5B
