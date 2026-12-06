# rohansheth/kitten-tts-reprogrammed

## Resumen

Kitten TTS Reprogrammed es una variante editada del modelo de síntesis de voz KittenML/kitten-tts-2-pico, desarrollada por el usuario rohansheth. Se trata de un modelo de text-to-speech en inglés de tan solo 7,2 millones de parámetros, pensado para inferencia ligera y despliegue en entornos con recursos muy limitados. La modificación no emplea entrenamiento por gradiente: aplica técnicas de programación en el espacio de pesos (weight-space programming), con ediciones en forma cerrada elegidas tras inspeccionar los pesos originales.

El objetivo declarado es reducir el carácter robótico de la voz del modelo base. Según la model card, la variante amplía el contorno de entonación sin introducir warble, alarga las pausas tras coma de 80 a 165 ms, ralentiza ligeramente el ritmo y suaviza las frases cortas mediante el alisado del voice-pack. El resultado es un reemplazo directo del modelo original, con el mismo tamaño (8 MB en int8) y las mismas cuatro voces.

La relevancia de esta ficha radica en que documenta una técnica emergente de edición de modelos sin reentrenamiento aplicada a un TTS de bolsillo, con licencia Apache-2.0 y formato ONNX, lo que facilita su integración en producción. No obstante, el alcance es limitado: solo inglés, cuatro voces y un conjunto de mejoras acotado a métricas subjetivas y de inteligibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de TTS de KittenML, 7,2 M de parámetros; arquitectura concreta no detallada en la información) |
| Parametros totales | 7,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (8 MB); fp32 disponible mediante backend torch |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo base KittenML/kitten-tts-2-pico es un sistema de text-to-speech de 7,2 millones de parámetros. La información disponible no detalla su arquitectura interna (tipo de encoder, decoder acústico o vocoder), por lo que este dato debe considerarse no disponible. El repositorio de la variante ocupa 0,1 GB e incluye pesos en ONNX y safetensors.

La innovación principal de esta variante no está en el entrenamiento, sino en el método de edición. Según la model card, se aplicó weight-space programming siguiendo el trabajo de Takehi, Teoh, Zhang y Khattab (MIT CSAIL, 2026): un LLM lee los pesos de la red y propone ediciones en forma cerrada que se aplican directamente al espacio de pesos, sin retropropagación ni descenso de gradiente. Las ediciones seleccionadas afectan al contorno de entonación, la duración de las pausas tras coma (de 80 a 165 ms), el ritmo y el alisado de frases cortas. La model card indica que estas modificaciones sobreviven a la cuantización int8, lo que permite mantener el tamaño de 8 MB del modelo original.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con cuatro voces predefinidas (entre ellas "Eleanor").
- Mejora del contorno de entonación respecto al modelo base, sin warble según el autor.
- Pausas tras coma más largas (165 ms frente a 80 ms) y ritmo ligeramente más lento.
- Generación de frases cortas con mayor limpieza gracias al alisado del voice-pack.
- Compatible con el paquete `kittenml` mediante `KittenTTS`, con backend ONNX por defecto y backend torch para fp32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de notificaciones y avisos en aplicaciones de escritorio o móvil: el modelo cabe en 8 MB en int8 y genera voz en inglés con latencia baja, adecuado para mensajes cortos donde el tamaño del binario es crítico.
- Asistentes de voz embebidos en dispositivos de bajo consumo: al ser un modelo de 7,2 M de parámetros, puede ejecutarse en CPU sin GPU dedicada, lo que encaja en raspberry pi o sistemas empotrados.
- Prototipado rápido de interfaces conversacionales: la instalación vía `pip install kittenml` y la carga directa desde el Hub permiten integrar TTS en un script de Python en pocas líneas.
- Generación de audiolibros o pódcasts de prueba con cuatro voces: útil para maquetas y validación de guiones antes de recurrir a un TTS de mayor calidad.
- Accesibilidad en documentación técnica: lectura en voz alta de fragmentos de texto en inglés para usuarios con discapacidad visual en entornos donde no se puede desplegar un modelo grande.
- Pruebas de regresión en pipelines de TTS: al ser un reemplazo directo del modelo base con la misma interfaz y tamaño, sirve para comparar métricas UTMOS y WER en CI sin cambiar la infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre 50 frases por 4 voces:

| Modelo | UTMOS (↑) | WER % (↓) | Similitud de hablante |
|---|---:|---:|---:|
| original (kitten-tts-2-pico) | 4,285 | 0,45 | 1,000 |
| reprogrammed | 4,358 | 0,36 | 0,922 |

La similitud de hablante cae de 1,000 a 0,922, lo que indica que la edición de pesos altera ligeramente la identidad vocal original. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa 8 MB en int8 y 7,2 M de parámetros en fp32 ocupan aproximadamente 29 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: paquete `kittenml` (backend ONNX por defecto, backend torch para fp32), ONNX Runtime; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kitten-tts-reprogrammed | 7,2 M | no disponible | en | Apache-2.0 | ONNX, safetensors |
| KittenML/kitten-tts-2-pico (base) | 7,2 M | no disponible | en | Apache-2.0 | no disponible |
| Coqui TTS (XTTS v2) | no disponible en la información | no disponible | multilingüe | no disponible en la información | no disponible |
| Piper TTS | no disponible en la información | no disponible | multilingüe | no disponible en la información | ONNX |

La comparativa con alternativas de la misma categoría (TTS ligero) no puede completarse con datos verificados en la información proporcionada; los datos de Coqui TTS y Piper TTS no están disponibles en las fuentes consultadas.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe.
- Las palabras compuestas presentan pequeñas vacilaciones ("fisher-men" según la model card).
- Las preguntas mantienen una entonación descendente al final, lo que puede sonar poco natural en interrogaciones.
- La similitud de hablante baja de 1,000 a 0,922, por lo que la voz resultante no es idéntica a la del modelo original.
- Riesgo de alucinación no aplica en el sentido de generación de texto libre, pero sí puede producir pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento.
- No se documentan sesgos específicos; al ser un TTS entrenado en inglés, la calidad puede degradarse con nombres propios o términos técnicos poco frecuentes.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base KittenML/kitten-tts-2-pico.
- El método de edición por weight-space programming es reciente (2026) y no está avalado por una evaluación extensa; los benchmarks se limitan a 50 frases por 4 voces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohansheth/kitten-tts-reprogrammed
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
- Organización KittenML: https://huggingface.co/KittenML
- Artículo sobre weight-space programming (MIT CSAIL): https://rikiyat.github.io/blog/weight-space-programming
