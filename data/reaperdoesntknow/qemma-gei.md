# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo híbrido experimental de generación de texto desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos arquitecturas distintas: el cuerpo MLP de Gemma-3 (1B) y la atención de Qwen-3 (0.6B), proyectadas y alineadas a la dimensión oculta de Gemma. No emplea adaptadores: la fusión es directa sobre los pesos, con un total de aproximadamente 999,9 millones de parámetros según los metadatos del Hub.

La variante GEI (Gap Envelope Integral) añade un segundo merge entre Qemma-redux y Qwen3-0.6B, junto con escalado de contexto basado en YaRN con ratio 1:1 respecto a `max_position_embeddings`. El modelo se ha afinado mediante SFT para seguimiento de instrucciones y razonamiento paso a paso, usando `HuggingFaceH4/ultrachat_200k` y `TIGER-Lab/MathInstruct`.

Su relevancia es principalmente investigadora: explora la fusión de pesos entre familias arquitectónicas heterogéneas (Gemma y Qwen) y forma parte del marco Discrepancy Calculus (DISC) del autor, un enfoque teórico-medida sobre las discontinuidades del entrenamiento. No es un modelo de producción y su licencia OSL-3.0 impone condiciones relevantes para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a 4×256 cabezas |
| Parámetros totales | 999.891.712 (~1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (usa YaRN con ratio 1:1 sobre `max_position_embeddings`; el valor base no se especifica) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (repo de 8,0 GB) |
| Tokenizador | Gemma-3 (con `chat_template.jinja`) |
| Librería | transformers (también etiquetado text-generation-inference y endpoints_compatible) |
| Modelo base | reaperdoesntknow/Qemma-redux |

## Arquitectura y entrenamiento

El modelo combina el cuerpo de Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) con mecanismos de atención de Qwen-3 (0.6B) reagrupados a la configuración de 4 cabezas de 256 dimensiones de Gemma. La fusión se realiza a nivel de pesos, sin adaptadores, con proyección y alineación posteriores al espacio oculto de Gemma. Sobre esta base se aplicó un segundo merge con Qwen3-0.6B y escalado de contexto YaRN. La lógica de fusión se actualizó para permitir fusión por capa y alineación de embeddings posterior a la fusión.

El entrenamiento consta de aproximadamente 512 pasos de warm-start sobre `HuggingFaceH4/ultrachat_200k`, una ronda breve posterior a la fusión de 8 pasos para favorecer la realineación de embeddings, y unos 256 pasos de SFT con `TIGER-Lab/MathInstruct` y `HuggingFaceH4/ultrachat_200k`. Se usó TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con plantilla de chat de Gemma-3 (etiquetas de rol `user`/`assistant`).
- Seguimiento de instrucciones y razonamiento paso a paso (SFT orientado a razonamiento secuencial, con etiquetas think en el prompt de ejemplo).
- Razonamiento matemático básico, reforzado con `TIGER-Lab/MathInstruct`.
- Conversación multi-turno en inglés (entrenado sobre `ultrachat_200k`).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible (no se documenta).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Visión, audio u otras modalidades: no disponibles (el tag es `gemma3_text`).
- Modo thinking: el prompt de ejemplo utiliza etiquetas think, pero no se documenta un modo de razonamiento explícito con presupuesto de tokens.

## Casos de uso

- Investigación sobre fusión de pesos entre arquitecturas heterogéneas: el modelo sirve como banco de pruebas para estudiar cómo se comporta la combinación de MLP de Gemma con atención de Qwen sin adaptadores, útil en líneas de investigación sobre model merging.
- Experimentos de escalado de contexto con YaRN: al aplicar YaRN 1:1 sobre `max_position_embeddings`, puede emplearse para evaluar la degradación de calidad al extender la ventana en modelos pequeños fusionados.
- Fine-tuning posterior (SFT/RLHF) como base de laboratorio: el autor lo declara explícitamente como uso previsto, por lo que encaja en pipelines de investigación que necesiten un backbone de ~1B en inglés con licencia permisiva para experimentación.
- Evaluación de seguimiento de instrucciones en inglés: con ~256 pasos de SFT sobre ultrachat y MathInstruct, es adecuado para medir la calidad de respuestas conversacionales en tareas sencillas de preguntas y respuestas.
- Estudio del marco Discrepancy Calculus (DISC): el modelo forma parte del portfolio del autor y puede usarse para reproducir o contrastar los conceptos de operador de discrepancia y conjuntos de salto descritos en su documentación.
- Prototipado de asistentes conversacionales en inglés de bajo coste: al tener ~1B parámetros y pesos safetensors, puede cargarse en GPU de consumo para demos y pruebas de integración con transformers antes de escalar a modelos mayores.
- Análisis de razonamiento matemático elemental: el entrenamiento con MathInstruct permite probar respuestas paso a paso en problemas aritméticos y algebraicos simples, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2 GB en bfloat16 para los ~1B parámetros, más overhead de activaciones y KV cache (el repo pesa 8,0 GB, lo que sugiere pesos en varios formatos o precisión superior; no se detalla).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; A100, H100 o RTX 4090 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 8 GB o más; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiquetado `endpoints_compatible`), y en principio llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se publican en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-GEI | ~1B | No disponible (YaRN 1:1) | OSL-3.0 | Hugging Face (2.192 descargas) | Fusión Gemma-3 + Qwen-3, SFT en inglés |
| Gemma-3 1B (Google) | ~1B | 32K (según documentación de Gemma-3) | Gemma Terms | Hugging Face | Base del cuerpo MLP; modelo oficial con benchmarks publicados |
| Qwen3-0.6B (Alibaba) | ~0.6B | 32K (según documentación de Qwen3) | Apache 2.0 | Hugging Face | Base de la atención; modelo oficial con benchmarks publicados |
| Qemma-redux | ~1B | No disponible | OSL-3.0 | Hugging Face | Versión anterior del mismo autor, base de esta variante |

Los datos de contexto de Gemma-3 y Qwen3-0.6B provienen de la documentación pública de sus respectivos autores y no de la información proporcionada en esta ficha; se incluyen como referencia comparativa.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor advierte que el modelo puede alucinar; no debe usarse en decisiones sanitarias, legales, financieras o de seguridad crítica.
- Idiomas: solo inglés según los metadatos; no hay soporte documentado para castellano ni otros idiomas.
- Licencia OSL-3.0: es una licencia de código abierto con cláusulas de reciprocidad y patentes; conviene revisar las obligaciones antes de uso comercial o distribución de derivados.
- Modelo experimental: la fusión de pesos entre arquitecturas distintas y el entrenamiento corto (~512 + 256 pasos) implican una calidad limitada y no comparable con modelos oficiales del mismo tamaño.
- Contexto: el valor exacto de `max_position_embeddings` no se documenta; el escalado YaRN 1:1 no garantiza calidad en ventanas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Soporte comunitario mínimo: 1 like y 2.192 descargas; no hay garantía de mantenimiento ni de compatibilidad futura con transformers.
- Tool calling y agentes: no documentados; no asumir su funcionamiento en producción.
- El modelo pertenece a un portfolio con documentación teórica propia (DISC) cuyas afirmaciones no han sido validadas de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base Qemma-redux: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor (Convergent Intelligence LLC: Research Division): https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
