# quynhphuong1209/2D-Machine-Learning-Computer-Vision

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador de visión por computador orientado a la evaluación de ejercicios de rehabilitación de hombro a partir de vídeo 2D. Lo desarrolla el usuario de Hugging Face `quynhphuong1209` y se publica bajo el identificador `quynhphuong1209/2D-Machine-Learning-Computer-Vision`, con el pipeline `video-classification`.

El modelo no es una red neuronal profunda: es una regresión logística (354 coeficientes y 3 interceptos) que opera sobre 118 características cinemáticas extraídas de ventanas de 16 poses esqueléticas 2D, lo que permite ejecutarlo íntegramente en CPU sin GPU y sin subir el vídeo a ningún servidor. Su función es clasificar cada ventana en `FAIL`, `NEAR` o `PASS` respecto a una referencia angular, para ejercicios como el péndulo de Codman y el ejercicio de palo.

Es relevante ahora por su enfoque ligero y reproducible: el fichero de pesos ocupa 2.660 bytes en disco, el entrenamiento puede repetirse en el navegador del usuario con etiquetas propias y el modelo expone métricas LOPO (leave-one-patient-out) declaradas por el autor sobre un cohorte de 4 pacientes y 631 ventanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística sobre 118 características cinemáticas extraídas de ventanas de 16 poses 2D (sin red neuronal profunda en el clasificador) |
| Parametros totales | 354 coeficientes logísticos y 3 interceptos (593 valores almacenados en total, incluyendo 236 valores de media y escala de las 118 características) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses a 5 Hz (3,2 segundos), con avance de 4 muestras (0,8 segundos) |
| Tipos de cuantizacion | No disponible (los tensores se almacenan en F32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con etiqueta adicional `research-only` en los tags) |
| Formato de pesos | safetensors (`model.safetensors`, 2.660 bytes en disco); exportación adicional a `.npz` para `finetune.py` |

## Arquitectura y entrenamiento

El clasificador es una regresión logística multiclase con tres salidas (`FAIL`, `NEAR`, `PASS`). La entrada no son píxeles, sino 118 características cinemáticas calculadas a partir de ventanas de 16 poses 2D convertidas al formato H36M mediante `mediapipe_to_h36m`. Entre esas características se incluyen ángulos de hombro y codo, trayectorias de muñeca, visibilidad y medidas de movimiento de la extremidad. El fichero `model.safetensors` contiene cuatro tensores F32: los 354 coeficientes, los 3 interceptos y los 236 valores de normalización (media y escala de las 118 características).

El entrenamiento se realizó sobre un cohorte de rehabilitación de hombro compuesto por 4 pacientes, 8 vídeos únicos y 631 ventanas, evaluado con validación cruzada LOPO (dejando un paciente fuera en cada pliegue). El autor documenta además un proceso de ajuste con etiquetas propias desde el navegador (pestaña Train del Playground), que compara el modelo reentrenado frente a los pesos publicados sobre pacientes no vistos. En una comprobación con datos públicos, un clasificador reajustado sobre estas características separó repeticiones correctas de incorrectas con un AUC de 0,69 a 0,80 en personas excluidas del entrenamiento. No se documenta el uso de RLHF ni de DPO, algo coherente con la naturaleza no generativa del modelo.

## Capacidades

- Clasificación de ventanas de vídeo 2D de ejercicios de hombro en tres clases: `FAIL`, `NEAR`, `PASS`.
- Extracción de 118 características cinemáticas por ventana (ángulos de hombro y codo, posición y trayectoria de la muñeca, visibilidad, métricas de movimiento).
- Evaluación sobre dos ejercicios con etiquetas de referencia de estudio: péndulo de Codman y ejercicio de palo (con la opción `pulley`).
- Medidas descriptivas adicionales en el Space: abducción, escalada en pared y rotación externa (sin etiquetas de referencia de estudio).
- Cálculo de la frecuencia de movimiento a partir de ciclos completos en la línea temporal original, independiente de la velocidad de reproducción.
- Ejecución en CPU sin GPU y sin subir el vídeo a servidores externos.
- Entrenamiento y reajuste del clasificador en el navegador con etiquetas propias y exportación de un `model.safetensors` o `.npz`.
- Análisis de vídeo por línea de comandos con generación de vídeo de esqueleto superpuesto, fotogramas anotados y ficheros CSV/JSON con comparación frente a una referencia angular externa.
- Capacidades multilingües: no disponible (el único idioma declarado es inglés).
- Tool calling, agentes y razonamiento multi-paso: no disponibles (no es un modelo generativo).
- Visión general: no, únicamente clasificación de pose 2D sobre vídeo.

## Casos de uso

- Monitorización domiciliaria de ejercicios de hombro: el paciente graba con el móvil y el modelo clasifica cada ventana de 3,2 segundos en `FAIL`, `NEAR` o `PASS`, permitiendo al fisioterapeuta revisar la adherencia sin subir vídeo a la nube.
- Telemedicina en red limitada: al ejecutarse en CPU con 2.660 bytes de pesos, puede desplegarse en dispositivos donde no hay GPU ni conexión estable, clasificando localmente la ejecución del ejercicio.
- Investigación biomecánica reproducible: las 118 características con nombre explícito permiten auditar qué medida (ángulo de hombro, trayectoria de la muñeca, visibilidad) impulsa cada decisión, en lugar de usar cajas negras.
- Reajuste a nuevos ejercicios de brazo: el usuario etiqueta repeticiones propias en la pestaña Train del Playground y obtiene un `model.safetensors` o `.npz` sin subir datos, con evaluación sobre personas excluidas del entrenamiento.
- Integración en pipelines de valoración angular: `pipeline.py` exporta CSV y JSON comparando la predicción 2D con una referencia angular separada y marca discrepancias, útil para protocolos de calidad de vídeo en evaluación fisioterapéutica.
- Selección y filtrado de datos de entrenamiento: clasificar automáticamente ventanas de ejercicios para descartar repeticiones incorrectas antes de entrenar modelos de rehabilitación más complejos.
- Docencia y validación de métodos ligeros: sirve de referencia reproducible (regresión logística con pesos de 2.660 bytes) frente a modelos de pose más pesados en asignaturas de visión por computador.
- Prototipado rápido en el navegador: el Space permite probar con un clip una sola vez sin instalar dependencias, útil para decidir si el enfoque de características cinemáticas cubre la necesidad antes de invertir en un pipeline completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (marcados como no verificados, `verified: false`):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| RehabMotion Lite 2D (Kinematic LR) | Shoulder Rehabilitation Exercise Quality (2D Pose Windows) | Shoulder Rehab Cohort (4 pacientes, 8 vídeos, 631 ventanas, LOPO) | Exactitud equilibrada media por pliegue LOPO (%) | 72,19 |
| RehabMotion Lite 2D (Kinematic LR) | Ibídem | Ibídem | Exactitud equilibrada agregada LOPO (%) | 75,8 |
| RehabMotion Lite 2D (Kinematic LR) | Ibídem | Ibídem | Exactitud agregada LOPO (%) | 85,1 |
| RehabMotion Lite 2D (Kinematic LR) | Ibídem | Ibídem | Macro-F1 agregado LOPO | 0,7318 |

El autor documenta además una comprobación con datos públicos en la que un clasificador reajustado sobre estas características separó repeticiones correctas de incorrectas con AUC entre 0,69 y 0,80 en personas excluidas del entrenamiento. No se publican resultados en benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el clasificador corre en CPU, con un fichero de pesos de 2.660 bytes en F32.
- GPU recomendadas: ninguna necesaria; el modelo está diseñado para ejecutarse sin GPU.
- Compatibilidad con GPU de consumo: sí, innecesaria; con CPU es suficiente.
- Opciones de despliegue: el flujo documentado es descargar el repositorio con Hugging Face CLI e instalarlo con `requirements.txt`; para el pipeline completo, `requirements-pipeline.txt` y `pipeline.py` (con salida de vídeo de esqueleto, fotogramas anotados y CSV/JSON). También está disponible el Space de Hugging Face para uso interactivo. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, coherente con la naturaleza no generativa del modelo.
- Latencia y throughput: no disponibles; el muestreo del Space es a 5 Hz (0,2 segundos por muestra) y cada ventana cubre 16 poses con avance de 0,8 segundos entre ventanas consecutivas.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de la misma categoría (clasificación de calidad de ejercicios de rehabilitación con características cinemáticas 2D y regresión logística). Por tanto, la comparativa se marca como no disponible.

| Criterio | RehabMotion Lite 2D | Alternativa 1 | Alternativa 2 |
|---|---|---|---|
| Parametros | 354 coeficientes logísticos | No disponible | No disponible |
| Contexto | Ventana de 16 poses a 5 Hz | No disponible | No disponible |
| Rendimiento | Exactitud equilibrada LOPO media 72,19 % | No disponible | No disponible |
| Licencia | Apache 2.0 (tag `research-only`) | No disponible | No disponible |
| Disponibilidad | Hugging Face, Space y entrenamiento en navegador | No disponible | No disponible |

## Limitaciones y advertencias

- Las etiquetas `FAIL`, `NEAR` y `PASS` miden el acuerdo con una referencia de vídeo, no la calidad clínica del ejercicio; el autor lo advierte explícitamente en la model card.
- Cohorte de evaluación pequeños: 4 pacientes, 8 vídeos únicos y 631 ventanas en validación LOPO, lo que introduce alta varianza en las métricas.
- Las métricas están marcadas como no verificadas (`verified: false`) en el `model-index`.
- El tag `research-only` convive con una licencia `apache-2.0`; antes de un uso comercial conviene confirmar la interpretación de esa restricción con los autores.
- Solo hay etiquetas de referencia de estudio para los ejercicios de Codman y de palo; abducción, escalada en pared y rotación externa se ofrecen únicamente como medidas descriptivas en el Space.
- El modelo trabaja sobre pose 2D: errores del estimador de pose, oclusiones, ángulos de cámara no frontales y cambios de visibilidad degradarán las características cinemáticas y, en consecuencia, la clasificación.
- No es un modelo generativo ni acepta entrada de texto o de píxeles 3D; no ofrece razonamiento, generación de código ni tool calling.
- El idioma declarado es exclusivamente inglés, tanto en la metadatos como en la model card y el código.
- En el ejemplo rápido se aclara que el clasificador devuelve etiquetas de acuerdo con una referencia de vídeo y no atestigua calidad clínica; cualquier uso en producción sanitaria debe superar validación prospectiva adicional.
- El tamaño del repositorio se reporta como 0,0 GB, lo que concuerda con la ligereza de los pesos; no debe inferirse ningún tamaño de modelo generativo a partir del recuento de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision
- Espacio de demostración: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pestaña de entrenamiento en el navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Peso del modelo: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision/resolve/main/model.safetensors
- Guía técnica: `GUIDE.md` (referenciada en la model card)
- GIF de demostración: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision/resolve/main/motion.gif
- Diagrama estático: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision/resolve/main/skeleton.png
- Nota: la model card cita enlaces a `https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D` para recursos adicionales (`GUIDE.md`, `requirements.txt`, `model.safetensors`); la URL correspondiente al modelo listado es el identificador indicado arriba.
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
