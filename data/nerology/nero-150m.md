# nerology/Nero-150M

## Resumen

Nero-150M es un modelo de lenguaje de tipo decoder-only, entrenado desde cero por el autor nerology y publicado con licencia CC-BY-4.0. Se trata de un modelo base (no instruido ni ajustado para chat) de aproximadamente 151 millones de parámetros, disenado como un ejercicio de entrenamiento reproducible con un presupuesto de computo muy acotado: exactamente 8.000 millones de tokens sobre un unico acelerador Modal B200.

El modelo sigue una arquitectura compatible con Llama en su grafo de computacion (Pre-RMSNorm, RoPE, SwiGLU sin sesgo, atencion con 16 cabezas de consulta y 4 de clave-valor), pero con pesos, tokenizador y entrenamiento propios. Su contexto maximo es de 2.048 tokens y su vocabulario de 24.576 tokens BPE a nivel de byte. La relevancia de esta ficha radica en que documenta un modelo pequeno, de codigo abierto, con trazabilidad completa de entrenamiento (fingerprints, hashes de pesos y tokenizador) y con resultados de evaluacion publicados, lo que lo convierte en una referencia util para experimentos de investigacion sobre modelos de menos de 200 millones de parametros.

Su publicacion se orienta a la investigacion y al desarrollo de modelos pequenos, no a la produccion comercial. Al ser un modelo base, su uso principal es la continuacion de texto y la evaluacion de tecnicas de entrenamiento o cuantizacion, no la conversacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Llama (Pre-RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 151.020.544 (con embeddings atados); 176.186.368 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (BF16) |

Detalles adicionales de arquitectura: 12 capas, dimension oculta de 1.024, atencion con 16 cabezas de consulta y 4 de clave-valor de tamano 64, MLP SwiGLU sin sesgo con tamano intermedio de 2.560, normalizacion Pre-RMSNorm con epsilon 1e-5, RoPE con theta 10.000 y vocabulario de 24.576 tokens BPE a nivel de byte.

## Arquitectura y entrenamiento

Nero-150M fue implementado para el entrenamiento como `NeroForCausalLM`, un decoder de PyTorch construido a proposito cuyas operaciones coinciden deliberadamente con el grafo estandar de Hugging Face Llama. Por ello, la release se carga sin codigo remoto como `LlamaForCausalLM`. La etiqueta "Llama-compatible" describe la interfaz y el grafo de computacion, no los pesos: estos, junto con el tokenizador, las dimensiones y el entrenamiento, se crearon desde cero.

El entrenamiento consumio exactamente 8.000 millones de tokens con una mezcla de datos de 70% FineWeb-Edu `sample-10BT` y 30% DCLM baseline. El calendario consistio en 7.000 millones de tokens con contexto de 1.024, seguidos de un enfriamiento coseno de 1.000 millones de tokens con contexto de 2.048. El batch global fue de 131.072 tokens, con AdamW (learning rate pico 6e-4, warmup de 200 millones de tokens, learning rate minimo del 10% del pico, weight decay 0.1, betas (0.9, 0.95), epsilon 1e-8 y gradient clipping 1.0). El entrenamiento se ejecuto en una unica Modal B200, con parametros maestros en FP32, estados del optimizador y reducciones en FP32, computo con autocast BF16 y pesos de release en BF16. La velocidad medida en el benchmark de preflight congelado fue de 817.950 tokens/s a contexto 1K y 752.121 tokens/s a contexto 2K.

No se documenta el uso de RLHF, DPO ni SFT en el checkpoint publicado. De hecho, la model card indica que el checkpoint base de 8B tokens fue seleccionado frente a un merge SFT disponible: en un cribado fijo de 100 ejemplos por tarea sobre HellaSwag, ARC-Easy, ARC-Challenge y PIQA, la base promedió 47,75% de exactitud normalizada frente a 45,25% del SFT. El pipeline de datos resolvio revisiones mutables de los datasets antes del preprocesado, empaqueto los datos en shards `uint16` con hash y mantuvo cursores reanudables. El snapshot publico contiene el modelo final, tokenizador, conteo exacto de tokens, fingerprint de la ejecucion y digest de pesos, pero no el estado del optimizador ni el corpus preparado privado.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante continuacion de prompt.
- Razonamiento basico de sentido comun y conocimiento general, evaluado en tareas de opcion multiple zero-shot (HellaSwag, ARC, PIQA).
- Aritmetica elemental en formato de continuacion, evaluada con ArithMark-3.
- Formato de pregunta y respuesta mediante prompts explicitos del tipo "Question: ... Answer:", aunque no es un asistente de chat.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Investigacion sobre modelos pequenos: permite reproducir y comparar tecnicas de entrenamiento (calendarios, mezclas de datos, cooldown a contexto extendido) en un presupuesto de computo reducido, gracias a la trazabilidad completa de hashes y fingerprints.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo de 151 millones de parametros en BF16, es un banco de pruebas economico para medir perdida de calidad al cuantizar a 8, 4 o 2 bits en GPUs de consumo.
- Generacion de texto en entornos con recursos muy limitados: su tamano permite ejecutar inferencia en CPU o en GPUs integradas para tareas de completado de texto de baja exigencia.
- Educacion y formacion: sirve como ejemplo didactico de un modelo causal completo (tokenizador, arquitectura, entrenamiento y evaluacion) con documentacion detallada del proceso.
- Experimentos de continuacion de texto: puede utilizarse para estudiar el comportamiento de un modelo base en tareas de completado de frases o documentos en ingles, como linea base en articulos academicos.
- Pruebas de pipelines de inferencia: al cargarse como `LlamaForCausalLM` sin codigo remoto, es util para validar integraciones con transformers, text-generation-inference y endpoints compatibles antes de desplegar modelos Llama de mayor tamano.
- Evaluacion de rendimiento de hardware: su velocidad de entrenamiento documentada (817.950 tokens/s en B200) y su tamano lo convierten en una referencia para medir throughput de inferencia en distintos aceleradores.

## Benchmarks y rendimiento

Resultados declarados por el autor, todos con evaluacion zero-shot por probabilidad de continuacion sobre el split completo de evaluacion:

| Benchmark | Ejemplos | Metrica | Nero-150M |
|---|---:|---|---:|
| HellaSwag | 10.042 | acc_norm | 33,65% |
| ARC-Easy | 2.376 | acc_norm | 47,47% |
| ARC-Challenge | 1.172 | acc_norm | 27,30% |
| PIQA | 1.838 | acc_norm | 64,42% |
| ArithMark-3 | 1.000 | acc_norm | 36,10% |
| Media no ponderada | - | - | 41,79% |

HellaSwag, ARC y PIQA se evaluaron con `lm-eval` en BF16 sobre Apple Metal con cero ejemplos few-shot. ArithMark-3 se evaluo con su protocolo oficial de tokenizacion independiente en FP32. El autor advierte de que la seleccion del checkpoint base se hizo usando datos de benchmark, por lo que las puntuaciones son mediciones descriptivas de release y no una estimacion final sin contaminacion. Los resultados JSON en bruto estan incluidos en el repositorio bajo `evals/`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,35-0,4 GB para los pesos, mas el overhead de activaciones y KV cache, que a 2.048 tokens de contexto es pequeno (4 cabezas KV por capa, 12 capas, dimension de cabeza 64).
- En cuantizacion de 8 bits o 4 bits (no oficial, generada por el usuario) el modelo ocuparia del orden de 150-200 MB y 80-100 MB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funciona en RTX 4090, A100, H100 y tambien en GPUs de gama baja y en CPU.
- Cabe en GPU de consumo sin problema, incluidas integradas con memoria compartida.
- Opciones de despliegue: transformers (requiere `transformers>=5` segun la model card), text-generation-inference, endpoints compatibles; no se documentan conversiones oficiales a GGUF ni soporte explicito de llama.cpp u Ollama, aunque podrian generarse a partir de los pesos safetensors.
- Latencia y throughput: no se publican cifras de inferencia. Solo se documenta el throughput de entrenamiento en Modal B200 (817.950 tokens/s a 1K y 752.121 tokens/s a 2K).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia de categoria, el modelo se situa en el segmento de modelos base de 100-200 millones de parametros entrenados sobre corpus web filtrados (FineWeb-Edu y DCLM), pero la ficha no dispone de datos de rendimiento de alternativas comparables para establecer una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nero-150M | 151.020.544 | 2.048 | CC-BY-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene conversaciones; requiere prompts de continuacion o formato pregunta-respuesta.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo alto de alucinacion y de generacion de texto incoherente, propio de un modelo de 151 millones de parametros entrenado con 8.000 millones de tokens.
- Los resultados de benchmark no son una estimacion limpia: el checkpoint se selecciono usando datos de evaluacion, segun reconoce el autor.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero al ser un modelo base sin ajuste de seguridad no se recomienda su despliegue directo ante usuarios finales.
- No se publican datos de sesgos ni de filtrado de contenido del corpus; los datasets de origen (FineWeb-Edu y DCLM) pueden contener sesgos y contenido no deseado.
- El conteo de parametros difiere entre la model card (151.020.544 con embeddings atados) y los metadatos del Hub (176.186.368), lo que conviene tener en cuenta al estimar memoria.
- No se incluye el estado del optimizador ni el corpus preparado, por lo que la reproduccion completa del entrenamiento no es posible con el snapshot publico.

## Enlaces

- Hugging Face: https://huggingface.co/nerology/Nero-150M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
