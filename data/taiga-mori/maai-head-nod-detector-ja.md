# Taiga-Mori/maai-head-nod-detector-ja

## Resumen

MaAI head-nod detector (Japanese) es un par de modelos ligeros desarrollados por Taiga-Mori dentro del ecosistema MaAI-NodDet (MaAI-Kyoto) para la deteccion automatica de asentimientos de cabeza (head nods) en conversaciones habladas en japones. No es un modelo de lenguaje generativo, sino un detector multimodal de comportamiento no verbal: recibe senal de video (movimiento de cabeza y flujo optico facial) y, opcionalmente, audio de las dos voces de la conversacion, y emite una probabilidad de asentimiento por fotograma a 25 Hz.

El repositorio incluye dos variantes con el mismo diseno: un modelo causal (`online/model.pt`) que decide cada 40 ms sin mirar al futuro, pensado para integracion en tiempo real dentro de sistemas de dialogo, y un modelo no causal (`offline/model.pt`) que observa la grabacion completa para asistencia a la anotacion (exportacion a ELAN y CSV). La arquitectura combina atencion sobre flujos de audio con un Conformer de 4 capas (d = 128) y apenas 2,0 M de parametros, sin contar el codificador Mimi congelado.

Su relevancia practica esta en el nicho: permite construir agentes conversacionales y herramientas de anotacion que detecten asentimientos con precision cercana al estado del arte en corpus japoneses (F1 de evento de 0,857-0,884 en el conjunto propio y 0,729-0,759 en Chiba), con un coste computacional minimo y licencia MIT. Es un componente especializado, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atencion sobre flujos de audio (Mimi congelado) + Conformer de 4 capas (d = 128) |
| Parametros totales | ~2,0 M (sin el codificador Mimi) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 s (modelo online, solo pasado); 60 s (modelo offline) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`) |
| Idiomas soportados | japones (habla); el modo solo video es independiente del idioma |
| Licencia | MIT (pesos); Mimi CC BY 4.0; MediaPipe Face Landmarker Apache-2.0 |
| Formato de pesos | PyTorch (`online/model.pt`, `offline/model.pt`) |

## Arquitectura y entrenamiento

La entrada de video se muestrea a 25 Hz: rotacion de cabeza y cinco landmarks faciales extraidos con MediaPipe Face Landmarker, la posicion de la cabeza ajustada a partir de ellos y flujo optico denso (OpenCV DIS) alrededor de la cara. La entrada de habla es opcional, a 12,5 Hz, con dos canales independientes (la voz del propio hablante y la del interlocutor), cada uno codificado por el encoder Mimi congelado de Kyutai. Los fotogramas de cabeza atienden a ambos flujos de habla y la secuencia resultante pasa por un Conformer de 4 capas con dimension 128.

El modelo online es causal y atiende solo a los 8 s de pasado, tomando una decision cada 40 ms; el offline atiende a una ventana completa de 60 s. Ambos se entrenaron sobre dos corpus japoneses: conversaciones informales de dos participantes de los autores (aun no publicadas) y el Chiba University 3-party Conversation Corpus (Den y Enomoto, 2007). Los conjuntos de entrenamiento y test no comparten hablantes ni conversaciones, y la epoca se selecciono sobre los conjuntos de desarrollo. La salida es una probabilidad de asentimiento por fotograma a 25 Hz, que se suaviza por voto mayoritario antes de contar eventos.

## Capacidades

- Deteccion de asentimientos de cabeza a partir de video, con o sin audio.
- Modo causal en tiempo real: decision cada 40 ms con ventana de 8 s de pasado.
- Modo offline no causal: analisis de la grabacion completa en ventanas de 60 s.
- Fusion multimodal de video y dos flujos de habla (hablante e interlocutor).
- Salida de probabilidad por fotograma a 25 Hz, exportable a ELAN (`.eaf`) y CSV.
- Funcionamiento solo con video cuando no hay canales de audio separados o el idioma no es japones.
- Integracion con el paquete MaAI-NodDet (`NodDetector`, `NodAnnotator`, comandos `maai-noddet serve` y `maai-noddet annotate`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Agentes conversacionales en tiempo real: el modelo online permite que un agente virtual detecte asentimientos del usuario cada 40 ms y module sus respuestas o turnos de habla en consecuencia, con un coste de ~18 ms por fotograma en CPU.
- Analisis de interaccion en investigacion: el modelo offline facilita el estudio de la sincronia no verbal en corpus de dialogo, exportando eventos a ELAN para su revision manual.
- Anotacion asistida de corpus: `maai-noddet annotate` genera archivos `.eaf` y `.csv` que reducen el trabajo manual de etiquetado de asentimientos en grabaciones japonesas.
- Sistemas de telepresencia y videollamadas: deteccion de retroalimentacion no verbal para indicar al hablante si el interlocutor esta siguiendo la conversacion.
- Evaluacion de habilidades sociales o entrevistas simuladas: cuantificacion de la frecuencia y timing de asentimientos en conversaciones grabadas.
- Investigacion intercultural: uso del modo solo video para comparar patrones de asentimiento en distintos idiomas, con la cautela de que el modelo se entreno con conversaciones japonesas.
- Monitorizacion de engagement en entornos educativos o de atencion al cliente, siempre con consentimiento y en grabaciones con una persona filmada de frente.

## Benchmarks y rendimiento

F1 de evento con umbral 0,5 sobre conversaciones de test no vistas (el fotograma suavizado por voto mayoritario cuenta como acierto si solapa con un asentimiento anotado):

| Conjunto de test | Online, video | Online, video + habla | Offline, video | Offline, video + habla |
|---|---|---|---|---|
| Propio (japones, dos participantes) | 0,857 | 0,863 | 0,880 | 0,884 |
| Chiba (japones, tres participantes) | 0,729 | 0,734 | 0,757 | 0,759 |

Velocidad: el modelo online ejecuta aproximadamente 18 ms por fotograma en CPU de escritorio (Intel Core i5-14600, 4 hilos), incluyendo seguimiento facial y flujo optico.

## Requisitos de hardware

- Inferencia en CPU: el modelo online corre a ~18 ms por fotograma en un Intel Core i5-14600 con 4 hilos, suficiente para tiempo real a 25 Hz.
- VRAM: no disponible; con ~2,0 M de parametros (mas Mimi y MediaPipe) cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponibles; cualquier GPU con soporte PyTorch es suficiente, y el uso en CPU es viable.
- Despliegue: paquete MaAI-NodDet (`pip install git+https://github.com/MaAI-Kyoto/MaAI-NodDet.git`), con `maai-noddet serve` para el modo online y `maai-noddet annotate` para el offline. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia: ~18 ms por fotograma en CPU (online); throughput no disponible para el modo offline.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores de asentimiento. Como referencia cualitativa, el modelo se distingue por su tamano minimo (~2,0 M de parametros sin Mimi), su licencia MIT y su doble variante causal/no causal; no obstante, no se dispone de datos de otros sistemas (parametros, contexto, F1, licencia) para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Un solo sujeto por video, filmado aproximadamente de frente.
- El audio debe provenir de microfonos independientes por hablante; un microfono de sala que mezcle voces se aleja de los datos de entrenamiento y obliga a usar solo video.
- Los encoders de habla se entrenaron solo con japones; para otros idiomas debe usarse el modo solo video.
- Sesgo cultural: el modelo se entreno con conversaciones japonesas y los patrones de asentimiento varian entre culturas y situaciones; es necesario validar sobre datos propios.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion, oclusion o angulos de camara no representados en el entrenamiento.
- El corpus propio de los autores aun no esta publicado, lo que limita la reproducibilidad del entrenamiento.
- Licencia MIT para los pesos, pero el codificador Mimi (CC BY 4.0) y MediaPipe Face Landmarker (Apache-2.0) imponen sus propias condiciones de atribucion.
- El modelo no es generativo: no produce texto ni razonamiento; su unica salida es una probabilidad de asentimiento por fotograma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taiga-Mori/maai-head-nod-detector-ja
- Repositorio MaAI-NodDet: https://github.com/MaAI-Kyoto/MaAI-NodDet
- Codificador Mimi (Kyutai): https://huggingface.co/kyutai/mimi
- Chiba University 3-party Conversation Corpus (Den y Enomoto, 2007): https://doi.org/10.1002/9780470512470.ch17
