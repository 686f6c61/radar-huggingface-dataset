# SLM-Records/FWKV__Myosotis-1-base

## Resumen

Myosotis-1-base es un modelo de lenguaje recurrente de unos 100 millones de parametros desarrollado por SLM-Records (publicado bajo el identificador SLM-Records/FWKV__Myosotis-1-base). Se apoya en FWKV, una arquitectura de recurrencia lineal con compuerta (estilo RWKV) que sustituye la atencion por pares por un vector de estado de tamano fijo actualizado mediante una decaimiento exponencial aprendido y acotado por canal. El modelo se presenta como la primera release "flagship" del autor.

Su interes practico reside en la eficiencia de inferencia: al ser una RNN real no acumula cache KV creciente y mantiene memoria constante (L x d_model), lo que le permite ejecutarse en CPU, dispositivos edge o notebooks sin CUDA. La model card reporta ~14,7 tokens/s de decodificacion y ~1244,7 tokens/s de prefill en CPU con PyTorch puro, y ~130 tokens/s en GPU con BF16.

Se distribuye con licencia Apache 2.0, en ingles, con tokenizer GPT-2 (50.257 tokens) y pesos en safetensors para `transformers`. Dado su tamano y su entrenamiento orientado a chat multiturno, es relevante como banco de pruebas para arquitecturas recurrentes eficientes mas que como alternativa competitiva a transformers de escala equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrencia lineal con compuerta estilo RWKV (FWKV), sin atencion por pares |
| Parametros totales | 101.860.800 (~100 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento empaquetado); la model card afirma ventana efectiva "infinita" por el decaimiento acotado |
| Tipos de cuantizacion | No disponible (pesos en BF16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`, requiere `trust_remote_code=True`) |

Detalles adicionales de arquitectura recogidos en la model card: `d_model` = 768, cuello de botella de embedding `d_emb` = 192, 13 capas, expansion FFN 4x con activacion GELU, vocabulario de 50.257 tokens (tokenizer GPT-2) y pesos de embedding compartidos y factorizados (weight tying).

## Arquitectura y entrenamiento

El nucleo FWKV sustituye la atencion por una recurrencia lineal con estado fijo: S_t = S_{t-1} * W + k_t * v_t, donde W = clamp(sigma(w), 0,1) es un decaimiento aprendido, constante por canal y acotado inferiormente a 0,1. Al no depender de los datos (sistema LTI), el entrenamiento puede paralelizarse con un scan asociativo Hillis-Steele en PyTorch puro, en complejidad O(log T), sin necesidad de kernels CUDA personalizados. El coste es la ausencia de selectividad: W no se adapta a la entrada, lo que la model card reconoce como menos expresivo que Mamba o RWKV-v5.

El embedding usa factorizacion de bajo rango: la matriz almacenada es V x d_emb frente a V x d_model, con una proyeccion lineal aprendida que eleva la entrada a d_model antes del primer bloque y reduce a d_emb para los logits finales. Esto ahorra unos 15 millones de parametros y, al reutilizar la proyeccion transpuesta, permite calcular la entropia cruzada por trozos sin materializar logits completos.

Entrenamiento en dos etapas segun la card: una fase de preentrenamiento sobre ~2.000 millones de tokens (mezcla estilo SmolLM-Corpus: 60 % fineweb-edu-dedup, 25 % cosmopedia-v2, 15 % python-edu), con AdamW fusionado, LR 1e-4, BF16 y gradient checkpointing; perplexity de validacion al guardar: 62,76. Posteriormente se afino exclusivamente con datos de chat multiturno, enmascarando la perdida para que solo los tokens del asistente contribuyan al gradiente. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelado de conversaciones multiturno: el ajuste final enmascara la perdida a los tokens del asistente, tratando los prompts del usuario como memoria contextual.
- Memoria de estado constante: al no usar cache KV, la huella de memoria durante la generacion no crece con la longitud de la secuencia.
- Entrenamiento con perdida enmascarada para chat (util para fine-tuning posterior con el mismo esquema).
- Compatible con la API de `transformers` (`AutoModelForCausalLM`, `use_cache=True`) mediante codigo remoto.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia en CPU y entornos sin GPU: el modelo ejecuta ~14,7 tokens/s en decodificacion y ~1244,7 tokens/s en prefill con PyTorch puro, lo que lo hace viable en servidores baratos, notebooks de nivel gratuito o dispositivos edge donde no hay CUDA disponible.
- Prototipado de arquitecturas recurrentes: sirve como referencia reproducible de FWKV con scan paralelo O(log T) para investigar alternativas a la atencion sin escribir kernels CUDA propios.
- Generacion de texto en streaming con memoria acotada: al mantener un estado de tamano fijo (L x d_model), se puede desplegar en entornos con presupuesto de RAM muy estricto frente a transformers de 100 M con cache KV.
- Experimentos de fine-tuning sobre chat: el esquema de loss masking para tokens de asistente permite reentrenar el modelo con datos conversacionales propios manteniendo el mismo protocolo.
- Investigacion sobre decodificacion y decaimiento: el parametro W acotado a 0,1 permite estudiar experimentalmente el compromiso entre retencion de informacion y estabilidad en recurrencias lineales.
- Educacion y evaluacion de modelos pequenos: con 100 M de parametros y licencia permisiva, es un candidato comodo para asignaturas y tutoriales sobre preentrenamiento, scaling tipo Chinchilla (20 tokens por parametro) y perplexidad.
- No es un caso de uso realista sustituir con este modelo un asistente de produccion en tareas de razonamiento o QA abierta: los benchmarks publicados son muy bajos (ver seccion siguiente).

## Benchmarks y rendimiento

Evaluacion publicada en la model card (0-shot, sin filtro):

| Tarea | Version | Metrica | Valor | StdErr |
|---|---|---|---|---|
| arc_challenge | 1 | acc | 0,1664 | ±0,0109 |
| arc_challenge | 1 | acc_norm | 0,2159 | ±0,0120 |
| arc_easy | 1 | acc | 0,3864 | ±0,0100 |
| arc_easy | 1 | acc_norm | 0,3434 | ±0,0097 |
| hellaswag | 1 | acc | 0,2621 | ±0,0044 |
| hellaswag | 1 | acc_norm | 0,2579 | ±0,0044 |
| piqa | 1 | acc | 0,5756 | ±0,0115 |
| piqa | 1 | acc_norm | 0,5533 | ±0,0116 |

Perplexidad de validacion al guardar el checkpoint de preentrenamiento: 62,76. No se publican resultados de MMLU, HumanEval ni GSM8K. El propio autor anota en la card que los resultados no son buenos y atribuye la causa al conjunto de datos.

Rendimiento de inferencia declarado por el autor: ~14,7 tokens/s de decodificacion y ~1244,7 tokens/s de prefill en CPU con PyTorch puro y sin kernels personalizados; ~130 tokens/s en GPU con BF16.

## Requisitos de hardware

- VRAM/RAM para inferencia: el repositorio ocupa 0,4 GB en safetensors; con 101,9 M de parametros el peso en BF16 ronda los 0,2 GB y en FP32 unos 0,4 GB. La memoria de estado es constante (L x d_model) al no existir cache KV creciente.
- GPU recomendadas: no se especifican modelos concretos; la card solo reporta ~130 tokens/s en GPU con BF16. Por tamano, cualquier GPU consumer reciente es suficiente.
- Cabe holgadamente en GPU consumer (por ejemplo RTX 3060, RTX 4070, RTX 4090) y en Apple Silicon y CPU, que es precisamente el objetivo declarado de portabilidad.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y codigo remoto personalizado de la arquitectura FWKV. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput: ~14,7 tokens/s de decodificacion y ~1244,7 tokens/s de prefill en CPU; ~130 tokens/s en GPU BF16 (cifras del autor, sin detallar hardware de medida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Observaciones |
|---|---|---|---|---|---|
| Myosotis-1-base (FWKV) | ~101,9 M | 1024 tokens de entrenamiento; ventana efectiva declarada "infinita" | Recurrencia lineal con compuerta (FWKV) | Apache 2.0 | Solo ingles; benchmark publicado unicamente en ARC/HellaSwag/PIQA |
| Modelos transformer de ~100 M (por ejemplo GPT-2 small / distilados tipo SmolLM) | ~100-135 M | 1024 tokens (GPT-2) | Transformer con atencion | MIT / Apache 2.0 segun variante | No se aportan datos comparativos en la informacion disponible |
| Mamba / RWKV-v5 de escala equivalente | No disponible | No disponible | SSM / recurrencia selectiva | No disponible | La card los cita como referencia de expresividad superior por su selectividad |

La model card menciona a Mamba y RWKV-v5 como terminos de comparacion en expresividad, pero no ofrece numeros de comparacion frente a otros modelos. Para el resto de celdas no hay datos en la informacion proporcionada y se indica "no disponible".

## Limitaciones y advertencias

- Calidad baja demostrada: las metricas publicadas (por ejemplo ARC-Challenge acc_norm 0,2159, HellaSwag acc_norm 0,2579, PIQA acc 0,5756) estan cerca o por debajo del azar en varias tareas; el autor atribuye el resultado al dataset. No es apto para tareas de razonamiento o QA sin verificacion humana.
- Riesgo alto de alucinacion y de generacion incoherente, esperable en un modelo de 100 M entrenado con ~2.000 M de tokens y evaluado con perplexidad de validacion de 62,76.
- Decaimiento no selectivo: W no depende de la entrada, a diferencia de Mamba o RWKV-v5, lo que reduce la capacidad expresiva. El autor lo reconoce explicitamente.
- Ventana "infinita" no verificada: se afirma por construccion (clamp de W a 0,1) pero el entrenamiento se hizo con paquetes de 1024 tokens; el comportamiento mas alla de ese rango no esta medido en la informacion disponible.
- Idioma: solo ingles; sin evaluacion ni datos en castellano.
- Codigo remoto: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar antes de usarlo en produccion.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones documentadas, siempre que se cumplan las obligaciones de atribucion del texto de la licencia.
- Repositorio recien publicado, con 0 descargas y 0 likes en el momento de la consulta, y sin soporte documentado de ecosistemas de inferencia estandar (vLLM, llama.cpp, Ollama).
- La model card aparece truncada en el apartado de fortalezas y limitaciones, por lo que puede faltar informacion adicional sobre restricciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/FWKV__Myosotis-1-base
- Imagen del banner citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6615494716917dfdc645c44e/j5v2ZbjaxA9owLhm_F0eI.png
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
