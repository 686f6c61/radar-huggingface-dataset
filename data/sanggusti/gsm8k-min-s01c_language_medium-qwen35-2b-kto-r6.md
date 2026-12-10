# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6

## Resumen
El modelo `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6` es un ajuste fino (fine-tuning) de un modelo de la familia Qwen 3.5, identificado por el tag de arquitectura `qwen3_5_text` y por el nombre del checkpoint, que apunta a una variante de 2B. Lo publica el usuario `sanggusti` en Hugging Face y se ha entrenado con la técnica KTO (Kahneman-Tversky Optimization) mediante la librería TRL. El nombre del repositorio sugiere que el ajuste se ha orientado al conjunto de datos GSM8K (problemas matemáticos de primaria) dentro de una campaña de experimentos etiquetada como `s01c_language_medium`.

El modelo cuenta con 1.881.825.088 parámetros reales (según los pesos en safetensors) y un tamaño de repositorio de 3,9 GB, lo que es coherente con un modelo de aproximadamente 2B parámetros en precisión de 16 bits. Es un modelo de generación de texto de tipo conversacional, empaquetado para `transformers` y con endpoints compatibles según sus tags. La relevancia de esta ficha es acotada: se trata de un checkpoint experimental de un autor individual, sin model card sustantiva, sin licencia declarada y sin resultados publicados, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

Al no existir información del autor sobre datos de entrenamiento, licencia o evaluación, esta ficha se construye a partir de los metadatos del Hub y del contenido del repositorio, marcando explícitamente como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tag `qwen3_5_text`); detalles exactos no disponibles |
| Parametros totales | 1.881.825.088 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento
La arquitectura declarada en los tags es `qwen3_5_text`, lo que indica que el modelo base pertenece a la familia Qwen 3.5 en su variante de texto. No se dispone de información sobre el número de capas, dimensión oculta, mecanismo de atención (estándar o lineal), ni sobre si incorpora innovaciones como decodificación especulativa o atención híbrida. El número de parámetros (≈1,88 mil millones) encaja con un modelo denso de tamaño 2B.

El ajuste se ha realizado con KTO, una técnica de optimización alineada por preferencias derivada de la familia de métodos tipo DPO, implementada en la librería TRL. El nombre del checkpoint (`gsm8k-min-s01c_language_medium`) sugiere un entrenamiento sobre GSM8K, probablemente en una variante "min" (subset reducido) y con un prompt o configuración de "language medium". No se han publicado hiperparámetros, número de tokens de entrenamiento, composición del dataset ni si hubo etapas previas de SFT. Toda esta información figura como "no disponible".

## Capacidades
- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matemático de tipo GSM8K, presumiblemente reforzado por el ajuste fino, aunque sin métricas publicadas que lo confirmen.
- Compatibilidad con `transformers` y con endpoints compatibles (tag `endpoints_compatible`), lo que facilita su despliegue mediante Inference Endpoints.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Experimentación académica con KTO: el modelo sirve como referencia para reproducir o comparar ajustes por preferencias sobre un base Qwen 3.5 de 2B, dado que el checkpoint está publicado con la configuración de TRL.
- Evaluación de razonamiento matemático: al estar ajustado sobre GSM8K, puede emplearse como baseline en pipelines de evaluación de aritmética de primaria, siempre que se validen sus respuestas con métricas propias.
- Prototipado de asistentes conversacionales ligeros: su tamaño (≈1,9B) permite ejecutarlo en una GPU de consumo para demos de chat multi-turno, aunque sin garantías de calidad por falta de benchmarks.
- Generación de datos sintéticos para destilación: puede usarse para producir pares pregunta-respuesta de matemáticas que luego se filtren y se utilicen en el entrenamiento de modelos mayores.
- Investigación sobre alineación: útil para estudiar el efecto de KTO frente a DPO/SFT en modelos pequeños y en tareas acotadas como GSM8K.
- Despliegue en entornos con recursos limitados: al caber en GPUs de 8-16 GB en fp16, puede integrarse en servicios internos de bajo coste para tareas de texto acotadas, previa validación de licencia y calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4 GB en fp16 (1,88B × 2 bytes) más overhead de activaciones y KV cache; en torno a 2-3 GB en cuantización de 8 bits y 1-2 GB en 4 bits, estimaciones teóricas no verificadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no publicados), y Inference Endpoints por el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6 | 1,88B | no disponible | no disponible | Hugging Face | Ajuste KTO experimental, sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k (tipico en la familia) | Apache 2.0 (familia Qwen) | Hugging Face, Ollama, vLLM | Base oficial con benchmarks publicados |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | 4k (tipico en variantes math) | Apache 2.0 | Hugging Face | Especializado en matemáticas, con evaluación publicada |
| SmolLM2-1.7B-Instruct | 1,7B | 8k | Apache 2.0 | Hugging Face | Alternativa ligera con benchmarks públicos |

La comparación es orientativa: los datos de los modelos alternativos provienen de sus model cards oficiales y no de la información proporcionada para este checkpoint. No se dispone de métricas del modelo evaluado para contrastar rendimiento.

## Limitaciones y advertencias
- Ausencia total de model card sustantiva: el autor no documenta datos, hiperparámetros ni evaluación, lo que impide validar el comportamiento del modelo.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor o tratar el modelo como no licenciado para producción.
- Riesgo elevado de alucinación y de errores aritméticos: el ajuste sobre GSM8K no garantiza corrección en problemas fuera de distribución.
- Idiomas soportados no disponibles: no se puede asegurar un rendimiento aceptable en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se debe asumir una ventana larga en aplicaciones multi-turno.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no es posible evaluar sesgos de género, culturales o políticos.
- Checkpoint experimental de un autor individual: recomienda validación propia antes de cualquier uso en producción y monitorización de la calidad de las respuestas.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6
- Paper de KTO (referenciado en los tags vía TRL): no disponible enlace directo en la información proporcionada
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact#compute
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentación de Transformers: https://huggingface.co/docs/transformers
