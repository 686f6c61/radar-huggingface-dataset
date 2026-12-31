# ScortexLabs/Taksimdelisi-Bilge-9B-HybridSNN

## Resumen

Taksimdelisi-Bilge-9B-HybridSNN es un modelo derivado de BILGEM-AI/Bilge-9B-base en el que los pesos se ejecutan mediante una red neuronal de impulsos (SNN, spiking neural network) en lugar de propagación convencional de activaciones por capas. Lo publica ScortexLabs (Baran Akyol, proyecto Synthetic Cortex) sobre el modelo base de TÜBİTAK BİLGEM, y su relevancia reside en que demuestra que un LLM de 9.000 millones de parámetros puede convertirse a un esquema de cómputo por impulsos con pérdida mínima, manteniendo 268 de las 269 preguntas de prueba que respondía el modelo original.

No hay reentrenamiento: los pesos del modelo base se almacenan en 8 bits y se añaden pasos de impulso, umbrales por neurona y una corriente de reposo. El resultado es un modelo híbrido con arquitectura base no detallada en la información disponible y unos 10,8 GB de tamaño de repositorio, frente a los 18 GB del original. Su objetivo es explorar cómputo neuromórfico en modelos de lenguaje, con soporte declarado de turco (tr) e inglés (en) y un 87 % de parámetros leídos por impulsos.

Es un modelo base que continúa texto, no un asistente conversacional. Exige código personalizado de transformers y no se carga en Ollama ni en LM Studio. La reducción de energía (cerca del 92 % en aritmética de pesos) es un cálculo teórico, no una medición, y en hardware convencional la inferencia es más lenta que un modelo de 8 bits estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Bilge-9B-base adaptado a cómputo por impulsos (SNN híbrida); softmax, normalización, puerta y capa de salida convencionales |
| Parametros totales | No disponible (el recuento del repositorio no está verificado) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 8 bits |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0, con modificaciones registradas) |
| Formato de pesos | safetensors, con requisito de código personalizado (trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo hereda los pesos de BILGEM-AI/Bilge-9B-base y sustituye el mecanismo de paso de activaciones numéricas por disparos de impulsos (+1 / -1) a lo largo de pasos temporales: las señales fuertes disparan antes y las débiles tarde. La conversión añade pasos de impulso, umbrales por neurona y una corriente de reposo, y almacena los pesos en 8 bits. El 87 % de los parámetros se estima que se leen mediante impulsos, y aproximadamente el 19 % de las neuronas permanecen silenciosas en cada palabra. No hubo entrenamiento ni ajuste posterior; solo cambia el modo de cómputo.

La ejecución es híbrida. Las capas de softmax, normalización, la puerta y la capa de salida operan de forma clásica. El modelo ofrece tres modos de control: registro de impulsos por capa (`record_spikes()`), bucle real impulso a impulso (`spike_loop = True`, con `early_leaving = False`), y modo de palabras silenciosas (`silent_words = True`) para textos largos. La energía aritmética declarada (índice 8 frente a 100 del original y 20 de la versión de 8 bits) es un cálculo, no una medición y no incluye memoria. No se mencionan datos de entrenamiento, composición del dataset ni métodos como RLHF o DPO: el modelo no fue entrenado por el autor de la conversión.

## Capacidades

- Generación de texto autoregresiva en modo base (continuación), no instruccional ni conversacional.
- Soporte multilingüe limitado a turco e inglés según la model card.
- Ejecución por impulsos: 87 % de parámetros leídos por spikes, con reporte por capa del porcentaje de neuronas activas y disparos por valor.
- Modo de bucle impulso a impulso real (más lento, misma salida) y modo de salida temprana de señales fuertes.
- Modo de palabras silenciosas para reducir activaciones en contextos largos.
- Conocimiento heredado del modelo base en preguntas de prueba (268 de 269 en preguntas nuevas).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; no disponibles.

## Casos de uso

- Investigación en cómputo neuromórfico: permite ejecutar un LLM real en un esquema de impulsos para medir precisión, dispersión de activaciones y comportamiento temporal frente al modelo base BILGEM-AI/Bilge-9B-base, con las métricas reportadas (perplejidad 25,12 frente a 24,15 del original).
- Desarrollo de modelos idiomáticos de turco: sirve como base para experimentos en turco con pesos de un modelo entrenado para tr/en, sin necesidad de reentrenar, aunque está orientado a continuación de texto más que a tareas de instrucción.
- Prototipos y pruebas en hardware neuromórfico o de memoria integrada: el modo de impulsos y los estados de umbral son aplicables a plataformas que ejecutan directement lógica de disparo, donde el ahorro energético calculado tiene sentido.
- Educación y divulgación técnica: permite mostrar de forma observables (histéresis, neuronas silenciosas, tiempos de disparo) cómo se comporta un modelo de lenguaje visto como red de neuronas de umbral.
- Optimización de despliegue en entornos restringidos de memoria: el repositorio ocupa 10,8 GB frente a 18 GB del original, lo que ayuda a reducir el uso de memoria de pesos aunque la velocidad sea menor en GPU convencional.
- Investigación sobre fusión de redes alternativas y transformer: el modo híbrido (capas de impulsos con softmax y normalización clásicas) permite evaluar qué capas admiten cómputo por impulsos sin degradar demasiado la perplejidad.
- Medición de dispersión de activaciones en contexto largo: con `silent_words = True` se puede estudiar el efecto de reduzir palabras activas en textos largos, útil para investigaciones sobre eficiencia de la atención.

## Benchmarks y rendimiento

Los datos de la model card comparan la versión SNN con el modelo original y con una cuantización de 8 bits del mismo (métricas declaradas por el autor, sobre sus propias pruebas internas):

| Metrica | Bilge original | Bilge 8-bit | Taksimdelisi-Bilge-9B-HybridSNN |
|---|---|---|---|
| Preguntas nuevas mantenidas | 269 | 268 | 268 |
| Preguntas antiguas mantenidas | 116 | 116 | 113 |
| Perplejidad (menor es mejor) | 24,15 | 24,05 | 25,12 |
| Energía aritmética (original = 100) | 100 | 20 | 8 |

También se indica que, al mantener los impulsos pero barajar su sincronización, la concordancia con Bilge cae del 86 % al 9 %, lo que el autor usa como evidencia de que los impulsos aportan información real. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 10,8 GB con pesos en 8 bits, pero no se detallan los requisitos exactos ni la memoria de estados de impulso.
- GPU recomendadas: no disponibles; el autor indica que en hardware convencional (CPU o GPU) la ejecución es más lenta que un modelo de 8 bits normal.
- Cabe en GPU de consumo: no disponible; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: solo transformers con `trust_remote_code=True` y `accelerate`. No abre en LM Studio ni en Ollama. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponibles; se advierte explícitamente de mayor lentitud frente a la versión de 8 bits en hardware estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo de computo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taksimdelisi-Bilge-9B-HybridSNN | No disponible (base 9B) | No disponible | Impulsos (híbrido SNN) con pesos 8-bit | Bilge Community License 1.0 | Transformers con código personalizado |
| BILGEM-AI/Bilge-9B-base | 9B (según nombre) | No disponible | Transformer convencional | Bilge Community License 1.0 | Transformers |
| Bilge-9B en versión 8-bit | 9B (según nombre) | No disponible | Transformer cuantizado a 8 bits | Bilge Community License 1.0 | No disponible |
| Alternativas SNN para LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos SNN de tamaño similar con datos publicados en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no responde instrucciones ni mantiene conversación; requiere token de inicio (`bos_token`) para generar texto correctamente.
- Riesgo de alucinación y sesgo: el autor advierte de que, como todo modelo de lenguaje, puede equivocarse o ser sesgado y que las respuestas importantes deben comprobarse.
- Contexto e idiomas limitados: solo se declaran turco e inglés; no hay información sobre ventana de contexto.
- Licencia restrictiva: Bilge Community License 1.0; es necesario revisar los términos antes de cualquier uso comercial. El modelo no está aprobado ni respaldado por TÜBİTAK ni por BİLGEM, y es un proyecto independiente.
- Rendimiento en producción: la ventaja energética es un cálculo teórico que no incluye memoria y solo se materializa en hardware neuromórfico o de memoria integrada; en CPU/GPU convencional la inferencia es más lenta que un modelo 8-bit estándar.
- Dependencia de código externo: exige `transformers` con `trust_remote_code=True`, lo que implica ejecutar código del repositorio y no es compatible con Ollama ni LM Studio.
- Pequeña pérdida de conocimiento observada: 268 de 269 preguntas nuevas y 113 de 116 antiguas, y perplejidad superior (25,12 frente a 24,15).
- Sin benchmarks estándar: las métricas publicadas son pruebas internas del autor y no comparaciones con terceiros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScortexLabs/Taksimdelisi-Bilge-9B-HybridSNN
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio de código, pruebas y resultados: https://github.com/SyntheticCortex-Op-Sci-Test/Taksimdelisi-Bilge-9B-HybridSNN
- Informe en inglés (PDF, incluido en el repositorio): Bilge-9B-SNN_Report_EN_Baran-Akyol.pdf
- Informe en turco (PDF, incluido en el repositorio): Bilge-9B-SNN_Rapor_TR_Baran-Akyol.pdf
- Licencia Bilge: https://bilge.gov.tr/license
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/baranakyol
- Synthetic Cortex: https://syntheticcortex.dev
- Generation Network: https://generationnetwork.app
- Vídeo de introducción (en turco): https://www.youtube.com/watch?v=RGDxVojoVlc
