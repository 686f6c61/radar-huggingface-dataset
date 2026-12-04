# sasakiy84/text-defragment-lite

## Resumen

Text Defragmenter Lite v0.5 es un modelo discriminativo de continuacion de texto disenado especificamente para reconstruir oraciones fragmentadas en salidas de OCR en japones e ingles. Lo desarrolla sasakiy84 y se distribuye como un fine-tuning de microsoft/mdeberta-v3-base, cuantizado a 4 bits, con un tamano de descarga de aproximadamente 87,22 MB. Su funcion no es generar texto libre, sino clasificar: recibe un fragmento ancla (la cola de un rectangulo de OCR) y entre uno y cinco fragmentos candidatos, y devuelve el identificador del candidato que continua la misma oracion, o `null` si el ancla ya cierra la oracion, si ningun candidato encaja o si el modelo decide abstenerse.

El problema que aborda es recurrente en digitalizacion de documentos: los motores de OCR segmentan el texto en rectangulos que cortan oraciones a mitad, y reconstruir el orden logico requiere decidir que fragmento sigue a cual. Este modelo resuelve esa decision de emparejamiento local sin necesidad de un LLM generativo, lo que permite ejecutarlo en CPU con un coste computacional muy bajo.

Es relevante ahora por su enfoque de inferencia local y su empaquetado ligero: la familia incluye tres variantes (estandar de 288,38 MB, Lite de 87,22 MB y Lite Lite de 9,93 MB), lo que permite elegir el compromiso entre precision y huella en funcion del pipeline. La version Lite es una vista previa con una precision declarada del 83,45% sobre el conjunto de test, por debajo del objetivo del 95% que se ha fijado el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base), tarea de clasificacion/ranking sobre pares ancla-candidato |
| Parametros totales | no disponible (modelo base mdeberta-v3-base; el autor no publica el recuento exacto de la variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantizacion aplicada al modelo base segun la model card) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | other (licencia personalizada; enlace a LICENSE y NOTICE.md en el repo) |
| Formato de pesos | no disponible (repo de 0,1 GB con script de inferencia `predict_joint_none.py` y `requirements.txt`) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/mdeberta-v3-base, un encoder transformer multilingue, y se ajusta para una tarea de seleccion entre candidatos. Segun la model card, se usa principalmente la version cuantizada a 4 bits del base. El entrenamiento se realizo sobre el split `train` de text-defragment-dataset v1, construyendo entradas en las que la misma oracion original aparece con distintas perturbaciones de ruido OCR, de modo que el modelo aprende tanto a ordenar candidatos como a decidir cuando debe abstenerse (devolver `null`). El umbral de decision se selecciono sobre el split `dev` de la misma version del dataset, con el objetivo de contener los falsos positivos.

Hay dos detalles tecnicos destacables. Primero, cuando un rectangulo candidato contiene varias oraciones, el modelo tambien puntua solo el texto hasta la primera oracion y, si esa puntuacion coincide con la del texto completo en el primer puesto, promedia ambas. Segundo, para candidatos en ingles con cuatro o cinco opciones, el modelo lee conjuntamente el ancla y los candidatos y los compara entre si, incluyendo el texto resultante de concatenar el inicio de cada candidato al final del ancla. No se documenta en la informacion disponible el uso de RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Seleccion de continuacion de oracion: dado un ancla y entre 1 y 5 candidatos, devuelve el `candidate_id` correcto o `null`.
- Abtencion calibrada: devuelve `null` cuando el ancla ya completa la oracion, cuando la continuacion correcta no esta entre los candidatos o cuando el modelo no se considera seguro.
- Deteccion de duplicados: si otro candidato tiene el mismo texto que el elegido tras recortar espacios, devuelve `null`.
- Procesamiento bilingue japones-ingles en el mismo modelo.
- Manejo de ruido OCR: entrenado con perturbaciones sinteticas sobre el texto original.
- Puntuacion multi-oracion: evalua candidatos con varias oraciones usando el prefijo hasta la primera oracion y el texto completo.
- Inferencia local en CPU mediante interfaz JSONL por linea de comandos.
- No soporta generacion de texto libre, tool calling, agentes ni vision.

## Casos de uso

- Reconstruccion de lecturas OCR en digitalizacion de documentos: se pasan los rectangulos adyacentes como candidatos al ancla y el modelo decide cual continua la oracion, permitiendo reordenar bloques de texto de forma automatica en pipelines de archivo y bibliotecas digitales.
- Post-procesado de PDF escaneados en japones: tras el OCR, los fragmentos cortados por saltos de columna o de linea se reensamblan consultando al modelo entre los rectangulos vecinos, reduciendo la intervencion manual en la correccion de maquetacion.
- Limpieza de subtitulos y transcripciones: cuando un OCR o un sistema de subtitulado parte frases entre lineas, el modelo elige la continuacion correcta entre las lineas candidatas y descarta las que no encajan.
- Normalizacion de datos para entrenamiento de LLM: al preparar corpus extraidos de escaneos, el modelo ayuda a fusionar fragmentos y a descartar continuaciones erroneas, mejorando la calidad del texto antes de tokenizar.
- Extraccion de texto de formularios y facturas: para campos multilinea donde el OCR separa etiqueta y valor, el modelo puede determinar si el fragmento siguiente pertenece a la misma oracion o es un campo independiente (devolviendo `null`).
- Despliegue en entornos sin GPU: al ejecutarse en CPU con un paquete de 87,22 MB, encaja en servicios de digitalizacion on-premise o en contenedores ligeros donde no hay acelerador disponible.
- Filtrado de candidatos en sistemas de busqueda documental: sirve como etapa de ranking barata que descarta continuaciones improbables antes de invocar un modelo mayor.

## Benchmarks y rendimiento

| Dataset y split | Casos | Precision | Falsos positivos | Omisiones |
|---|---:|---:|---:|---:|
| text-defragment-dataset v1 `test` | 2.000 | 83,45% | 114 | 217 |

Comparacion con la version anterior segun la model card: v0.4 registraba 118 falsos positivos y 212 omisiones, con una precision del 83,50%; v0.5 reduce los falsos positivos a 114 y aumenta las omisiones a 217, con una precision del 83,45%. La metrica incluye los casos cuya etiqueta correcta es `null`. El objetivo declarado por el autor es alcanzar el 95% de precision. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de uso previsto; el modelo esta pensado para ejecucion en CPU. En GPU, el paquete de 87,22 MB de descarga cabe holgadamente en cualquier tarjeta con mas de 1 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede alojar el modelo sin problema, aunque el diseno apunta a CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual.
- Opciones de despliegue: el repositorio incluye un punto de entrada de CPU (`python predict_joint_none.py`) que lee JSONL por entrada estandar; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo esas herramientas no son el cauce natural.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (test v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-defragment-lite (este) | no disponible | no disponible | 83,45% | other | Hugging Face, 87,22 MB |
| text-defragment (estandar) | no disponible | no disponible | no disponible en la informacion | other | Hugging Face, 288,38 MB |
| text-defragment-lite-lite | no disponible | no disponible | no disponible en la informacion | other | Hugging Face, 9,93 MB |
| microsoft/mdeberta-v3-base | no disponible | no disponible | no aplica (modelo base, no afinado para esta tarea) | MIT (modelo base) | Hugging Face |

La comparativa mas directa es dentro de la propia familia del autor, que ofrece tres tamanos con el mismo proposito. No se dispone de datos de precision de las variantes estandar y Lite Lite en la informacion proporcionada, por lo que no es posible ordenarlas por calidad. Frente a un LLM generativo usado como emparejador, este modelo ofrece un coste de inferencia mucho menor a cambio de una tarea mucho mas restringida.

## Limitaciones y advertencias

- Precision por debajo del objetivo: 83,45% frente al 95% declarado por el autor; 217 omisiones y 114 falsos positivos sobre 2.000 casos de test.
- Version de vista previa: la model card la etiqueta explicitamente como preview, con posible inestabilidad en el comportamiento entre versiones.
- Alcance limitado a dos idiomas (japones e ingles); no hay evidencia de comportamiento en castellano ni en otras lenguas.
- Restriccion de uso: la licencia es "other" y la model card indica que la version de vista previa puede usarse para evaluacion local; el uso comercial requiere revisar LICENSE y NOTICE.md, que incluyen las fuentes y condiciones de los materiales de entrenamiento.
- Dependencia del formato de entrada: exige JSONL con un ancla y entre 1 y 5 candidatos con `id` unicos; fuera de ese contrato el modelo no opera.
- Ambiguedad por duplicados: si dos candidatos coinciden en texto tras recortar espacios, devuelve `null`, lo que puede descartar continuaciones validas en documentos con repeticiones.
- Riesgo de error en cadenas largas: al resolver el emparejamiento por pares, los errores pueden propagarse al reconstruir oraciones de muchos fragmentos.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling; usarlo fuera de la tarea de seleccion no es adecuado.
- Sin datos publicados sobre sesgos, contexto maximo ni rendimiento en hardware especifico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sasakiy84/text-defragment-lite
- Demo publica: https://huggingface.co/spaces/sasakiy84/text-defragment-demo
- Variante estandar: https://huggingface.co/sasakiy84/text-defragment
- Variante Lite Lite: https://huggingface.co/sasakiy84/text-defragment-lite-lite
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Licencia: https://huggingface.co/sasakiy84/text-defragment-lite/blob/main/LICENSE
- Aviso legal y fuentes: https://huggingface.co/sasakiy84/text-defragment-lite/blob/main/NOTICE.md
- Registro de evaluacion: https://huggingface.co/sasakiy84/text-defragment-lite/blob/main/evaluation.json
