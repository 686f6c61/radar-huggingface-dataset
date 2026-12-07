# sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación publicado en Hugging Face por el usuario `sanggusti`. Se trata de un ajuste fino por DPO (Direct Preference Optimization) sobre una base Qwen 3.5 de aproximadamente 2 000 millones de parámetros, según se deduce del identificador del repositorio (`qwen35-2b`) y del tag de arquitectura `qwen3_5_text`. El modelo cuenta con 1 881 825 088 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 3,9 GB.

El nombre del checkpoint revela el propósito experimental: entrenamiento sobre una variante mínima del dataset GSM8K (`dev-gsm8k-min`), con DPO (`dpo`), preferencias generadas mediante el método `discopop`, tasa de aprendizaje 5e-6 (`lr5e6`), 3 épocas (`e3`), semilla 01a (`s01a`) y un modelo de referencia `pref-r1`. Es, por tanto, un artefacto de ablación o barrido de hiperparámetros más que un modelo listo para producción.

La relevancia es limitada fuera del contexto de investigación: no hay model card sustantiva (la existente es la plantilla automática de Hugging Face sin rellenar), cero descargas, cero likes y ausencia de datos sobre licencia, idiomas o evaluación. Resulta útil únicamente como referencia para reproducir experimentos de DPO sobre bases Qwen pequeñas en tareas de razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1 881 825 088 (~1,88 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Tipo de ajuste | DPO (Direct Preference Optimization) sobre base Qwen 3.5 2B |
| Dataset de entrenamiento | variante mínima de GSM8K (según identificador) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parámetros. No se dispone de información publicada sobre número de capas, dimensión oculta, cabezas de atención, tipo de atención (estándar, GQA o lineal) ni longitud de contexto nativa. El tag `qwen3_5_text` sugiere que se trata de la torre de texto de un modelo multimodal de la familia Qwen 3.5, pero este extremo no está confirmado en la información disponible.

El entrenamiento consiste en un ajuste por DPO, técnica de optimización de preferencias que ajusta el modelo para aumentar la probabilidad de respuestas preferidas frente a rechazadas sin necesidad de un reward model explícito. El identificador indica que las preferencias se generaron con un método denominado `discopop` sobre una versión mínima del dataset GSM8K, con tasa de aprendizaje 5e-6, 3 épocas y semilla 01a. No se especifican el número de pasos, el tamaño de lote, el beta de DPO, la composición exacta del dataset de preferencias ni si hubo etapas previas de SFT. La model card no aporta detalles técnicos adicionales.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matemático de nivel escolar, orientado por el ajuste sobre GSM8K.
- Alineación por preferencias mediante DPO, lo que en teoría reduce respuestas no deseadas en el dominio entrenado.
- Compatibilidad con la librería `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Capacidad de seguir instrucciones generales: no verificada; el ajuste está acotado al dominio GSM8K.

## Casos de uso

- Reproducción de experimentos de DPO: sirve como checkpoint de referencia para comparar barridos de hiperparámetros (learning rate, épocas, semilla) sobre una base Qwen 3.5 2B en tareas de matemáticas.
- Ablación de métodos de generación de preferencias: permite contrastar `discopop` frente a otras estrategias de construcción de pares preferido/rechazado en GSM8K.
- Estudio académico de alineación en modelos pequeños: útil para analizar cómo DPO afecta a un modelo de ~2 B en un dominio acotado.
- Evaluación comparativa de checkpoints intermedios: al ser un artefacto de barrido, puede integrarse en pipelines de evaluación automática de razonamiento aritmético.
- Base para ajustes posteriores: punto de partida para SFT o RLHF adicional en dominios matemáticos o de razonamiento.
- Docencia y formación: ejemplo práctico de cómo se nombra y publica un checkpoint experimental de DPO en Hugging Face.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dado que no hay evidencia de capacidades generales ni de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 5 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2 GB para pesos; en 4 bits: ~1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10). Para cuantización 4 bits, cabe en GPUs de 4-6 GB (GTX 1650 Super, RTX 3050).
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo), vLLM y TGI (previa conversión a formatos compatibles), llama.cpp/Ollama (requiere generar GGUF, no publicado).
- Latencia y throughput estimados: no disponibles. Para un modelo de ~2 B en una RTX 4090 en fp16 se puede esperar un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` | ~1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint experimental de DPO |
| Qwen 2.5 1.5B Instruct | ~1,5 B | 32 768 tokens (nativo) | Apache 2.0 | Hugging Face, ampliamente usado | Base generalista con instrucciones |
| Qwen 2.5 3B Instruct | ~3 B | 32 768 tokens (nativo) | Apache 2.0 (variantes) | Hugging Face | Alternativa de mayor tamaño |
| SmolLM2 1.7B Instruct | ~1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face | Modelo pequeño alineado |

La comparación con Qwen 2.5 se ofrece como referencia de la familia, ya que no se dispone de datos verificados sobre la base Qwen 3.5 2B utilizada. No hay benchmarks publicados para el checkpoint evaluado, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: la publicada es la plantilla automática de Hugging Face sin rellenar, con múltiples campos `[More Information Needed]`.
- Licencia no especificada: no se puede garantizar el uso comercial; debe contactarse con el autor o verificar la licencia de la base Qwen 3.5 subyacente.
- Idiomas no declarados: se desconoce si conserva el multilingüismo de la base o si el ajuste lo ha degradado.
- Contexto no documentado: no se conoce la ventana máxima efectiva.
- Riesgo elevado de alucinación y de sobreajuste al dominio GSM8K: el ajuste DPO sobre una variante mínima del dataset puede degradar capacidades generales (olvido catastrófico).
- Sin evaluación publicada: no hay métricas de exactitud en GSM8K ni en otros benchmarks, por lo que no se puede afirmar que el ajuste haya mejorado al modelo base.
- Cero descargas y cero likes: no hay evidencia de uso ni de validación por la comunidad.
- No apto para producción: es un artefacto de investigación sin garantías de robustez, seguridad ni sesgo controlado.
- Nombre del repositorio muy específico (hiperparámetros y semilla): confirma que es un checkpoint de barrido, no un modelo final.
- Posible dependencia de versiones concretas de `transformers` y `trl` para cargar correctamente el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Paper de DPO (referencia del método): https://arxiv.org/abs/2305.18290
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML CO2: https://mlco2.github.io/impact
- Documentación de TRL (DPO): https://huggingface.co/docs/trl/dpo_trainer
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
