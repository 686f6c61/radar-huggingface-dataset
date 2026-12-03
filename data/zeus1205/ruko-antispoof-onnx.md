# zeus1205/ruko-antispoof-onnx

## Resumen

ruko-antispoof-onnx es una exportación a ONNX del modelo garystafford/wav2vec2-deepfake-voice-detector, publicada por el usuario zeus1205 para alimentar la demo Ruko. Se trata de un clasificador de audio basado en wav2vec2 que distingue entre voz real (etiqueta 0) y voz sintética o clonada (etiqueta 1), pensado para ejecutarse directamente en el navegador mediante transformers.js. El modelo no entrena nada nuevo: es una conversión de pesos con cuantización dinámica int8 sobre el checkpoint original de Apache-2.0.

La relevancia actual del modelo es práctica: permite integrar detección de deepfakes de voz en aplicaciones web sin backend de inferencia, gracias al formato ONNX y a la librería transformers.js. El input esperado son ventanas de 4 segundos de audio mono a 16 kHz, y el repo ocupa aproximadamente 0,3 GB.

Se trata de una pieza de infraestructura para una demo concreta (Ruko) más que de un modelo de investigación con benchmarks propios. El propio autor advierte que el modelo es imperfecto con audio comprimido (WhatsApp, telefonía) y con audio en lenguas de la India, y que Ruko nunca bloquea un pago basándose únicamente en esta puntuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer de audio para clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 4 s a 16 kHz) |
| Tipos de cuantizacion | ONNX con cuantización dinámica int8 |
| Idiomas soportados | no disponible (el autor advierte bajo rendimiento en lenguas de la India) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 0,3 GB) |
| Pipeline | audio-classification |
| Etiquetas de salida | 0 = real, 1 = fake |
| Frecuencia de muestreo | 16 kHz mono |
| Modelo base | garystafford/wav2vec2-deepfake-voice-detector |
| Libreria | transformers.js |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base garystafford/wav2vec2-deepfake-voice-detector, un clasificador construido sobre wav2vec2 que procesa representaciones de audio auto-supervisadas y las proyecta a una cabeza de clasificación binaria (real frente a sintética). Esta exportación no aporta entrenamiento adicional: aplica una cuantización dinámica int8 al grafo ONNX para reducir el peso y permitir la inferencia en el navegador con transformers.js.

No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento, ni sobre si el modelo base empleó ajuste fino supervisado, RLHF o DPO. La model card de esta exportación delega explícitamente todo el crédito del entrenamiento al autor original y no documenta detalles del proceso.

## Capacidades

- Clasificación binaria de audio: distingue voz real (0) de voz sintética o clonada (1).
- Detección de deepfakes de voz y anti-spoofing en ventanas de 4 segundos a 16 kHz mono.
- Inferencia en el navegador mediante transformers.js y ONNX, sin necesidad de servidor.
- Integración en pipelines de audio-classification estándar de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües documentadas.
- No incluye visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Verificación antifraude en pagos: la demo Ruko puntúa el audio del usuario antes de confirmar una operación, usando la salida binaria como señal adicional y nunca como único criterio de bloqueo.
- Detección de voces clonadas en atención al cliente: se puede puntuar cada ventana de 4 segundos de una llamada grabada para marcar posibles suplantaciones antes de una revisión humana.
- Moderación de contenido en plataformas de audio: clasificación por lotes de clips subidos por usuarios para señalar audio sintético y derivarlo a revisión.
- Verificación de autenticidad en periodismo: comprobación rápida de grabaciones recibidas por canales digitales, con la advertencia de que el modelo falla en audio comprimido.
- Demo educativa en el navegador: ejemplo de despliegue de un clasificador de audio con transformers.js y ONNX int8 sin backend.
- Filtro previo en pipelines de verificación de identidad por voz: primera pasada barata que descarta clips claramente sintéticos antes de modelos más costosos.
- Pruebas de robustez de sistemas de biometría de voz: uso del clasificador como atacante de referencia para medir la resistencia de un sistema de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, EER ni comparaciones numéricas con otros detectores.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo completo ocupa 0,3 GB y la cuantización int8 reduce aún más el peso en memoria.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; también está diseñado para ejecutarse en CPU dentro del navegador.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; dependen del hardware y del runtime ONNX empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruko-antispoof-onnx | no disponible | ventanas de 4 s a 16 kHz | Detección de voz sintética | apache-2.0 | Hugging Face (ONNX) |
| garystafford/wav2vec2-deepfake-voice-detector | no disponible | no disponible | Detección de voz sintética | apache-2.0 | Hugging Face (modelo base) |
| Alternativas de anti-spoofing tipo AASIST | no disponible | no disponible | Detección de voz sintética | variable | Repos académicos |

La comparación cuantitativa con otras alternativas no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato: esta versión es ONNX int8 para navegador, mientras que el original se distribuye en el formato nativo de transformers.

## Limitaciones y advertencias

- Rendimiento degradado en audio comprimido (WhatsApp, telefonía), según advierte el propio autor.
- Rendimiento degradado en audio en lenguas de la India, según la model card.
- Riesgo de falsos positivos y falsos negativos: el autor indica que Ruko nunca bloquea un pago basándose solo en esta puntuación.
- No hay información sobre sesgos por género, edad o acento más allá de la advertencia sobre lenguas de la India.
- No se documentan métricas de calibración ni umbrales recomendados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y esta exportación no ofrecen garantías de precisión para producción.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento.
- El modelo es una exportación de terceros: la responsabilidad del entrenamiento recae en el autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeus1205/ruko-antispoof-onnx
- Modelo base: https://huggingface.co/garystafford/wav2vec2-deepfake-voice-detector
- Librería transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
