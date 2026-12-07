# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M CIx Long-Context es un checkpoint de investigación derivado de AxiomicLabs/GPT-X2-125M, publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de lenguaje causal decoder-only de arquitectura compacta (126.006.398 parámetros reales según los pesos en safetensors) orientado a experimentos de contexto largo, codificaciones posicionales rotatorias y pruebas de un optimizador heterogéneo propio denominado CIxOpt.

El modelo emplea una arquitectura tipo GPT-X2 con 30 bloques transformer, 576 dimensiones ocultas, atención con grouped-query attention (9 cabezas de consulta y 3 de clave/valor), RMSNorm, capas MLP SwiGLU y embeddings de entrada/salida atados. Su vocabulario es de 32.768 tokens y declara una longitud máxima de posición de 32.768 tokens, con soporte opcional de escalado YaRN y un mecanismo experimental llamado Symplectic Metric-RoPE Governor que modula las frecuencias rotatorias mediante un estado de reloj Hamiltoniano aprendido.

La relevancia de este checkpoint es fundamentalmente de investigación: no compite en rendimiento con modelos de producción, sino que sirve como banco de pruebas para estudiar optimizadores heterogéneos, variantes de RoPE y comportamiento en contextos largos con un modelo pequeño que cabe en hardware de consumo. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-X2 (causal LM) |
| Parametros totales | 126.006.398 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings) |
| Tipos de cuantizacion | No disponible (no se documentan en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers con custom code) |

Otros parámetros de configuración: hidden_size 576, 30 capas, 9 cabezas de atención, 3 cabezas KV, head_dim 64, intermediate_size 1536, vocab_size 32768, rope_theta 100000.0, rms_norm_eps 1e-6, tie_word_embeddings true.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal con 30 bloques, atención grouped-query (GQA) con 9 cabezas de consulta y 3 de clave/valor, RMSNorm y MLP SwiGLU. Usa rotary position embeddings (RoPE) con theta 100000.0 y admite escalado estilo YaRN. Los embeddings de entrada y salida están atados. El código incluye soporte de caché dinámica para generación, manejo de position IDs compatible con left-padding y comportamiento seguro de la pérdida cuando las etiquetas están enmascaradas.

El checkpoint incorpora un mecanismo experimental opcional, el Symplectic Metric-RoPE Governor, que añade un estado de reloj Hamiltoniano global y estados de reloj simplécticos por capa, módulos de proyección métrica y deltas de masa y espín para modular las frecuencias rotatorias. Las proyecciones del governor se inicializan a cero para que el modelo arranque desde el comportamiento RoPE estándar antes de aprender desviaciones. El entrenamiento se diseñó en torno a CIxOpt, un optimizador heterogéneo que enruta distintos tipos de parámetros a actualizaciones distintas (estilo sign-momentum para matrices de proyección grandes, AdamW para normalización y parámetros sensibles, AdaMax para embeddings y lm-head, y una ruta adaptativa precisa para parámetros del governor). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto causal en inglés.
- Modelado de lenguaje de contexto largo experimental hasta 32.768 tokens.
- Soporte de caché dinámica para generación eficiente.
- Compatibilidad con escalado YaRN de RoPE para extensión de contexto.
- Modo experimental de governor simpléctico para modulación de frecuencias rotatorias.
- Base para fine-tuning e instrucción (se menciona como uso previsto, no como capacidad ya entrenada).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Investigación en codificaciones posicionales: sirve para comparar RoPE estándar frente a variantes YaRN y el governor simpléctico en un modelo pequeño y controlable.
- Pruebas de optimizadores: permite estudiar el comportamiento de CIxOpt frente a AdamW en una arquitectura compacta, aislando el efecto del enrutamiento por tipo de parámetro.
- Experimentos de contexto largo: con 32.768 tokens de ventana se pueden diseñar ablaciones sobre degradación de atención a larga distancia en un modelo que cabe en una GPU de consumo.
- Fine-tuning de instrucciones a pequeña escala: el tamaño de 126M permite iterar rápidamente en tareas de ajuste supervisado con recursos limitados.
- Prototipos locales de generación de texto: despliegue ligero en entornos de desarrollo para validar pipelines antes de escalar a modelos mayores.
- Ablaciones de arquitectura: al ser un checkpoint de investigación con configuración documentada, es adecuado para estudiar efectos de GQA, RMSNorm o SwiGLU de forma aislada.
- Estudio de estabilidad numérica: el uso de estado de optimizador en fp32 para parámetros fp16/bf16 lo hace útil para analizar estabilidad de entrenamiento en precisión mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que los resultados de benchmarks aún no están incluidos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 126M parámetros, en fp16/bf16 los pesos ocupan aproximadamente 0,25 GB; en fp32 unos 0,5 GB. El estado de caché KV para contexto de 32.768 tokens añade memoria adicional según el batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para inferencia en fp16; tarjetas como RTX 3060, RTX 4090, A100 o H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con custom code (requiere confiar en el código del repositorio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el uso de custom code puede complicar la conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-X2-125M CIx Long-Context | 126M | 32.768 | Apache 2.0 | Checkpoint de investigación con governor y CIxOpt |
| AxiomicLabs/GPT-X2-125M (base) | ~125M | No disponible | No disponible | Modelo base del que deriva |
| GPT-2 small (referencia de tamaño) | 124M | 1.024 | MIT | Referencia clásica de tamaño similar, sin contexto largo |

La comparación de rendimiento con alternativas no está disponible porque no se han publicado benchmarks de este checkpoint.

## Limitaciones y advertencias

- Puede alucinar hechos, fechas, citas o detalles técnicos.
- Puede heredar limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Sensible al formato del prompt.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El comportamiento del Symplectic Metric-RoPE Governor es experimental y no validado.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de líneas base entrenadas con AdamW.
- El comportamiento de seguridad no ha sido evaluado en profundidad.
- Solo declarado para inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia Apache 2.0, sujeta a posibles restricciones de los términos del modelo base o de los datasets upstream.
- Uso fuera de alcance: no debe emplearse como única autoridad en decisiones de alto riesgo (médicas, legales, financieras, emergencias, selección de personal, infraestructura crítica, vigilancia o ciberoperaciones autónomas).
- Requiere cargar custom code del repositorio, lo que implica un riesgo de seguridad y de compatibilidad con herramientas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
