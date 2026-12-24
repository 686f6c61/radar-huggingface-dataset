# qmmughal/openscamdefense-model

## Resumen

OpenScamDefense Local ONNX Text MLP (`osd_text_mlp_v1`) es un clasificador de texto ONNX disenado para la deteccion de phishing y estafas (scam detection), desarrollado por qmmughal dentro del proyecto OpenScamDefense. El modelo resuelve el problema de la clasificacion binaria de mensajes potencialmente fraudulentos en entornos locales, con enfasis en privacidad (procesamiento sin conexion y sin telemetria) y explicabilidad.

Tecnicamente es un perceptron multicapa compacto de arquitectura `2048 -> 64 -> 1` que opera sobre n-gramas de palabras y caracteres usando hashing determinista mediante `text_featurizer.py`. Se distribuye en formato ONNX en dos variantes: FP32 (525.352 bytes) e INT8 cuantizada dinamicamente (133.988 bytes), lo que permite ejecucion en CPU sin GPU.

El modelo esta entrenado sobre un corpus sintetico muy pequeno (50 muestras sin PII) y declarado como indice heuristico no calibrado de caracter asesor, no como garantia de seguridad. Su relevancia radica en su ligereza y soporte multilingue (en, es, fr, de, pt, id), aunque su rendimiento en produccion debe considerarse limitado por el volumen y naturaleza del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP sobre n-gramas hasheados (2048 -> 64 -> 1) |
| Parametros totales | No disponible (calculable a partir de las capas: ~131.000) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 e INT8 dinamica |
| Idiomas soportados | en, es, fr, de, pt, id |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`osd_text_mlp_v1.onnx`, `osd_text_mlp_v1_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un perceptron multicapa de tres capas (`2048 -> 64 -> 1`) que recibe como entrada una representacion vectorial de 2048 dimensiones obtenida mediante hashing determinista de n-gramas de palabras y caracteres. Esta featurizacion se realiza con `text_featurizer.py`, un componente separado del repositorio OpenScamDefense. No se emplea atencion ni mecanismos secuenciales; la clasificacion se obtiene por propagacion directa sobre el vector de features hasheado.

El entrenamiento se realizo sobre 50 muestras sinteticas sin datos personales (`synthetic_train_v1.jsonl`), disjuntas del conjunto de evaluacion `OpenScamBench`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La salida del modelo se combina con el resto de `DetectionPipeline` para producir un indice heuristico de riesgo en escala 0-100, no calibrado. La cuantizacion dinamica INT8 reduce el tamano del artefacto en aproximadamente un 75% (de 525 KB a 134 KB).

## Capacidades

- Clasificacion binaria de texto como phishing/scam o legitimo.
- Operacion 100% en CPU mediante ONNX Runtime, sin requisitos de GPU.
- Soporte multilingue declarado para en, es, fr, de, pt e id.
- Integracion en pipelines de deteccion de fraude y ciberseguridad.
- Procesamiento local orientado a privacidad (sin llamadas externas).
- Explicabilidad declarada como parte del ecosistema OpenScamDefense (indice heuristico 0-100).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Filtrado de correos y mensajes en clientes de correo locales: el clasificador puede ejecutarse en CPU sobre el cuerpo del mensaje para marcar potenciales intentos de phishing antes de mostrarselo al usuario, gracias a su reducido tamano y a la ausencia de dependencias externas.
- Analisis de formularios y comentarios en aplicaciones web: interceptar texto introducido por usuarios y puntuarlos con el indice heuristico 0-100 para bloquear o revisar contenidos sospechosos en tiempo real.
- Integracion en gateways de mensajeria (SMS, chats corporativos): usar el modelo INT8 (0,422 ms de latencia medida en CPU) para clasificar grandes volumenes de mensajes sin coste de infraestructura GPU.
- Sistemas de soporte a analistas SOC: complementar reglas y reputacion de URL con una senal textual adicional de phishing sobre el cuerpo de los tickets o correos reportados.
- Endpoints de proteccion en navegadores o extensiones: cargar el modelo ONNX empaquetado en una extension para alertar al usuario sobre textos sospechosos sin enviar datos a servidores externos.
- Proyectos con requisitos de privacidad (sanidad, banca, sector publico): el procesamiento exclusivamente local y la ausencia de PII en el entrenamiento facilitan despliegues con restricciones regulatorias.
- Investigacion en clasificacion de fraude: servir como linea base ligera frente a la que comparar modelos basados en transformers o LLM.

## Benchmarks y rendimiento

Resultados observados por el autor junto con `DetectionPipeline` sobre el banco `OpenScamBench`:

| Conjunto | Muestras | Accuracy | Precision | Recall | F1 | FPR | ECE (10 bins) | Brier |
|---|---|---|---|---|---|---|---|---|
| `synthetic_eval_v1.jsonl` | 64 | 0,9844 | 0,9778 | 1,0000 | 0,9888 | 0,0500 | 0,1458 | 0,0406 |
| `synthetic_eval_v2.jsonl` | 40 (multimodal) | 1,0000 | no disponible | no disponible | 1,0000 | 0,0000 | no disponible | no disponible |

| Metrica de inferencia | FP32 | INT8 |
|---|---|---|
| Latencia CPU | 5,338 ms | 0,422 ms |
| Tamano del artefacto | 525.352 bytes | 133.988 bytes |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se dispone de comparativas con modelos similares publicadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion exclusivamente en CPU; el modelo pesa 525 KB en FP32 y 134 KB en INT8).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna.
- Cabe en cualquier dispositivo, incluidos moviles y sistemas embebidos (tamano inferior a 1 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/onnxruntime-web), integracion en extensiones de navegador, contenedores ligeros; no aplica vLLM, llama.cpp ni TGI por su naturaleza de clasificador ONNX.
- Latencia estimada: 5,338 ms en FP32 y 0,422 ms en INT8 por inferencia en CPU segun datos del autor.
- Throughput: no disponible; potencia de inferencia superior a 2.000 clasificaciones por segundo en INT8 con una sola CPU segun la latencia reportada (calculo derivado, no reportado oficialmente).

## Comparativa con modelos similares

No hay modelos comparables publicados con el mismo perfil (clasificador ONNX de phishing ligero y multilingue) en la informacion proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenScamDefense `osd_text_mlp_v1` | MLP ONNX | ~131.000 (derivado) | No disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Alternativas de phishing detection basadas en transformers | No disponible | No disponible | No disponible | No disponible | No disponible |
| Clasificadores de spam ligueros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre solo 50 muestras sinteticas sin PII: alto riesgo de sobreajuste y de sesgo hacia los patrones sinteticos del corpus.
- El indice de riesgo 0-100 se declara heuristico y no calibrado; el ECE de 0,1458 en `synthetic_eval_v1` refleja una calibracion deficiente de las probabilidades.
- Un nivel de riesgo bajo nunca garantiza que un mensaje sea seguro.
- La evaluacion se realizo sobre datasets sinteticos propios (`OpenScamBench`), no sobre corpus reales de phishing en produccion; el rendimiento real puede diferir significativamente.
- La arquitectura de n-gramas hasheados no captura contexto largo ni dependencias semantica finas mas alla de las ventanas de n-gramas.
- No se documenta el proceso de entrenamiento ni la composicion detallada del dataset; la reproducibilidad completa no esta garantizada.
- Licencia Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones de redistribucion.
- El autor lo posiciona explicitamente como indice asesor, no como sistema autonomo de bloqueo.
- Descargas y likes nulos en el momento de la ficha; sin evidencia de adopcion en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/qmmughal/openscamdefense-model
- Repositorio GitHub del proyecto: https://github.com/qmmughal/OpenScamDefense
