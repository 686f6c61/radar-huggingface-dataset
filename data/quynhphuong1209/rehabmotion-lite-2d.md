# quynhphuong1209/RehabMotion-Lite-2D

## Resumen
RehabMotion Lite 2D es un clasificador ligero de calidad de movimiento para ejercicios de rehabilitación de hombro a partir de vídeo 2D. Lo desarrolla el usuario quynhphuong1209 y se publica en Hugging Face como un pipeline de clasificación de vídeo orientado a investigación. El modelo convierte una grabación de móvil en ventanas de 16 poses de las que extrae 118 características cinemáticas de hombro y codo (ángulos y trayectorias del esqueleto) y aplica una regresión logística que devuelve etiquetas `FAIL`, `NEAR` o `PASS` frente a una referencia en vídeo.

El valor práctico radica en que el clasificador pesa 2,66 kB (cuatro tensores F32 con 593 valores almacenados: 354 coeficientes, 3 interceptos y la media y escala de las 118 características) y se ejecuta completamente en CPU, sin GPU ni subida de datos, lo que permite procesar vídeos de pacientes en local. Incluye un playground que permite reentrenar el clasificador en el navegador con clips propios y exportar los pesos en safetensors o NPZ, lo que facilita adaptarlo a otros ejercicios de brazo.

Es relevante porque demuestra un patrón útil para IA clínica de bajo coste: separar la extracción de pose 2D (MediaPipe, convertida a formato H36M) de un clasificador lineal interpretable, con evaluación por paciente (LOPO, leave-one-patient-out) sobre una cohorte pequeña pero transparente, y con todas las características etiquetadas para trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (regresión logística multiclase) sobre características cinemáticas de pose 2D; no es una red neuronal profunda |
| Parametros totales | 354 coeficientes + 3 interceptos (clasificador); 593 valores almacenados en total, incluidos media y escala de las 118 características |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses, muestreada a 5 Hz (3,2 s de movimiento por ventana, con avance de 4 muestras, 0,8 s) |
| Tipos de cuantizacion | No disponible; pesos en F32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (etiqueta `research-only` en los tags del repositorio) |
| Formato de pesos | safetensors (`model.safetensors`, 2.660 bytes); también exportable a `.npz` |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura en dos etapas. Primero se estima el esqueleto 2D del brazo con MediaPipe y se convierte al formato H36M (`mediapipe_to_h36m`). A continuación, cada ventana de 16 poses se resume en 118 características cinemáticas con nombre propio, que incluyen ángulos proyectados de hombro y codo, trayectorias de la muñeca y medidas derivadas. Sobre esas características se ajusta una regresión logística multiclase con tres clases (`FAIL`, `NEAR`, `PASS`) contra una referencia de ángulo.

El entrenamiento y la evaluación se realizan sobre una cohorte reducida: 4 pacientes, 8 vídeos únicos y 631 ventanas, con validación cruzada *leave-one-patient-out* (LOPO). No se informa de número de tokens (es una arquitectura clásica sin entrenamiento de lenguaje), ni de RLHF/DPO, ni de composición de datos más allá de la cohorte descrita. La model card menciona una validación adicional frente a datos públicos, en la que un clasificador reajustado sobre estas características separó repeticiones correctas de incorrectas con AUC 0,69–0,80 en pacientes no vistos en entrenamiento. El playground permite reentrenar el clasificador en navegador y comparar frente a los pesos publicados.

## Capacidades
- Clasificación de calidad de ejercicio de hombro en tres clases (`FAIL`, `NEAR`, `PASS`) frente a una referencia de vídeo.
- Extracción automática de 118 características cinemáticas por ventana a partir de pose 2D (MediaPipe → H36M).
- Evaluación orientada a rehabilitación de hombro: ejercicios Codman (pendular) y de palo/polea.
- Medidas descriptivas adicionales reportadas en el playground: abducción, ascenso por pared y rotación externa.
- Reentrenamiento del clasificador en el navegador con clips etiquetados propios y exportación a safetensors o NPZ.
- Inspeccionabilidad: nombres legibles de cada característica y vídeo de esqueleto superpuesto que muestra qué se midió.
- Ejecución en CPU sin GPU y sin subida de vídeo a servidor.
- Salidas estructuradas: vídeo overlay (`*_overlay.mp4`), frames anotados (`*_frames.zip`), CSV y JSON con comparación frente a referencia de ángulo y marcado de discrepancias.
- No soporta tool calling, ni agentes, ni generación de texto; el pipeline declarado es exclusivamente `video-classification`.

## Casos de uso
- Evaluación domiciliaria de ejercicios Codman o con palo: el paciente graba con el móvil y el modelo, ejecutado en CPU, emite `FAIL`/`NEAR`/`PASS` por ventana de 3,2 s sin enviar el vídeo a la nube, algo clave por privacidad de datos sanitarios.
- Herramienta de apoyo en consulta de fisioterapia: el vídeo overlay de esqueleto y las medidas de ángulo permiten al fisioterapeuta revisar la ejecución y validar discrepancias marcadas en el JSON frente a una referencia.
- Adaptación a nuevos ejercicios de brazo: reentrenar el clasificador sobre las 118 características con repeticiones etiquetadas del propio servicio; la model card reporta AUC 0,69–0,80 en sujetos no vistos en un conjunto público.
- Teleasistencia y seguimiento remoto: integrar el pipeline en una app que procese lotes de vídeos al final de la sesión y genere un informe con métricas (abducción, ascenso por pared, rotación externa).
- Prototipado de investigación en biomecánica: usar las características con nombre propio para estudios comparativos entre pacientes sin necesidad de infraestructura de GPU.
- Formación de pacientes: el vídeo con esqueleto superpuesto y las etiquetas por ventana sirven como visor educacional de referencia de postura.
- Auditoría de grabaciones anonimizadas en investigación clínica: al ser un modelo lineal interpretable con coeficientes exportables, las decisiones son revisables y versionables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (cohorte: 4 pacientes, 8 vídeos únicos, 631 ventanas, validación LOPO; métricas no verificadas):

| Métrica | Valor | Contexto |
|---|---|---|
| Balanced accuracy (media por pliegue LOPO) | 72,19 % | Media de los 4 pliegues LOPO |
| Balanced accuracy (pooled LOPO) | 75,80 % | Ventanas agregadas de LOPO |
| Accuracy (pooled LOPO) | 85,10 % | Ventanas agregadas de LOPO |
| Macro-F1 (pooled LOPO) | 0,7318 | Ventanas agregadas de LOPO |

Tarea: *Shoulder Rehabilitation Exercise Quality (2D Pose Windows)*, tipo `video-classification`. El autor reporta además, fuera del model-index, una separación con AUC 0,69–0,80 sobre datos públicos en personas fuera de entrenamiento. No se publican comparativas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM: 0 GB. La inferencia se ejecuta en CPU; el clasificador almacena 593 valores F32 (2,66 kB en disco).
- GPU recomendada: no requiere GPU. Cualquier CPU doméstica o de servidor es suficiente para inferencia.
- Perfiles objetivo: portátiles, móviles con backend de MediaPipe y servicios web ligeros. No aplica el criterio habitual de RTX 4090/A100/H100.
- Despliegue: scripts Python propios (`ml2d.py`, `pipeline.py`) y opción de reentrenamiento en el Playground de Hugging Face Spaces; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Muestreo: 5 Hz (0,2 s por muestra); ventana de 16 poses (3,2 s), paso de 4 muestras (0,8 s).
- Latencia y throughput: no se publican cifras. En la práctica, la mayor parte del coste proviene del paso de estimación de pose 2D (MediaPipe), no del clasificador.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros / complejidad | Ventana/contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RehabMotion Lite 2D | Regresión logística sobre 118 features cinemáticas 2D | 354 coeficientes + 3 interceptos | 16 poses a 5 Hz (3,2 s) | Vídeo 2D (pose) | Apache-2.0 (tag `research-only`) | Hugging Face + Space |
| RehabMotion Lite 2D (reentrenado por usuario) | Mismo pipeline, clasificador ajustado a otros ejercicios | Igual orden de magnitud | Igual | Igual | Apache-2.0 | Playground en navegador |
| Modelos de reconocimiento de acción basados en esqueleto (p.ej. ST-GCN y variantes) | Redes neuronales sobre grafos de esqueleto | Millones de parámetros | Variable | Vídeo/pose | Variable | Repos de investigación |
| Modelos 3D de estimación de pose humana (p.ej. H36M-based) | Redes profundas de estimación 3D | Decenas de millones | Por frame | Vídeo | Variable | Hugging Face o repos de investigación |

La información disponible no incluye benchmarks comparativos frente a otros modelos; las filas de ST-GCN y estimación 3D son referencias genéricas de categoría, no modelos concretos evaluados junto a este. No disponible como comparativa cuantitativa.

## Limitaciones y advertencias
- Cohort muy reducida: 4 pacientes, 8 vídeos y 631 ventanas; las métricas LOPO tienen alta varianza y no representan poblaciones amplias.
- Las etiquetas `FAIL`/`NEAR`/`PASS` indican acuerdo con una referencia en vídeo, no calidad clínica del ejercicio. La model card lo advierte explícitamente.
- Solo los ejercicios Codman y con palo tienen etiquetas de referencia del estudio; las demás medidas (abducción, ascenso por pared, rotación externa) son descriptivas.
- Dependencia de la estimación de pose 2D de MediaPipe: ángulos proyectados sensibles a ángulo de cámara, oclusiones, ropa y condiciones de luz.
- Sesgo potencial por los sujetos de la cohorte del estudio; no se informa de diversidad demográfica.
- Marca `research-only` en los tags del repositorio, aunque el campo de licencia es Apache-2.0; conviene aclarar con el autor antes de uso comercial y no se recomienda uso clínico sin validación adicional y supervisión profesional.
- No es un modelo de lenguaje: no tiene contexto textual ni soporte multilingüe; los textos de la interfaz están en inglés.
- No se reportan métricas de latencia ni de throughput, y las cifras de benchmark declaradas no están verificadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Pesos safetensors: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Reentrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Guía técnica: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/GUIDE.md
- Animación de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Vídeo del pipeline: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/pipeline.gif
- Configuración y evaluación: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/config.json
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
