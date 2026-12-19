# sheernaz/domain-ai-assistant-gpt2

## Resumen

`sheernaz/domain-ai-assistant-gpt2` es un ajuste fino (fine-tuning) de GPT-2, el transformer decoder-only de 124 millones de parametros publicado por OpenAI en 2019, realizado por el usuario de Hugging Face `sheernaz`. El modelo se ha entrenado para la tarea de generacion de texto condicionada a instrucciones, es decir, producir respuestas a peticiones del usuario en formato instruccion-respuesta, usando como conjunto de datos Databricks Dolly 15K.

El proyecto se presenta explicitamente en su model card como un ejercicio educativo para demostrar el ajuste fino de un transformer decoder-only con la API `Trainer` de Hugging Face Transformers. No es un asistente de proposito general ni un modelo de produccion: su relevancia es la de un ejemplo reproducible y ligero (124M de parametros, repositorio de 0,5 GB) de como adaptar un modelo base pequeno a una tarea de seguimiento de instrucciones.

La ficha se redacta a partir de los metadatos del Hub y de la model card; no se dispone de resultados de benchmarks ni de informacion detallada sobre la composicion del conjunto de entrenamiento mas alla del dataset citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2, transformer decoder-only (causal language model) |
| Parametros totales | 124.439.808 (124M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia usada en el ajuste fino; el GPT-2 base soporta hasta 1024) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el dataset Dolly 15K es predominantemente en ingles) |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura GPT-2 original: un transformer decoder-only con tokenizador BPE de GPT-2 y objetivo de modelado de lenguaje causal. No se han introducido cambios arquitectonicos; el ajuste se realizo mediante la API `Trainer` de Hugging Face Transformers sobre el checkpoint `openai-community/gpt2`.

Los hiperparametros documentados en la model card son: 2 epocas, tasa de aprendizaje 5e-5, tamano de batch de entrenamiento 2, division de validacion del 10% y longitud maxima de secuencia de 512 tokens. El conjunto de datos es Databricks Dolly 15K (15.000 pares instruccion-respuesta). No se documenta el numero total de tokens procesados, la composicion exacta del dataset ni si se aplico RLHF, DPO u otra fase de alineacion posterior. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modo de razonamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma inferido del dataset, no declarado en la model card).
- Seguimiento basico de instrucciones en formato instruccion-respuesta, aprendido del dataset Dolly 15K.
- Generacion de respuestas conversacionales de un solo turno o con contexto corto.
- No dispone de soporte documentado de tool calling o function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de pensamiento (etiquetas think).
- Capacidades multilingues no disponibles: la model card no declara idiomas y el dataset de entrenamiento es en ingles.

## Casos de uso

- Prototipado educativo de ajuste fino: sirve como ejemplo reproducible para aprender a adaptar un GPT-2 a una tarea de instrucciones con la API `Trainer`, dado su tamano reducido y su configuracion documentada.
- Generacion de respuestas en entornos de bajo recursos: al ocupar unos 0,5 GB en safetensors, puede ejecutarse en CPU o en GPU consumer para pruebas de concepto de generacion de texto condicionada.
- Evaluacion de pipelines de datos instruccion-respuesta: permite comprobar el efecto de Dolly 15K sobre un modelo base pequeno antes de escalar a modelos mayores.
- Baseline de comparacion en experimentos academicos: su naturaleza de modelo de referencia con hiperparametros conocidos lo hace util para medir mejoras frente a otros ajustes finos de GPT-2.
- Demostraciones docentes de generacion causal: su contexto de 512 tokens y su tokenizador GPT-2 facilitan explicar conceptos de modelado de lenguaje en aula o talleres.
- Pruebas de integracion con `text-generation-inference` y endpoints compatibles: los tags del Hub indican compatibilidad con TGI y endpoints, lo que permite validar despliegues ligeros de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision fp32 para los 124M de parametros, mas el coste de la cache KV; en fp16 o bf16 baja a unos 0,25 GB. Cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) con margen amplio.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag del Hub) y endpoints compatibles. No se documentan conversiones a GGUF ni integracion con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sheernaz/domain-ai-assistant-gpt2 | 124M | 512 (ajuste fino) | Generacion de texto instruccion-respuesta | cc-by-sa-3.0 | Hugging Face |
| openai-community/gpt2 | 124M | 1024 | Generacion de texto base | MIT (segun el repositorio original) | Hugging Face |
| Modelos ajustados con Dolly 15K sobre bases mayores | no disponible | no disponible | Instruccion-respuesta | variable | Hugging Face |

La comparativa se limita al modelo base GPT-2, del que este checkpoint es un ajuste fino; no se dispone de datos de rendimiento para comparar con otras alternativas ajustadas a instrucciones.

## Limitaciones y advertencias

- La model card advierte de que es un modelo experimental que puede generar respuestas incorrectas, repetitivas o irrelevantes.
- Riesgo alto de alucinacion: GPT-2 de 124M no tiene conocimiento factual fiable ni alineacion con instrucciones complejas.
- Contexto limitado a 512 tokens en el ajuste fino, insuficiente para conversaciones largas o documentos extensos.
- Idiomas no declarados; el entrenamiento con Dolly 15K sugiere un sesgo hacia el ingles.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de GPT-2 (WebText), no documentados en esta model card.
- Restricciones de licencia: cc-by-sa-3.0 exige atribucion y compartir igual; conviene revisar la compatibilidad con el uso comercial previsto.
- No apto para produccion ni para asesoramiento profesional, segun la propia model card.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita su despliegue en entornos que no usen `transformers` o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheernaz/domain-ai-assistant-gpt2
- Modelo base: https://huggingface.co/openai-community/gpt2
- Dataset de entrenamiento: https://huggingface.co/datasets/databricks/databricks-dolly-15k
