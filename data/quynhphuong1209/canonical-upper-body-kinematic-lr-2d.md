# quynhphuong1209/canonical-upper-body-kinematic-lr-2d

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador de regresión logística publicado por el usuario quynhphuong1209 en Hugging Face, orientado al análisis de ejercicios de rehabilitación de hombro a partir de vídeo. No es un modelo de lenguaje ni una red neuronal profunda: el artefacto `model.safetensors` ocupa 2.660 bytes y contiene cuatro tensores F32 con 593 valores almacenados, de los cuales 354 coeficientes y tres interceptores corresponden al clasificador y 236 valores son la media y la escala de las 118 características de entrada.

El modelo recibe ventanas de 16 poses 2D (extraídas con MediaPipe y convertidas al formato H36M) y devuelve una etiqueta entre `FAIL`, `NEAR` y `PASS` que indica el grado de acuerdo con una referencia de ángulos de hombro y codo. Está etiquetado con el pipeline `video-classification` y los tags `rehabmotion`, `shoulder-rehabilitation`, `pose-estimation` y `logistic-regression`.

Su relevancia es acotada pero concreta: demuestra que un clasificador de 2,66 kB entrenado sobre 8 vídeos de 4 pacientes puede ejecutarse en CPU sin checkpoints adicionales y servir como línea base reproducible para investigación en rehabilitación. El propio autor advierte que es de uso exclusivamente investigador y que las etiquetas provienen de una regla de ángulos sin valoración clínica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre 118 caracteristicas cinematicas extraidas de ventanas de 16 poses 2D |
| Parametros totales | 354 coeficientes + 3 interceptores (clasificador); 593 valores almacenados en total incluyendo media y escala de las 118 caracteristicas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses a 5 Hz (3,2 segundos por ventana, avance de 4 muestras = 0,8 segundos) |
| Tipos de cuantizacion | No disponible (pesos en F32) |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache 2.0 (con aviso adicional de uso solo para investigacion en la model card) |
| Formato de pesos | safetensors (F32, 2.660 bytes en disco) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer, MoE ni SSM. Se trata de una regresion logistica multiclase que opera sobre un vector de 118 caracteristicas calculadas a partir de ventanas de 16 poses 2D. La extraccion de pose se realiza con MediaPipe (33 puntos) y se convierte al esquema de 17 puntos de Human3.6M mediante la funcion `mediapipe_to_h36m` incluida en el paquete `ml2d`. Las ventanas se muestrean a 5 Hz y cada una cubre 3,2 segundos con un desplazamiento de 0,8 segundos.

El entrenamiento se realizo sobre una cohorte de rehabilitacion de hombro con 4 pacientes, 8 videos unicos y 863 ventanas, evaluada con validacion leave-one-patient-out (LOPO). El autor indica que el reajuste desde las ocho grabaciones originales reproduce exactamente los pesos publicados. Las etiquetas de referencia se derivan de una regla basada en angulos de hombro y codo, sin puntuacion clinica independiente. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable dado el tipo de modelo.

## Capacidades

- Clasificacion de ventanas de movimiento en tres clases: `FAIL`, `NEAR` y `PASS`.
- Analisis de ejercicios de hombro a partir de video grabado con telefono movil.
- Extraccion de caracteristicas cinematicas 2D a partir de poses MediaPipe convertidas a H36M.
- Estimacion de acuerdo con una referencia de angulos de hombro y codo.
- Ejecucion en CPU sin checkpoints adicionales.
- Calculo de frecuencia de movimiento a partir de ciclos completos en la linea temporal de origen (independiente de la velocidad de reproduccion).
- Mediciones descriptivas adicionales en el Space asociado para abduccion, escalada en pared y rotacion externa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del ingles declarado.

## Casos de uso

- Linea base de investigacion en rehabilitacion de hombro: util para comparar clasificadores mas complejos contra un modelo trivial de 2,66 kB sobre la misma cohorte LOPO de 863 ventanas.
- Prototipado rapido de pipelines de analisis de movimiento: el paquete `pipeline.py` procesa un video, genera un video de esqueleto superpuesto y frames anotados a 5 Hz, ademas de CSV y JSON con la prediccion y la referencia angular.
- Validacion de que un video casero grabado con telefono es suficiente para obtener una senal de calidad de movimiento, aunque sea aproximada y solo en investigacion.
- Docencia y demostraciones: el ejemplo incluido con 16 poses sinteticas del ejercicio de palo permite ejecutar el modelo en CPU sin datos propios.
- Analisis de ejercicios Codman y de palo (pulley), los unicos con etiquetas de referencia en el estudio.
- Extraccion de caracteristicas cinematicas para alimentar modelos posteriores: las 118 caracteristicas por ventana pueden reutilizarse como entrada de clasificadores mas sofisticados.
- Comparacion con RehabMotion Fusion 3D, version en 3D del mismo proyecto, para evaluar la ganancia de la tercera dimension frente a la vista 2D fija.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| Mean Fold LOPO Balanced Accuracy (%) | 61,63 |
| Pooled LOPO Balanced Accuracy (%) | 64,83 |
| Pooled LOPO Accuracy (%) | 75,67 |
| Pooled LOPO Macro-F1 | 0,6226 |

Cohorte de evaluacion: Shoulder Rehab Cohort, 4 pacientes, 8 videos unicos, 863 ventanas, validacion LOPO.

Dato adicional de la model card: en el ejercicio Codman la balanced accuracy fue del 32,20 % y el clasificador etiqueto 5 de 5 ventanas `FAIL` como `PASS`.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. El artefacto pesa 2.660 bytes en F32 y se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente para la inferencia del clasificador.
- Cabe en cualquier GPU consumer (y en CPU); no hay restriccion de memoria.
- Opciones de despliegue: ejecucion directa en Python con el paquete `ml2d` y el pipeline incluido; tambien hay un Space de Hugging Face (RehabMotion Playground) para uso interactivo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita. El muestreo del pipeline es de 5 Hz (0,2 segundos por muestra) y las ventanas avanzan 0,8 segundos, lo que fija el ritmo de procesamiento del analisis de video.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Lite 2D (este modelo) | Regresion logistica sobre caracteristicas de pose 2D | 354 coeficientes + 3 interceptores | Ventana de 16 poses a 5 Hz (3,2 s) | Apache 2.0 (uso investigador segun model card) | Hugging Face, Space y pipeline Python |
| RehabMotion Fusion 3D | Modelo del mismo autor, fusion 3D | No disponible | No disponible | No disponible | Hugging Face (quynhphuong1209/RehabMotion-Fusion-3D) |
| Otros clasificadores de accion basados en esqueleto | Redes profundas sobre secuencias de pose | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente investigador segun la model card, pese a la licencia Apache 2.0 del repositorio; existe una aparente tension entre ambos metadatos que conviene resolver antes de cualquier uso comercial.
- Las etiquetas de referencia provienen de una regla de angulos sin valoracion clinica independiente; las predicciones no establecen calidad clinica del ejercicio.
- Cohortes muy pequenas: 4 pacientes, 8 videos, 863 ventanas. La generalizacion a nuevos pacientes, camaras o ejercicios no esta demostrada.
- Balanced accuracy media LOPO de 61,63 %, insuficiente para uso clinico.
- En el ejercicio Codman la balanced accuracy cae al 32,20 % y el modelo clasifico 5 de 5 ventanas `FAIL` como `PASS`, un falso negativo critico en contexto de rehabilitacion.
- Depende de una vista 2D fija; la extraccion de pose con MediaPipe introduce errores que se propagan a las caracteristicas.
- Solo se dispone de etiquetas de referencia para los ejercicios Codman y de palo (pulley); el resto de mediciones del Space son descriptivas.
- Idioma declarado: solo ingles.
- No apto para tool calling, agentes ni razonamiento; es un clasificador de ventanas de pose.
- Riesgo de sobreajuste a la cohorte y a la configuracion de captura del estudio original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/canonical-upper-body-kinematic-lr-2d
- Space de demostracion: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- RehabMotion Fusion 3D: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Coleccion del autor: https://huggingface.co/collections/quynhphuong1209/shoulder-rehabilitation
- Sitio del proyecto: https://rehab-ai-monitor.com
- Perfil del autor: https://huggingface.co/quynhphuong1209
- Guia tecnica (GUIDE.md) y configuracion (config.json): referenciados en la model card del repositorio
