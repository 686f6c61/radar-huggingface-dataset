# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M CIx Long-Context es un checkpoint experimental de generación de texto desarrollado por el usuario reaperdoesntknow, derivado del modelo base AxiomicLabs/GPT-X2-125M. Se trata de un modelo causal decoder-only de 126 millones de parámetros (126.006.398 exactos según los pesos en safetensors), adaptado específicamente para investigación en contexto largo y en codificaciones posicionales rotatorias. Su relevancia radica en que incorpora mecanismos poco habituales en modelos de este tamaño: un gobernador experimental denominado Symplectic Metric-RoPE y un optimizador heterogéneo llamado CIxOpt, ambos orientados a estudiar cómo modular RoPE mediante capas de control aprendidas en el espacio de fases.

La arquitectura emplea 30 bloques transformer con 576 dimensiones ocultas, 9 cabezas de consulta y 3 cabezas clave/valor (Grouped-Query Attention), MLP con SwiGLU, RMSNorm y embeddings de entrada/salida atados. La longitud máxima de posiciones configurada es de 32.768 tokens, con soporte opcional de escalado YaRN. El vocabulario es de 32.768 tokens y el modelo está entrenado únicamente en inglés.

Es un checkpoint de investigación, no un modelo de producción: el propio autor lo presenta como material para ablaciones de arquitectura, pruebas de optimizadores, estudios de RoPE/YaRN y fine-tuning continuado. Su licencia Apache 2.0 y su reducido tamaño lo hacen accesible para experimentación en hardware de consumo, aunque no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-X2), causal LM, con GQA, RoPE y gobernador Symplectic Metric-RoPE opcional |
| Parametros totales | 126.006.398 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 posiciones (max_position_embeddings); soporte opcional de escalado YaRN |
| Tipos de cuantizacion | No especificados en la información disponible (pesos en safetensors; cuantización a GGUF/AWQ no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers con custom_code) |

Otros parámetros de configuración: hidden_size 576, num_hidden_layers 30, num_attention_heads 9, num_key_value_heads 3, head_dim 64, intermediate_size 1536, vocab_size 32768, rope_theta 100000.0, rms_norm_eps 1e-6, tie_word_embeddings true.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de 30 capas con atención de consultas agrupadas (9 cabezas Q, 3 cabezas KV), dimensión de cabeza 64, MLP SwiGLU con intermediate_size 1536, normalización RMSNorm y embeddings de entrada y salida atados. Usa embeddings posicionales rotatorios (RoPE) con theta 100000.0 y admite escalado estilo YaRN de forma opcional. El código incluye soporte de caché dinámica para generación, manejo de position IDs consciente del left-padding y comportamiento seguro de la pérdida cuando las etiquetas están enmascaradas.

La innovación principal es el gobernador Symplectic Metric-RoPE, un mecanismo experimental que modula las frecuencias rotatorias mediante una capa de control aprendida en el espacio de fases. Añade un estado de reloj global tipo Hamiltoniano, estados de reloj locales por capa, módulos de proyección métrica, deltas de masa y espín para modular la frecuencia, actualizaciones de reloj dependientes del contexto, reordenamiento de estado de reloj compatible con beam search, diagnósticos de reloj y términos opcionales de regularización. Las proyecciones del gobernador se inicializan a cero para que el modelo arranque desde el comportamiento RoPE estándar antes de aprender desviaciones.

El entrenamiento se diseñó en torno a CIxOpt, un optimizador heterogéneo que enruta distintos tipos de parámetros hacia actualizaciones distintas: AdamW para parámetros sensibles de normalización, momentum de signo (estilo Lion) para matrices de proyección grandes, AdaMax para embeddings y lm-head, y una ruta adaptativa precisa para los parámetros del gobernador. Soporta centralización de gradientes, weight decay desacoplado, filtrado de cautela para actualizaciones de signo, hooks de decaimiento conscientes de activación y estado del optimizador en fp32 para seguridad con parámetros fp16/bf16. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto causal en inglés, orientada a continuación de texto y prototipos ligeros.
- Modelado de contexto largo experimental hasta 32.768 posiciones, con soporte opcional de YaRN.
- Investigación de codificaciones posicionales: RoPE estándar, YaRN y modulación mediante Symplectic Metric-RoPE.
- Experimentación con optimizadores heterogéneos (CIxOpt) y enrutado de parámetros por tipo.
- Fine-tuning continuado e instrucción: el autor lo contempla para experimentos de instruction-style fine-tuning.
- Ablaciones de arquitectura y estudios de comportamiento de capas de control.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación de contexto largo: permite estudiar cómo se degrada la perplejidad al aumentar la longitud de secuencia hasta 32.768 tokens en un modelo compacto, útil para validar técnicas de extensión de contexto antes de aplicarlas a modelos mayores.
- Estudios de RoPE y YaRN: al exponer parámetros como rope_theta y soporte YaRN, sirve para comparar codificaciones posicionales en ablaciones controladas con un coste de cómputo bajo.
- Pruebas del gobernador Symplectic Metric-RoPE: investigadores pueden activar o desactivar el mecanismo y medir su efecto en tareas de recuperación de información a larga distancia, aprovechando que la inicialización es identidad respecto a RoPE.
- Evaluación de optimizadores: CIxOpt permite experimentar con enrutado de actualizaciones por tipo de parámetro (AdamW, Lion, AdaMax) en un modelo pequeño donde los ciclos de entrenamiento son rápidos y baratos.
- Fine-tuning de instrucciones a pequeña escala: el tamaño de 126M permite iterar fine-tunings en una sola GPU de consumo para prototipos de asistentes en inglés.
- Prototipos locales de generación de texto: despliegue en portátiles o GPUs modestas para demos de continuación de texto y pruebas de integración con transformers.
- Ablaciones de arquitectura: comparar variantes con y sin GQA, embeddings atados o gobernador, manteniendo el resto de hiperparámetros fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks aún no se incluyen.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,25 GB solo para pesos (126M parámetros × 2 bytes), más overhead de caché KV y activaciones; en la práctica, menos de 1 GB para secuencias moderadas.
- En cuantización de 8 bits o 4 bits, los pesos ocuparían del orden de 0,13 GB y 0,07 GB respectivamente (estimación teórica; no se documentan cuantizaciones publicadas).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia lenta.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 3090/4090 (24 GB) suficientes para fine-tuning completo o LoRA con secuencias largas; A100/H100 no necesarias por el tamaño del modelo.
- Opciones de despliegue: transformers con custom_code (requiere confiar en el código del repositorio), y potencialmente llama.cpp/Ollama/vLLM si se generan pesos GGUF, aunque no se documenta su disponibilidad.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera throughput alto en GPU moderna, pero no hay cifras publicadas.
- Nota: la ventana de 32.768 tokens incrementa el coste de la caché KV; con 3 cabezas KV y head_dim 64, la caché por token es reducida (30 capas × 3 × 64 × 2 × 2 bytes ≈ 23 KB por token en fp16), lo que permite secuencias largas con poca VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-X2-125M CIx Long-Context | 126M | 32.768 | Apache 2.0 | Checkpoint experimental con gobernador RoPE y CIxOpt; sin benchmarks publicados |
| AxiomicLabs/GPT-X2-125M (base) | ~125M | No disponible | No disponible | Modelo base del que deriva; sin las modificaciones experimentales |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Referencia clásica de tamaño similar; contexto mucho menor |
| SmolLM-135M (HuggingFace) | 135M | 2.048 (ampliable) | Apache 2.0 | Alternativa moderna de tamaño comparable con benchmarks publicados |

La comparación se basa en el tamaño de parámetros y la categoría; no hay datos de rendimiento del modelo evaluado para contrastar empíricamente con las alternativas.

## Limitaciones y advertencias

- Puede alucinar hechos, fechas, citas o detalles técnicos; no debe usarse como fuente de verdad.
- Hereda limitaciones del modelo base AxiomicLabs/GPT-X2-125M, cuyas características no están documentadas en la información disponible.
- Sensible al formato del prompt; el comportamiento puede variar con cambios menores en la plantilla.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El gobernador Symplectic Metric-RoPE es experimental y su comportamiento no está validado.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de líneas base entrenadas con AdamW.
- El comportamiento de seguridad no se ha evaluado por completo.
- Solo entrenado en inglés; no se espera un rendimiento fiable en castellano u otros idiomas.
- No apto para ámbitos de alto riesgo: consejo médico, legal, financiero, respuesta a emergencias, selección de personal, infraestructura crítica, vigilancia o ciberoperaciones autónomas.
- Requiere cargar código personalizado (custom_code) del repositorio, lo que implica un riesgo de seguridad al ejecutar código de terceros; conviene auditar el código antes de usarlo.
- Licencia Apache 2.0, pero sujeta a posibles restricciones de los términos del modelo base o de los datasets upstream.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
