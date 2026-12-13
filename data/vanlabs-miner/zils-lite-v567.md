# vanlabs-miner/zils-lite-v567

## Resumen

zils-lite-v567 es un modelo de decisión de 0,85 mil millones de parámetros desarrollado por vanlabs-miner, construido como un ajuste fino del modelo base Qwen/Qwen3.5-0.8B. Se presenta como un "soup-pool body" dentro de un chasis denominado d3-lite, un formato de empaquetado propietario del autor que agrupa los pesos en BF16. El modelo está especializado en tareas de decisión con formato de examen (Zils exam format), un dominio muy concreto que sugiere aplicaciones de clasificación y elección entre opciones más que generación abierta de texto.

La relevancia de este lanzamiento es limitada y muy específica: se trata de un experimento de ajuste fino sobre un modelo pequeño, con cero descargas y cero interacciones en el momento de la consulta, lo que indica una adopción prácticamente nula. Su interés técnico reside en la metodología de construcción, basada en un "model soup" de tres ajustes finos completos con distintos seeds, agregados mediante media ponderada de los deltas de pesos, una técnica que busca mejorar la robustez y estabilidad del entrenamiento sin incrementar el coste de inferencia.

El modelo hereda la arquitectura y el contexto del Qwen3.5-0.8B, aunque la model card no detalla explícitamente ni la longitud de contexto ni la composición de los datos de entrenamiento más allá de los aproximadamente 513.000 ítems de decisión. No se han publicado resultados de benchmarks ni información sobre idiomas soportados, por lo que muchas especificaciones deben considerarse no disponibles a partir de la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros. Sobre esa base se aplicó un proceso de "soup-pool": se ejecutaron tres ajustes finos completos de los pesos del lenguaje con learning rate 1.5e-6 y seeds distintos, y el cambio promedio de esos tres ajustes se aplicó con un factor de 1.0 sobre el soup d3-lite del 23 de noviembre de 2026, cuyo único miembro era malkolm777/zils-lite-l22-correct-attn. Este enfoque de media de deltas (model soup) es una técnica de agregación de pesos que busca combinar la señal de varios entrenamientos independientes para reducir la varianza y mejorar la generalización.

Los datos de entrenamiento consisten en aproximadamente 513.000 ítems de decisión en formato de examen Zils, construidos exclusivamente a partir de splits TRAIN públicos con etiquetas gold. La función de pérdida es entropía cruzada con objetivos suaves (soft-target cross-entropy) más un anclaje KL de peso 1.0 respecto al modelo de partida, lo que limita la deriva de los pesos durante el ajuste. El autor declara explícitamente que no se usaron ítems escritos ni etiquetados por modelos cerrados, ni seeds de examen, ni splits de validación o test durante el entrenamiento. No se documenta el número total de tokens procesados ni la composición lingüística del dataset.

## Capacidades

- Generación de texto y decisión sobre ítems en formato de examen Zils, la tarea para la que fue entrenado de forma explícita.
- Clasificación y elección entre opciones, derivada del formato de examen con etiquetas gold.
- Herencia de las capacidades del modelo base Qwen3.5-0.8B, aunque el ajuste fino puede haber alterado o degradado parte de ellas; no se documenta el alcance de esta transferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación automática de exámenes tipo test: el modelo puede recibir un ítem con opciones y emitir una decisión, aprovechando que fue entrenado específicamente sobre 513.000 ítems con etiquetas gold en ese formato.
- Clasificación de respuestas en pipelines de corrección: dado un par pregunta-respuesta, el modelo puede puntuar o etiquetar la respuesta dentro de un sistema de evaluación educativa, siempre que el formato se ajuste al esquema Zils.
- Filtrado de candidatos en procesos de selección con pruebas de opción múltiple: el modelo puede priorizar respuestas correctas en baterías de preguntas estructuradas, reduciendo el coste de revisión manual.
- Generación de datos sintéticos de decisión controlados: al ser un modelo pequeño y con licencia Apache-2.0, puede usarse para producir borradores de ítems que luego se revisan y etiquetan manualmente, sin restricciones de uso comercial.
- Investigación sobre model soups: sirve como caso de estudio reproducible de agregación de deltas de pesos con anclaje KL, útil para estudiar estabilidad de ajustes finos pequeños.
- Despliegue en entornos con recursos limitados: con 0,85 mil millones de parámetros y pesos BF16, cabe en GPUs de consumo para tareas de clasificación de baja latencia, aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para los pesos (0,85 mil millones de parámetros a 2 bytes), más el overhead de activaciones y del runtime; en la práctica, entre 2 y 3 GB según la longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB para los pesos; en 4 bits, alrededor de 0,5 GB. Estas cuantizaciones no están publicadas por el autor y requerirían conversión manual.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 en contextos cortos; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en muchos casos sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente vLLM, llama.cpp u Ollama tras conversión a los formatos correspondientes; el autor no documenta compatibilidad con estos runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-v567 | 852.985.920 | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Ajuste fino especializado en decisiones formato Zils |
| Qwen/Qwen3.5-0.8B | ~0,8 mil millones | no disponible | no disponible | Hugging Face (modelo base) | Modelo generalista del que deriva; capacidades más amplias pero sin especialización en Zils |
| malkolm777/zils-lite-l22-correct-attn | no disponible | no disponible | no disponible | Hugging Face | Miembro único del soup de partida; predecesor directo en la cadena de construcción |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino sobre 513.000 ítems de decisión en formato Zils puede degradar capacidades generales del modelo base, como generación abierta o conversación.
- Cero adopción verificable: el modelo registra 0 descargas y 0 likes, sin evidencia de uso en producción ni validación externa.
- Ausencia de benchmarks: no hay métricas publicadas de precisión, robustez ni latencia, lo que impide estimar su calidad real frente al modelo base.
- Idiomas no documentados: se desconoce si el ajuste conserva el multilingüismo del Qwen3.5-0.8B o si lo ha reducido al dominio del dataset de entrenamiento.
- Riesgo de alucinación: al ser un modelo pequeño y ajustado en un dominio concreto, puede producir decisiones erróneas con alta confianza en ítems fuera de distribución.
- Sesgos: no documentados; el dataset proviene de splits TRAIN públicos con etiquetas gold, cuya composición y posibles sesgos no se detallan.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B, que no se especifica en la información disponible.
- Formato propietario: el chasis d3-lite y el "soup-pool" son convenciones del autor sin documentación pública sobre su compatibilidad con herramientas estándar.
- Fecha de creación futura: el repositorio figura creado el 15 de noviembre de 2026, lo que debe tenerse en cuenta al evaluar la madurez y el soporte del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanlabs-miner/zils-lite-v567
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Miembro del soup de partida: https://huggingface.co/malkolm777/zils-lite-l22-correct-attn
