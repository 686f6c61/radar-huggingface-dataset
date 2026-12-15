# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5000.5248` es un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`, orientado a la tarea WebShop (compra en línea simulada). El modelo se entrenó en dos etapas: primero con 24.860 filas de *world model* (transiciones estado-acción hacia la siguiente observación real) y después con 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`). Los pesos publicados corresponden al paso 5.000 de un calendario de 5.248 pasos en la segunda etapa.

El modelo tiene 3.606.752.256 parámetros y se distribuye en formato safetensors bajo licencia `llama3.2`. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible (run `srrwsiwm`, brazo `IWM`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) que documenta un experimento de entrenamiento con *imagined experience* sobre un agente de compra. El autor reporta un éxito del 43,0 % y una puntuación de 63,1 en 256 episodios de validación de WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible (heredados del modelo base, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.606.752.256 parámetros con atención causal estándar. El ajuste se realizó con LlamaFactory en modo SFT y *full fine-tune*, con tasa de aprendizaje 1e-5, calendario coseno con un 3 % de *warmup* por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El tamaño de lote efectivo fue de 4 filas por paso.

El entrenamiento consta de dos etapas encadenadas. La etapa 1 (`WM.6215.6215`) usó 24.860 filas de *world model* que mapean pares (estado, acción) a la siguiente observación real, combinando transiciones expertas con alternativas propuestas por `Llama-3.2-3B-Instruct` y sus resultados reales; se completó 1,00 época en 6.215 pasos. La etapa 2 (`IL.5000.5248`) partió de los pesos de la etapa 1 y usó 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`); los pesos publicados son una instantánea del paso 5.000 de un calendario de 5.248 pasos (1,28 épocas). El estado del optimizador no se publica; el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio de WebShop (interpretación de observaciones de tienda y emisión de acciones de compra).
- Predicción de transiciones de entorno (etapa de *world model*): dado un estado y una acción, estimar la siguiente observación.
- Seguimiento de instrucciones heredado del modelo base Instruct.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: orientado específicamente a agentes en WebShop (se evaluó con 15 pasos por episodio).
- Capacidades multilingües: no disponibles; no hay evaluación ni declaración de idiomas.
- Capacidades especiales: no se documentan visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo actúa como política para WebShop, emitiendo acciones de búsqueda y selección de productos en episodios de hasta 15 pasos; es adecuado porque se entrenó con datos expertos y transiciones reales de ese entorno.
- Reproducción de experimentos de *imagined experience*: sirve como referencia para replicar el run `srrwsiwm` (brazo `IWM`) y comparar la contribución de las filas de *world model* frente al SFT experto.
- Modelado de dinámica de entorno: la etapa 1 permite usar el modelo para predecir la siguiente observación dado un estado y una acción, útil en planificación basada en modelo.
- Evaluación de políticas en entornos sintéticos: con 256 episodios y semillas 1000+ del conjunto de validación de verl-agent, se puede medir éxito y puntuación de forma reproducible.
- Estudio de ajuste fino completo en modelos de 3B: como ejemplo documentado de hiperparámetros (lr 1e-5, bf16, AdamW 8-bit paginado) aplicables a tareas de agente.
- Base para *continue training*: los pesos en el paso 5.000 de 5.248 pueden reanudarse si se dispone de la configuración en `resume/`, aunque el optimizador no está publicado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 43,0 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuacion | 63,1 | Misma configuracion; pesos en el paso 5.000 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos (el repositorio ocupa 7,2 GB), más overhead de activaciones y caché KV para 4.096 tokens; en la práctica, entre 8 y 10 GB en bf16.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB (no hay cuantizaciones oficiales publicadas; habría que generarlas).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF) y Ollama (requiere conversión); no se documenta compatibilidad específica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5000.5248 | 3,61B | 4.096 | Exito 43,0; puntuacion 63,1 | llama3.2 | Hugging Face (34 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,61B | 128K (modelo base) | No disponible | llama3.2 | Hugging Face |
| Otros agentes WebShop (p. ej. fine-tunes de modelos 7B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma tarea no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base, del que no se reportan métricas de WebShop.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; hereda los del modelo base `Llama-3.2-3B-Instruct`.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en WebShop puede emitir acciones inválidas o referencias a productos inexistentes.
- Limitaciones de contexto: entrenado con longitud máxima de 4.096 tokens, aunque el modelo base soporta ventanas mayores; no se ha verificado el comportamiento fuera de ese rango.
- Limitaciones de idioma: no hay declaración ni evaluación multilingüe; el entrenamiento se hizo sobre datos de WebShop en inglés.
- Restricciones de licencia: licencia `llama3.2`, que impone condiciones de uso (incluida la política de uso aceptable de Llama) y requiere cumplir sus términos para uso comercial.
- Caveat de producción: los pesos son una instantánea intermedia (paso 5.000 de 5.248), no el modelo final del calendario; el estado del optimizador no se publica, lo que limita la reanudación exacta.
- Especialización estrecha: el modelo está ajustado a WebShop y no debe esperarse un rendimiento de propósito general comparable al del modelo base.
- Reproducibilidad: depende del repositorio `github.com/patrickamadeus/imagined-experience` y de los hashes del dataset en `resume/`; sin ellos, la réplica exacta no es posible.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5000.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto: https://huggingface.co/datasets/osunlp/early-experience (archivo `webshop/expert_sft.jsonl`)
- WebShop (benchmark): no se proporciona enlace en la información disponible.
