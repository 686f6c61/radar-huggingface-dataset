# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M-CIx-Long-Context es un checkpoint experimental de generacion de texto derivado de AxiomicLabs/GPT-X2-125M, publicado por el usuario reaperdoesntknow. Se trata de un modelo causal decoder-only de 126 millones de parametros orientado a la investigacion en contexto largo, codificacion posicional y optimizacion de entrenamiento. Su interes radica en que incorpora mecanismos poco habituales en modelos de este tamano: atencion con grouped-query attention (GQA), RoPE con soporte opcional de escalado YaRN, un modulo experimental denominado Symplectic Metric-RoPE Governor y un optimizador heterogeneo propio llamado CIxOpt.

El modelo usa una arquitectura compacta de 30 bloques transformer con 576 dimensiones ocultas, 9 cabezas de consulta y 3 cabezas clave/valor, con una ventana maxima declarada de 32.768 tokens. Esta pensado como checkpoint de investigacion para experimentos de generacion con contexto largo, ablaciones de arquitectura, pruebas de optimizadores y fine-tuning continuado, no como modelo de produccion. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (familia GPT-X2, codigo personalizado) |
| Parametros totales | 126.006.398 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings) |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB) |

Datos adicionales de configuracion: vocab_size 32.768, hidden_size 576, num_hidden_layers 30, num_attention_heads 9, num_key_value_heads 3, head_dim 64, intermediate_size 1.536, rope_theta 100.000,0, rms_norm_eps 1e-6, tie_word_embeddings true.

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 30 bloques, con GQA (9 cabezas de consulta frente a 3 de clave/valor), RMSNorm, capas MLP SwiGLU, embeddings de entrada y salida compartidos y embeddings posicionales rotatorios (RoPE) con soporte opcional de escalado estilo YaRN. La implementacion incluye cache dinamica para generacion, manejo de position IDs con left-padding y comportamiento seguro de la perdida cuando las etiquetas estan enmascaradas.

El checkpoint anade un mecanismo experimental llamado Symplectic Metric-RoPE Governor, que modula las frecuencias rotatorias mediante un estado de reloj global tipo hamiltoniano, relojes simplecticos locales por capa, modulos de proyeccion metrica y deltas de masa y espin. Las proyecciones se inicializan de forma que el gobernador arranca desde el comportamiento estandar de RoPE y solo se desvia al aprender. El entrenamiento se diseno alrededor de CIxOpt, un optimizador heterogeneo que enruta distintos tipos de parametros a actualizaciones de estilo AdamW, Lion, AdaMax o ASGD, con centralizacion de gradiente, weight decay desacoplado y estado en fp32. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles con ventana declarada de hasta 32.768 tokens.
- Razonamiento y generacion de codigo basicos, limitados por el tamano de 126M parametros.
- Soporte de cache dinamica para generacion autoregresiva eficiente.
- Codificacion posicional configurable: RoPE estandar, escalado YaRN opcional y gobernador simplectico experimental.
- Compatible con Hugging Face Transformers mediante codigo personalizado (trust_remote_code).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en codificacion posicional: el modelo permite comparar RoPE estandar frente a escalado YaRN y frente al gobernador simetrico en tareas de contexto largo, gracias a que el gobernador se inicializa como identidad y puede desactivarse.
- Experimentos de optimizacion: sirve como banco de pruebas para CIxOpt, comparando rutas de actualizacion heterogeneas frente a AdamW en una arquitectura pequena y controlable.
- Ablaciones de arquitectura: con 30 capas y 576 dimensiones ocultas, es viable entrenar variantes desde cero o por fine-tuning continuado en una sola GPU consumer.
- Fine-tuning instruccional ligero: el checkpoint puede adaptarse con datasets pequenos para prototipos de generacion de texto local, dado su tamano reducido y su licencia Apache 2.0.
- Prototipos de generacion en local: cabe en GPUs de gama media y permite probar pipelines de Transformers con codigo personalizado antes de escalar a modelos mayores.
- Estudio de degradacion en contexto largo: util para medir hasta que distancia el modelo mantiene coherencia, ya que la ventana declarada de 32.768 tokens no garantiza razonamiento preciso a larga distancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que los resultados de benchmarks aun no se incluyen.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en fp16/bf16 para los 126M parametros, mas overhead de cache KV; en fp32, alrededor de 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia lenta.
- Opciones de despliegue: Transformers con trust_remote_code (requerido por el codigo personalizado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF publicados limita el despliegue en llama.cpp sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-X2-125M-CIx-Long-Context | 126M | 32.768 | Apache 2.0 | Checkpoint experimental con gobernador simetrico y CIxOpt |
| AxiomicLabs/GPT-X2-125M | 125M (familia) | No disponible | No disponible | Modelo base del que deriva |
| GPT-2 (124M) | 124M | 1.024 | MIT | Referencia clasica de la categoria; contexto mucho menor |
| GPT-Neo (125M) | 125M | 2.048 | MIT | Alternativa open source de tamano comparable |

La ventaja diferencial de este checkpoint frente a GPT-2 o GPT-Neo es la ventana de contexto declarada de 32.768 tokens y los mecanismos experimentales de codificacion posicional; la contrapartida es que no hay benchmarks publicados que respalden su calidad frente a esas alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que puede inventar hechos, fechas, citas y detalles tecnicos.
- Hereda las limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Sensibilidad al formato del prompt: el rendimiento puede variar segun el formato de entrada.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El comportamiento del Symplectic Metric-RoPE Governor es experimental y no esta validado.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de baselines entrenados con AdamW.
- La seguridad no ha sido evaluada en profundidad.
- Solo ingles; no hay soporte multilingue declarado.
- Uso comercial permitido por Apache 2.0, salvo restricciones que pudieran derivarse del modelo base o de los datasets de entrenamiento.
- No debe usarse como unica autoridad en contextos de alto riesgo: consejo medico, legal, financiero, respuesta a emergencias, seleccion de personal, infraestructura critica, vigilancia u operaciones ciberneticas autonomas.
- Requiere codigo personalizado (trust_remote_code) en Transformers, lo que implica revisar el codigo antes de ejecutarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
