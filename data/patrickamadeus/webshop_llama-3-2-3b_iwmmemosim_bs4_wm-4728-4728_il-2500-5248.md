# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2500.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus sobre el entorno WebShop (compra online simulada). El modelo forma parte de un experimento de investigacion denominado `imagined-experience` (rama `repro/srreal`), en el que se entrena un "world model" sobre transiciones (estado, accion) -> siguiente observacion y despues se aplica SFT con trayectorias expertas del dataset Early Experience de WebShop. El checkpoint publicado corresponde al paso 2.500 de un plan de 5.248 pasos de la segunda etapa (IL), por lo que no es un modelo final sino una instantanea a mitad de entrenamiento.

El modelo resuelve una tarea muy concreta: actuar como agente de compra dentro de WebShop, generando acciones a partir de observaciones textuales del entorno. No es un modelo de proposito general ni un chat asistente, aunque herede la base instruct de Llama 3.2. Su relevancia es acotada: sirve como artefacto reproducible de un estudio sobre world models y aprendizaje por imitacion, con configuracion, hashes de dataset y commit de git documentados en el repositorio. La arquitectura subyacente es la de Llama 3.2 3B (transformer decoder-only denso), con 3.606.752.256 parametros y contexto de entrenamiento de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune, no LoRA) de `meta-llama/Llama-3.2-3B-Instruct`, es decir, un transformer decoder-only denso de 3.606.752.256 parametros. El entrenamiento se realizo con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se organiza en dos etapas secuenciales:

La primera etapa (`WM.4728.4728`) entrena un world model sobre 18.911 filas de transiciones (estado, accion) -> siguiente observacion, mezclando transiciones expertas con observaciones reales y alternativas generadas por Llama-3.2-3B-Instruct con MemoSim r2 (descrito en la model card como Qwen3.8-27B-FP8 con memoria completa). Se completaron 4.728 pasos, equivalentes a 1,00 epoca sobre esas filas.

La segunda etapa (`IL.2500.5248`) aplica aprendizaje por imitacion sobre 15.678 filas expertas del dataset `osunlp/early-experience` (webshop/expert_sft.jsonl). El checkpoint publicado corresponde al paso 2.500 de un plan de 5.248 pasos, es decir, 0,64 epocas sobre las 15.678 filas: es una instantanea intermedia, no el modelo final. El batch efectivo es de 4 filas por paso (un paso = una actualizacion del optimizador). El estado del optimizador no se publica; solo los pesos.

## Capacidades

- Generacion de acciones de agente en el entorno WebShop a partir de observaciones textuales del estado de la tienda y del objetivo de compra.
- Modelado de transiciones (estado, accion) -> siguiente observacion, adquirido en la primera etapa de entrenamiento.
- Razonamiento de corto alcance sobre objetivos de compra sinteticos en episodios de hasta 15 pasos.
- Hereda las capacidades linguisticas basicas de Llama 3.2 3B Instruct (generacion de texto en ingles, sobre todo), aunque el ajuste fino esta orientado exclusivamente a la tarea WebShop.
- Soporte de tool calling / function calling: no disponible de forma especifica; el modelo emite acciones en el formato del entorno WebShop, no llamadas a herramientas genericas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking), vision o audio: no disponibles.

## Casos de uso

- Investigacion reproducible sobre world models en entornos de agente: el checkpoint permite replicar la etapa WM y comparar el efecto de la etapa IL sobre el rendimiento en WebShop, con configuracion, hashes de dataset y commit de git documentados en `resume/`.
- Evaluacion de politicas de agente en WebShop: sirve como linea base intermedia para medir como evoluciona el exito y la puntuacion entre el paso 2.500 y el final del schedule de 5.248 pasos.
- Estudio de aprendizaje por imitacion con datos expertos: al estar entrenado sobre `expert_sft.jsonl` de Early Experience, permite analizar el efecto de 0,64 epocas de SFT sobre un modelo instruct de 3B.
- Generacion de trayectorias sinteticas para aumentar datos de entrenamiento: el modelo puede proponer acciones alternativas en episodios de WebShop para construir datasets de transiciones, de forma analoga a como se generaron las alternativas MemoSim en la etapa WM.
- Analisis de fallos en agentes de compra: con 17,6 de exito y 34,0 de puntuacion en 256 episodios, es util para estudiar modos de fallo (bucles, acciones invalidas, objetivos no cumplidos) en entornos con objetivos sinteticos.
- Docencia y experimentacion en ajuste fino completo: al ser un full fine-tune de un modelo de 3B con hiperparametros y schedule documentados, sirve como ejemplo practico de pipeline SFT en dos etapas con LlamaFactory.
- Comparacion de estrategias de entrenamiento (WM frente a IL puro): el nombre del checkpoint y la documentacion permiten aislar el efecto de la etapa de world model sobre el rendimiento final del agente.

## Benchmarks y rendimiento

Resultados publicados en la model card para WebShop, 256 episodios muestreados como en la validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos, temperatura 0,4, con los pesos del paso 2.500 de 5.248:

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temp 0,4) | Success rate | 17,6 |
| WebShop (256 episodios, 15 pasos, temp 0,4) | Score | 34,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos (el repo ocupa 7,2 GB), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada con cuantizacion de 8 bits: en torno a 4 GB de pesos; con 4 bits, en torno a 2,2 GB, mas overhead.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia por lotes; para inferencia individual, RTX 3090, RTX 4090 o RTX 4080 son suficientes en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, o con 8 GB usando cuantizacion de 8 bits; en 4 bits puede ejecutarse en tarjetas de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama u otras herramientas compatibles con Llama 3.2 3B; el formato publicado es safetensors, por lo que para llama.cpp u Ollama habria que convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este checkpoint) | 3.606.752.256 | 4.096 tokens (entrenamiento) | Success 17,6; Score 34,0 (paso 2.500/5.248) | llama3.2 | Hugging Face, 24 descargas, 0 likes |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.606.752.256 | 128.000 tokens (modelo base) | no disponible | llama3.2 | Hugging Face, modelo oficial de Meta |
| Checkpoint final del mismo schedule (IL.5248.5248) | 3.606.752.256 | 4.096 tokens (entrenamiento) | no disponible | llama3.2 | no disponible en la informacion proporcionada |
| Otros modelos de agente para WebShop (p. ej. baselines de verl-agent) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros agentes de WebShop no puede completarse con los datos proporcionados; el unico punto de referencia claro es el modelo base Llama-3.2-3B-Instruct, del que este checkpoint es un ajuste fino completo orientado a una tarea concreta.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.248 en la etapa IL): el rendimiento final del schedule puede ser distinto y no se publica en la informacion disponible.
- El ajuste fino es especifico de WebShop: el modelo no debe usarse como asistente general, ya que su comportamiento esperado es emitir acciones del entorno de compra.
- El rendimiento publicado es bajo (17,6 de exito, 34,0 de puntuacion en 256 episodios), lo que limita su uso en produccion.
- Riesgo de alucinacion en observaciones o acciones: el modelo puede generar acciones invalidas o descripciones de estado inexistentes, especialmente al haberse entrenado parcialmente sobre transiciones sinteticas generadas por otro modelo (MemoSim r2).
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos de Llama 3.2 3B Instruct y de los datos de WebShop.
- Limitaciones de contexto e idioma: el entrenamiento uso 4.096 tokens como maximo y la model card no declara idiomas soportados; el dataset WebShop es en ingles.
- Restricciones de licencia: licencia llama3.2, con las condiciones de uso de la licencia comunitaria de Llama 3.2; el uso comercial esta sujeto a los terminos de dicha licencia y a la politica de uso aceptable de Meta.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin reconstruirlo.
- El repositorio tiene 24 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- La model card menciona un modelo generador de alternativas descrito como "Qwen3.8-27B-FP8"; no se dispone de mas detalles para verificar esa referencia.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2500.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): `osunlp/early-experience` (archivo `webshop/expert_sft.jsonl`)
- Entorno WebShop: no se proporciona enlace en la informacion disponible
- Paper o blog del autor: no disponible en la informacion proporcionada
