# quynhphuong1209/pose-logistic-regression-2d

## Resumen

RehabMotion Lite 2D es un clasificador ligero de calidad de ejercicios de rehabilitación de hombro a partir de ventanas de pose 2D. Lo publica el usuario `quynhphuong1209` en Hugging Face y no es una red neuronal profunda entrenada de extremo a extremo: es una regresión logística de 2,66 kB (cuatro tensores F32 en `safetensors`, con 354 coeficientes logísticos y tres interceptos) que opera sobre 118 características cinemáticas extraídas de ventanas de 16 poses.

El modelo convierte una ventana de 16 poses (3,2 segundos a 5 Hz) en una de tres etiquetas: `FAIL`, `NEAR` o `PASS`, comparando la ejecución con una referencia de vídeo. Está pensado para los ejercicios de Codman y de palo/polea, y sus características pueden reentrenarse con datos propios mediante un cuaderno o el espacio de Hugging Face.

Su relevancia actual es de tipo práctico: permite análisis de movimiento en CPU, sin GPU ni subida de vídeo a la nube, con un pipeline que extrae poses 2D (formato MediaPipe convertido a H36M) y evalúa cada ventana. El alcance es deliberadamente de investigación y no establece calidad clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (regresión logística) sobre 118 características cinemáticas derivadas de ventanas de pose 2D; no es un transformer ni una red profunda |
| Parametros totales | 593 valores almacenados: 354 coeficientes logísticos, 3 interceptos y 236 valores de media y escala de las 118 características |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; trabaja con ventanas de 16 poses (3,2 s a 5 Hz) y desplazamiento de 4 muestras (0,8 s) |
| Tipos de cuantizacion | F32 (tensores en `safetensors`); no se documentan otras precisiones |
| Idiomas soportados | Inglés (`en`) en etiquetas y documentación; la salida es una clase (`FAIL`, `NEAR`, `PASS`) |
| Licencia | Apache 2.0, con la etiqueta adicional `research-only` |
| Formato de pesos | `safetensors` (2.660 bytes en disco) |

## Arquitectura y entrenamiento

La pieza central es una regresión logística multinomial sobre 118 características extraídas de ventanas de pose 2D. El pipeline convierte las poses de MediaPipe al formato H36M y calcula ángulos de hombro y codo, trayectorias de muñeca y otras medidas cinemáticas. El clasificador devuelve una probabilidad para cada clase (`FAIL`, `NEAR`, `PASS`) por ventana, y el pipeline compara después la predicción 2D con una referencia angular independiente y marca las discrepancias.

El entrenamiento se realizó sobre una cohorte propia de rehabilitación de hombro: 4 pacientes, 8 vídeos únicos y 631 ventanas, evaluados con validación *leave-one-patient-out* (LOPO). El autor menciona además una comprobación con datos públicos en la que un clasificador reentrenado sobre estas características separó repeticiones correctas de incorrectas con AUC de 0,69 a 0,80 en sujetos excluidos del entrenamiento. No se documenta uso de RLHF ni de ajuste por preferencias; el ajuste es supervisado sobre etiquetas de referencia de vídeo. El muestreo del espacio es de 5 Hz (0,2 s por muestra), y la frecuencia de movimiento se calcula por ciclos completos en la línea temporal de origen.

## Capacidades

- Clasificación de calidad de ejercicio de hombro (`FAIL`, `NEAR`, `PASS`) por ventana de 16 poses.
- Análisis de movimiento basado en pose 2D: extracción de 118 características cinemáticas (ángulos de hombro y codo, trayectoria de muñeca, etc.).
- Funcionamiento en CPU, sin GPU y sin subir el vídeo a un servidor.
- Generación de vídeo con esqueleto superpuesto (`*_overlay.mp4`) y fotogramas anotados (`*_frames.zip`) muestreados a 5 Hz.
- Salida en CSV y JSON con comparación entre predicción 2D y referencia angular, con marca de discrepancias.
- Reentrenamiento con datos propios etiquetados por repeticiones, tanto en el espacio de Hugging Face (en el navegador, subiendo pesos `model.safetensors` o `.npz`) como con `finetune.py`.
- Mediciones descriptivas adicionales para abducción, escalada de pared y rotación externa (solo los ejercicios de Codman y palo tienen etiquetas de referencia del estudio).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Monitorización domiciliaria de ejercicios de hombro: el modelo evalúa cada ventana de 16 poses a partir de una grabación con móvil y devuelve `FAIL`, `NEAR` o `PASS`, sin enviar vídeo a la nube, lo que encaja con requisitos de privacidad en rehabilitación.
- Evaluación de ejercicios de Codman y de palo/polea: el pipeline `pipeline.py` con `--exercise codman` o `--exercise pulley` procesa un vídeo, genera el esqueleto superpuesto y compara la predicción 2D con una referencia angular independiente para señalar discrepancias.
- Reentrenamiento para otros ejercicios de brazo: si el fisioterapeuta dispone de repeticiones etiquetadas, el clasificador puedo refitarse sobre las 118 características; el autor reporta AUC de 0,69 a 0,80 en sujetos externos en una comprobación con datos públicos.
- Herramienta de investigación en biomecánica: al ser un modelo lineal con características nombradas, permite inspeccionar qué medidas cinemáticas impulsan cada predicción, algo útil para estudios exploratorios y para auditar el comportamiento del sistema.
- Prototipado de aplicaciones de fisioterapia: su tamaño de 2,66 kB permite embarcarlo en aplicaciones de escritorio o web, procesando poses en local, sin dependencias de GPU ni de servicios de inferencia externos.
- Filtrado previo en estudios clínicos: uso como paso de cribado para marcar ventanas de movimiento dudoso (`NEAR` o discrepancias con la referencia angular) antes de la revisión manual por un especialista.
- Docencia y demostración de pipelines de visión por computador: ejemplo reproducible de extremo a extremo, desde poses MediaPipe a la clasificación, con vídeo de esqueleto y ficheros CSV/JSON de salida.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (etiqueta `verified: false` en todas las métricas). Conjunto: Cohorte de rehabilitación de hombro, 4 pacientes, 8 vídeos únicos, 631 ventanas, validación LOPO.

| Metrica | Valor |
|---|---|
| Balanced accuracy media por pliegue LOPO (%) | 72,19 |
| Balanced accuracy agrupada LOPO (%) | 75,80 |
| Accuracy agrupada LOPO (%) | 85,10 |
| Macro-F1 agrupado LOPO | 0,7318 |

No se han publicado resultados de benchmarks en la información disponible para tareas estándar (MMLU, HumanEval, GSM8K, etc.), porque el modelo no cubre esas tareas. La comprobación con datos públicos reportada en la model card indica un AUC de 0,69 a 0,80 en sujetos excluidos del entrenamiento, sin detallar el conjunto ni la metodología completa.

## Requisitos de hardware

- Inferencia en CPU: el modelo tiene 2,66 kB de peso y opera sobre características precalculadas; no requiere GPU.
- La extracción de pose 2D (MediaPipe) es la parte más costosa del pipeline y determina los requisitos reales; debe ejecutarse en CPU o GPU según el flujo de vídeo.
- GPU recomendadas: no aplica al clasificador. La extracción de pose puede beneficiarse de cualquier GPU consumer (RTX 3050 o superior), aunque no se documentan requisitos concretos.
- Cabe en cualquier GPU consumer y en equipos sin GPU; el límite práctico es el coste de decodificación de vídeo y de inferencia de pose.
- Opciones de despliegue: Python con `ml2d.py` y `pipeline.py`; espacio de Hugging Face; reentrenamiento en el navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles de forma explícita; el muestreo del espacio es de 5 Hz (0,2 s por muestra) y cada ventana cubre 3,2 s con avance de 0,8 s.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa cuantitativa con otros clasificadores de calidad de ejercicio basados en pose 2D. Como referencias cualitativas de la misma categoría:

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RehabMotion Lite 2D (este) | Regresión logística sobre características cinemáticas | Ventanas de pose 2D (MediaPipe/H36M) | Apache 2.0 con etiqueta `research-only` | Hugging Face |
| Clasificadores ST-GCN / PoseC3D | Redes de grafos espacio-temporales | Esqueletos 2D o 3D | Varía según implementación | Repositorios públicos |
| Modelos de calidad de ejercicio con vídeo (3D-CNN, transformers de vídeo) | Redes profundas | Fotogramas de vídeo o pose 3D | No disponible | No disponible |

Las redes ST-GCN y PoseC3D suelen requerir GPU y más datos de entrenamiento, mientras que este modelo prioriza tamaño (2,66 kB) y ejecución en CPU. No se dispone de parámetros, contexto ni resultados comparables de esas alternativas en la información disponible.

## Limitaciones y advertencias

- Las etiquetas `FAIL`, `NEAR` y `PASS` miden la concordancia con una referencia de vídeo; el propio autor advierte de que no establecen calidad clínica del ejercicio.
- Cohorte de entrenamiento muy pequeña: 4 pacientes, 8 vídeos y 631 ventanas, con validación LOPO. La generalización a otros pacientes, cámaras y ejercicios no está demostrada.
- Solo los ejercicios de Codman y de palo tienen etiquetas de referencia del estudio; las mediciones de abducción, escalada de pared y rotación externa son descriptivas.
- La etiqueta `research-only` acompaña a la licencia Apache 2.0; conviene revisar el alcance previsto antes de un uso comercial o clínico.
- Depende de la calidad de la estimación de pose 2D (MediaPipe); oclusiones, ángulos de cámara adversos o ropa que interfiera degradan las características de entrada.
- La entrada es de una sola vista 2D, por lo que la profundidad y la rotación del hombro se infieren de forma aproximada.
- Riesgo de alucinación no aplicable en su sentido habitual por ser un clasificador; el riesgo equivalente es la sobreconfianza en ventanas ambiguas.
- La información de idioma es `en`; no se documenta soporte multilingüe.
- Resultados de benchmarks no verificados (`verified: false` en el `model-index`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/pose-logistic-regression-2d
- Repositorio de la variante RehabMotion-Lite-2D: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Pesos (`model.safetensors`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en el navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Guía técnica (GUIDE.md): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/blob/main/GUIDE.md
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
