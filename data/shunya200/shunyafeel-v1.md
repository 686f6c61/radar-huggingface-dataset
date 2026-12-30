# ShUnYA200/ShunyaFeel-v1

## Resumen

ShunyaFeel v1 es un clasificador de emociones y prosodia en voz desarrollado por Shunya Studio (autor de Hugging Face: ShUnYA200), pensado para asistentes de voz que necesitan detectar el tono emocional del hablante y adaptar su respuesta. El modelo clasifica audio en seis emociones (neutral, happy, sad, angry, fearful, disgust) y soporta ingles, hindi y marati.

Con 451.110 parametros (1,81 MB en ONNX FP32), es un modelo extremadamente compacto que se ejecuta unicamente con NumPy y ONNX Runtime sobre CPU, sin dependencia de PyTorch. Su relevancia radica en que demuestra que la deteccion de emociones en voz puede llevarse a dispositivos de muy bajos recursos y escenarios offline: procesa un clip de 3 segundos en 1,64 ms en un solo hilo de CPU (MacBook Air M4), lo que equivale a 1.832 veces el tiempo real.

La arquitectura combina un frontend log-Mel de 64 bins que preserva energia absoluta y prosodia (sin CMVN), tres bloques residuales 1D dilatados, Attentive Statistics Pooling (media y desviacion tipica) y una cabeza de clasificacion de 6 clases. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 1D con bloques residuales dilatados y Attentive Statistics Pooling sobre log-Mel de 64 bins |
| Parametros totales | 451.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; evaluado en clips de 3,0 s) |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr) |
| Licencia | Apache 2.0 (codigo y pesos) |
| Formato de pesos | ONNX (1,81 MB en FP32) |

## Arquitectura y entrenamiento

El modelo parte de un frontend de espectrograma log-Mel de 64 bins que conserva la energia absoluta y los rasgos prosodicos en lugar de aplicar normalizacion CMVN, algo relevante para preservar la informacion emocional de la senal. A continuacion aplica tres bloques residuales 1D con convoluciones dilatadas, seguidos de Attentive Statistics Pooling que agrega media y desviacion tipica, y una cabeza de clasificacion de 6 clases.

La evaluacion se realizo sobre un split de validacion retenido del 12% (n=1.540 clips) usando CREMA-D para ingles (91 hablantes) y AI4Bharat Rasa para hindi y marati. No se documentan en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de ajuste como RLHF o DPO (no aplicables habitualmente a clasificacion de audio). Se reporta una diferencia maxima entre la implementacion PyTorch y la de ONNX de 1,43e-06, lo que indica una conversion practicamente exacta.

## Capacidades

- Clasificacion de emociones en voz en 6 clases: neutral, happy, sad, angry, fearful y disgust.
- Deteccion de prosodia mediante caracteristicas log-Mel que preservan energia absoluta y variaciones del habla.
- Clasificacion multilingue en ingles, hindi y marati.
- Inferencia en CPU pura con NumPy y ONNX Runtime, sin PyTorch.
- Integracion en pipelines como clasificador de audio (pipeline_tag: audio-classification).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Asistentes de voz con respuesta adaptativa al tono: el modelo permite al asistente detectar si el usuario esta enfadado, triste o alegre y modular la respuesta; su coste de 1,64 ms por clip de 3 s hace viable ejecutarlo en cada turno de conversacion.
- Atencion al cliente en centros de llamadas: clasificar el estado emocional de las intervenciones para priorizar casos de frustracion o escalar a un agente humano; el soporte multilingue (en, hi, mr) encaja con mercados de India.
- Aplicaciones offline en dispositivos de bajos recursos: al ejecutarse solo con ONNX Runtime en CPU y ocupar 1,81 MB, puede embeberse en moviles, Raspberry Pi o portatiles sin GPU.
- Monitorizacion de bienestar en apps de voz: detectar patrones de tristeza o miedo en diarios hablados o llamadas para generar alertas o registros emocionales.
- Analisis de contenido audiovisual: etiquetar automaticamente el tono emocional de grabaciones para indexado, moderacion o estudios de opinion.
- Interfaces accesibles: enriquecer sistemas de transcripcion o asistencia para personas con discapacidad auditiva anadiendo la emocion detectada a la transcripcion.
- Prototipado rapido de investigacion en reconocimiento emocional de voz: con una instalacion de cuatro paquetes (numpy, onnxruntime, huggingface_hub, soundfile) y sin GPU, sirve como linea base reproducible.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion retenido (12%, n=1.540 clips) reportado por el autor:

| Metrica | Resultado |
|---|---|
| Precision global 6 clases | 73,77% (azar: 16,7%) |
| Ingles (CREMA-D, n=897) | 63,9% |
| Hindi (Rasa, n=321) | 82,6% |
| Marati (Rasa, n=322) | 92,5% |
| Reparto por emocion | angry 83,1% · neutral 82,7% · sad 74,1% · happy 69,8% · disgust 66,5% · fearful 66,0% |
| Velocidad (MacBook Air M4, 1 hilo de CPU) | 1,64 ms por clip de 3,0 s (1.832x tiempo real) |
| Diferencia maxima PyTorch vs ONNX | 1,43e-06 |

Nota del autor: la tasa de concordancia humana por mayoria en CREMA-D solo-audio para 6 clases es aproximadamente 63,6%, por lo que el 63,9% en ingles esta en ese nivel de referencia. En hindi y marati, el propio autor advierte de que la cifra de validacion (82%-92%) probablemente sobreestime el rendimiento en voces nuevas, mas cercano al 65%-75% en condiciones reales.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. El fichero ONNX ocupa 1,81 MB en FP32.
- GPU recomendadas: no se requieren; cualquier CPU de escritorio o portatil moderna es suficiente.
- Cabe en GPU de consumo: irrelevante, pero si se desea acelerar, funciona con ONNX Runtime en cualquier GPU compatible con el backend correspondiente.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) con Python; el autor incluye Shunya-Suite y el script shunya_feel.py.
- Latencia y throughput: 1,64 ms por clip de 3,0 s en un unico hilo de CPU (MacBook Air M4), equivalente a 1.832x tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Se indica "no disponible". Como referencia cualitativa, el modelo se distingue por su tamano (1,81 MB), su ejecucion en CPU sin PyTorch y su cobertura de hindi y marati, frente a clasificadores de emociones de voz tipicamente basados en wav2vec2 o WavLM, que requieren cientos de MB y GPU en la mayoria de escenarios.

## Limitaciones y advertencias

- Menos hablantes en hindi y marati (Rasa) que en ingles (CREMA-D, 91 hablantes): el rendimiento real en voces nuevas de hindi/marati podria situarse en torno al 65%-75%, por debajo del 82%-92% reportado en el split de estudio.
- Confusion entre emociones sutiles: sin expresiones faciales ni contexto textual, distinguir fearful de sad o disgust de angry es mas dificil que separar angry de neutral.
- Solo audio: no incorpora transcripcion ni prosodia textual; la informacion emocional se limita a la senal acustica.
- Riesgo de sesgo por dataset: la evaluacion sesga la precision hacia las condiciones de grabacion de CREMA-D y Rasa.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no hay restricciones documentadas adicionales.
- Repositorio con 0 descargas y 0 likes: es un modelo reciente (publicado el 30-12-2026) sin adopcion publica ni soporte comunitario verificado.
- Un fichero de pesos tan pequeno implica capacidad limitada para nuances y generalizacion fuera de dominio; conviene validarlo con datos propios antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaFeel-v1
- Repositorio Shunya-Suite: https://github.com/Shunya2003/Shunya-Suite
