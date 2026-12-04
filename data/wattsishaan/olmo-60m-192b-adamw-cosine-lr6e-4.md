# WattsIshaan/OLMo-60m-192B-adamw-cosine-lr6e-4

## Resumen

OLMo-60m-192B-adamw-cosine-lr6e-4 es un checkpoint de investigación del modelo OLMo de 60 millones de parámetros, publicado por Ishaan Watts en el contexto del paper "Sharpness-Aware Pretraining Mitigates Catastrophic Forgetting" (ICML 2026). No se trata de un modelo pensado para uso en producción, sino de una pieza de un estudio académico sobre olvido catastrófico durante el preentrenamiento: el checkpoint sirve como referencia base (entrenado con AdamW, schedule coseno y LR pico 6e-4) frente al que se comparan variantes con técnicas de sharpness-aware minimization.

El modelo se ha preentrenado sobre 192 mil millones de tokens del dataset DCLM, un corpus web filtrado de forma agresiva que se ha convertido en el estándar de facto para reproducir recetas de preentrenamiento abiertas. La relevancia de esta ficha es acotada: el interés está en la receta de entrenamiento y en su papel como baseline experimental, no en sus capacidades de generación, que a 60M de parámetros son muy limitadas.

La licencia es CC-BY-4.0, lo que permite uso y redistribución con atribución, pero conviene subrayar que no se han publicado especificaciones de contexto, idiomas ni pipeline de inferencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo); detalles de capas y dimensiones no disponibles |
| Parametros totales | 60 millones (aproximado, según nombre del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos presumiblemente en precisión completa; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 1,6 GB; no se especifica safetensors ni bin) |

## Arquitectura y entrenamiento

El checkpoint pertenece a la familia OLMo, que emplea una arquitectura transformer decoder-only estándar con normalización y atención causal convencionales. El autor no detalla en la model card el número de capas, dimensión oculta, cabezas de atención ni el tokenizador utilizado, por lo que esos datos deben consultarse en el paper asociado o en los repositorios de OLMo. El tamaño de 60M de parámetros sitúa al modelo en la gama de los "tiny models" usados para experimentos controlados de scaling y dinámica de entrenamiento.

El entrenamiento se realizó con el optimizador AdamW, un schedule de learning rate coseno y un pico de 6e-4, sobre 192 mil millones de tokens extraídos de DCLM. Esta combinación (AdamW + coseno + LR 6e-4) es la configuración de referencia del estudio; el paper investiga si sustituirla por variantes con sharpness-aware minimization reduce el olvido catastrófico de capacidades previas. No se documentan fases de RLHF, DPO ni ajuste fino instructivo: es un checkpoint puramente preentrenado. Tampoco se indican innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño de 60M de parámetros.
- Modelado de lenguaje y continuación de texto; útil como sujeto de experimentos de preentrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no se especifican idiomas).
- Sin modo thinking, visión, audio ni capacidades multimodales.
- No es un modelo instructivo: no sigue instrucciones de forma fiable sin ajuste posterior.

## Casos de uso

- Reproducción de experimentos de olvido catastrófico: sirve como baseline AdamW frente a variantes con sharpness-aware minimization, cargando el checkpoint y midiendo la degradación en tareas retenidas.
- Estudio de dinámicas de learning rate: permite analizar el efecto del schedule coseno con pico 6e-4 sobre 192B tokens en un modelo pequeño y barato de entrenar.
- Investigación de scaling laws en miniatura: al ser un modelo de 60M entrenado con una receta documentada, se puede usar para calibrar predicciones de modelos mayores.
- Ajuste fino educativo: su tamaño permite entrenar en una sola GPU consumer para cursos y tutoriales de preentrenamiento y fine-tuning.
- Pruebas de infraestructura de entrenamiento: útil para validar pipelines de datos DCLM, tokenización y checkpoints en entornos pequeños antes de escalar.
- Generación de texto de bajo coste en entornos embebidos o de prototipado, siempre que se acepte una calidad limitada y se realice un ajuste específico a la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 240 MB de pesos (60M × 4 bytes) más overhead de activaciones; en fp16/bf16, unos 120 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el cuello de botella no es la memoria sino la falta de un pipeline de inferencia documentado.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al no publicarse formato GGUF, sería necesario convertir los pesos manualmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OLMo-60m-192B-adamw-cosine-lr6e-4 | 60M | no disponible | CC-BY-4.0 | Hugging Face | Baseline de investigación del paper ICML 2026 |
| OLMo-1B (AllenAI) | 1B | 2k tokens (versión original) | Apache 2.0 | Hugging Face | Modelo abierto de la misma familia, con datos y receta publicados |
| Pythia-70M (EleutherAI) | 70M | 2k tokens | Apache 2.0 | Hugging Face | Suite de modelos pequeños para investigación de entrenamiento |
| TinyLlama-1.1B | 1.1B | 2k tokens | Apache 2.0 | Hugging Face | Modelo pequeño instructivo, orientado a uso práctico |

La comparación es aproximada: el checkpoint de Watts es un artefacto de investigación sin documentación de contexto ni de evaluación, mientras que las alternativas cuentan con suites de benchmarks y tooling de inferencia.

## Limitaciones y advertencias

- Modelo de 60M de parámetros: la calidad de generación será muy inferior a la de modelos de 1B o superiores; no es apto para producción sin ajuste y evaluación.
- No es un modelo instructivo: no sigue instrucciones ni mantiene diálogos multi-turno de forma fiable.
- Riesgo elevado de alucinación y de generar texto incoherente en contextos largos o dominios especializados.
- Sesgos conocidos: no documentados, pero al entrenarse sobre DCLM (corpus web) es probable que reproduzca sesgos presentes en la web.
- Idiomas soportados no especificados; probablemente el inglés domine el corpus DCLM.
- Longitud de contexto no disponible, lo que impide planificar su uso en tareas que requieran ventanas amplias.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- Sin formato GGUF ni integración con runtimes de inferencia: requiere trabajo de conversión y carga manual.
- Al ser un checkpoint de investigación, puede quedar obsoleto o eliminado sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/WattsIshaan/OLMo-60m-192B-adamw-cosine-lr6e-4
- Paper: https://arxiv.org/abs/2605.02105
- Dataset DCLM: no disponible en la información proporcionada
- Repositorio de OLMo (AllenAI): no disponible en la información proporcionada
