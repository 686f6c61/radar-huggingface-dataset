# wrspatii/utamastra-125m-base

## Resumen

Utamastra-1 Base es un modelo de lenguaje causal de 125,86 millones de parametros entrenado desde cero en ingles por WRSPATI, un proyecto abierto de modelos y datasets. Su rasgo diferencial es la arquitectura MH-GQDA (Multi-Head Grouped-Query Differential Attention), que combina Differential Attention con Grouped-Query Attention para reducir el ruido en los mapas de atencion manteniendo la eficiencia de memoria de GQA.

El modelo se distribuye como checkpoint de preentrenamiento (no instruido) en formato safetensors y precision bfloat16, con una longitud de contexto de 1.024 tokens y un vocabulario BPE propio de 32.768 tokens. Fue entrenado sobre aproximadamente 1.260 millones de tokens (75% de fineweb-edu sample-10BT y 25% de smollm-corpus cosmopedia-v2) durante 2.700 pasos en una unica NVIDIA RTX 4090 de 24 GB.

Su interes para desarrolladores e investigadores es doble: por un lado, sirve como base ligera para experimentacion en tareas de generacion de texto en ingles y para estudios de arquitecturas de atencion alternativa; por otro, la combinacion Differential Attention mas GQA es una variante poco comun en modelos de este tamano, lo que lo convierte en un caso de estudio reproducible de entrenamiento desde cero con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MH-GQDA (Multi-Head Grouped-Query Differential Attention), clase `UtamastraForCausalLM`, transformer causal con SwiGLU, RMSNorm (eps = 1e-6) y RoPE (theta = 10000.0) |
| Parametros totales | 125.857.536 (~125,86 M); los metadatos del Hub reportan 151.023.360 incluyendo posiblemente capas adicionales o empaquetado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, precision bfloat16, con weight tying entre `embed_tokens` y `lm_head` |

## Arquitectura y entrenamiento

Utamastra-1 implementa una atencion diferencial (Differential Attention) fusionada con Grouped-Query Attention bajo el nombre MH-GQDA. La atencion diferencial calcula los pesos como la diferencia entre dos mapas de softmax calculados de forma independiente, una tecnica disenada para cancelar el ruido de atencion y mejorar la concentracion sobre los tokens relevantes. Al integrarlo con GQA, el modelo reduce el numero de cabezas KV compartidas y conserva la eficiencia de memoria de GQA frente a la atencion multi-cabeza completa. El bloque completo usa SwiGLU como red feed-forward, RMSNorm con epsilon 1e-6 y embeddings posicionales rotatorios RoPE con theta 10000. El tokenizador es un BPE propio de 32.768 entradas.

El preentrenamiento consumio aproximadamente 1.260 millones de tokens empaquetados en shards binarios uint16, con una composicion del 75% de `HuggingFaceFW/fineweb-edu` (configuracion sample-10BT) y 25% de `HuggingFaceTB/smollm-corpus` (configuracion cosmopedia-v2). La optimizacion empleo Fused AdamW con betas (0,9, 0,95), weight decay 0,1, gradient clipping 1,0, batch de 456 secuencias por paso (466.944 tokens por paso), 2.700 pasos totales, learning rate pico de 6e-4 con minimo de 6e-5, 150 pasos de warmup, 2.100 pasos de fase estable y decaimiento coseno en los 450 pasos finales. Todo el entrenamiento se ejecuto en una RTX 4090 de 24 GB con PyTorch, `torch.compile` y FlashAttention. No se documenta ninguna fase de RLHF, DPO o ajuste por instrucciones; es estrictamente un checkpoint base.

## Capacidades

- Generacion de texto causal en ingles (continuacion de prompt y modelado de lenguaje).
- Modelado de lenguaje autoregresivo con contexto de hasta 1.024 tokens.
- Razonamiento y conocimiento factual basicos limitados por el tamano (125 M) y el volumen de datos (1,26 B tokens).
- Tokenizacion BPE propia de 32.768 tokens, con soporte del tokenizador incluido en el repositorio.
- Capacidad de ejecutarse con `torch.compile` y FlashAttention para acelerar la inferencia.
- No dispone de soporte documentado de tool calling, function calling ni modos agenticos.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- No es un modelo instruido: no sigue instrucciones de forma fiable sin un ajuste posterior.

## Casos de uso

- Investigacion sobre arquitecturas de atencion: permite reproducir y comparar el comportamiento de Differential Attention combinada con GQA frente a GQA o MHA estandar en un modelo pequeno y entrenable en una sola GPU.
- Generacion de texto en ingles de bajo coste: util como modelo de autocompletado o continuacion de parrafos en aplicaciones donde el presupuesto de VRAM es reducido (menos de 1 GB en bfloat16).
- Fine-tuning academico: base ligera para experimentos de ajuste supervisado (SFT) o LoRA en tareas especificas en ingles, dado su tamano y su licencia Apache 2.0 permisiva.
- Punto de partida para destilacion: puede servir como modelo profesor o alumno en experimentos de destilacion con modelos de mayor o menor tamano.
- Benchmark de infraestructura de entrenamiento: al haberse entrenado en una RTX 4090 con `torch.compile` y FlashAttention, sirve como referencia de reprodubilidad para configuraciones de entrenamiento en hardware de consumo.
- Evaluacion de la perplexity como metrica de calidad de datos: la tabla de validacion por checkpoint permite estudiar la relacion entre volumen de tokens vistos y calidad del modelado de lenguaje en corpus educativos (fineweb-edu y cosmopedia-v2).
- Prototipado de modelos de lenguaje para docencia: por su tamano manejable y su licencia abierta, es adecuado para cursos y talleres sobre entrenamiento de LLM desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son la loss de validacion y la perplexity registradas durante el preentrenamiento:

| Checkpoint | Tokens vistos | Validation loss | Perplexity |
|---|---:|---:|---:|
| Step 100 | 46,7 M | 6,6650 | 784,48 |
| Step 500 | 233,5 M | 4,2536 | 70,36 |
| Step 1.000 | 467,0 M | 3,8297 | 46,05 |
| Step 1.500 | 700,4 M | 3,4875 | 32,71 |
| Step 2.000 | 933,9 M | 3,3585 | 28,75 |
| Step 2.500 | 1,17 B | 3,2398 | 25,53 |
| Step 2.600 | 1,21 B | 3,2534 | 25,88 |

El autor advierte explicitamente que estas metricas reflejan solo el rendimiento de modelado de lenguaje durante el preentrenamiento y no deben interpretarse como evidencia de capacidad de seguir instrucciones, conversacion o tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en bfloat16 (125,86 M de parametros x 2 bytes), mas el overhead de activaciones y cache KV.
- Cabe en cualquier GPU de consumo con 4 GB o mas de VRAM; incluso puede ejecutarse en CPU con un rendimiento aceptable para pruebas.
- GPUs recomendadas: RTX 4090 (con la que fue entrenado), RTX 3090, RTX 3060, A100 o H100 para mayor throughput; tambien funciona en GPUs de portatil modestas.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code=True` (requiere `custom_code` por la arquitectura MH-GQDA); `torch.compile` y FlashAttention estan soportados; no se documenta soporte directo en llama.cpp, Ollama, vLLM o TGI, aunque seria tecnicamente posible convertirlo a GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Comentario |
|---|---:|---:|---|---|
| Utamastra-1 Base | 125,86 M | 1.024 | Apache 2.0 | Arquitectura MH-GQDA propia, solo ingles, checkpoint base |
| GPT-2 Small (OpenAI) | 124 M | 1.024 | MIT | Referencia clasica de mismo tamano y contexto; ampliamente soportado en llama.cpp y transformers |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | Apache 2.0 | Entrenado con el corpus SmolLM; mas contexto y versiones instruidas disponibles |
| Pythia-160M (EleutherAI) | 160 M | 2.048 | Apache 2.0 | Suite de investigacion con checkpoints intermedios y estudios de escalado |

La comparativa se basa en caracteristicas publicas de estos modelos; no hay datos de benchmarks comparativos publicados para Utamastra-1 en la informacion disponible.

## Limitaciones y advertencias

- Es exclusivamente un modelo base preentrenado: no sigue instrucciones ni mantiene conversaciones de forma fiable; requiere ajuste posterior (SFT, LoRA) para tareas de instruccion.
- Entrenado unicamente en ingles; el rendimiento en otros idiomas, incluido el castellano, sera muy limitado o nulo.
- Ventana de contexto reducida (1.024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Volumen de entrenamiento bajo (1,26 B tokens) para los estandares actuales: es probable que presente alucinaciones y errores factuales frecuentes, especialmente en conocimiento especializado y matematicas.
- Sesgos de genero, culturales y sociales heredados de fineweb-edu y cosmopedia-v2; no se documenta ninguna mitigacion.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; no hay restricciones adicionales documentadas.
- Requiere `trust_remote_code=True` para cargar el modelo por la implementacion personalizada de atencion diferencial; auditar el codigo antes de desplegar en produccion.
- No se documenta la existencia de una version instruida o alineada.
- El tamano del repositorio en el Hub es de 21,8 GB, muy superior al peso real de los parametros, probablemente por archivos adicionales o versiones antiguas; conviene comprobar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/utamastra-125m-base
- Perfil del autor en Hugging Face: https://hf.co/wrspatii
- Sitio web del proyecto: https://wrspati.ai.id
- Logo / repositorio del autor: https://raw.githubusercontent.com/wrspatii/wrspatii/refs/heads/main/wrspati.svg
- Dataset de entrenamiento propio: https://huggingface.co/datasets/wrspatii/utamastra-125M-dataset
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
