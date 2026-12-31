# ryankim17920/mechanistic-sps

## Resumen

`ryankim17920/mechanistic-sps` es un repositorio de checkpoints de investigación publicado por Ryan Kim (2026) que acompaña al artículo *Which State Should Prediction Read? A Mechanistic Analysis of State–Prediction Separation* (arXiv:2611.36917). No es un modelo único, sino un conjunto de 86 modelos de lenguaje entrenados desde cero (familias Transformer, SPS, Two-tower y Sequential, entre 50M y 960M parámetros) para estudiar mecanicistamente cómo se organizan el estado interno (*state*) y la predicción del siguiente token (*prediction*) en un transformer.

El interés principal es de interpretabilidad mecanística: los modelos SPS asignan a cada token dos ranuras que comparten todos los pesos (una de estado y otra de predicción, esta última marcada con el token `<predict>`), los modelos Two-tower separan los pesos de ambas torres y los Sequential hacen que cada bloque de predicción lea el estado final. Todos usan tokenizador GPT-2 BPE (vocabulario ampliado a 50.304), contexto de 4.096 tokens (32.768 en la variante `long_context_32k/`) y se entrenaron sobre FineWeb-Edu (`sample-100BT`) con AdamW en 8×H100.

Su relevancia actual es metodológica: ofrece una familia controlada de arquitecturas comparables a igualdad de datos y presupuesto de cálculo, con código autocontenido, cargador de una llamada y sumas SHA256, lo que permite replicar análisis de separación estado–predicción y estudiar cómo escala esa separación con el tamaño del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU) en cuatro familias: Transformer, SPS, Two-tower y Sequential (con lectura multinivel `mix`/`attnmix`) |
| Parametros totales | 50M–960M según la ejecución (86 modelos; escalera `xxs`/`xs`/`s`/`m`/`l`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (32.768 en `long_context_32k/`) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante; entrenamiento e inferencia en bf16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), con código de modelo propio (`modeling/`) y `load.py`; no hay GGUF ni safetensors |

## Arquitectura y entrenamiento

Las cuatro familias difieren en cómo reparten las dos tareas del modelo. El Transformer estándar usa un único flujo con bloques Llama (RMSNorm, RoPE, SwiGLU). SPS (State–Prediction Separation, Monea et al. 2026) da a cada token dos ranuras que comparten todos los pesos: una de estado y otra de predicción; las predicciones atienden a claves de estado a cualquier distancia y a claves de predicción dentro de una ventana de 64 tokens. Two-tower emplea dos torres con pesos separados, donde el bloque de predicción *i* lee el nivel de estado *i* (profundidades alineadas). Sequential usa las mismas dos torres pero cada bloque de predicción lee el estado final (`read_map=final`), y la variante de lectura multinivel (`read_map=mix`) aprende una mezcla de todos los niveles de estado inicializada en one-hot sobre el nivel final.

El entrenamiento es desde cero sobre FineWeb-Edu (`sample-100BT`) con AdamW y 8×H100 en bf16. Los finales del artículo son de tamaño `s` con 20B tokens; la escalera de tamaños cubre `xxs`, `xs`, `m` y `l` con semillas, y existe un conjunto `iso_flop/` con Sequential entrenado a los FLOPs de entrenamiento de SPS para comparar a igualdad de cálculo. El tokenizador es GPT-2 BPE con vocabulario rellenado a 50.304 (`<|endoftext|>` = 50256 separa documentos; 50257 es el id de `<predict>`). La atención usa kernels Triton personalizados en Transformer y SPS, y `torch.nn.attention.flex_attention` en Two-tower y Sequential.

## Capacidades

- Modelado de lenguaje causal y generación de texto en inglés mediante la interfaz `model(idx_BxT, targets_BxT) -> (logits, loss, stats)`.
- Evaluación de *perplexity* / NLL por token sobre ficheros de validación tokenizados (uint16) con `val_nll()`.
- Análisis mecanicista de atención, flujos de información y separación estado–predicción, con estadísticas devueltas en `stats`.
- Comparación controlada entre arquitecturas a igualdad de datos y presupuesto de cálculo (incluye `iso_flop/` y `controls/`).
- Checkpoints intermedios y escaleras de embeddings en el repositorio hermano `ryankim17920/mechanistic-sps-extra`.
- No dispone de API de generación con caché KV, ni de *tool calling*, agentes, visión, audio o modo de razonamiento explícito.

## Casos de uso

- Investigación en interpretabilidad mecanística: cargar pares Transformer/SPS del mismo tamaño y comparar curvas de pérdida y patrones de atención para medir cuánto se separan estado y predicción.
- Reproducción de resultados del artículo: ejecutar `val_nll()` sobre un binario de validación tokenizado para verificar las cifras de NLL publicadas por el autor.
- Estudios de escalado: usar la escalera `xxs`–`l` (50M–960M) para trazar cómo evoluciona la métrica de separación con el tamaño y los tokens de entrenamiento.
- Análisis de lectura multinivel: comparar `read_map=final` frente a `read_map=mix`/`attnmix` para estudiar qué nivel de estado resulta más útil para predecir el siguiente token.
- Experimentos de contexto largo: emplear las continuaciones de 32K en `long_context_32k/` para medir degradación de NLL al aumentar la ventana.
- Docencia y formación: el código autocontenido y el cargador `load_model()` permiten montar prácticas sobre arquitecturas transformer alternativas sin infraestructura compleja.
- Auditoría de kernels: usar los kernels Triton de SPS y Transformer como banco de pruebas para validar implementaciones de atención enmascarada por documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona métricas de NLL de validación (por ejemplo, la nota sobre caché Triton compartida, donde un mismo checkpoint dio NLL 9,71 en lugar de 3,11) y la advertencia de que evaluar solo las primeras ventanas lee unas 0,02 nats menos que el conjunto completo.

## Requisitos de hardware

- Entrenamiento y evaluación de referencia en H100 con autocast bf16 (8×H100 para el entrenamiento).
- VRAM estimada: no disponible de forma explícita; con 50M–960M parámetros, en bf16 el peso ocupa aproximadamente entre 0,1 GB y 1,9 GB, más activaciones y memoria de atención.
- GPU recomendadas: H100 (entorno validado); cualquier GPU CUDA reciente debería servir para inferencia, aunque SPS y Transformer requieren kernels Triton (probado con triton 3.5.0) y Two-tower/Sequential requieren compilación de `flex_attention` en la primera llamada.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con suficiente VRAM para el tamaño elegido, aunque no se publican requisitos mínimos; `overrides={"attn_backend": "sdpa"}` evita la compilación de flex_attention a cambio de más memoria.
- Despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; solo el cargador propio `load_model()` y ejecución directa con PyTorch 2.9.0, NumPy, huggingface_hub y tiktoken (Python ≥ 3.10).
- Latencia y throughput: no disponible.
- Nota operativa: apuntar `TRITON_CACHE_DIR` y `TORCHINDUCTOR_CACHE_DIR` a disco local; una caché compartida por red devolvió kernels incorrectos en una ocasión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mechanistic-sps (este repo) | 50M–960M (86 checkpoints) | 4.096 (32.768 en variante) | Investigación de separación estado–predicción | MIT | Hugging Face + GitHub |
| Transformer estándar del mismo repo | 50M–960M | 4.096 / 32.768 | Línea base Llama-style | MIT | Incluido en el repo |
| SPS (Monea et al. 2026) | no disponible | no disponible | Arquitectura de referencia citada | no disponible | no disponible |
| GPT-2 (OpenAI) | 124M–1.5B | 1.024 | Modelo de lenguaje generalista | MIT (pesos) | Hugging Face |

La comparación más directa es interna: el propio repositorio incluye Transformer, SPS, Two-tower y Sequential a tamaños equivalentes, lo que permite contrastar arquitecturas con los mismos datos y tokenizador. Frente a GPT-2, los modelos aquí tienen contexto cuatro veces mayor (4.096 frente a 1.024) pero están orientados a experimentos de interpretabilidad y no a uso generalista.

## Limitaciones y advertencias

- Solo inglés; no hay capacidades multilingües.
- Entrenados únicamente sobre FineWeb-Edu, por lo que heredan los sesgos y el sesgo de dominio de ese corpus (texto educativo web).
- Riesgo de alucinación propio de modelos pequeños (50M–960M) entrenados con 20B tokens; no están ajustados con RLHF ni DPO.
- No existe API de generación con caché KV: el *forward* procesa secuencias completas de hasta `block_size` tokens, lo que limita el uso interactivo.
- Requiere CUDA para la mayoría de rutas (solo la construcción del modelo funciona en CPU) y kernels Triton o `flex_attention`, con dependencias de compilación.
- Los checkpoints están en `.pt` (78,9 GB el repositorio completo), sin versiones GGUF ni safetensors, lo que complica el despliegue en herramientas estándar.
- Licencia MIT, por lo que el uso comercial está permitido, pero el propósito declarado es la investigación; no hay garantías de calidad para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha del artículo (2026) y del identificador arXiv deben verificarse antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/ryankim17920/mechanistic-sps
- Checkpoints intermedios y escaleras de embeddings: https://huggingface.co/ryankim17920/mechanistic-sps-extra
- Artículo: https://arxiv.org/abs/2611.36917
- Código: https://github.com/RyanKim17920/mechanistic-sps
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
