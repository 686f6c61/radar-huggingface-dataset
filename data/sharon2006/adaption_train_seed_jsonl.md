# Sharon2006/adaption_train_seed_jsonl

## Resumen

adaption_train_seed_jsonl es un adaptador LoRA publicado por el usuario Sharon2006 sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino supervisado (SFT) entrenados con la herramienta AutoScientist de Adaption Labs, orientados a mejorar el comportamiento del modelo base en tareas conversacionales de caracter general con enfasis en idiomas y tecnologia.

El adaptador se entrena sobre 2.507 filas de datos en formato chat, con una distribucion por dominios dominada por lenguaje (44%) y tecnologia (34%), seguida de negocios corporativos (5%), analisis de datos (4%), codigo (3%) y otros dominios minoritarios. El entrenamiento emplea LoRA con rango 32, alpha 64 y dropout 0,05 sobre los modulos de atencion y MLP, durante 4 epocas con tasa de aprendizaje 2e-4 y scheduler coseno.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de ajuste fino gestionado (AutoScientist) y como adaptador ligero (0,2 GB) que puede fusionarse con el modelo base de 4B para despliegues con requisitos modestos de hardware. La evaluacion publicada es escasa: solo se reporta una win rate del 44% frente al modelo base en el dominio general, lo que indica que, en ese agregado, el adaptador no supera de forma consistente al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en, it, nl |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con dropout 0,05, aplicado sobre los modulos k_proj, q_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen3.5-4B. El entrenamiento es SFT en formato chat, con 4 epocas, batch size maximo, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,08, weight decay 0,02, max grad norm 1 y min lr ratio 0,1. No se entrena sobre las entradas (train_on_inputs false), es decir, la perdida se calcula solo sobre las respuestas.

Los datos de entrenamiento son 2.507 filas adaptadas con distribucion por dominio: lenguaje 44%, tecnologia 34%, corporate-business 5%, data-analysis-visualization 4%, code 3%, cooking 2%, academic-education 2%, writing-editing-communication 2%, legal 1%, science 1%. No se especifica el numero de tokens, la composicion linguistica exacta del dataset ni si hubo etapas de RLHF o DPO; el pipeline reportado es exclusivamente SFT gestionado por AutoScientist (Adaption Labs), con job_id ac6944b8-9bef-4d58-b25d-d9872b698fe6.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat, heredando las capacidades del modelo base Qwen3.5-4B.
- Ajuste orientado a dominios de lenguaje y tecnologia, que concentran el 78% de los datos de entrenamiento.
- Soporte de idiomas en, it y nl segun la model card; el resto de idiomas del base no se declaran.
- Razonamiento, codigo y matematicas: no se documentan mejoras especificas ni evaluaciones en estas areas; las capacidades dependen del modelo base.
- Tool calling / function calling: no documentado para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.
- Fusion del adaptador con el base mediante merge_and_unload para inferencia mas rapida.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles, italiano y neerlandes: el adaptador puede fusionarse con Qwen3.5-4B y desplegarse en una unica GPU consumer para pruebas de concepto de atencion al cliente en esos tres idiomas.
- Experimentacion academica con pipelines de ajuste fino gestionado: sirve como referencia reproducible de un entrenamiento SFT con AutoScientist, incluyendo hiperparametros y configuracion completos.
- Generacion de contenido tecnico y divulgativo: el peso del dominio tecnologia (34%) en los datos sugiere utilidad en redaccion de documentacion y explicaciones tecnicas, aunque sin garantias medidas.
- Base para ajustes posteriores: al ser un adaptador LoRA ligero (0,2 GB), puede combinarse o compararse con otros adaptadores sobre el mismo base en experimentos de composicion de LoRA.
- Evaluacion comparativa de tecnicas de alineacion: util para estudiar el efecto de SFT sobre un base de 4B midiendo win rates frente al base en dominios concretos.
- Despliegue con recursos limitados: tras fusionar y cuantizar el modelo resultante, puede ejecutarse en GPUs de 8-16 GB para tareas de generacion de texto de baja latencia, aunque el rendimiento real no esta documentado.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 44% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la win rate del 44% en el dominio general, inferior al 50%, lo que sugiere que el adaptador no mejora de forma consistente al modelo base en ese agregado.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa 0,2 GB; el modelo fusionado con Qwen3.5-4B requiere aproximadamente 8 GB en FP16 y entre 2,5 y 4 GB en cuantizaciones de 4 bits, estimaciones basadas en el tamano del base y no en mediciones publicadas.
- GPU recomendadas: A100 o H100 para servir el modelo base sin cuantizar a mayor throughput; RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB para inferencia en FP16 o 8 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas tras cuantizacion del modelo fusionado.
- Opciones de despliegue: transformers con PEFT (merge_and_unload), vLLM o TGI tras fusionar los pesos, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_train_seed_jsonl | LoRA sobre base 4B | no disponible | other | Hugging Face | Win rate 44% vs. base en dominio general |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | segun el base | Hugging Face | Modelo de referencia sin ajuste |
| Otros adaptadores LoRA sobre Qwen3.5-4B | LoRA sobre base 4B | no disponible | variable | Hugging Face | No se dispone de comparativas publicadas |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La win rate del 44% frente al base en el dominio general indica que el adaptador puede degradar el rendimiento agregado; no se recomienda su uso en produccion sin evaluacion propia.
- Entrenado con solo 2.507 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los dominios de lenguaje y tecnologia.
- Idiomas declarados limitados a en, it y nl; el comportamiento en castellano no esta validado.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial, y ademas respetar la licencia del modelo base Qwen3.5-4B.
- Riesgo de alucinacion heredado del modelo base, sin mitigaciones documentadas en el adaptador.
- No hay evaluaciones de seguridad, sesgos ni robustez publicadas.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Sharon2006/adaption_train_seed_jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
