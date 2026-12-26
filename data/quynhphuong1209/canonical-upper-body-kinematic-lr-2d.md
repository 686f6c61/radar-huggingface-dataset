# quynhphuong1209/canonical-upper-body-kinematic-lr-2d

## Resumen
RehabMotion Lite 2D (Kinematic LR) es un clasificador ligero de calidad de movimiento para ejercicios de rehabilitación de hombro y codo, desarrollado por el usuario quynhphuong1209 y publicado en Hugging Face. A diferencia de los modelos generativos, no es una red neuronal profunda de gran tamaño: se trata de una regresión logística multiclase (FAIL/NEAR/PASS) que opera sobre 118 características cinemáticas extraídas de ventanas de 16 poses 2D, con un peso en disco de apenas 2.660 bytes (cuatro tensores F32 en safetensors).

El modelo resuelve el problema de evaluar automáticamente la ejecución de ejercicios rehabilitadores como el péndulo de Codman y el ejercicio del palo a partir de vídeo de móvil, sin necesidad de GPU ni de subir vídeo a la nube. Su pipeline (video-classification) procesa poses 2D (formato MediaPipe convertido a H36M) muestreadas a 5 Hz, generando ventanas de 3,2 segundos que avanzan 0,8 segundos.

Su relevancia actual reside en la combinación de coste computacional mínimo (inferencia en CPU), transparencia total (cada característica tiene nombre y las probabilidades por ventana son inspeccionables) y adaptabilidad: las características pueden reajustarse a nuevos ejercicios en segundos mediante el Playground o `finetune.py`. Está etiquetado como research-only y su idioma declarado es inglés.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística multiclase sobre características cinemáticas extraídas de ventanas de poses 2D (no es un transformer ni un modelo neuronal profundo) |
| Parámetros totales | 593 valores almacenados en `model.safetensors` (354 coeficientes logísticos + 3 interceptos = 357 parámetros de clasificador; 236 valores adicionales corresponden a la media y escala de las 118 características) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses 2D a 5 Hz, equivalente a 3,2 segundos de movimiento; avance de 4 muestras (0,8 s) |
| Tipos de cuantización | No disponible (los pesos ya son F32 de ~2,66 kB; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con etiqueta adicional `research-only` en los tags) |
| Formato de pesos | safetensors (cuatro tensores F32); también exportable a `.npz` para `finetune.py` |

## Arquitectura y entrenamiento
El modelo no es una red neuronal de gran escala sino un clasificador de regresión logística entrenado sobre 118 características cinemáticas por ventana (ángulos de hombro y codo, trayectorias de muñeca, etc.) calculadas a partir de poses 2D extraídas con MediaPipe y remapeadas al esquema H36M mediante `mediapipe_to_h36m`. Cada ventana cubre 16 poses muestreadas a 5 Hz (3,2 s) con solapamiento de 4 muestras (0,8 s). La salida son tres clases (`FAIL`, `NEAR`, `PASS`) definidas por referencia a un vídeo de ángulo, no por juicio clínico.

El entrenamiento y evaluación del cohorte se realizaron sobre un conjunto denominado Shoulder Rehab Cohort con 4 pacientes, 8 vídeos únicos y 631 ventanas, empleando validación leave-one-patient-out (LOPO). No se documenta el número de tokens de entrenamiento ni el uso de RLHF/DPO, al no ser un modelo de lenguaje. La principal innovación técnica es la transparencia y baja huella: cada característica tiene nombre, las probabilidades por ventana se muestran por barra y el clasificador puede reentrenarse en el navegador (Playground, pestaña Train) sin subir datos, o mediante `finetune.py`. La frecuencia del movimiento se calcula aparte a partir de ciclos completos en la línea temporal original, de modo que la velocidad de reproducción no altera el resultado.

## Capacidades
- Clasificación de calidad de ejercicio rehabilitador de hombro/codo en tres niveles (`FAIL`, `NEAR`, `PASS`) contra una referencia angular.
- Procesamiento de vídeo de móvil o streaming, extrayendo 118 características cinemáticas por ventana de 16 poses a 5 Hz.
- Evaluación de los ejercicios Codman (péndulo) y palo (stick / púlpito-polea) con etiquetas de referencia de estudio.
- Mediciones descriptivas adicionales para abducción, escalado en pared y rotación externa (en el Space de demostración).
- Salida de vídeo con esqueleto superpuesto (`*_overlay.mp4`) y fotogramas anotados (`*_frames.zip`) para inspección.
- Comparación entre la predicción 2D y una referencia angular separada, marcando desacuerdos.
- Reentrenamiento del clasificador sobre datos propios (reajuste de las 118 características a nuevos ejercicios) en segundos, en el navegador o en local.
- Inferencia en CPU sin GPU y sin subida de vídeo; ejecutable en entornos mínimos.

## Casos de uso
- Rehabilitación domiciliaria supervisada: el modelo clasifica cada ventana de 3,2 s de un vídeo grabado con un móvil y avisa al paciente o terapeuta si la ejecución cae en `FAIL` o `NEAR` respecto a la referencia angular, funcionando en CPU y sin enviar vídeo a la nube.
- Adaptación rápida a nuevos ejercicios: con un puñado de repeticiones etiquetadas de un paciente o protocolo, se reajustan las 118 características y se valida en personas held-out (el autor reporta AUC de 0,69 a 0,80 en datos públicos), permitiendo construir clasificadores específicos por centro o por patología.
- Investigación clínica y biomecánica reproducible: el formato ligero (2,66 kB) y la exportación de características hacen posible reproducir experimentos, citar el clasificador exacto y auditar cada variable usada en la predicción.
- Telemedicina con priorización de casos: en un flujo de revisión asíncrona, el modelo marca automáticamente las ventanas sospechosas y genera un archivo JSON/CSV para que el fisioterapeuta filtre antes de ver el vídeo completo.
- Monitorización longitudinal de pacientes: recalibrando `NEAR`/`PASS` contra la propia línea base del paciente en sesiones previas, se puede rastrear la mejora de la calidad del movimiento a lo largo de semanas, con la frecuencia calculada independientemente del playback.
- Integración como preprocesador en pipelines de visión: las 118 características por ventana pueden servir como entrada a clasificadores de acción basados en esqueleto (skeleton-based action recognition) o a modelos temporales aguas abajo (LSTM/1D-CNN) sin necesidad de infraestructura GPU.
- Prototipado educativo y demos: el Playground y `pipeline.py` permiten a estudiantes o terapeutas entender cómo se mapea una pose 2D a un juicio de calidad, viendo el esqueleto y las probabilidades por ventana en tiempo real en CPU.
- Evaluación de la adherencia y ejecución en entornos con baja conectividad: al correr en CPU y guardar resultados locales, puede desplegarse en portátiles o dispositivos modestos en zonas sin buena red.

## Benchmarks y rendimiento
Datos declarados por el autor en el `model-index` (no verificados por terceros). Conjunto: Shoulder Rehab Cohort (4 pacientes, 8 vídeos únicos, 631 ventanas, validación LOPO).

| Métrica | Valor | Conjunto/Protocolo |
|---|---|---|
| Balanced accuracy medio por fold (LOPO) | 72,19 % | LOPO (media de folds) |
| Balanced accuracy agrupado (pooled) | 75,80 % | LOPO (pooled) |
| Accuracy agrupado (pooled) | 85,10 % | LOPO (pooled) |
| Macro-F1 agrupado (pooled) | 0,7318 | LOPO (pooled) |
| AUC en datos públicos (reajuste) | 0,69–0,80 | Held-out, reajuste sobre características |

## Requisitos de hardware
- VRAM para inferencia: 0 MB en GPU; el modelo ejecuta en CPU con tensor F32 de 2,66 kB en disco, por lo que la memoria principal necesaria es mínima (unos pocos KB para los pesos, además del coste de extracción de poses si el pipeline usa MediaPipe).
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente; el cuello de botella real estará en la extracción de poses 2D del vídeo, no en el clasificador.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y en dispositivos de borde o portátiles de gama baja; no hay ventaja perceptible al usar aceleración.
- Opciones de despliegue: script Python `ml2d.py` y `pipeline.py`; ejecución en navegador vía el Playground (cuyo espacio es un Hugging Face Space); `finetune.py` con `.npz`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no se proporcionan cifras medidas. Por diseño, el cómputo del clasificador es prácticamente despreciable (dot-product de 118 dimensión); la latencia dominante será la extracción de poses del vídeo y el muestreo a 5 Hz.

## Comparativa con modelos similares
No se dispone de modelos directamente comparables en la información proporcionada: no es un LLM ni un modelo de visión generalista, sino un clasificador de regresión logística sobre características cinemáticas 2D.

| Aspecto | RehabMotion Lite 2D (este modelo) | Clasificadores basados en esqueleto con red profunda (referencia cualitativa, no disponible) | LLM/VLM generalistas (no comparables directamente) |
|---|---|---|---|
| Parámetros | 357 parámetros de clasificador (+236 de normalización) | Millones–cientos de millones (no disponible) | Miles de millones (no disponible) |
| Contexto/entrada | Ventana fija de 16 poses 2D (3,2 s) a 5 Hz | Secuencias más largas de poses | Tokens de texto/imagen |
| Licencia | Apache 2.0 + etiqueta research-only | No disponible | No disponible |
| Hardware | CPU | GPU habitualmente | GPU/CPU según cuantización |
| Adaptabilidad | Reentrenamiento en segundos con etiquetas pequeñas | Fine-tuning costoso | Prompting/fine-tuning |

No se identifican alternativas concretas publicadas con nombre y versión en la información disponible.

## Limitaciones y advertencias
- Etiqueta `research-only` en los tags, aunque la licencia declarada sea Apache 2.0; antes de uso clínico o comercial conviene aclarar la intención del autor y validar el cumplimiento regulatorio (producto sanitario).
- Las etiquetas `FAIL`/`NEAR`/`PASS` describen la concordancia con una referencia de vídeo, no la calidad clínica real del ejercicio; el propio autor lo advierte.
- Evaluación sobre un cohorte muy pequeño: 4 pacientes, 8 vídeos únicos y 631 ventanas. Las métricas LOPO (balanced accuracy 72,19 % media; 75,80 % pooled; accuracy 85,10 %; Macro-F1 0,7318) tienen alta varianza y no garantizan generalización a otras poblaciones, vistas de cámara o condiciones de iluminación.
- Las métricas del `model-index` aparecen marcadas como `verified: false`; son datos declarados por el autor y no verificados por terceros.
- Rendimiento asimétrico entre clases (accuracy 85,1 % frente a balanced accuracy 75,8 %), indicativo de desequilibrio de clases y riesgo de clasificar erróneamente casos minoritarios.
- Dependencia de poses 2D: oclusiones, ángulos de cámara desfavorables, ropa y velocidad de movimiento pueden degradar la extracción y, con ella, la predicción. La ventana de 3,2 s impide capturar ejercicios con ciclos más lentos.
- Sesgos: no hay análisis documentado de sesgo por edad, sexo, complexión o grupo étnico; dado el tamaño de la cohorte, es probable que el modelo no cubra adecuadamente variaciones antropométricas.
- Limitación de idioma: declarado solo en inglés; la salida y la documentación están en inglés, sin garantías para otros idiomas.
- La API de salida expone probabilidades por ventana; no se documenta calibración formal, por lo que no conviene usar esas probabilidades como medida absoluta de gravedad.
- La frecuencia de movimiento se calcula a partir de ciclos completos en la línea temporal de origen; si esta no es limpia, el cálculo puede ser inestable.
- Ausencia de benchmarks frente a modelos existentes de rehabilitación o de reconocimiento de acciones basado en esqueleto, lo que impide situar el modelo frente a alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/canonical-upper-body-kinematic-lr-2d
- Pesos safetensors: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo en vivo (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador (Playground, pestaña Train): https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Guía técnica: https://github.com/quynhphuong1209/RehabMotion-Lite-2D/blob/main/GUIDE.md (referenciada como `GUIDE.md` en la model card)
- GIF animado: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama estático del esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Configuración y evaluación: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/blob/main/config.json
- Poses de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/blob/main/example-poses.json
