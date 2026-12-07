# shiva123782/my-finetuned-model45

## Resumen

my-finetuned-model45 es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario shiva123782 en Hugging Face. El modelo se presenta como un adaptador de bajo rango (rank 16, alpha 32) entrenado sobre un dataset personalizado de 40 filas (`kaveri_kirana_items_train_40.jsonl`) orientado a un caso de uso concreto de listado de articulos, presumiblemente para un negocio de tipo kirana (tienda de alimentacion de proximidad en el contexto indio). El repositorio se encuentra en estado de staging: la model card indica que el entrenamiento en GPU ha sido despachado y que los pesos finales en safetensors sustituiran automaticamente a la tarjeta provisional cuando el worker de GPU finalice.

La relevancia de esta ficha es limitada desde el punto de vista tecnico, ya que no se han publicado pesos definitivos ni resultados de evaluacion. Se trata de un artefacto de un pipeline BYOC (bring your own compute) con infraestructura declarada sobre Kaggle Spot T4, sin descargas ni interacciones en el momento de la consulta. La informacion disponible procede exclusivamente de la model card y de los metadatos del repositorio.

El modelo hereda la arquitectura y capacidades de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.540 millones de parametros con ventana de contexto de 32.768 tokens y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El ajuste LoRA anade una capa de especializacion sobre ese comportamiento base, pero su alcance real no puede verificarse sin pesos ni evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.540 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no confirmada en la model card del adaptador) |
| Tipos de cuantizacion | Entrenamiento en 16-bit FP16/BF16; cuantizaciones posteriores (GGUF, AWQ, GPTQ) no publicadas |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta principalmente ingles y chino, con cobertura parcial de otras lenguas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; se anuncia exportacion a pesos completos tras el entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste se realiza mediante LoRA con rango 16 y alpha 32, lo que introduce un numero reducido de parametros entrenables sobre las proyecciones del modelo base. La model card declara 10 epocas de entrenamiento sobre un dataset personalizado de 40 filas (`kaveri_kirana_items_train_40.jsonl`), lo que constituye un volumen muy reducido y sugiere un ajuste de estilo o formato mas que una especializacion profunda.

El pipeline incluye un paso de anonimizacion de datos personales descrito como "Verhoeff DPDP scrub", con 0 tokens PII redactados segun el informe del autor, y una firma de integridad denominada "BLA Counter-REA". El entrenamiento se despacha a un Kaggle Spot T4 mediante un motor propio del autor ("Kaveri Crash-Immune BYOC Engine"). No se especifica la composicion completa del dataset, el numero total de tokens vistos ni si se aplico RLHF o DPO adicional; la model card solo indica el metodo LoRA y la configuracion de precision. No hay innovaciones tecnicas destacables mas alla del uso de LoRA sobre un modelo base ya publicado.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en el rango propio de un modelo de 1.5B parametros.
- Generacion de codigo y matematicas a nivel introductorio, segun las capacidades del modelo base.
- Soporte de tool calling y function calling segun el formato de chat de Qwen2.5 (no verificado en el adaptador).
- Capacidad multilingue limitada, principalmente ingles y chino en el modelo base; el adaptador no documenta idiomas adicionales.
- Especializacion declarada sobre un dataset de articulos de tienda (kirana), sin evaluacion publica de su efecto real.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prototipado de asistentes de catalogo para pequenos comercios: el adaptador se entreno sobre un dataset de articulos de tienda (kirana), por lo que puede usarse para experimentar con la generacion de listados o descripciones de producto en ese dominio, siempre que se valide la calidad con datos propios.
- Generacion de respuestas conversacionales en ingles sobre el modelo base: al heredar Qwen2.5-1.5B-Instruct, puede emplearse como chatbot ligero en entornos con recursos limitados, con contexto de hasta 32.768 tokens si se confirma la ventana del base.
- Fine-tuning adicional como punto de partida: al ser un adaptador LoRA sobre un modelo Apache 2.0, sirve como ejemplo de pipeline BYOC para equipos que quieran replicar el flujo de entrenamiento en GPU spot.
- Educacion y experimentacion con LoRA: el repositorio incluye `train_byoc.py` y un `Modelfile`, lo que permite reproducir el entrenamiento y estudiar el efecto de rank 16 y alpha 32 sobre un dataset pequeno.
- Despliegue en local con Ollama: la presencia de un `Modelfile` sugiere compatibilidad con Ollama una vez exportados los pesos, util para pruebas en estaciones de trabajo sin GPU dedicada.
- Evaluacion de pipelines de privacidad: el repositorio documenta un paso de scrub PII con Verhoeff y un certificado de integridad, util como referencia para disenar flujos de anonimizacion antes del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones del adaptador sobre el dataset de entrenamiento o de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB para los pesos del modelo base (1.540 millones de parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB; en 4 bits, alrededor de 0,9 GB, aunque no se han publicado versiones cuantizadas del adaptador.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM puede ejecutar el modelo base en FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento LoRA, una T4 de 16 GB (la declarada por el autor) o una RTX 4090 son adecuadas.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en FP16 y en tarjetas con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama (el repositorio incluye `Modelfile`), TGI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| my-finetuned-model45 | 1.540 M (base) + LoRA | 32.768 (heredado, no confirmado) | Apache 2.0 | Repositorio en staging, sin pesos finales publicados | Adaptador LoRA sobre Qwen2.5-1.5B-Instruct |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | Apache 2.0 | Publico y estable en Hugging Face | Modelo base del que deriva este adaptador |
| Llama 3.2 1B Instruct | 1.240 M | 128.000 | Llama 3.2 Community License | Publico y estable | Contexto mayor, licencia con restricciones de uso |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 | Apache 2.0 | Publico y estable | Alternativa ligera con licencia permisiva |

## Limitaciones y advertencias

- El repositorio se encuentra en estado de staging: la model card indica que los pesos definitivos se subiran cuando finalice el entrenamiento en GPU, por lo que el contenido actual puede no ser el modelo final.
- El dataset de entrenamiento tiene solo 40 filas y 10 epocas, lo que aumenta el riesgo de sobreajuste y de degradacion del comportamiento general del modelo base.
- No se han publicado evaluaciones, benchmarks ni ejemplos de salida que permitan verificar la calidad del ajuste.
- El modelo base Qwen2.5-1.5B-Instruct tiene un conocimiento limitado y una tasa de alucinacion relativamente alta en tareas de conocimiento factual; el adaptador no corrige esta limitacion.
- Los idiomas soportados no estan documentados en la model card; el modelo base esta orientado principalmente a ingles y chino, por lo que el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el origen del dataset ni sobre la ausencia de sesgos en el mismo.
- El pipeline de privacidad declarado (scrub PII con Verhoeff) no es verificable externamente; el certificado de integridad es generado por el propio autor.
- No se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) ni mediciones de latencia o throughput.
- El modelo no debe usarse en produccion sin una evaluacion propia sobre el dominio objetivo y sin validacion de sesgos y alucinaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiva123782/my-finetuned-model45
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentacion de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio de Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Documentacion de PEFT (LoRA): https://huggingface.co/docs/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
