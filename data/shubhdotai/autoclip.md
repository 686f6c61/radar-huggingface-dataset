# shubhdotai/autoclip

## Resumen

AutoClip no es un modelo de lenguaje, sino un repositorio de pesos que da soporte a un pipeline en Python para reencuadrar video horizontal a vertical conservando el audio y centrando el encuadre en quien habla. El repositorio, publicado por el usuario `shubhdotai`, no contiene modelos entrenados por ese autor: replica dos checkpoints upstream ya existentes, un detector de hablante activo (ASD) basado en LR-ASD y un detector de caras y personas basado en YOLOv8x, para facilitar su descarga y verificación de integridad.

El primer checkpoint, `pretrain_AVA.model` (3,43 MB), implementa LR-ASD, una red ligera que combina secuencias de caras en escala de grises de 112×112 con características MFCC de audio para puntuar qué cara está hablando en cada instante. El segundo, `yolov8x_person_face.pt` (136,72 MB, con variante ONNX int8 de 68,6 MB), es un detector YOLOv8x que localiza personas y caras en cada fotograma. Ambos se combinan dentro de la aplicación AutoClip, que aporta el seguimiento temporal, el scoring y el renderizado del video final.

La relevancia de este repositorio es práctica: ofrece pesos con hash SHA-256 documentado y procedencia fijada a revisiones concretas de los proyectos originales, lo que simplifica la reproducibilidad en un pipeline de reencuadre automático. No incluye benchmarks nuevos, evaluación de sesgos ni datos de entrenamiento propios, y su licencia es mixta por fichero (MIT para el ASD, AGPL-3.0 para el detector YOLO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos independientes: LR-ASD (red ligera de deteccion de hablante activo, audio-visual) y YOLOv8x (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision y audio, no de texto) |
| Tipos de cuantizacion | FP32 para `pretrain_AVA.model` y `yolov8x_person_face.pt`; int8 para `yolov8x_person_face_int8.onnx` |
| Idiomas soportados | no disponible (el modulo de audio usa MFCC, independiente del idioma; no se documenta cobertura linguistica) |
| Licencia | Mixta por fichero: MIT para el checkpoint ASD, AGPL-3.0 para el checkpoint YOLO; Ultralytics aplica sus propios terminos |
| Formato de pesos | PyTorch state dict (`.model`, `.pt`) y ONNX (`.onnx`) |
| Entrada del ASD | Secuencias de caras en escala de grises de 112×112 a 25 fps y 13 valores MFCC de audio a 16 kHz mono |
| Entrada del detector | Fotogramas de video; salida de cajas y confianza para clase 0 (persona) y clase 1 (cara) |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El checkpoint ASD corresponde a LR-ASD, presentado en "A Light Weight Model for Active Speaker Detection" (CVPR 2023) y ampliado en el articulo de IJCV 2025. Es una red audio-visual que recibe por un lado secuencias sincronizadas de caras recortadas en escala de grises de 112×112 a 25 fps y, por otro, características MFCC de 13 valores extraidas de audio mono a 16 kHz. La red compara ambas modalidades para producir una puntuacion de habla por pista de cara; la aplicacion usa el logit crudo de la clase 1, que no es una probabilidad calibrada. El checkpoint `pretrain_AVA.model` fue entrenado sobre AVA-ActiveSpeaker por los autores originales de LR-ASD y se distribuye como state dict de PyTorch que requiere la arquitectura y el preprocesamiento de LR-ASD; no es un modelo standalone de Transformers.

El segundo componente es YOLOv8x, en la variante `yolov8x_person_face` publicada por `iitolstykh`, que predice cajas delimitadoras y puntuaciones de confianza para personas (clase 0) y caras (clase 1). La model card upstream indica entrenamiento sobre un dataset propietario de caras y personas; este espejo no anade datos ni modificaciones. La deteccion por si sola no determina quien habla ni mantiene identidades en el tiempo: el seguimiento lo realiza la aplicacion AutoClip de forma separada. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni fases de RLHF o DPO, ya que no son modelos generativos de texto.

## Capacidades

- Deteccion de hablante activo (ASD) audio-visual: puntua que cara visible esta hablando en cada instante combinando video y audio sincronizados.
- Deteccion de caras y personas por fotograma con YOLOv8x, con cajas y confianza para dos clases.
- Integracion en un pipeline de reencuadre de video horizontal a vertical con conservacion del audio y de la linea temporal completa.
- Seleccion de dispositivo automatica en PyTorch (MPS, CUDA o CPU) segun disponibilidad.
- Backend de deteccion de caras alternativo mediante Apple Vision en macOS, sin pesos de detector adicionales.
- Exportacion ONNX int8 del detector para despliegue con menor huella de memoria.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No incluye modo thinking, vision generativa, audio generativo ni capacidades multilingues en el sentido de los LLM.

## Casos de uso

- Reencuadre automatico de entrevistas y podcasts para redes verticales: el pipeline usa el ASD para mantener en cuadro a la persona que habla mientras el detector YOLO localiza caras y cuerpos, generando un video 9:16 sin recortes manuales.
- Produccion de clips para TikTok, Reels o Shorts a partir de grabaciones horizontales largas: AutoClip conserva la linea temporal completa y aplica el encuadre dinamico, adecuado para creadores que publican material de formato largo en vertical.
- Transcripcion y postproduccion de webinars o clases grabadas: el detector de personas y caras permite centrar el encuadre en el ponente activo en sesiones con varios participantes, reduciendo el trabajo de edicion.
- Analisis de reuniones y videollamadas grabadas: la puntuacion de hablante activo por pista de cara sirve para estudiar la dinamica de turnos de palabra, siempre que se trate como senal interna y no como identificacion de personas.
- Sistemas de edicion asistida en macOS: con el backend Apple Vision y la seleccion automatica de MPS, el pipeline puede ejecutarse en equipos Apple sin pesos adicionales de detector.
- Despliegue en entornos con recursos limitados: la variante ONNX int8 de 68,6 MB del detector reduce el coste de inferencia frente al checkpoint PyTorch de 136,72 MB, util para procesado por lotes en CPU o GPUs modestas.
- Verificacion de integridad en pipelines reproducibles: los hashes SHA-256 documentados permiten fijar exactamente los pesos usados en produccion y auditar la procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no acompana a este espejo ninguna evaluacion nueva de precision, ningun estudio de sesgo demografico ni ninguna prueba de rendimiento sobre videos de 60 minutos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de los ficheros (3,43 MB el ASD y 136,72 MB el detector en FP32, 68,6 MB en int8), la huella de pesos es reducida y el cuello de botella probable es el procesado de video, no la memoria del modelo.
- GPU recomendadas: no disponibles; el pipeline selecciona MPS, CUDA o CPU automaticamente segun disponibilidad.
- Compatibilidad con GPU de consumo: previsiblemente si en la mayoria de tarjetas actuales por el tamano de los checkpoints, aunque no se documenta una medicion concreta.
- Opciones de despliegue: aplicacion AutoClip en Python, PyTorch, ONNX Runtime para la variante int8, Ultralytics para cargar el detector YOLO y Apple Vision como backend de deteccion de caras en macOS.
- Latencia y throughput: no disponibles; no se aportan mediciones de velocidad de procesado por minuto de video.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoClip (LR-ASD + YOLOv8x) | ASD audio-visual + detector de caras/personas | no disponible | no aplica | MIT (ASD) y AGPL-3.0 (YOLO) | Hugging Face, 0 descargas |
| LR-ASD upstream (`Junhua-Liao/LR-ASD`) | ASD audio-visual | no disponible | no aplica | MIT | GitHub |
| YOLOv8x person/face upstream (`iitolstykh/YOLO-Face-Person-Detector`) | Detector de caras y personas | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| TalkNet-ASD | ASD audio-visual | no disponible | no aplica | no disponible | Repositorio academico |

La comparativa se limita a los componentes upstream y a alternativas academicas de ASD; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- Caras pequenas u ocluidas, vistas de perfil, audio doblado, habla fuera de camara, conversaciones cruzadas y cortes rapidos degradan la calidad del ASD y de la deteccion.
- Ninguno de los checkpoints produce por si solo un video reencuadradado: la aplicacion aporta el seguimiento, el scoring y el renderizado.
- La salida conserva la linea temporal completa, sin subtitulos ni seleccion de clips.
- La puntuacion del ASD es un logit crudo de la clase 1, no una probabilidad calibrada; no debe interpretarse como confianza directa.
- No se ha publicado evaluacion de sesgos demograficos; no deben usarse las puntuaciones de deteccion o de habla como juicios fiables de identidad ni de atributos personales.
- No se aporta benchmark de rendimiento en videos largos, lo que impide garantizar comportamiento estable en produccion con material de 60 minutos o mas.
- Licencia mixta por fichero: el checkpoint YOLO es AGPL-3.0, lo que impone obligaciones de copyleft de red en servicios expuestos; la licencia MIT del ASD no relicencia el checkpoint YOLO. Ultralytics aplica ademas sus propios terminos.
- El repositorio es un espejo de pesos upstream, sin datos de entrenamiento ni cambios propios; no hay garantia de mantenimiento por parte del autor del espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shubhdotai/autoclip
- LR-ASD upstream (GitHub): https://github.com/Junhua-Liao/LR-ASD
- Licencia de LR-ASD: https://github.com/Junhua-Liao/LR-ASD/blob/main/LICENSE
- Detector YOLO upstream: https://huggingface.co/iitolstykh/YOLO-Face-Person-Detector
- Seccion de licencia del detector YOLO: https://huggingface.co/iitolstykh/YOLO-Face-Person-Detector#license
- Texto de la licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Articulo LR-ASD (CVPR 2023): Liao et al., "A Light Weight Model for Active Speaker Detection", paginas 22932-22941
- Articulo LR-ASD (IJCV 2025): Liao et al., "LR-ASD: Lightweight and Robust Network for Active Speaker Detection"
