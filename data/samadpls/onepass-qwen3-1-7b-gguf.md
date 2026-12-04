# samadpls/onepass-qwen3-1.7b-GGUF

## Resumen

onepass-qwen3-1.7b-GGUF es la distribucion en formato GGUF de onepass-decision-qwen3-1.7b, un modelo de decision de tipo "un solo pase" construido por samadpls sobre Qwen3-1.7B mediante un adaptador LoRA de aproximadamente 35 millones de parametros entrenables. En lugar de generar texto, el modelo recibe un estado textual y un conjunto de preguntas tipadas (si/no, eleccion unica o seleccion de nivel en una escala) y devuelve, en una sola pasada hacia delante, una distribucion de probabilidad sobre todas las respuestas posibles de todas las preguntas simultaneamente.

La relevancia del modelo reside en su enfoque de calibracion: se entreno sobre la proporcion de anotadores humanos que eligieron cada respuesta, no sobre una unica etiqueta mayoritaria, de modo que las probabilidades emitidas reflejan frecuencias humanas reales. Al leer las respuestas directamente de las puntuaciones del modelo, la salida no puede ser malformada, lo que elimina los fallos de parseo tipicos de los modelos generativos en tareas de clasificacion estructurada.

El modelo cuenta con 1.720.574.976 parametros totales, se distribuye bajo licencia Apache-2.0, soporta unicamente ingles y esta pensado para integrarse en pipelines de decision (atencion al cliente, agentes, moderacion) mediante llama.cpp o el runtime propio onepass. Esta version GGUF incluye los pesos cuantizados para su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA para cabeza de decision tipada |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenados | ~35 millones (LoRA) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; se menciona explicitamente el fichero Q8_0 (8 bits). Otras variantes no detalladas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y runtime onepass); el modelo base en safetensors |
| Temperatura de calibracion | 1.05 |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repo | 2.9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y le anade un adaptador LoRA que lo transforma en un cabezal de decision tipada. En lugar de generar tokens de respuesta, el modelo lee las puntuaciones de los criterios definidos en cada pregunta y las normaliza mediante una temperatura de calibracion fija de 1.05, produciendo una distribucion de probabilidad sobre todas las opciones de todas las preguntas en una sola pasada. Este diseno garantiza que la salida sea siempre estructuralmente valida y que el coste de inferencia sea el de un unico forward pass, sin decodificacion autoregresiva.

El entrenamiento utilizo 68.061 textos con 138.928 preguntas procedentes de 19 datasets abiertos, entre ellos BoolQ, MultiNLI, WANLI, UNLI, Civil Comments, PAWS, VitaminC, SMS Spam Collection, Banking77, CLINC OOS, DBpedia14, Hate Speech Offensive, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER. La innovacion clave es la calibracion frente a frecuencias humanas: el objetivo de entrenamiento no es la etiqueta mayoritaria, sino la proporcion de anotadores que eligieron cada opcion, lo que permite que las probabilidades emitidas sean interpretables como estimaciones de consenso humano.

## Capacidades

- Decision tipada si/no (formato noul) sobre un estado textual, con probabilidad calibrada de cada respuesta.
- Eleccion unica entre opciones definidas por el usuario (tipo choice), devolviendo distribucion sobre todas las alternativas.
- Seleccion de nivel en una escala ordenada (tipo level), util para intensidades y grados.
- Respuesta simultanea a multiples preguntas en una sola pasada, con independencia entre preguntas.
- Salida siempre bien formada: al no generar texto, no produce JSON invalido ni etiquetas mal cerradas.
- Probabilidades calibradas interpretables como frecuencia de anotadores humanos.
- Capacidad de clasificacion en dominios diversos: atencion al cliente, facturas, incidentes de seguridad, trazas de agentes, moderacion de contenido, deteccion de spam, analisis de sentimiento y emociones.
- Capacidad de verificacion de soporte de respuestas (RAGTruth), util para detectar alucinaciones en pipelines RAG.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible como generador; se usa como componente de decision dentro de agentes.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision y audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un mensaje de cliente, el modelo devuelve simultaneamente la probabilidad de que requiera reembolso y la del equipo adecuado (facturacion, tecnico), como muestra el ejemplo de la model card con probabilidades 0.92 y 0.95. Es adecuado porque la salida calibrada permite fijar umbrales de escalado a humanos.
- Moderacion de contenido: clasificacion de comentarios en categorias de odio, emocion o toxicidad usando los criterios definidos por el operador, con probabilidad interpretable para priorizar revision manual.
- Verificacion de respuestas en RAG: el modelo evalua si una respuesta generada esta soportada por el contexto recuperado (conjunto RAGTruth), con precision reportada de 0.760, integrable como filtro previo a la entrega al usuario.
- Deteccion de spam y clasificacion de intenciones: sobre SMS o consultas bancarias, usando los criterios del dominio para etiquetar y priorizar.
- Analisis de trazas de agentes: evaluacion de si una traza de agente cumple criterios de exito o seguridad (precision reportada de 0.574 en trazas de agente), util para monitorizacion de sistemas agenticos.
- Evaluacion de calidad de resumenes: seleccion de nivel de calidad de un resumen generado (SummEval), con mejora de precision de 0.073 a 0.376 tras el ajuste, para filtrar salidas antes de publicarlas.
- Procesamiento de facturas y documentos financieros: clasificacion de campos y estados (precision reportada de 0.654 en el conjunto de facturas) en pipelines de back office.
- Clasificacion de incidentes de seguridad: asignacion de severidad y categoria (precision reportada de 0.668) para triaje automatizado.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions, con las formulas del script oficial del benchmark:

| Modelo | Accuracy | KL from gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-1.7B sin ajuste | 0.278 | 1.914 | 0.812 | 0.611 |
| Frecuencias de etiquetas del train split (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 1.7B | 0.646 | 0.236 | 0.129 | 0.076 |

Desglose por tipo de pregunta y flujo de trabajo (onepass 1.7B):

| Categoria | Accuracy |
|---|---|
| Si/no | 0.755 |
| Eleccion unica | 0.605 |
| Seleccion de nivel | 0.594 |
| Trazas de agente | 0.574 |
| Atencion al cliente | 0.686 |
| Facturas | 0.654 |
| Incidentes de seguridad | 0.668 |

Conjuntos humanos retenidos (nunca vistos en entrenamiento):

| Conjunto | Respuesta mas comun | Accuracy antes → despues |
|---|---|---|
| CondaQA (negacion, si/no) | 0.483 | 0.495 → 0.476 |
| Cosmos QA (sentido comun, eleccion unica) | 0.260 | 0.529 → 0.506 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.073 → 0.376 |
| RAGTruth (respuesta soportada, si/no) | 0.768 | 0.476 → 0.760 |

La model card senala que la accuracy es mixta en estos conjuntos, pero que las probabilidades mejoran en todos ellos (la KL frente al gold cae en los cuatro).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 de un modelo de 1.7B ocupa aproximadamente 1.8-2 GB en disco y requiere en torno a 2-2.5 GB de VRAM o RAM para cargarse, mas la memoria del contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para Q8_0; para lotes grandes o mayor contexto conviene una RTX 3060/4060 en adelante. En A100/H100 el modelo queda sobredimensionado en memoria y el cuello de botella sera el ancho de banda, no la capacidad.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp y el runtime onepass (comando `onepass-serve`, instalable via `uvx --from "onepassai[serve]"`), que expone un endpoint HTTP en `/v1/systemone`; tambien es posible usar llama.cpp directamente con el fichero GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un unico forward pass sin decodificacion, la latencia deberia ser baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onepass-qwen3-1.7b-GGUF | 1.72B (35M LoRA) | no disponible | Decision tipada calibrada, un solo pase | Apache-2.0 | Hugging Face, llama.cpp, runtime onepass |
| Qwen3-1.7B (base sin ajuste) | 1.7B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| onepass-decision-qwen3-0.6b-GGUF | ~0.6B | no disponible | Misma tarea, menor tamano | Apache-2.0 | Hugging Face |

La comparacion directa con modelos generativos de clasificacion no esta disponible en la informacion proporcionada. Frente a su base sin ajuste, onepass 1.7B mejora la accuracy de 0.278 a 0.646 en el benchmark de decisiones tipadas, con Brier de 0.129 frente a 0.812.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La accuracy en conjuntos humanos retenidos es mixta: en CondaQA y Cosmos QA el ajuste no mejora (incluso empeora ligeramente) la accuracy frente al modelo base, aunque las probabilidades si mejoran.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso; su uso esta limitado a decisiones tipadas sobre criterios predefinidos.
- Riesgo de sesgo heredado de los datasets de entrenamiento (Civil Comments, Hate Speech Offensive, Measuring Hate Speech, HelpSteer2, entre otros), que pueden reflejar sesgos de anotacion y de dominio.
- Las probabilidades calibradas son estimaciones de consenso humano; no deben interpretarse como certeza factual ni usarse sin umbrales de revision en decisiones de alto impacto.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar el despliegue con estados largos.
- Aunque la licencia es Apache-2.0, conviene revisar las licencias de los datasets de entrenamiento para usos comerciales especificos.
- El modelo no ha sido evaluado en benchmarks genericos (MMLU, HumanEval, GSM8K); los resultados disponibles se limitan a tareas de decision tipada.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/samadpls/onepass-qwen3-1.7b-GGUF
- Modelo base ajustado (safetensors): https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b
- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-lora
- Version 0.6B GGUF: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de codigo: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Dataset de evaluacion: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
