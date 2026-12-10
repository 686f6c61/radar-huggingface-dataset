# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M CIx Long-Context es un checkpoint de investigación publicado por el usuario reaperdoesntknow en Hugging Face, derivado por fine-tuning del modelo base AxiomicLabs/GPT-X2-125M. Se trata de un modelo de lenguaje causal decoder-only de tan solo 126 millones de parámetros, orientado a experimentación con contexto largo, codificaciones posicionales rotatorias y optimizadores heterogéneos. Su relevancia no reside en el rendimiento bruto, sino en servir como banco de pruebas reproducible para técnicas de investigación arquitectónica en un tamaño que cabe en cualquier GPU de consumo.

El modelo emplea una arquitectura compacta tipo GPT-X2 con 30 bloques transformer, 576 dimensiones ocultas, atención con grouped-query attention (9 cabezas de consulta y 3 de clave/valor) y embeddings de entrada y salida atados. Incorpora soporte opcional para YaRN y para un mecanismo experimental denominado Symplectic Metric-RoPE Governor, que modula las frecuencias rotatorias mediante un controlador aprendido en espacio de fases.

El entrenamiento y los experimentos se diseñaron alrededor de CIxOpt, un optimizador heterogéneo que enruta distintos tipos de parámetros hacia reglas de actualización diferentes (momentum tipo signo, AdamW, AdaMax, ASGD). La licencia es Apache 2.0 y el modelo solo declara soporte para inglés. No se han publicado resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (tipo GPT-X2), con GQA, RoPE, RMSNorm y SwiGLU |
| Parámetros totales | 126.006.398 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (`max_position_embeddings`) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no especificada en la model card) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code` por código personalizado) |

Parámetros arquitectónicos adicionales: `vocab_size` 32.768, `hidden_size` 576, `num_hidden_layers` 30, `num_attention_heads` 9, `num_key_value_heads` 3, `head_dim` 64, `intermediate_size` 1.536, `rope_theta` 100.000,0, `rms_norm_eps` 1e-6, embeddings atados.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal de 30 capas con atención de consultas agrupadas (GQA), embeddings posicionales rotatorios (RoPE) con soporte opcional de escalado YaRN, normalización RMSNorm y capas MLP con activación SwiGLU. Los embeddings de entrada y la cabeza de salida están atados, lo que reduce el recuento de parámetros. El modelo soporta caché dinámica durante la generación y manejo de position IDs compatible con padding a la izquierda.

El componente más singular es el Symplectic Metric-RoPE Governor, un mecanismo opcional que añade un estado de reloj global tipo hamiltoniano, relojes locales por capa, módulos de proyección métrica y deltas de masa y espín que modulan las frecuencias rotatorias. Las proyecciones del governor se inicializan a cero para que, al activarse, el modelo parta del comportamiento RoPE estándar antes de aprender desviaciones. El entrenamiento se diseñó en torno a CIxOpt, un optimizador que aplica actualizaciones tipo signo-momentum a matrices de proyección grandes, AdamW a parámetros de normalización, AdaMax a embeddings y cabeza de salida, y una ruta adaptativa precisa a los parámetros del governor. Incluye centralización de gradientes, weight decay desacoplado, filtrado de cautela ante discrepancias y estado del optimizador en fp32 para seguridad con fp16/bf16. No se especifican en la model card el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto causal en inglés con contexto de hasta 32.768 tokens.
- Razonamiento básico y continuación de texto a pequeña escala (modelo de 126 M de parámetros).
- Soporte experimental de contexto largo mediante RoPE y escalado YaRN opcional.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.
- Capacidades especiales de investigación: governor Symplectic Metric-RoPE, diagnósticos de reloj y regularización opcional del reloj.

## Casos de uso

- Investigación en codificaciones posicionales: permite estudiar el efecto de RoPE, YaRN y el governor simplectico sobre la calidad de la generación en contexto largo, comparando ablaciones con la inicialización a cero del governor.
- Experimentación con optimizadores: sirve como banco de pruebas para CIxOpt frente a AdamW estándar, analizando el enrutamiento heterogéneo de actualizaciones en una arquitectura compacta.
- Fine-tuning instructivo ligero: al ser un checkpoint base de 126 M, se puede adaptar a tareas de instrucción o dominio específico en una sola GPU de consumo.
- Prototipos locales de generación de texto: útil para validar pipelines de inferencia (transformers, vLLM si soporta el código personalizado) antes de escalar a modelos mayores.
- Estudios de ablación arquitectónica: permite medir el impacto de GQA, SwiGLU, RMSNorm y embeddings atados en un modelo pequeño y reproducible.
- Docencia y formación: adecuado para ilustrar el funcionamiento interno de un transformer causal con código personalizado y utilidades de entrenamiento incluidas.
- Pruebas de decodificación y generación: validación de caché dinámica, beam search con reordenación de estado de reloj y manejo de padding a la izquierda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks aún no están incluidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,25 GB para los pesos (126 M de parámetros), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB para contextos moderados.
- En cuantización de 8 bits o 4 bits (si se convierte a GGUF), cabría en menos de 0,2 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) es suficiente; también CPU para prototipos.
- Cabe holgadamente en GPU de consumo.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); llama.cpp/Ollama/vLLM/TGI solo si se genera una conversión compatible, no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-X2-125M CIx Long-Context | 126 M | 32.768 | Apache 2.0 | Hugging Face | Código personalizado, governor experimental |
| AxiomicLabs/GPT-X2-125M (base) | 125 M (aprox.) | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face | Referencia clásica de tamaño similar |
| SmolLM-135M | 135 M | 2.048 (aprox.) | Apache 2.0 | Hugging Face | Alternativa moderna compacta |

La comparación de rendimiento no está disponible porque no se han publicado benchmarks de este checkpoint.

## Limitaciones y advertencias

- Puede alucinar hechos, fechas, citas o detalles técnicos.
- Puede heredar limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Sensible al formato del prompt.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El comportamiento del Symplectic Metric-RoPE es experimental y no validado a gran escala.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de líneas base entrenadas con AdamW.
- El comportamiento de seguridad no se ha evaluado por completo.
- Solo soporta inglés.
- No debe usarse como única autoridad en contextos de alto riesgo (médico, legal, financiero, emergencias, selección de personal, infraestructura crítica, vigilancia, ciberoperaciones autónomas).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisarlo antes de usarlo en producción.
- Licencia Apache 2.0, sujeta a posibles restricciones de los términos del modelo base o de los datasets upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- No se han encontrado en la información proporcionada papers, blogs, repositorios o demos adicionales.
