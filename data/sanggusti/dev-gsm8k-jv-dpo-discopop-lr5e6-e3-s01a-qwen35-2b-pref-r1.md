# sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo base Qwen 3.5 de 2B parámetros, desarrollado por el usuario sanggusti. Se trata de un checkpoint experimental entrenado con DPO (Direct Preference Optimization) sobre el dataset GSM8K, un conjunto de problemas matemáticos de nivel escolar. El nombre del modelo revela la configuración del entrenamiento: DPO con optimizador DiscoPOP, learning rate de 5e-6, 3 épocas y una semilla (s01a), con Qwen 3.5 2B como modelo base y la variante "pref-r1" como referencia.

El modelo tiene 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones) y se distribuye en formato safetensors para su uso con la librería transformers. La arquitectura declarada es qwen3_5_text, lo que indica que hereda la arquitectura de texto de la familia Qwen 3.5.

La relevancia de este modelo es limitada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (la existente es la plantilla automática de Hugging Face sin rellenar) y sin información sobre licencia, idiomas o datos de entrenamiento. Debe considerarse un artefacto experimental, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, según tag del Hub) |
| Parametros totales | 1.881.825.088 (≈1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5_text, la variante de texto de la familia Qwen 3.5, un transformer decoder-only. El checkpoint se ha obtenido mediante DPO (Direct Preference Optimization), una técnica de alineación que ajusta el modelo para preferir respuestas elegidas frente a rechazadas, usando el optimizador DiscoPOP. Los hiperparámetros visibles en el nombre del modelo indican un learning rate de 5e-6, 3 épocas de entrenamiento y una semilla concreta (s01a), con un modelo de referencia etiquetado como "pref-r1".

El dataset de entrenamiento es GSM8K, un conjunto de problemas matemáticos de nivel escolar, por lo que el ajuste está orientado a mejorar el razonamiento aritmético de pocos pasos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preferencias, ni si hubo etapas previas de SFT o RLHF adicionales. La model card no aporta detalles sobre la innovación técnica ni sobre el procedimiento exacto de generación de pares de preferencia.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está formateado para diálogo multi-turno.
- Razonamiento matemático de nivel escolar: el ajuste con DPO sobre GSM8K busca mejorar la resolución de problemas aritméticos de pocos pasos.
- Alineación por preferencias: el entrenamiento DPO busca favorecer respuestas preferidas por el anotador frente a alternativas rechazadas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse mediante la infraestructura de inferencia de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en alineación con DPO: el modelo sirve como punto de partida para reproducir o comparar experimentos de DPO con el optimizador DiscoPOP sobre un modelo base pequeño de 2B, útil en entornos académicos con recursos limitados.
- Evaluación de razonamiento aritmético: dado su ajuste sobre GSM8K, puede emplearse para medir la mejora en resolución de problemas matemáticos de primaria frente al modelo base Qwen 3.5 2B.
- Prototipado rápido en local: con 1,88B parámetros, el checkpoint cabe en GPUs de consumo con cuantización, lo que permite experimentar con pipelines de transformers sin infraestructura dedicada.
- Generación de texto conversacional de bajo coste: para demos y pruebas de integración en aplicaciones de chat donde no se requiera alta calidad ni garantías de producción.
- Estudio de hiperparámetros: el nombre del modelo codifica lr, épocas y semilla, lo que facilita el análisis comparativo dentro de una batería de experimentos del mismo autor.
- Base para posteriores ajustes: al ser un checkpoint intermedio, puede servir como inicialización para fine-tunings específicos en dominios matemáticos o educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,8 GB solo para pesos (1,88B × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 1,9 GB; en 4 bits, alrededor de 1 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: para fp16 sin cuantizar, una GPU con 8 GB o más (RTX 3070/4060 Ti, RTX 4090, A10, L4); para cuantización 4/8 bits, GPUs de 4-6 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, así como en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente vLLM, TGI o llama.cpp si se generan cuantizaciones GGUF (no publicadas). El tag endpoints_compatible sugiere despliegue en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1 | 1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 3.5 2B (modelo base) | ≈2B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54B | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 (según ficha oficial) | Hugging Face, ampliamente desplegado |
| Gemma 2 2B | 2,6B | 8.192 tokens (según ficha oficial de Google) | Gemma Terms of Use | Hugging Face, Ollama, etc. |

La comparativa con Qwen 2.5 1.5B y Gemma 2 2B se incluye como referencia de la misma categoría de tamaño; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Model card vacía: la información disponible es la plantilla automática de Hugging Face sin rellenar; no hay datos verificables sobre entrenamiento, datos o evaluación.
- Licencia no especificada: no se puede confirmar el uso comercial; debe contactarse con el autor o asumir la licencia del modelo base Qwen 3.5, que no se detalla.
- Cero tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Riesgo de alucinación: inherente a los modelos de 2B parámetros y no mitigado de forma documentada.
- Sesgos: no documentados; el ajuste sobre GSM8K puede sobreajustar el estilo de respuesta a problemas matemáticos y degradar otras capacidades.
- Limitaciones de contexto e idioma: no documentadas; el modelo base Qwen 3.5 tiene soporte multilingüe, pero el ajuste DPO podría haber alterado el comportamiento en idiomas distintos del inglés.
- Uso en producción: no recomendado sin evaluación previa, dado que es un checkpoint experimental de investigación.
- Fecha de creación anómala: la fecha indicada (2026-12-07) es futura respecto al momento habitual de consulta, lo que sugiere metadatos inconsistentes o un entorno de pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Paper de DPO (referenciado por la técnica): https://arxiv.org/abs/2305.18290
- Paper de DiscoPOP: https://arxiv.org/abs/2406.08414
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
