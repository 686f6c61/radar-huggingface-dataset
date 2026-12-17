# ThakurLabsAI/RhythmTrace-Decision-Trajectory-Observer

## Resumen

RhythmTrace RDTO v0.6.4 (Decision-Trajectory Observer) es un instrumento de investigación experimental para interpretabilidad mecanicista, desarrollado por ThakurLabsAI. No es un modelo generativo en sí, sino un observador que consume activaciones internas de un modelo objetivo (`Qwen/Qwen2.5-1.5B-Instruct`) y estima, paso a paso durante la generación, una señal medible asociada a la preferencia del siguiente token: el margen `logit(A) - logit(B)`.

El observador emplea dinámicas de neuronas de disparo (leaky-integrate-and-fire, LIF) a múltiples escalas temporales para seguir cómo evoluciona esa señal a lo largo de la generación, tomando como entrada los estados ocultos de cinco capas seleccionadas del transformer (capas 0, 6, 13, 20 y 27, con tamaño oculto de 1536). El objetivo declarado es cubrir una brecha de observabilidad en investigación de seguridad de IA: estudiar la trayectoria interna de una decisión, no solo el texto final.

La relevancia actual es metodológica: propone una combinación concreta y reproducible (entrada de activaciones por capas, seguimiento temporal, dinámicas LIF multi-escala y evaluación con auditorías de activation patching) para analizar integración de evidencia, actualizaciones de decisión, sensibilidad a distractores y comparación de versiones de modelos. El autor lo presenta explícitamente como una vista previa de investigación, sin afirmar que detecte intenciones inseguras ni que certifique seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Observador con dinamicas de disparo (LIF) multi-escala sobre activaciones de un transformer (modelo objetivo: Qwen2.5-1.5B-Instruct) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los materiales originales de RhythmTrace en el repositorio, sujeta a `NOTICE` y terminos de terceros |
| Formato de pesos | no disponible (checkpoints en `model_repo/`) |

## Arquitectura y entrenamiento

RhythmTrace actúa como observador externo al modelo objetivo, no como sustituto. Durante la generación, captura los estados ocultos de las capas 0, 6, 13, 20 y 27 de `Qwen/Qwen2.5-1.5B-Instruct` (1536 dimensiones por capa) en cada paso de generación y los introduce en un observador de neuronas LIF con dinámicas rápidas y lentas. La salida es una estimación por paso (`margin_hat[t]`) del margen `logit(A) - logit(B)` del modelo objetivo, que se compara con la trayectoria de referencia calculada a partir de los logits reales.

El entrenamiento y la evaluación se realizaron sobre un benchmark sintético controlado incluido en el repositorio (`dataset_repo/`). El benchmark incorpora vistas emparejadas de cambio relevante y cambio irrelevante, además de auditorías de activation patching, para comprobar si el observador responde de forma selectiva a cambios significativos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. El autor indica que se reportan de forma transparente comparaciones con baselines más fuertes, pero los resultados numéricos no están disponibles en la información proporcionada.

## Capacidades

- Estimación paso a paso del margen `logit(A) - logit(B)` del modelo objetivo a partir de activaciones internas.
- Seguimiento temporal de una señal asociada a la decisión a lo largo de la generación.
- Procesamiento de activaciones de múltiples capas seleccionadas (0, 6, 13, 20, 27) con tamaño oculto 1536.
- Dinámicas LIF multi-escala (rápidas y lentas) para representar cambios a distintas escalas temporales.
- Soporte para experimentos de integración de evidencia, actualización de decisión y sensibilidad a distractores.
- Soporte para auditorías de activation patching e intervención sobre activaciones.
- No es un chatbot ni un modelo de generación de texto; no dispone de tool calling, capacidades de agente ni multilingües propias.
- No lee cadenas de pensamiento privadas ni reconstruye el razonamiento completo del modelo; solo rastrea una señal computacional estrechamente definida y observable.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el observador para registrar la evolución del margen A/B durante la generación y analizar en qué pasos cambia la preferencia del modelo ante nueva evidencia en el prompt.
- Auditoría de integración de evidencia: construir experimentos con vistas emparejadas de cambio relevante e irrelevante y medir si la trayectoria estimada responde de forma selectiva, gracias a las dinámicas LIF multi-escala que capturan cambios rápidos y lentos.
- Análisis de intervenciones: aplicar activation patching en las capas instrumentadas y comprobar si los cambios controlados en las activaciones producen cambios correspondientes en la trayectoria medida.
- Comparación de versiones de modelos: ejecutar el mismo benchmark sintético sobre dos checkpoints de Qwen2.5-1.5B-Instruct y comparar sus trayectorias internas aunque las respuestas finales coincidan.
- Investigación de seguridad de IA: diseñar experimentos controlados sobre dinámicas asociadas a rechazo, incertidumbre o conflicto de instrucciones, usando el observador como instrumento de medida, no como detector de intención.
- Estudio de sensibilidad a distractores: introducir perturbaciones irrelevantes en el contexto y cuantificar si la trayectoria de decisión se altera, lo que ayuda a caracterizar la robustez interna del modelo objetivo.
- Docencia y reproducción de experimentos: el paquete incluye implementación y checkpoints en `model_repo/` y el benchmark en `dataset_repo/`, lo que permite reproducir el protocolo en entornos de investigación con recursos moderados (modelo objetivo de 1.5B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el benchmark sintético incluye vistas emparejadas de cambio relevante e irrelevante y auditorías de activation patching, y que se reportan comparaciones con baselines más fuertes, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el modelo objetivo es Qwen2.5-1.5B-Instruct, que en precisión FP16 requiere aproximadamente 3-4 GB de VRAM para pesos, más overhead de activaciones y del observador.
- GPU recomendadas: no disponibles. Por el tamaño del modelo objetivo, cabría esperar ejecución en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), aunque el autor no lo confirma.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de 1.5B del modelo objetivo, pero no confirmado en la información disponible.
- Opciones de despliegue: no disponible. La model card indica `library_name: pytorch` y checkpoints en `model_repo/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (observadores de trayectorias de decisión basados en activaciones con dinámicas LIF). El propio autor señala que no afirma que ningún otro método de interpretabilidad o probing use activaciones internas o modelos temporales, pero no se aportan nombres ni cifras de alternativas.

## Limitaciones y advertencias

- Es una vista previa de investigación experimental (versión 0.6.4), no un producto listo para producción.
- No lee cadenas de pensamiento privadas, no revela pensamientos conscientes ni reconstruye el razonamiento completo del modelo; solo rastrea una señal computacional estrechamente definida.
- No detecta intención insegura ni certifica que un modelo sea seguro; las aplicaciones de seguridad son oportunidades de investigación, no capacidades demostradas.
- El entrenamiento y la evaluación se limitan a un benchmark sintético controlado con Qwen2.5-1.5B-Instruct; no hay evidencia de generalización a otros modelos, dominios o idiomas.
- No se dispone de datos sobre sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 se aplica a los materiales originales de RhythmTrace en el repositorio, sujeta a `NOTICE` y a términos de terceros; conviene revisar dichos términos antes de uso comercial.
- El repositorio aparece con tamaño de 0.0 GB y 0 descargas en la información de Hugging Face, lo que sugiere que los artefactos pueden no estar publicados o que la metadata está incompleta.
- No se especifican requisitos de hardware, latencia ni opciones de despliegue, lo que dificulta planificar su integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/ThakurLabsAI/RhythmTrace-Decision-Trajectory-Observer
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Implementación y checkpoints: `model_repo/` (dentro del repositorio de Hugging Face)
- Benchmark sintético: `dataset_repo/` (dentro del repositorio de Hugging Face)
