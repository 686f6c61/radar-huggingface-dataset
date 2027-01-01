# sharmaram25/miniature-llm

## Resumen

Miniature LLM es un modelo de lenguaje de tipo decoder-only Transformer escrito desde cero en PyTorch (sin usar la librería `transformers`), desarrollado por el usuario de Hugging Face sharmaram25. Con 14,56 millones de parámetros, ha sido entrenado exclusivamente sobre el conjunto de datos sintético TinyStories (229,4 millones de tokens) con el objetivo de generar cuentos infantiles cortos en inglés.

El modelo es relevante como ejercicio educativo y de referencia para quienes quieren entender el pipeline completo de entrenamiento de un LLM (tokenizador BPE byte-level propio, arquitectura con GQA, RoPE, SwiGLU, RMSNorm y QK-Norm, y entrenamiento completo en una GPU de portátil RTX 3050 en menos de una hora). También sirve como base para experimentos de decodificación, cuantización y despliegue en entornos con recursos muy limitados.

No es un modelo de propósito general: no tiene conocimiento del mundo, no sigue instrucciones y su seguimiento de entidades en historias largas es débil, tal y como reconoce el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (8 capas, d_model 384, 8 query heads / 4 KV heads con GQA, RoPE, SwiGLU, RMSNorm, QK-Norm, embeddings atados) |
| Parametros totales | 14,56 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en PyTorch, `best.pt`) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`best.pt`); el tamaño del repositorio es de 0,1 GB |

Datos adicionales: tokenizador byte-level BPE propio con vocabulario de 4096 tokens; 229,4 millones de tokens de entrenamiento; 57,8 minutos de entrenamiento en una NVIDIA GeForce RTX 3050 Laptop GPU con un pico de 1526 MB de VRAM.

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only estándar de 8 capas con dimensión de modelo 384. Incorpora Grouped Query Attention (8 cabezas de consulta y 4 de clave/valor), embeddings rotatorios (RoPE) para la posición, activación SwiGLU en la capa feed-forward, RMSNorm como normalización y QK-Norm para estabilizar la atención. Los embeddings de entrada y salida están atados. El tokenizador es un BPE byte-level entrenado desde cero con 4096 tokens de vocabulario.

El entrenamiento se realizó exclusivamente con el dataset TinyStories, que contiene historias infantiles sintéticas generadas por un modelo grande y validadas para mantener coherencia y vocabulario simple. Se consumieron 229,4 millones de tokens en 57,8 minutos sobre una RTX 3050 Laptop, con un pico de VRAM de 1526 MB. No se indica en la información disponible si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; los tags y la model card sugieren un entrenamiento puramente autoregresivo sobre texto.

## Capacidades

- Generacion de texto en ingles: cuentos infantiles cortos y coherentes dentro de su dominio de entrenamiento.
- Continuacion de prompts narrativos (por ejemplo, "Once upon a time") hasta 200 nuevos tokens o más, con control de temperatura.
- Capacidad limitada de seguimiento de personajes y entidades en historias de poca longitud gracias al contexto de 512 tokens.
- No se menciona soporte de tool calling ni de function calling.
- No se menciona soporte de agentes ni de razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No dispone de modo de pensamiento (etiquetas think), visión, audio ni otras capacidades multimodales.
- No sigue instrucciones generales.

## Casos de uso

- Generacion de cuentos infantiles: el modelo genera historias cortas en ingles a partir de un prompt narrativo. Es adecuado para demos educativas y prototipos de aplicaciones de cuentacuentos.
- Ensenanza de arquitecturas Transformer: al estar implementado desde cero en PyTorch, sirve para que desarrolladores y estudiantes inspeccionen una implementación completa de GQA, RoPE, SwiGLU y QK-Norm en un modelo de 14,56 M de parámetros.
- Experimentos de tokenizacion: el tokenizador BPE byte-level de 4096 tokens permite investigar el impacto del tamaño del vocabulario en modelos muy pequeños.
- Banchmarking academico de modelos pequenos: puede usarse como línea base para comparar técnicas de entrenamiento, inicializacion, scheduling de learning rate y arquitecturas alternativas en el regimen TinyStories.
- Pruebas de despliegue en hardware minimo: con 14,56 M de parámetros y pesos en `best.pt`, se puede ejecutar en CPU y en GPU de portátil para validar pipelines de inferencia personalizados sin `transformers`.
- Prototipos de investigacion sobre decodificacion: el código de generacion (temperatura, número de tokens nuevos) facilita probar estrategias de muestreo y su efecto en la coherencia narrativa.
- Fine-tuning didactico: la licencia MIT y el tamaño reducido permiten reentrenar o ajustar el modelo en datasets reducidos para practicar pipelines de entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el entrenamiento consumió un pico de 1526 MB en una RTX 3050 Laptop; en inferencia, con pesos en precisión completa (14,56 M de parámetros, unos 58 MB), el consumo es muy inferior y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; también puede ejecutarse en CPU. El entrenamiento de referencia se realizó en una NVIDIA GeForce RTX 3050 Laptop GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en Apple Silicon.
- Opciones de despliegue: el checkpoint usa código custom del repositorio de GitHub (`src.inference.generate.load_for_inference`), no `transformers`. No se documenta integración con vLLM, llama.cpp, Ollama o TGI. Se puede llamar desde Python con `huggingface_hub.hf_hub_download`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (14,56 M de parámetros), se espera una generación muy rápida incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Miniature LLM (sharmaram25) | 14,56 M | 512 tokens | en | MIT | Hugging Face, repo GitHub y demo en Spaces |
| TinyStories 1M-param | no disponible en la informacion | no disponible | en | MIT (dataset) | No disponible |
| GPT-2 small | 124 M | 1024 tokens | en | MIT | Hugging Face (`openai-community/gpt2`) |
| SmolLM-135M | 135 M | no disponible | en | Apache 2.0 | Hugging Face |

La comparativa se ofrece a modo orientativo: Miniature LLM es entre 8 y 10 veces más pequeño que GPT-2 small y SmolLM-135M, y fue entrenado solo en TinyStories, por lo que su dominio es mucho más estrecho. No se dispone de datos de benchmarks en la información proporcionada para comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con historias infantiles sintéticas, el vocabulario y los patrones narrativos están sesgados hacia ese registro; no representa el lenguaje general.
- Riesgo de alucinacion: no tiene conocimiento del mundo; cualquier afirmación sobre hechos reales será inventada. No debe usarse para preguntas factuales.
- Limitaciones de contexto: 512 tokens, suficiente solo para historias muy cortas; el seguimiento de entidades en textos largos es débil, según el propio autor.
- Idioma: solo ingles; no garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: MIT, permite uso comercial, aunque su utilidad en producción es muy limitada por las razones anteriores.
- Caveats de produccion: no sigue instrucciones, no dispone de tool calling ni de modo de razonamiento, y no tiene integración estándar con `transformers` (se necesita el código del repositorio de GitHub). El número de descargas y de likes es cero, lo que sugiere que no ha sido validado por la comunidad.
- El repositorio está catalogado como creado y actualizado el mismo día (2027-01-01), lo que indica que es un lanzamiento muy reciente y sin histórico de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/sharmaram25/miniature-llm
- Demo en Spaces: https://huggingface.co/spaces/sharmaram25/miniature-llm-demo
- Codigo fuente: https://github.com/sharmaram25/Miniature-LLM
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
