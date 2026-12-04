# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo de lenguaje de 999,89 millones de parámetros desarrollado por reaperdoesntknow, dentro del portafolio de Convergent Intelligence LLC (Research Division). Se trata de un modelo híbrido que fusiona a nivel de pesos dos arquitecturas distintas: el cuerpo y la MLP de Gemma-3 (1B) combinados con la atención y la cabeza de Qwen-3 (0.6B), realineados a la dimensión oculta de Gemma. No emplea adaptadores: la fusión es estructural, con proyecciones para alinear las dimensiones y un ajuste posterior mediante SFT.

El modelo parte de un checkpoint previo (Qemma-redux) al que se le incorpora un merge adicional con Qwen3-0.6B y escalado RoPE de tipo YaRN con ratio 1:1 respecto a `max_position_embeddings`. Sobre esa base se aplica un entrenamiento supervisado (SFT) orientado a seguir instrucciones y razonamiento paso a paso, usando Ultrachat-200k y MathInstruct. La variante GEI ("Gap Envelope Integral") se presenta como una formulación matemática del autor para medir saltos entre puntos de discontinuidad en funciones no diferenciables, enmarcada en su marco teórico Discrepancy Calculus (DISC).

Es relevante ahora por su enfoque poco habitual: en lugar de escalar parámetros, propone la fusión entre arquitecturas heterogéneas como vía para obtener un modelo conversacional pequeño (menos de 1B parámetros) con capacidades de razonamiento por pasos. Su licencia OSL-3.0 y su tamaño lo hacen desplegable en hardware muy modesto, aunque su validación empírica pública es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a 4×256 cabezas de Gemma |
| Parametros totales | 999.891.712 (≈1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; usa YaRN RoPE scaling con ratio 1:1 sobre `max_position_embeddings` |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; sin GGUF publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors |
| Tokenizador | Gemma-3 tokenizer y chat template (`chat_template.jinja`) |
| Framework | transformers, TRL 0.25.0, PyTorch 2.8.0, Transformers 4.57.1 |
| Modelo base | reaperdoesntknow/Qemma-redux |
| Tamano del repo | 8.0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido construido por fusión de pesos entre Gemma-3 (1B) y Qwen-3 (0.6B). El cuerpo y las capas MLP provienen de Gemma-3, mientras que el mecanismo de atención y la cabeza de salida se toman de Qwen-3, proyectados y alineados a la dimensión oculta de Gemma (1152). La atención Qwen se reagrupa a la configuración de 4 cabezas de 256 dimensiones de Gemma. Sobre el checkpoint previo (Qemma-redux) se aplica un merge adicional con Qwen3-0.6B y se añade escalado RoPE basado en YaRN con ratio 1:1 respecto a la longitud máxima de posiciones. La lógica de fusión se actualiza para permitir fusión por capas y realineamiento de embeddings posterior a la fusión.

El entrenamiento consiste en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda corta de post-fusión (8 pasos) para favorecer el realineamiento de embeddings, y finalmente unos 256 pasos de SFT con la mezcla de TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. No se documenta uso de RLHF ni DPO. El autor enmarca el trabajo en su marco Discrepancy Calculus (DISC), que interpreta las singularidades de entrenamiento (mesetas de pérdida, colapso de modos, olvido catastrófico) como señales estructurales, e introduce conceptos como el operador de discrepancia, los conjuntos de salto y el "ghost imprinting".

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat propia (`<|user|>` / `<|assistant|>`).
- Razonamiento paso a paso mediante SFT específico, con etiquetas think para estructurar la cadena de razonamiento.
- Seguimiento de instrucciones (instruction following) entrenado sobre Ultrachat-200k.
- Razonamiento matemático básico, reforzado con TIGER-Lab/MathInstruct.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: escalado YaRN RoPE; fusión por capas con realineamiento de embeddings; no se documenta visión ni audio.

## Casos de uso

- Asistente conversacional ligero en inglés: el modelo puede mantener diálogos multi-turno con la plantilla de chat de Gemma-3, adecuado para prototipos y demos donde el coste de inferencia debe ser mínimo (menos de 1B parámetros).
- Razonamiento paso a paso en entornos educativos: gracias al SFT con etiquetas think, puede generar explicaciones estructuradas de problemas matemáticos sencillos, útil para tutores automáticos de bajo coste.
- Investigación sobre fusión de modelos: sirve como caso de estudio reproducible de merge a nivel de pesos entre arquitecturas heterogéneas (Gemma + Qwen), con configuración documentada (26 capas, hidden 1152, MLP 6912, 4×256 cabezas).
- Fine-tuning adicional o RLHF: al ser un modelo pequeño y en safetensors, es viable como base para experimentos de SFT/DPO en una sola GPU consumer.
- Generación de texto en pipelines de CI/CD para pruebas: su reducido tamaño permite ejecutarlo en tests automatizados de integración de sistemas LLM sin depender de APIs externas.
- Despliegue en dispositivos con recursos limitados: con menos de 1B parámetros en bfloat16 (≈2 GB de pesos), puede ejecutarse en GPUs de gama media o incluso CPU para tareas de generación no crítica.
- Experimentación con escalado de contexto: el uso de YaRN RoPE permite probar extrapolación de longitud de contexto en un modelo pequeño, útil para investigación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bfloat16 (999,89 M parámetros × 2 bytes); alrededor de 1 GB en cuantización de 8 bits y unos 0,5-0,7 GB en 4 bits (estimación teórica, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas. También cabe en iGPU y CPU para inferencia lenta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas (GTX 1660 en adelante, con margen).
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repo). Para llama.cpp/Ollama sería necesario convertir los pesos a GGUF, ya que no se publica versión GGUF.
- Latencia y throughput estimados: no disponibles. Por tamaño, se espera throughput alto en GPU moderna (cientos de tokens por segundo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-GEI | ≈1B | no disponible (YaRN) | OSL-3.0 | Hugging Face, safetensors | Fusión híbrida Gemma-3 + Qwen-3, solo inglés |
| Gemma-3 1B | ≈1B | 32K (según familia Gemma-3) | Gemma Terms | Hugging Face, amplio ecosistema | Modelo base del cuerpo; soporte multilingüe amplio |
| Qwen3-0.6B | ≈0,6B | 32K (según familia Qwen3) | Apache 2.0 | Hugging Face, GGUF, vLLM | Modelo base de la atención; licencia permisiva |
| Qwen3-1.7B | ≈1,7B | 32K (según familia Qwen3) | Apache 2.0 | Hugging Face, amplio ecosistema | Alternativa de mayor tamaño con benchmarks publicados |

Nota: los datos de contexto y licencia de Gemma-3 y Qwen3 provienen del conocimiento general de esas familias; la model card de Qemma-GEI no aporta comparaciones cuantitativas.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor advierte que el modelo puede alucinar; no debe usarse para decisiones críticas de seguridad, médicas, legales o financieras.
- Idiomas: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Validación empírica escasa: sin benchmarks publicados, sin evaluación independiente y con solo 1 like y 1.950 descargas en el momento de la ficha; la calidad real del modelo no está verificada.
- Licencia OSL-3.0: licencia de tipo copyleft que impone obligaciones sobre obras derivadas y distribución; conviene revisar sus términos antes de uso comercial. Además, los pesos derivan de Gemma-3, cuyos términos de uso pueden imponer restricciones adicionales.
- Arquitectura no estándar: al ser una fusión híbrida con atención reagrupada, puede presentar incompatibilidades con herramientas de inferencia optimizadas (vLLM, llama.cpp) y requerir conversión manual.
- Contexto no especificado: aunque se aplica YaRN, no se documenta la longitud efectiva de contexto soportada ni su calidad en secuencias largas.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que dependan de function calling sin validación previa.
- Marco teórico propio: las afirmaciones sobre "Gap Envelope Integral" y Discrepancy Calculus no cuentan con validación por pares independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base (Qemma-redux): https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor / Convergent Intelligence LLC: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Dataset Ultrachat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
