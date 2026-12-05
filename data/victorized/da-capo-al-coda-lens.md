# Victorized/da-capo-al-coda-lens

## Resumen

Da Capo al Coda spelling lens es un artefacto de interpretabilidad publicado por el equipo Da Capo al Coda (bajo la cuenta de Hugging Face Victorized). No es un modelo generativo, sino un conjunto de pesos de lectura (readout weights) ajustados sobre las activaciones internas de un modelo denominado Inkling 2 Mini, con el objetivo de predecir características ortográficas a partir de la activación de un único token. El artefacto se entrenó con 10.500 contextos de final de palabra que combinan palabras correctas y errores ortográficos sintéticos, y emplea conjuntos separados de palabras objetivo para calibrar el peso de mezcla y evaluar la generalización.

El componente principal son dos mapas ridge (visitas 11 y 35 del modelo) que proyectan una activación hacia características ortográficas fijas de 256 dimensiones. La predicción final combina la similitud coseno con esas características fijas y las puntuaciones nativas centradas del vocabulario de Inkling en la misma posición y visita, estandarizadas sobre 56.887 formas de token elegibles, con pesos de 0,4 y 0,6 respectivamente. El artefacto incluye además los índices de vocabulario correspondientes y las características ortográficas fijas.

La relevancia es acotada pero específica: se trata de una herramienta de investigación para estudiar cómo un modelo concreto codifica información ortográfica en estados intermedios, no de un modelo desplegable en producción. El repositorio tiene 0 GB de tamaño registrado, 0 descargas y 0 likes, y la model card incluye además un artefacto secundario experimental de lectura factual (paired factual readout) que no forma parte del release ortográfico original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas ridge lineales (readout) sobre activaciones de Inkling 2 Mini; el modelo base no se especifica |
| Parametros totales | no disponible (el artefacto contiene dos mapas afines entrenados, no un modelo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto de pesos de lectura, no pensado para cuantizacion) |
| Idiomas soportados | no disponible (la model card no declara idiomas; los datos de entrenamiento son contextos de final de palabra en inglés presumiblemente, sin confirmar) |
| Licencia | MIT |
| Formato de pesos | no disponible (la model card no especifica safetensors ni GGUF; el tamaño del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

El artefacto no es un transformer ni un modelo de lenguaje, sino un conjunto de sondas lineales (lenses) ajustadas sobre las activaciones de Inkling 2 Mini. Se entrenaron dos mapas afines ridge, uno por visita (visita 11 y visita 35), que predicen características ortográficas fijas de 256 dimensiones a partir de la activación de un único token. El entrenamiento usó 10.500 contextos de final de palabra con palabras limpias y errores ortográficos sintéticos, y se reservaron conjuntos separados de palabras objetivo para elegir el peso de mezcla y medir la generalización.

La predicción combina dos señales: la similitud coseno entre la activación proyectada y las características ortográficas fijas, y las puntuaciones nativas centradas del vocabulario de Inkling en la misma posición y visita. Cada componente se estandariza sobre 56.887 formas de token elegibles y se mezcla con pesos 0,4 y 0,6. La model card indica que la cabeza de salida del modelo se invoca en NDIF (Neural Network Debugging and Intervention Framework), lo que sugiere que la inferencia del modelo base se ejecuta de forma remota y el artefacto solo contiene los mapas y features. El artefacto secundario de lectura factual se ajustó sobre pares de prompts indirectos y directos de Natural Questions Open y preguntas puente generadas, con un detector escalar que decide cuándo incluir la lectura y un segundo escalar que estima el chat wrapper para el centrado de referencia.

## Capacidades

- Predicción de características ortográficas a partir de la activación de un token en las visitas 11 y 35 de Inkling 2 Mini.
- Detección de señales de error ortográfico en contextos de final de palabra, gracias al entrenamiento con errores sintéticos.
- Lectura factual experimental: estimación del intermedio representado cuando se pregunta directamente por él, mediante el artefacto de paired factual readout.
- Mezcla calibrada de señal de sonda y puntuaciones nativas del vocabulario, con estandarización sobre 56.887 formas de token.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un artefacto de interpretabilidad, no un modelo de propósito general.
- Capacidades multilingües: no disponibles ni declaradas.

## Casos de uso

- Investigación en interpretabilidad mecanística: usar los mapas ridge para localizar en qué visitas y posiciones Inkling 2 Mini codifica información ortográfica, comparando la señal de la sonda con las puntuaciones nativas del vocabulario.
- Análisis de errores ortográficos en modelos de lenguaje: reproducir el protocolo de contextos de final de palabra con errores sintéticos para estudiar si el modelo detecta la anomalía antes de generarla.
- Validación de sondas lineales: emplear los conjuntos separados de palabras objetivo para calibrar el peso de mezcla y medir generalización, como plantilla metodológica para otras sondas.
- Estudio de representaciones factuales: usar el artefacto de paired factual readout con Natural Questions Open para analizar cómo se representa un intermedio en la visita 35 ante preguntas directas e indirectas.
- Docencia y reproducción de experimentos: el artefacto, con licencia MIT, permite replicar el pipeline de ajuste de mapas ridge sobre activaciones de un modelo servido en NDIF.
- Auditoría de sesgos ortográficos: examinar si la sonda detecta de forma desigual errores en distintas formas de token, usando la estandarización sobre 56.887 formas como base comparativa.
- Desarrollo de herramientas de depuración: integrar la lógica de mezcla (coseno 0,4 + puntuaciones nativas 0,6) en frameworks de intervención como NDIF para monitorizar la codificación ortográfica durante la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de precisión, recall ni comparación con otras sondas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto es un conjunto de mapas lineales y features de 256 dimensiones; su huella es mínima, pero la inferencia del modelo base Inkling 2 Mini se ejecuta en NDIF, cuyos requisitos no se detallan.
- GPU recomendadas: no disponibles para el modelo base; el artefacto en sí no requiere GPU dedicada.
- Cabe en GPU de consumo: el artefacto de lectura sí; el modelo base depende de la infraestructura de NDIF, no especificada.
- Opciones de despliegue: la model card menciona invocación de la cabeza de salida en NDIF; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Da Capo al Coda spelling lens | Sonda lineal de interpretabilidad | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| Alternativas de sondas lineales para interpretabilidad | Sondas lineales | no disponible | no disponible | variable | no disponible |
| Modelos de propósito general comparables | no aplica | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (sondas de interpretabilidad sobre activaciones) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, código, matemáticas, visión ni tool calling.
- Los resultados dependen de Inkling 2 Mini y de sus visitas 11 y 35; no son transferibles a otras arquitecturas sin reajuste.
- El entrenamiento usa errores ortográficos sintéticos, lo que puede no reflejar la distribución real de errores en producción.
- La evaluación de generalización se limita a conjuntos separados de palabras objetivo; no se publican métricas de rendimiento.
- El artefacto de paired factual readout es experimental y la propia model card lo señala como extensión sujeta a cambios.
- La invocación del modelo base depende de NDIF, una infraestructura externa no documentada en el repositorio.
- Licencia MIT: permite uso comercial del artefacto, pero no exime de las restricciones del modelo base Inkling 2 Mini, que no se detallan.
- Riesgo de alucinación: no aplica al artefacto en sí, pero las lecturas pueden ser espurias si la sonda se aplica fuera de la distribución de entrenamiento.
- El repositorio registra 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Victorized/da-capo-al-coda-lens
- NDIF (framework citado en la model card): no disponible como enlace en la información proporcionada
- Paper, blog o repositorio del equipo Da Capo al Coda: no disponible en la información proporcionada
