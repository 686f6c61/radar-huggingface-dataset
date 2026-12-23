# quynhphuong1209/RehabMotion-Lite-2D

## Resumen

RehabMotion Lite 2D es un modelo de clasificación de vídeo orientado al análisis de ejercicios de rehabilitación de hombro. Lo desarrolla el usuario quynhphuong1209 y se publica en Hugging Face bajo el identificador `quynhphuong1209/RehabMotion-Lite-2D`. No es una red neuronal profunda de gran escala: el clasificador es una regresión logística de 2.660 bytes (cuatro tensores F32 en `model.safetensors`, 593 valores almacenados, de los cuales 354 son coeficientes logísticos y tres interceptos, y 236 son medias y escalas de normalización) que opera sobre 118 características cinemáticas extraídas de ventanas de 16 poses 2D.

El problema que resuelve es la evaluación automática de la calidad de ejecución de ejercicios de hombro (concretamente el péndulo de Codman y el ejercicio del palo) a partir de vídeo grabado con un teléfono móvil, sin necesidad de GPU ni de subir el vídeo a un servidor. El pipeline extrae un esqueleto de 33 puntos con MediaPipe, lo convierte al formato H36M y calcula 118 características de hombro y codo por ventana; el clasificador devuelve una etiqueta `FAIL`, `NEAR` o `PASS` frente a una referencia angular.

Su relevancia actual reside en que demuestra un enfoque de bajo coste computacional y auditable (cada característica tiene nombre y el vídeo de esqueleto muestra qué se midió) para fisioterapia digital, y en que las características son reutilizables: el propio autor reporta que un clasificador reajustado sobre ellas separó repeticiones correctas e incorrectas con un AUC de 0,69 a 0,80 en personas no vistas durante el entrenamiento. El muestreo es de 5 Hz (0,2 s por muestra), cada ventana de 16 poses cubre 3,2 s y avanza 0,8 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de regresión logística sobre 118 características cinemáticas extraídas de ventanas de 16 poses 2D (esqueleto MediaPipe de 33 puntos convertido a H36M) |
| Parametros totales | 354 coeficientes logísticos y 3 interceptos (593 valores almacenados en total, incluidos 236 de media y escala); el fichero `model.safetensors` ocupa 2.660 bytes |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Ventana de 16 poses a 5 Hz, equivalente a 3,2 segundos de vídeo, con avance de 4 muestras (0,8 s) |
| Tipos de cuantizacion | No disponible; los tensores se almacenan en F32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (la model card incluye además la etiqueta `research-only`) |
| Formato de pesos | `safetensors` (F32) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red recurrente: es un clasificador lineal (regresión logística) que consume 118 características cinemáticas calculadas por ventana deslizante de 16 poses. La extracción de pose la realiza MediaPipe con 33 puntos, que se remapean al esqueleto H36M antes de calcular las características de hombro y codo. El repositorio incluye el módulo `ml2d` con las funciones `ML2D`, `mediapipe_to_h36m` y `extract_features`, así como un pipeline completo (`pipeline.py`) que procesa vídeo, genera un vídeo de esqueleto superpuesto y exporta CSV y JSON con la comparación entre la predicción 2D y una referencia angular independiente.

Los datos de entrenamiento y evaluación proceden de una cohorte de rehabilitación de hombro con 4 pacientes, 8 vídeos únicos y 631 ventanas, evaluada con validación leave-one-patient-out (LOPO). No se dispone de información sobre el número de tokens (no aplica), la composición detallada del dataset ni sobre el uso de RLHF o DPO (no aplica a un clasificador lineal). Como innovación técnica destacable, el autor subraya la interpretabilidad: cada una de las 118 características tiene nombre y el vídeo de esqueleto permite inspeccionar visualmente qué se ha medido. Además, las características son reutilizables para reajustar el clasificador a otros ejercicios de brazo con repeticiones etiquetadas; en una comprobación sobre datos públicos con unas 130 repeticiones de nueve personas por ejercicio, el reajuste alcanzó un AUC de 0,69 a 0,80 en sujetos excluidos del entrenamiento.

## Capacidades

- Clasificación de calidad de ejecución de ejercicios de hombro en tres clases: `FAIL`, `NEAR` y `PASS`, frente a una referencia angular.
- Análisis de movimiento 2D mediante estimación de pose humana (MediaPipe, 33 puntos) y esqueleto H36M.
- Extracción de 118 características cinemáticas de hombro y codo por ventana de 16 poses.
- Procesamiento de vídeo a 5 Hz con ventanas deslizantes de 3,2 s y paso de 0,8 s.
- Ejercicios con etiquetas de referencia en el estudio: péndulo de Codman (`codman`) y ejercicio del palo (`pulley`).
- Medidas descriptivas adicionales en la demo: abducción, escalada en pared y rotación externa.
- Cálculo de la frecuencia de movimiento a partir de ciclos completos en la línea temporal original, independiente de la velocidad de reproducción.
- Reajuste del clasificador a nuevos ejercicios mediante regresión logística sobre las características extraídas (`extract_features`).
- Generación de vídeo de esqueleto superpuesto (`*_overlay.mp4`), fotogramas anotados (`*_frames.zip`) y resultados numéricos en CSV y JSON.
- Ejecución en CPU sin GPU y sin subir el vídeo a un servidor.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multimodalidad de texto o audio.

## Casos de uso

- Evaluación domiciliaria de ejercicios de hombro: el paciente graba con el móvil el péndulo de Codman o el ejercicio del palo y el modelo devuelve `FAIL`, `NEAR` o `PASS` por ventana de 3,2 s, lo que permite dar retroalimentación inmediata sin GPU ni conexión a un servidor.
- Telefisioterapia con privacidad de datos: al ejecutarse en CPU y procesar el vídeo localmente, el material clínico no necesita salir del dispositivo del paciente, lo que facilita el cumplimiento de requisitos de protección de datos.
- Investigación en biomecánica y reconocimiento de acciones basado en esqueleto: las 118 características con nombre y el esqueleto H36M sirven como representación intermedia reproducible para comparar ejercicios y sujetos.
- Adaptación a nuevos protocolos de rehabilitación: un equipo clínico etiqueta repeticiones correctas e incorrectas de otro ejercicio de brazo y reajusta una regresión logística sobre las características, con AUC reportado de 0,69 a 0,80 en sujetos no vistos.
- Auditoría y revisión de vídeos clínicos: el pipeline genera vídeo de esqueleto superpuesto y fotogramas anotados que permiten a un profesional revisar qué ángulos se midieron y dónde discrepa la predicción 2D de la referencia angular.
- Docencia y formación en fisioterapia: la demo interactiva y los 16 poses sintéticos de ejemplo (`example-poses.json`) permiten ilustrar el cálculo de ángulos de hombro y codo y el funcionamiento de un clasificador lineal interpretable.
- Control de calidad en estudios con múltiples pacientes: la evaluación LOPO sobre 631 ventanas de 4 pacientes y 8 vídeos sirve como plantilla metodológica para validar clasificadores de movimiento con separación por sujeto.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy media por pliegue (LOPO) | 72,19 % | Cohorte de rehabilitación de hombro (4 pacientes, 8 vídeos, 631 ventanas) |
| Balanced accuracy agrupada (LOPO) | 75,80 % | Cohorte de rehabilitación de hombro (4 pacientes, 8 vídeos, 631 ventanas) |
| Accuracy agrupada (LOPO) | 85,10 % | Cohorte de rehabilitación de hombro (4 pacientes, 8 vídeos, 631 ventanas) |
| Macro-F1 agrupado (LOPO) | 0,7318 | Cohorte de rehabilitación de hombro (4 pacientes, 8 vídeos, 631 ventanas) |

Comprobación adicional declarada por el autor sobre datos públicos: un clasificador reajustado sobre las mismas características separó repeticiones correctas e incorrectas con un AUC de 0,69 a 0,80 en sujetos excluidos del entrenamiento, usando aproximadamente 130 repeticiones de nueve personas por ejercicio.

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el clasificador ocupa 2.660 bytes en disco y se ejecuta en CPU.
- GPU recomendadas: ninguna; el modelo está diseñado para funcionar sin GPU. La carga principal es la extracción de pose con MediaPipe, que también puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada y dispositivos móviles, siempre que puedan ejecutar MediaPipe y Python.
- Opciones de despliegue: ejecución local con Python mediante el paquete `ml2d` y `pipeline.py`; demo interactiva en Hugging Face Spaces (`RehabMotion-Playground`); descarga del repositorio con la CLI de Hugging Face (`hf download`).
- Latencia y throughput estimados: no disponible. El muestreo está fijado a 5 Hz (0,2 s por muestra) y el pipeline procesa vídeo con ventanas de 16 poses y paso de 4 muestras.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables directamente con RehabMotion Lite 2D. Se trata de un clasificador lineal específico de dominio, no de un modelo fundacional, por lo que las comparaciones habituales de parámetros y contexto no resultan aplicables. Como referencia estructural, el propio autor compara el enfoque con el reajuste de un clasificador sobre las mismas características, que alcanza un AUC de 0,69 a 0,80 en sujetos no vistos, frente a los resultados LOPO del modelo publicado recogidos en la sección de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Lite 2D | 354 coeficientes y 3 interceptos (593 valores almacenados) | Ventana de 16 poses (3,2 s a 5 Hz) | Balanced accuracy LOPO 72,19 % media; 75,80 % agrupada; accuracy 85,10 %; Macro-F1 0,7318 | Apache 2.0 (etiqueta `research-only`) | Hugging Face, demo en Spaces |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las etiquetas `FAIL`, `NEAR` y `PASS` describen la concordancia con una referencia de vídeo; no establecen calidad clínica del ejercicio.
- Cohorte de evaluación muy reducida: 4 pacientes, 8 vídeos únicos y 631 ventanas, lo que limita la generalización de las métricas reportadas.
- Las métricas del `model-index` figuran como no verificadas (`verified: false`); proceden del autor.
- Solo los ejercicios de Codman y del palo tienen etiquetas de referencia del estudio; el resto de mediciones de la demo son descriptivas.
- La model card incluye la etiqueta `research-only`, que debe tenerse en cuenta aunque la licencia declarada sea Apache 2.0.
- El análisis es 2D: la proyección de ángulos desde un único plano puede introducir error frente a una referencia angular independiente, y el pipeline marca las discrepancias.
- El modelo solo está etiquetado para inglés (`en`); no se documenta soporte multilingüe.
- El uso clínico en producción requeriría validación con una cohorte mayor y supervisión profesional; el propio autor advierte de que las etiquetas no constituyen una evaluación clínica.
- No se dispone de información sobre sesgos demográficos, condiciones de iluminación, oclusión o calidad de vídeo que puedan degradar la estimación de pose.
- El tamaño del repositorio se reporta como 0.0 GB, coherente con un artefacto de 2.660 bytes; no debe inferirse capacidad de cómputo a partir del recuento de parámetros sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos (`model.safetensors`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Guía técnica (`GUIDE.md`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/blob/main/GUIDE.md
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Configuración y evaluación (`config.json`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/blob/main/config.json
- Poses sintéticas de ejemplo (`example-poses.json`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/blob/main/example-poses.json
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
