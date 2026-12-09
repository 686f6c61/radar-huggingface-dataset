# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6

## Resumen
El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6` es un ajuste fino supervisado (SFT) mediante la librería TRL sobre una base identificada en el nombre como Qwen 3.5 de 2B parámetros, publicado por el usuario sanggusti en Hugging Face. El identificador sugiere un entrenamiento orientado a tareas de razonamiento matemático (GSM8K) con variantes de idioma y configuración experimental (`jv`, `s01c`, `language_medium`, `r6`), aunque la model card no documenta ninguno de estos detalles.

El repositorio contiene 1.881.825.088 parámetros en formato safetensors (3,9 GB), lo que confirma que se trata de un modelo denso de aproximadamente 1,9B parámetros, no de una arquitectura MoE. Está etiquetado con `qwen3_5_text`, `text-generation`, `conversational` y `endpoints_compatible`, lo que indica que es compatible con la inferencia estándar de transformers y con los endpoints de Hugging Face.

La relevancia de esta ficha es principalmente como referencia de un artefacto experimental: la model card es la plantilla autogenerada de Hugging Face sin rellenar, sin licencia declarada, sin idiomas especificados y sin resultados de evaluación. Cualquier uso en producción requiere validación propia y verificación de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.5, según tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (≈1,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización a GGUF/AWQ no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura corresponde a un transformer denso de la familia Qwen 3.5, según el tag `qwen3_5_text` del repositorio. El nombre del modelo indica un ajuste fino supervisado (SFT) con TRL sobre una base Qwen 3.5 de 2B, pero no se especifican ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo etapas de RLHF o DPO posteriores.

El identificador `gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6` sugiere un experimento de ajuste sobre GSM8K (problemas matemáticos de primaria) con variantes de idioma y una revisión `r6`, pero la model card no aporta información sobre hiperparámetros, precisión de entrenamiento (fp16, bf16, fp32) ni infraestructura utilizada. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de texto conversacional, según el tag `conversational`.
- Razonamiento matemático orientado a problemas tipo GSM8K, inferido del nombre del modelo (no verificado).
- Compatibilidad con la librería transformers y con endpoints compatibles de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el identificador menciona `language_medium`, sin más detalle).
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Evaluación de ajustes SFT sobre GSM8K: el modelo sirve como referencia para comparar recetas de fine-tuning matemático en modelos de ~2B, midiendo la mejora frente a la base Qwen 3.5 2B en problemas de aritmética de varios pasos.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 1,9B parámetros, puede desplegarse en entornos con recursos limitados para generar respuestas de chat, siempre que se valide su calidad previamente.
- Investigación en destilación y ajuste de modelos pequeños: útil para estudiar cómo se comporta un SFT con TRL sobre una base de 2B en tareas de razonamiento, comparando curvas de pérdida y resultados.
- Generación de datos sintéticos matemáticos: puede emplearse para producir borradores de soluciones a problemas de primaria que luego se filtren y verifiquen manualmente.
- Pruebas de integración con el ecosistema transformers: el repositorio es válido para validar pipelines de carga, tokenización y generación en entornos de CI.
- Benchmarking interno de infraestructura de inferencia: al ser pequeño, permite medir latencia y throughput en GPUs de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 5-6 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para fp16; A100 o H100 solo si se busca alto throughput.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB y superiores.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (compatibles con arquitecturas Qwen), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_...-qwen35-2b-sft-r6 | ≈1,9B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54B | 32K (típico) | Apache 2.0 | Hugging Face |
| Qwen 2.5 3B Instruct | 3,09B | 32K (típico) | Apache 2.0 (Qwen Research para 3B) | Hugging Face |
| SmolLM2 1.7B Instruct | 1,7B | 8K (típico) | Apache 2.0 | Hugging Face |

La comparación con modelos oficiales es aproximada: este repositorio es un ajuste experimental sin documentación, mientras que las alternativas citadas cuentan con model cards completas, evaluación publicada y licencias claras. No se dispone de datos de rendimiento del modelo evaluado para comparar en benchmarks.

## Limitaciones y advertencias
- La model card es la plantilla autogenerada sin rellenar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar la licencia de la base Qwen 3.5.
- Riesgo de alucinación elevado en tareas matemáticas si el ajuste SFT no fue validado; no hay benchmarks que lo respalden.
- Idiomas soportados no documentados; el uso en castellano no está garantizado.
- Longitud de contexto desconocida; no se debe asumir la ventana de la base Qwen 3.5 sin verificación.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El nombre sugiere un experimento concreto (`r6`, `s01c`) que puede corresponder a un checkpoint intermedio, no a una versión final.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversión propia.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6
- Paper citado en los tags (ML Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Documentación de TRL: https://huggingface.co/docs/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
