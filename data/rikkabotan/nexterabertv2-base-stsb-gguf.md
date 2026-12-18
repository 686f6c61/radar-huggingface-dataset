# RikkaBotan/NexteraBERTv2-base-stsb-gguf

## Resumen

NexteraBERTv2-base-stsb-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-base-stsb, un modelo encoder de tipo BERT fine-tuneado para clasificacion de secuencias (text-classification) en ingles. Lo publica RikkaBotan, investigador independiente japones, y deriva del checkpoint base RikkaBotan/NexteraBERTv2-base-stsb. El modelo cuenta con 128.751.063 parametros y una arquitectura encoder propia denominada nexterabert_v2.

La particularidad tecnica es que estos GGUF no son compatibles con llama.cpp: usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura no esta soportada por `llama-server` ni `llama-embedding`. Se cargan mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch. Cada fichero es autocontenido (pesos, hiperparametros, tokenizer y cabeza de clasificacion).

Su relevancia es acotada pero clara: ofrece una via para ejecutar un encoder de clasificacion de ~129M parametros en tamanos de 90-135 MiB (Q4_K_M a Q8_0) con perdida practicamente nula frente al modelo fp32, lo que facilita despliegues ligeros de clasificacion de texto en ingles. La licencia MIT permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (nexterabert_v2) con cabeza de clasificacion de secuencias |
| Parametros totales | 128.751.063 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml, cuantizacion de llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de la familia nexterabert_v2, con 128.751.063 parametros, orientado a clasificacion de secuencias. El modelo original esta fine-tuneado sobre el checkpoint RikkaBotan/NexteraBERTv2-base-stsb, que a su vez parte de una arquitectura base NexteraBERTv2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO; tampoco sobre innovaciones tecnicas especificas del encoder.

En la version GGUF, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings. Las normas, kernels de convolucion, biases y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. La evaluacion de fidelidad frente al modelo fp32 se realizo desquantizando cada fichero y ejecutandolo en el mismo modelo PyTorch: sobre 500 ejemplos de validacion, la correlacion de Spearman se mantiene en 94,59-94,60 y el coseno con fp32 es 1,0000 en todas las cuantizaciones salvo Q4_K_M, que da 0,9999.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification).
- Procesamiento de pares de frases (el tokenizer acepta dos sentencias o una sola), lo que permite tareas de similitud semantica y comparacion de textos.
- Ejecucion en precision reducida con degradacion despreciable frente a fp32.
- Carga autocontenida: cada fichero GGUF incluye pesos, hiperparametros, tokenizer y cabeza de clasificacion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No hay soporte documentado de tool calling ni de agentes.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de textos en produccion con requisitos de memoria muy bajos: el fichero Q4_K_M ocupa 90,6 MiB y mantiene una correlacion de Spearman de 94,60 frente a 94,60 del fp32, por lo que puede desplegarse en contenedores pequenos o en CPU sin perder precision practica.
- Filtrado de contenido y moderacion en ingles: un encoder de 129M parametros con cabeza de clasificacion permite etiquetar comentarios o tickets en tiempo real con latencia baja y sin GPU dedicada.
- Similitud semantica entre pares de frases: el tokenizer admite dos sentencias como entrada, lo que encaja con tareas de comparacion de textos (parafrasis, duplicados, relevancia de consultas).
- Clasificacion de tickets de soporte o correos: asignacion de categoria o prioridad en pipelines de atencion al cliente, ejecutando el modelo en Q8_0 (135,4 MiB) para maxima fidelidad.
- Enrutamiento de consultas en sistemas de recuperacion: clasificar la intencion de una consulta antes de decidir que indice o herramienta consultar, con un coste de inferencia minimo.
- Evaluacion offline en entornos con memoria restringida: usar la variante F16 (250,0 MiB) o Q6_K (111,9 MiB) para reproducir resultados de investigacion en maquinas sin GPU de gran capacidad.
- Integracion en pipelines de datos: clasificacion por lotes de corpus en ingles mediante el script de carga de NexteraBERTv2.cpp, desquantizando a PyTorch y ejecutando en CPU o GPU.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los de fidelidad de cuantizacion frente al modelo fp32, medidos sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 94,60 | - |
| F32 | 94,59 | 1,0000 |
| F16 | 94,60 | 1,0000 |
| Q8_0 | 94,60 | 1,0000 |
| Q6_K | 94,59 | 1,0000 |
| Q5_K_M | 94,60 | 1,0000 |
| Q4_K_M | 94,60 | 0,9999 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, STS-B, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 90,6 MiB (Q4_K_M) y 494,6 MiB (F32) solo para los pesos; el modelo completo en memoria ronda los 0,5-1 GB segun cuantizacion y overhead de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o incluso GPUs integradas. En entornos de servidor, A100 o H100 estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI. La unica via documentada es `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad llama.cpp |
|---|---:|---|---|---|---|
| NexteraBERTv2-base-stsb-gguf | 128,75M | no disponible | GGUF propio | MIT | No |
| BERT-base (referencia) | ~110M | 512 tokens (tipico) | safetensors | Apache 2.0 | No aplica |
| DistilBERT-base | ~66M | 512 tokens (tipico) | safetensors | Apache 2.0 | No aplica |

La comparativa con BERT-base y DistilBERT es orientativa: son encoders de clasificacion en ingles de tamano comparable, pero no se dispone de datos de rendimiento del modelo de RikkaBotan frente a ellos en la informacion proporcionada. La diferencia clave de NexteraBERTv2-base-stsb-gguf es el empaquetado GGUF autocontenido y la licencia MIT, junto con la limitacion de que requiere un cargador propio en lugar de las herramientas estandar de llama.cpp.

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en `llama-server` ni `llama-embedding` de llama.cpp: la arquitectura nexterabert_v2 no esta soportada por esas herramientas. Solo funcionan con el script de NexteraBERTv2.cpp.
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion (es un encoder de clasificacion, no un generador) ni sobre la longitud de contexto soportada.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-18: se trata de un modelo reciente y sin validacion comunitaria.
- La evaluacion de fidelidad se limita a 500 ejemplos de validacion y a una metrica de correlacion; no hay benchmarks estandar que permitan comparar su calidad de clasificacion con alternativas.
- Al desquantizar a PyTorch se pierde la ventaja de memoria del formato GGUF durante la inferencia, ya que el modelo se ejecuta en precision completa en memoria.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-stsb-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-stsb
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
