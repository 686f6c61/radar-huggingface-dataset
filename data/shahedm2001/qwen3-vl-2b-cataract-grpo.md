# shahedm2001/qwen3-vl-2b-cataract-grpo

## Resumen

Qwen3-VL-2B Cataract Surgery GRPO es un ajuste fino multimodal del modelo Qwen/Qwen3-VL-2B-Instruct, desarrollado por el usuario shahedm2001, especializado en el analisis de video quirurgico de cirugia de cataratas (facoemulsificacion). El modelo acepta como entrada un video quirurgico (50 fotogramas) junto con un prompt de texto y genera una salida clinica estructurada en JSON, cubriendo tareas como razonamiento clinico de opcion multiple, localizacion temporal, deteccion de fronteras de transicion entre fases quirurgicas e identificacion de instrumentos.

La relevancia del modelo reside en su metodologia de entrenamiento: un curriculum de optimizacion de politica relativa de grupo (GRPO) en dos etapas con recompensas deterministas basadas en reglas, disenado para resolver la asimetria entre tareas categoricas de baja cardinalidad (preguntas de opcion multiple con linea base del 25 %) y tareas categoricas de alta cardinalidad (reconocimiento de 13 fases quirurgicas con linea base del 7,69 %). El resultado son pesos fusionados en BFloat16 de 16 bits listos para inferencia directa con transformers.

El modelo se distribuye bajo licencia Apache 2.0, con un tamano de repositorio de 14,6 GB, y esta etiquetado como compatible con endpoints. Su ambito declarado es el ingles ("en") y su pipeline es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL-2B-Instruct (vision-language multimodal) |
| Parametros totales | no disponible (el alcance del recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son BFloat16 de 16 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, BFloat16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct y se entrena en dos fases de ajuste supervisado previas (referenciadas por el checkpoint base shahedm2001/qwen3-vl-2b-cataract-sft-stage2) seguidas de un curriculum GRPO en dos etapas con recompensas deterministas basadas en reglas. La etapa 1 (Fundacion Multi-Tarea GRPO) comprende 532 pasos globales del optimizador sobre 4.252 clips de video, con G = 4 rollouts por prompt y micro-prompt batching; la composicion del dataset es 80,5 % preguntas de opcion multiple quirurgicas (1.141 de observacion visual, 1.142 de identificacion de paso, 1.141 de identificacion de instrumento), 10,0 % tareas espacio-temporales continuas (214 de localizacion temporal y 210 de deteccion de fronteras) y 9,5 % clasificacion de fases (203 de timestamp a fase y el resto no especificado). La etapa 2 (Especializacion de fases y alineamiento continuo) comprende 64 pasos globales sobre 506 clips, con 80 % de tareas de fase, 10 % de replay de preguntas de opcion multiple y 10 % de tareas continuas, usando G = 8 rollouts por prompt y un buffer de replay ancla para evitar el olvido catastrofico.

La innovacion tecnica destacable es la separacion en dos etapas para abordar el cuello de botella de exploracion y la trampa de ventaja cero en tareas de alta cardinalidad: en la etapa 1 las preguntas de opcion multiple alcanzaron cerca del 100 % de acierto, la localizacion temporal (tIoU) crecio de 0,49 a 0,76 y el reconocimiento de fases se estanco en torno al 36-42 % con una tasa de desviacion estandar cero del 62,6 %; en la etapa 2 la tasa de gradiente cero bajo de aproximadamente el 63 % a menos del 15 % y la precision de fases subio al 65-75 %, manteniendo las preguntas de opcion multiple cerca del 100 %. El entrenamiento se realizo con TRL y PEFT, y los datos de telemetria de ejecucion y checkpoints intermedios se publican en un dataset separado.

## Capacidades

- Analisis de video quirurgico de cirugia de cataratas (facoemulsificacion) a partir de 50 fotogramas y un prompt de texto.
- Razonamiento clinico de opcion multiple: observacion visual, identificacion de paso e identificacion de instrumentos quirurgicos.
- Localizacion temporal de eventos quirurgicos (metrica tIoU) y deteccion de fronteras de transicion entre fases.
- Reconocimiento de fases quirurgicas en 13 clases (P01 a P13).
- Generacion de salida clinica estructurada en JSON.
- Capacidad multimodal de vision y video heredada de la arquitectura Qwen3-VL-2B-Instruct.
- Capacidad conversacional (pipeline image-text-to-text).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Capacidades multilingues: unicamente ingles declarado.

## Casos de uso

- Revision automatica de videos quirurgicos: el modelo procesa 50 fotogramas de una intervencion y devuelve la fase quirurgica y los eventos relevante en JSON, lo que permite etiquetar y clasificar grabaciones de archivo sin revision manual.
- Control de calidad en quirofano simulado o docencia: clasificacion de la fase actual (P01-P13) para verificar que la secuencia de pasos de la facoemulsificacion se ejecuta en el orden correcto.
- Segmentacion temporal de videos para bibliotecas quirurgicas: la localizacion temporal y la deteccion de fronteras permiten indexar automaticamente clips de cataratas por fase e instrumento.
- Identificacion de instrumentos en video: util para auditar la instrumentacion utilizada en cada paso del procedimiento y generar informes estructurados.
- Generacion de conjuntos de datos etiquetados: las salidas JSON del modelo se pueden usar como preanotacion para acelerar la creacion de datasets de video quirurgico de cataratas.
- Evaluacion educativa en oftalmologia: las preguntas de opcion multiple de observacion visual permiten construir cuestionarios interactivos basados en fotogramas reales de cirugia.
- Investigacion en refuerzo aplicado: el repositorio de telemetria (dataset qwen3-vl-2b-cataract-grpo-runs) sirve como referencia reproducible para estudiar GRPO en tareas multiobjetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el formato de evaluacion estandar (MMLU, HumanEval, GSM8K, etc.). La model card unicamente reporta metricas internas del proceso de entrenamiento GRPO, recogidas en la tabla siguiente.

| Metrica | Etapa 1 (pasos 1-532) | Etapa 2 (pasos 533-596) |
|---|---|---|
| Acierto en MCQs | ~100 % | ~100 % |
| Localizacion temporal (tIoU) | 0,49 -> 0,76 | no disponible |
| Precision en reconocimiento de fases (13 clases) | 36-42 % | 65-75 % |
| Tasa de desviacion estandar cero | 62,6 % | <15 % |
| Rollouts por prompt (G) | 4 | 8 |
| Clips de entrenamiento | 4.252 | 506 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos publicados son BFloat16 de 16 bits y el repositorio ocupa 14,6 GB, pero el alcance del recuento de parametros no esta verificado por el autor, por lo que no se infiere el tamano de pesos a partir de el.
- Procesamiento de video de 50 fotogramas por inferencia: incrementa el consumo de memoria de activaciones respecto a una imagen unica (no se publican cifras).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers y qwen-vl-utils (citados por el autor); compatibilidad con endpoints declarada en las etiquetas. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shahedm2001/qwen3-vl-2b-cataract-grpo | no disponible (base Qwen3-VL-2B) | no disponible | 65-75 % en fases; ~100 % en MCQs (metricas internas) | apache-2.0 | Hugging Face, 21 descargas, 0 likes |
| Qwen/Qwen3-VL-2B-Instruct | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| shahedm2001/qwen3-vl-2b-cataract-sft-stage2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint previo del mismo autor) |

No se dispone de resultados comparativos publicados frente a otros modelos de analisis de video quirurgico en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance estrecho: el modelo esta especializado en video quirurgico de cataratas; fuera de ese dominio su comportamiento no esta garantizado.
- Riesgo de alucinacion: la model card no incluye evaluaciones de calibracion ni advertencias especificas sobre alucinacion; la precision en reconocimiento de fases (65-75 %) implica un 25-35 % de errores en esa tarea.
- Sesgos conocidos: no disponibles.
- Idiomas: solo se declara ingles, por lo que entradas en castellano u otros idiomas no estan soportadas oficialmente.
- Longitud de contexto: no disponible; la entrada de video esta fijada a 50 fotogramas segun la model card.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct puede tener condiciones propias que no se detallan en la informacion disponible.
- Uso en produccion: los propios autores presentan el modelo como orientado a investigacion en analisis clinico quirurgico; no se declara validacion clinica ni regulatoria y no debe usarse para decision clinica sin supervision.
- Los pesos estan fusionados en BFloat16; no se publican versiones cuantizadas (GGUF, AWQ, GPTQ) en la informacion disponible.
- Repositorio de 14,6 GB: la descarga e inferencia requieren espacio y memoria significativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Checkpoint SFT previo: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-stage2
- Dataset de ejecuciones y checkpoints intermedios: https://huggingface.co/datasets/shahedm2001/qwen3-vl-2b-cataract-grpo-runs
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
