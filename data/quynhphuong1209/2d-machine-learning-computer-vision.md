# quynhphuong1209/2D-Machine-Learning-Computer-Vision

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador de ventanas de pose 2D orientado al análisis de ejercicios de rehabilitación de hombro. Lo desarrolla el usuario de Hugging Face quynhphuong1209 y se publica bajo el identificador de repositorio `quynhphuong1209/2D-Machine-Learning-Computer-Vision`. No es un modelo de lenguaje ni una red neuronal profunda: es una regresión logística de 354 coeficientes y tres interceptores (2,66 kB en disco, 593 valores almacenados en `model.safetensors`) que consume 118 características cinemáticas extraídas de ventanas de 16 poses (3,2 segundos a 5 Hz) y devuelve una de tres etiquetas: `FAIL`, `NEAR` o `PASS`.

El problema que resuelve es la evaluación automática de la calidad de ejecución de ejercicios de fisioterapia de hombro a partir de un vídeo grabado con un teléfono. El pipeline externo (MediaPipe, 33 puntos) extrae el esqueleto, se convierte al formato H36M y la regresión logística puntúa cada ventana comparándola con una referencia angular de hombro y codo. Su relevancia radica en que demuestra que un clasificador de apenas 2,6 kB, entrenable y reproducible en CPU, puede aportar señal útil en escenarios de telesalud o seguimiento domiciliario, aunque con métricas modestas y un alcance estrictamente de investigación.

La arquitectura no es un transformer: es un modelo lineal sobre características geométricas. La longitud de contexto no aplica en el sentido de LLM; la ventana temporal efectiva es de 16 poses (3,2 s con avance de 0,8 s). El modelo está etiquetado como `research-only` en sus tags, pese a declarar licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (modelo lineal) sobre 118 caracteristicas cinematicas extraidas de ventanas de pose 2D |
| Parametros totales | 354 coeficientes de clasificacion + 3 interceptores (593 valores almacenados en total, incluidos 236 de media y escala de las 118 caracteristicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses (3,2 s a 5 Hz, avance de 4 muestras / 0,8 s); no aplica contexto de LLM |
| Tipos de cuantizacion | No disponible (pesos F32 en `model.safetensors`) |
| Idiomas soportados | Ingles (`en`) en documentacion y etiquetas; el modelo opera sobre coordenadas, no sobre texto |
| Licencia | Apache 2.0 (tag adicional `research-only`) |
| Formato de pesos | safetensors (F32, 2.660 bytes en disco) |
| Tamano del repositorio | 0,0 GB |
| Pipeline | `video-classification` |
| Entrada | 33 puntos de esqueleto MediaPipe convertidos a H36M, muestreo a 5 Hz |
| Salida | Etiqueta por ventana: `FAIL`, `NEAR` o `PASS` |

## Arquitectura y entrenamiento

El modelo es una regresion logistica multiclase. Cada ventana de 16 poses 2D se transforma en 118 caracteristicas cinematicas (angulos proyectados de hombro y codo, trayectorias de muñeca, etc.) que se estandarizan con la media y la escala almacenadas en el propio fichero de pesos. Sobre esas 118 caracteristicas estandarizadas se aplican 354 coeficientes (118 x 3 clases) y tres interceptores para producir las probabilidades de `FAIL`, `NEAR` y `PASS`. No hay capas ocultas, atencion ni mecanismo de secuencia aprendido: la informacion temporal queda codificada implícitamente en las caracteristicas agregadas de la ventana.

El entrenamiento se realizo sobre una cohorte de rehabilitación de hombro con 4 pacientes, 8 vídeos únicos y 863 ventanas, evaluada con validación leave-one-patient-out (LOPO). Las etiquetas provienen de una regla angular sobre una referencia de vídeo, no de valoraciones clínicas independientes. El autor indica que reajustar el modelo desde las ocho grabaciones originales reproduce exactamente los pesos publicados, lo que facilita la reproducibilidad. No se documenta uso de RLHF, DPO ni datos sinteticos de entrenamiento (aunque el ejemplo incluido usa 16 poses sintéticas de un ejercicio de palo). El pipeline de extracción de pose emplea MediaPipe (33 puntos) y una conversión a H36M.

## Capacidades

- Clasificacion de ventanas de pose 2D en tres niveles de acuerdo con una referencia angular: `FAIL`, `NEAR`, `PASS`.
- Analisis de ejercicios de hombro (abduccion, escalada en pared, rotacion externa, Codman y ejercicio de palo/polea) a partir de vídeo de telefono.
- Extraccion de caracteristicas cinematicas (118 por ventana) a partir de esqueletos de 33 puntos.
- Calculo de frecuencia de movimiento a partir de ciclos completos en la linea temporal original, independiente de la velocidad de reproduccion.
- Medidas descriptivas adicionales en el Space: abduccion, escalada en pared y rotacion externa.
- Generacion de resultados numericos (CSV/JSON) y visualizaciones (vídeo de esqueleto superpuesto, fotogramas anotados) mediante el script `pipeline.py`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni generacion de texto.

## Casos de uso

- Seguimiento domiciliario de ejercicios de hombro: el paciente graba con el telefono, MediaPipe extrae el esqueleto y el clasificador etiqueta cada ventana de 3,2 s como `FAIL`, `NEAR` o `PASS`, permitiendo generar un informe CSV/JSON de adherencia y calidad aproximada sin infraestructura de GPU.
- Telesalud y triaje remoto en fisioterapia: el fisioterapeuta recibe un resumen de ventanas y fotogramas anotados para priorizar revisiones, usando el modelo como filtro previo y no como diagnostico.
- Investigacion en reconocimiento de acciones basado en esqueleto: el modelo sirve como linea base reproducible (regresion logistica sobre 118 caracteristicas) para comparar con redes profundas en cohortes pequenas con validacion LOPO.
- Prototipado rapido en CPU: al ocupar 2,66 kB y no requerir GPU, se puede integrar en un portatil, un movil o un contenedor ligero para validar pipelines de captura y extraccion de pose antes de invertir en modelos mayores.
- Auditoria de calidad de captura: la comparacion entre la prediccion 2D y la referencia angular permite marcar desacuerdos y detectar grabaciones mal encuadradas o movimientos atipicos.
- Docencia y demostracion de pipelines de vision por computador: el ejemplo incluido con 16 poses sinteticas y el Space interactivo permiten ilustrar el flujo completo MediaPipe -> H36M -> caracteristicas -> clasificador sin dependencias pesadas.
- Monitorizacion de frecuencia de movimiento: el calculo de ciclos completos en la linea temporal original permite estimar repeticiones independientemente de la velocidad de reproduccion del vídeo.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy media por fold (LOPO) | 61,63 % | Cohort de 4 pacientes, 8 videos, 863 ventanas |
| Balanced accuracy agrupada (LOPO) | 64,83 % | Cohort de 4 pacientes, 8 videos, 863 ventanas |
| Accuracy agrupada (LOPO) | 75,67 % | Cohort de 4 pacientes, 8 videos, 863 ventanas |
| Macro-F1 agrupado (LOPO) | 0,6226 | Cohort de 4 pacientes, 8 videos, 863 ventanas |
| Balanced accuracy en Codman | 32,20 % | Subconjunto Codman |
| Falsos positivos criticos | 5/5 ventanas `FAIL` etiquetadas como `PASS` | Subconjunto Codman |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el clasificador ocupa 2,66 kB en F32 y se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente; el cuello de botella es la extraccion de pose con MediaPipe, que tambien corre en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU (Raspberry Pi, moviles, contenedores ligeros).
- Opciones de despliegue: script Python propio (`pipeline.py` con `requirements-pipeline.txt`), libreria `ml2d` incluida en el repositorio, y Hugging Face Space `RehabMotion-Playground`. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Latencia y throughput: no disponibles de forma explicita; el muestreo es de 5 Hz (0,2 s por muestra) y las ventanas avanzan cada 0,8 s, por lo que el coste dominante es el procesado de vídeo con MediaPipe, no la inferencia del clasificador.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros modelos de la misma categoria. Como referencia interna del propio autor, existe RehabMotion Fusion 3D (https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D), pero no se aportan datos de sus metricas ni especificaciones en la informacion disponible.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| RehabMotion Lite 2D (Kinematic LR) | 354 coeficientes + 3 interceptores | 16 poses (3,2 s a 5 Hz) | Apache 2.0 (tag `research-only`) | Hugging Face, Space, pipeline Python |
| RehabMotion Fusion 3D | No disponible | No disponible | No disponible | Hugging Face (referenciado por el autor) |
| Otras alternativas de la categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cohorte de entrenamiento y evaluacion muy pequena (4 pacientes, 8 videos, 863 ventanas), lo que limita la generalizacion a otros pacientes, camaras, angulos y condiciones de iluminacion.
- Balanced accuracy media LOPO de 61,63 % y accuracy agrupada de 75,67 %: rendimiento modesto, insuficiente para uso clinico autonomo.
- En el subconjunto Codman, balanced accuracy de 32,20 % y 5/5 ventanas `FAIL` clasificadas como `PASS`: riesgo alto de falsos negativos en un ejercicio concreto.
- Las etiquetas provienen de una regla angular sobre una referencia de vídeo, no de valoraciones clinicas independientes; las etiquetas `PASS`/`NEAR`/`FAIL` describen acuerdo con la referencia, no calidad clinica del ejercicio.
- El modelo esta marcado como `research-only` en sus tags, aunque la licencia declarada sea Apache 2.0; debe revisarse la compatibilidad antes de cualquier uso comercial o clinico.
- Depende de la calidad de la extraccion de pose con MediaPipe; oclusiones, encuadres deficientes o ropa que confunda al detector degradan la entrada.
- Solo se han validado con etiquetas de referencia los ejercicios Codman y de palo/polea; el resto de mediciones del Space son descriptivas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks de LLM.
- La evaluacion se limita a un unico idioma declarado (`en`) en la documentacion; el modelo en si opera sobre coordenadas y no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision
- Pesos del modelo: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Modelo relacionado RehabMotion Fusion 3D: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Coleccion del autor: https://huggingface.co/collections/quynhphuong1209/shoulder-rehabilitation
- Web del proyecto: https://rehab-ai-monitor.com
- Perfil del autor: https://huggingface.co/quynhphuong1209
- Guia tecnica y metodo de revision: referenciada en la model card como `GUIDE.md` dentro del repositorio
- GIF de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
