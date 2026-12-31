# sk20220/easysmartinput-macbert-base-zh-tw

## Resumen
EasySmartInput MacBERT-Base-TW es un modelo de lenguaje BERT de 102,3 millones de parámetros derivado de `hfl/chinese-macbert-base` y ajustado por el autor `sk20220` para el motor de entrada EasySmartInput, enfocado en escritura con zhuyin (bopomofo) y entrada mixta chino-inglés en taiwanés tradicional (`zh-TW`). Resuelve dos tareas simultáneas sobre un mismo tronco compartido: la reordenación semántica de homófonos en zhuyin (mediante un objetivo de masked language modeling) y la restauración en tiempo real de puntuación en seis clases (sin signo, coma, punto, signo de interrogación, signo de admiración y signo de pausa o enumeración).

Su relevancia actual radica en que empaqueta los pesos en formatos orientados a producción local: un archivo `model.safetensors` con la cabeza de puntuación (`punctuation_head.pt`), más exportaciones listas para ejecutar en macOS Apple Silicon con Core ML (INT8, 87 MiB) y en Windows x64 con ONNX (QUInt8 por canal, con cabezal FP32, 196 MiB). Todo ello bajo licencia Apache-2.0, lo que facilita su integración en aplicaciones de escritorio sin dependencia de clústeres GPU.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, MacBERT-Base) con dos cabezales: MLM y clasificador de puntuación de 6 clases |
| Parametros totales | 102.290.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo BERT-Base de arquitectura estándar, la model card no declara la ventana exacta) |
| Tipos de cuantizacion | FP32 (original); INT8 en la exportación Core ML; QUInt8 per-channel con cabezal FP32 en la exportación ONNX |
| Idiomas soportados | zh (chino, con especialización en taiwanés tradicional `zh-TW` y entrada mixta chino-inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (+ `punctuation_head.pt` para el cabezal), además de paquetes Core ML (zip) y ONNX (zip) |

## Arquitectura y entrenamiento
El modelo se construye sobre `hfl/chinese-macbert-base`, un transformer tipo BERT de 12 capas y 102M parámetros, y añade un cabezal adicional de clasificación en 6 clases para los signos de puntuación. El entrenamiento combina tres objetivos: MLM con enmascaramiento continuo de grupos de 1 a 3 caracteres, una pérdida contrastiva de negativos duros basada en homófonos de zhuyin generados con `libchewing`, y una pérdida conjunta para la restauración de puntuación. Además, se protegen los casos negativos de títulos nominales sin puntuación para evitar insertar signos indebidamente.

El conjunto de datos consta de 500.000 frases de chino tradicional de Taiwán sometidas a limpieza y deduplicación, sin caracteres exclusivos del simplificado ni expresiones de alta frecuencia de China continental. Las fuentes son `wikimedia/wikipedia` (versión `20231101.zh`, calibrada con OpenCC `s2twp`, CC BY-SA 3.0), `HPLT/HPLT2.0_cleaned` (`zho_Hant`, CC0-1.0), `voidful/DRCD` (CC BY-SA 3.0) y `SetFit/amazon_massive_intent_zh-TW` (CC BY 4.0). La selección final del checkpoint se realizó mediante Model Soup, con pesos `0.30 Ep1 + 0.30 Ep2 + 0.40 Smoke` en el tronco y `0.50 Ep1 + 0.50 Ep2` en el cabezal de puntuación.

## Capacidades
- Reordenación semántica de homófonos de zhuyin para candidatos de entrada provenientes de `libchewing`, orientada a expresiones habituales del chino tradicional de Taiwán.
- Restauración automática de puntuación en seis clases: sin signo, coma (`，`), punto (`。`), interrogación (`？`), exclamación (`！`) y pausa o enumeración (`、`), con disparo por pausa de tecleo.
- Manejo de entrada mixta chino-inglés durante la composición.
- Rellenado de huecos (*fill-mask*) mediante el objetivo MLM original, tal como declara el pipeline del Hub.
- Ejecución local en macOS Apple Silicon (Core ML INT8) y Windows x64 (ONNX QUInt8), sin requerir GPU en la nube.
- Inferencia de baja latencia apta para software de escritorio, gracias a las exportaciones cuantizadas de 87 MiB y 196 MiB.
- No dispone de tool calling, function calling, visión, audio, modo de razonamiento explícito ni capacidades de agente.

## Casos de uso
- Motor de entrada IME en macOS: el paquete Core ML INT8 (87 MiB) se integra en el flujo de tecleo para ordenar candidatos de zhuyin y colocar puntuación con latencia reducida en Apple Silicon.
- Motor de entrada IME en Windows: la exportación ONNX QUInt8 (196 MiB) se carga en una aplicación nativa x64 para reordenar homófonos mientras se teclea, sin dependencias de CUDA.
- Revisión automática de puntuación en textos taiwaneses: a partir de frases sin signos, el cabezal de 6 clases inserta comas y puntos de cierre y marca interrogaciones por pausa, útil en editores de notas o gestores de correo.
- Transcripción y limpieza de subtítulos en chino tradicional: el modelo recompone el puntuado de oraciones segmentadas generadas por reconocimiento de voz en `zh-TW`.
- Preprocesado para pipelines de NLP en taiwanés: como generador de etiquetas MLM locales, sirve para filtrar candidatos en sistemas de corrección ortográfica o de desambiguación homofónica de bajo coste.
- Aplicaciones de escritorio offline con privacidad: el despliegue local (Core ML u ONNX) permite procesar texto sin enviar datos a servidores externos, adecuado para entornos corporativos.
- Auxiliar en formularios y buscadores locales: la restauración de puntuación y la reordenación de candidatos mejoran la precisión de consultas escritas en zhuyin sin teclado predictivo en la nube.

## Benchmarks y rendimiento
Los datos proceden de una evaluación propia del autor sobre tres conjuntos: `eval_zh_tw` (322 preguntas en taiwanés tradicional, sin solapamiento con entrenamiento), `benchmark.py` (66 preguntas) y una prueba de estrés de 28 casos denominada «detall 28».

| Modelo o versión | `eval_zh_tw` MLM (256) | Puntuación (64) | Detall 28 (estrés) | `benchmark.py` (66) |
|---|---:|---:|---:|---:|
| `hfl/chinese-macbert-base` original | 78,9 % (202) | 84,4 % (sin cabezal dedicado) | 26/28 | 58/66 |
| `ckiplab/bert-base-chinese` (referencia) | 91,4 % (234) | 37,5 % (sin cabezal dedicado) | 27/28 | 62/66 |
| Este modelo en FP32 (Model Soup) | 91,0 % (233) | 93,8 % (60) | 28/28 | 62/66 |
| Este modelo en Core ML INT8 (macOS) | 91,8 % (235) | validación de cabezales duales superada | 28/28 | no disponible |
| Este modelo en ONNX INT8 (Windows) | 91,4 % (234) | 90,6 % (58) | 28/28 | no disponible |

## Requisitos de hardware
- El modelo completo en FP32 ocupa aproximadamente 392 MiB (pesos safetensors más `punctuation_head.pt`); la inferencia cabe en memoria de CPU con varios gigabytes disponibles.
- La exportación Core ML INT8 ocupa 87 MiB y está pensada para Apple Silicon (M1, M2, M3 y superiores), con un consumo de memoria inferior a 200 MiB en tiempo de ejecución.
- La exportación ONNX QUInt8 ocupa 196 MiB y está orientada a CPU x64 en Windows; no requiere GPU dedicada.
- Con 102M parámetros, podría ejecutarse además en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090) usando PyTorch o vLLM, aunque el caso de uso declarado es local en CPU.
- Opciones de despliegue: Sofinferencia en PyTorch, Core ML (macOS), ONNX Runtime (Windows y Linux) o cualquier runtime compatible con BERT, como llama.cpp a través de las versiones con soporte de arquitectura BERT, o Transformers con el pipeline `fill-mask`.
- Latencia y throughput concretos no disponibles en la información proporcionada; el empaquetado de 87 MiB para Core ML está orientado a respuesta interactiva por pulsación.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad | Rendimiento en la evaluación del autor |
|---|---|---|---|---|---|---|
| EasySmartInput MacBERT-Base-TW (este modelo) | 102,3 M | no disponible | MLM + puntuación en 6 clases (zh-TW) | Apache-2.0 | Hugging Face, Core ML, ONNX | 91,0 % MLM, 93,8 % puntuación |
| `hfl/chinese-macbert-base` | ~102 M (BERT-Base) | no disponible | MLM en chino | Apache-2.0 | Hugging Face | 78,9 % MLM, 84,4 % puntuación |
| `ckiplab/bert-base-chinese` | ~102 M (BERT-Base) | no disponible | MLM y tareas PST en chino | revisar la del modelo base | Hugging Face | 91,4 % MLM, 37,5 % puntuación |

## Limitaciones y advertencias
- El modelo está especializado en chino tradicional de Taiwán; su rendimiento en chino simplificado o en registros con expresiones de alta frecuencia de China continental no está documentado y el entrenamiento excluyó explícitamente este último caso.
- La evaluación presentada proviene del propio autor sobre conjuntos propios (`eval_zh_tw`, `benchmark.py`, «detall 28»); no hay una validación independiente publicada ni comparaciones con estándares amplios.
- Al ser un BERT de 102M, no admite generación libre de textos largos ni razonamiento multi-paso; su salida puntuación o candidatos MLM es la esperada.
- No soporta tool calling, modos de razonamiento con etiquetas think ni acceso a herramientas externas, por lo que no es adecuado para agentes.
- Aunque la licencia declarada es Apache-2.0 y permite uso comercial, conviene verificar la licencia de las fuentes de datos (Wikimedia CC BY-SA 3.0, HPLT CC0, DRCD CC BY-SA 3.0, SetFit MASSIVE CC BY 4.0) si se distribuye la aplicación final con fines no estrictamente internos.
- Riesgo de alucinación en el relleno de huecos MLM y de insertar puntuación incorrecta en títulos, abreviaturas o listas sin contexto; el autor declara medidas específicas contra títulos sin puntuación, pero no cobertura general de casos raros.
- Los hashes SHA-256 de los paquetes Core ML y ONNX vienen dados por el autor; conviene verificarlos al descargar antes de usar en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sk20220/easysmartinput-macbert-base-zh-tw
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
- Referencia de evaluación: https://huggingface.co/ckiplab/bert-base-chinese
- Repositorio del proyecto EasySmartInput: https://github.com/johnnydddd/EasySmartInput
- Dataset de entrenamiento (Wikipedia, `20231101.zh`): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HPLT 2.0: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
- Dataset DRCD: https://huggingface.co/datasets/voidful/DRCD
- Dataset SetFit MASSIVE zh-TW: https://huggingface.co/datasets/SetFit/amazon_massive_intent_zh-TW
