# ryusuke8318/Qwen3.5-0.8B-JRAG-QR-qr1

## Resumen

Qwen3.5-0.8B-JRAG-QR-qr1 es un ajuste fino mediante LoRA (con posterior fusion de los adaptadores) de Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318 en Hugging Face. Su proposito es muy acotado: actua como reescritor de la segunda pregunta de un sistema RAG en dos etapas sobre Wikipedia en japones, recibiendo como entrada una pregunta de dos saltos junto con el nombre de la entidad identificada en el primer salto, y devolviendo un JSON con la pregunta reescrita y un campo `chunk_id` a `null`.

El modelo se creo para el proyecto final de "LLM講座2 2026", una competicion de RAG en la que el modelo base Qwen3.5-0.8B debe responder preguntas recuperando articulos de Wikipedia japonesa. Es relevante como ejemplo de especializacion quirurgica de un modelo pequeno (873 millones de parametros, contexto de 0.8B-class) para una tarea concreta de reescritura de queries en pipelines multi-salto, en lugar de fine-tuning generico.

Los metadatos del Hub indican aproximadamente 873.438.784 parametros, un tamano de repositorio de 1,8 GB, licencia Apache-2.0 y pesos en safetensors compatibles con transformers. El pipeline declarado es text-generation (aunque entre los tags aparece tambien image-text-to-text, heredado del modelo base). El modelo acumula 151 descargas y 0 likes desde su creacion el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B, ajustado con LoRA y fusionado) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors de precision completa; cuantizacion a cargo del usuario) |
| Idiomas soportados | No disponible en metadatos; la tarea de especializacion es en japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 873 millones de parametros con licencia Apache-2.0. Sobre esa base se aplico Supervised Fine-Tuning (SFT) con LoRA y posteriormente se fusionaron los adaptadores en los pesos, dado que el autor indica "Qwen3.5-0.8B を LoRA で SFT して統合した".

El conjunto de entrenamiento es sintetico y generado por reglas y codigo (no por LLM ni por anotacion humana): 2.020 ejemplos de "cadenas" de dos saltos, entrenados durante 3 epocas. Las fuentes de datos originales son JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y el conjunto de chunks distribuido en el curso (derivado de Wikipedia japonesa, CC BY-SA 4.0). Las modificaciones consisten en filtrar, combinar por reglas y reformatear para el formato de entrenamiento. El autor indica que no hubo generacion por LLM ni correccion manual en la sintesis.

El formato de entrada/salida es fijo: dos preguntas de la cadena mas el nombre de entidad identificado en el primer salto como entrada, y como salida un JSON con la forma `{"answer": <pregunta reescrita>, "chunk_id": null}`. No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa, RLHF o DPO; el ajuste es exclusivamente SFT supervisado.

## Capacidades

- Reescritura de queries para RAG en dos etapas en japones: recibe una pregunta de dos saltos y la entidad del primer salto, y devuelve una consulta reescrita orientada al segundo salto de recuperacion.
- Salida en JSON estructurado con la forma `{"answer": ..., "chunk_id": null}`.
- Generacion de texto conversacional heredada del modelo base Qwen3.5-0.8B.
- Capacidad de vision (image-text-to-text) heredada del modelo base segun los tags del Hub, aunque la tarea entrenada es puramente textual.
- Capacidades multilingues del modelo base no documentadas para este ajuste; el uso entrenado es en japones.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Reescritura de queries en RAG de dos saltos sobre Wikipedia japonesa: dado un sistema que primero identifica una entidad y despues necesita recuperar informacion sobre ella, este modelo transforma la pregunta original en una consulta enfocada al segundo salto, encajando en el formato JSON que espera el pipeline.
- Componente de un pipeline de recuperacion jerarquica: el modelo actua como modulo intermedio entre el primer retriever y el segundo, reduciendo la ambiguedad de la query sin cambiar el resto de la arquitectura.
- Proyectos educativos de competicion RAG: reproduce el caso exacto para el que se creo, util como punto de partida o baseline para estudiantes que repliquen la tarea de "LLM講座2 2026".
- Extraccion de entidades y reformulacion en sistemas de question answering sobre corpus cerrados en japones: al devolver JSON con la pregunta reescrita y `chunk_id` a `null`, se puede integrar como nodo de reescritura en frameworks de QA.
- Experimentos de sintesis de datos por reglas: el modelo sirve como ejemplo reproducible de entrenamiento de un reescritor con 2.020 ejemplos sinteticos en 3 epocas, sin intervencion humana.
- Prototipado rapido de RAG multilingue con un modelo de menos de mil millones de parametros: permite desplegar en una sola GPU de consumo y validar el enfoque antes de escalar a modelos mayores.
- Inferencia en entornos con restricciones de recursos: el tamano (873M parametros, repo de 1,8 GB) lo hace viable en portatiles con GPU consumer, aunque el caso de uso principal sigue siendo muy especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de evaluacion (ni Exact Match, ni F1, ni metricas de recuperacion) para la tarea de reescritura, ni tampoco resultados en MMLU, GSM8K, HumanEval u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de precision completa (fp32/bf16 segun el checkpoint, repo de 1,8 GB), se situa en torno a 1,8 a 3,5 GB de VRAM si se carga en bf16/fp16; las estimaciones exactas no estan disponibles en la informacion proporcionada.
- GPU recomendadas: el tamano permite ejecucion en RTX 3060/4060/4070/4090 y GPUs similares de consumo, asi como en A100 o H100 sin necesidad de optimizaciones especiales.
- Cabe en GPU de consumo: si, con margen amplio dado que el modelo tiene menos de mil millones de parametros.
- Opciones de despliegue: el repo esta en formato transformers con safetensors, por lo que se puede cargar con la libreria `transformers`. No se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo pequeno en safetensors puede convertirse a GGUF o servir mediante vLLM/TGI si la arquitectura Qwen3.5-0.8B lo soporta en esas herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-QR-qr1 | 873M | No disponible | Apache-2.0 | Reescritor de queries en japones para RAG de dos saltos |
| Qwen/Qwen3.5-0.8B | No disponible | No disponible | Apache-2.0 | Modelo base generalista del que deriva |
| Otros reescritores RAG japoneses de ~1B | No disponible | No disponible | No disponible | No disponible |

El unico modelo directamente comparable disponible en la informacion es el base Qwen/Qwen3.5-0.8B, del que este ajuste hereda arquitectura, tamano y licencia, pero al que anade una especializacion muy estrecha en la reescritura de queries en japones con salida JSON. No se dispone de datos sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El ajuste es extremadamente especializado: solo cubre la tarea de reescritura de la segunda pregunta de un RAG de dos saltos en japones, con un formato de entrada y salida fijos. El uso fuera de esa distribucion puede producir salidas degeneradas o JSON mal formado.
- Los datos de entrenamiento son sinteticos (2.020 ejemplos generados por reglas y codigo, 3 epocas), sin validacion humana ni por LLM: el modelo puede sobreajustar a los patrones de los templates y fallar ante variaciones de formulacion.
- No se han publicado benchmarks ni resultados de evaluacion, por lo que no hay evidencia cuantificada de su calidad frente al modelo base.
- Riesgo de alucinacion: al ser un modelo de generacion de texto pequeno (873M), puede producir rewriting incorrecta o inventar contenidos, especialmente si la entrada se aleja del dominio de Wikipedia japonesa.
- Limitaciones de idioma: aunque el modelo base puede manejar varios idiomas, no hay documentacion sobre el rendimiento en idiomas distintos del japones tras el ajuste.
- Restricciones de licencia: los pesos del modelo estan bajo Apache-2.0, pero el conjunto de entrenamiento synthdtico deriva de JSQuAD, JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y chunks de Wikipedia japonesa bajo CC BY-SA (3.0 y 4.0), lo que implica obligaciones de atribucion y comparticion bajo la misma licencia para las obras derivadas de esos datos; hay que revisar el cumplimiento de CC BY-SA antes de uso comercial.
- El modelo hereda los sesgos y errores de Qwen3.5-0.8B y de las fuentes de datos originales.
- No se documentan riesgos adicionales de produccion (por ejemplo, comportamiento en contextos largos, que no esta cuantificado).

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-QR-qr1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
