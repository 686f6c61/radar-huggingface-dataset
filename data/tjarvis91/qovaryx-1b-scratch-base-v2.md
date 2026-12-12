# tjarvis91/qovaryx-1b-scratch-base-v2

## Resumen

Qovaryx 1B scratch base v2 es un checkpoint de pesos aleatorios sin entrenar publicado por el usuario tjarvis91 en Hugging Face. No es un modelo de lenguaje funcional: se trata de una inicialización reproducible de una arquitectura decoder-only tipo Llama con 1.004.769.024 parámetros, pensada como punto de partida para experimentos de preentrenamiento desde cero. El autor lo distribuye junto con un tokenizador de 32.000 entradas, scripts de verificación y un arranque de entrenamiento en PyTorch.

La relevancia del repositorio es metodológica, no de rendimiento: ofrece una base documentada con decisiones de diseño explícitas (profundidad y anchura siguiendo MobileLLM, GQA, SwiGLU, RoPE con base 500.000, embeddings atados) y una receta de inicialización escalada por fan-in y profundidad de las capas residuales. Frente a la v1, elimina la dependencia de `trust_remote_code`, sustituye el archivo pickle por safetensors en float32 y amplía el contexto de 4.096 a 8.192 tokens.

El modelo no genera lenguaje útil y el propio autor lo advierte de forma explícita: la pérdida inicial sobre la muestra incluida es 10,58 frente a ln(32.000) = 10,37, lo que confirma que los pesos son esencialmente aleatorios. Cualquier uso en producción requeriría un ciclo completo de preentrenamiento previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (pre-norm RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 1.004.769.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE base 500.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés); el tokenizador está centrado en inglés y Python, con fallback a bytes para otros idiomas |
| Licencia | Apache-2.0 con atribución |
| Formato de pesos | safetensors (float32) |

Detalles adicionales de arquitectura: 28 capas, anchura 1.792, 28 cabezas de atención y 7 cabezas KV (GQA, tamaño de cabeza 64), anchura de feed-forward 4.800. El embedding atado suma 57.344.000 parámetros, un 5,7% del total. El tokenizador es un BPE a nivel de byte de 32.000 entradas con plantilla ChatML y tokens de control para chat y herramientas.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con las elecciones habituales de la familia Llama: normalización RMSNorm pre-norm, embeddings posicionales rotatorios, activación SwiGLU, atención con consultas agrupadas y pesos de entrada/salida atados. La forma 28 × 1.792 es una interpolación propia del autor entre las variantes de 360M y 3B de MobileLLM; ninguna arquitectura publicada usa exactamente esta configuración. Se descartaron explícitamente QK-norm, mezcla de expertos, atención latente multi-cabeza y optimizadores de la familia Muon por no haber sido validados en ejecuciones de entrenamiento emparejadas.

No hay entrenamiento: los pesos son la inicialización aleatoria. La receta de inicialización usa desviación típica 1/√fan-in, escalado de las capas residuales por 1/√(2 × capas) y embeddings con 0,5/√anchura. El repositorio incluye `train.py`, `train_config.json` y `TRAINING.md` con un arranque basado en AdamW con maestro en fp32. No se documentan tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque no existen. El autor cita como referencias los papers de MobileLLM, GQA, RoPE y trabajos sobre inicialización y estabilidad de transformers profundos.

## Capacidades

- Generación de texto: no disponible en el estado actual; los pesos no han sido entrenados y producen salidas sin sentido.
- Razonamiento, código y matemáticas: no disponibles sin preentrenamiento previo.
- Tool calling / function calling: la arquitectura y el tokenizador reservan los tokens `<|tool_call|>` y `<|tool_result|>`, pero no hay capacidad aprendida.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingüe: limitado a inglés por diseño del tokenizador; otros idiomas caen a representación por bytes.
- Capacidades especiales: ninguna (sin visión, audio ni modo de razonamiento). La v1 incluía cabezas de predicción multi-token y campos de configuración para un cabezal de decisión de trading y un codificador de gráficos; la v2 los elimina.

## Casos de uso

- Investigación en preentrenamiento desde cero: punto de partida reproducible para estudiar dinámicas de entrenamiento, curvas de pérdida y estabilidad en modelos de ~1B parámetros sin partir de un checkpoint ya entrenado.
- Ablaciones de arquitectura: la forma 28 × 1.792 con GQA permite comparar frente a configuraciones más anchas y menos profundas manteniendo el presupuesto de parámetros.
- Estudio de inicialización: la receta escalada por fan-in y profundidad sirve para medir el efecto de distintas escalas de inicialización en la pérdida inicial y la convergencia temprana.
- Evaluación de tokenizadores: el tokenizador v2 permite reproducir las comparaciones publicadas (mejora del 40,2% en tokens sobre código Python, empeoramiento del 2,7% en web inglesa y del 12,3% en JSON numérico) frente a alternativas.
- Desarrollo de pipelines de entrenamiento: los scripts de verificación y el test de humo de 20 pasos permiten validar infraestructura (carga, forward, bucle de optimización) antes de lanzar ejecuciones costosas.
- Docencia y formación: útil para explicar la anatomía de un transformer decoder-only y el proceso de preentrenamiento con un modelo de tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se hace ninguna afirmación de calidad ni de rendimiento. Las únicas métricas publicadas son comprobaciones de integridad: pérdida inicial de 10,58 frente a ln(32.000) = 10,37, logits finitos con forma [4, 256, 32000] y descenso de pérdida de 10,48 a 5,57 en el test de humo de 20 pasos sobre una muestra de frases plantilla, que el propio autor advierte que no constituye una señal de calidad.

## Requisitos de hardware

- VRAM para inferencia: los pesos en float32 ocupan aproximadamente 4,0 GB; en float16 o bfloat16 bajarían a unos 2,0 GB.
- VRAM para entrenamiento: el arranque por defecto usa AdamW con maestro en fp32, lo que requiere del orden de 16 GB o más para estados del optimizador, gradientes y activaciones con lotes pequeños; no se publican cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 16 GB para el test de humo (RTX 4090, A100, H100); para preentrenamiento real se necesitarían múltiples aceleradores.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y GPUs con 24 GB o más para inferencia y pruebas de entrenamiento a pequeña escala.
- Despliegue: compatible con `transformers` estándar (versión 5.27.1 citada por el autor), sin `trust_remote_code`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no estar entrenado carece de sentido desplegarlo en inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx 1B scratch base v2 | 1.004.769.024 | 8.192 | Sin entrenar (inicialización aleatoria) | Apache-2.0 | Hugging Face |
| Qovaryx 1B scratch base (v1) | ~1B (22 × 2.048) | 4.096 | Sin entrenar | Apache-2.0 | Hugging Face |
| TinyLlama 1.1B | 1.100.000.000 | 2.048 | Entrenado (3T tokens) | Apache-2.0 | Hugging Face |
| MobileLLM 1.4B | ~1.400.000.000 | 2.048 (ampliable) | Entrenado | Licencia de investigación | GitHub / pesos |

La comparación con TinyLlama y MobileLLM es solo estructural: ambos están entrenados y son utilizables, mientras que Qovaryx v2 es una base vacía. La ventaja de Qovaryx v2 es la reproducibilidad y la documentación del diseño, no el rendimiento.

## Limitaciones y advertencias

- Los pesos son aleatorios y no generan lenguaje coherente; cualquier uso en producción sin preentrenamiento previo es inviable.
- No hay datos de sesgo, alucinación ni robustez porque no hay entrenamiento que los genere.
- El tokenizador está centrado en inglés y Python; el resto de idiomas se degrada a bytes, y el texto con muchos números consume más tokens (un 12,3% más en JSON numérico).
- La forma 28 × 1.792 es una interpolación propia sin validación publicada en ejecuciones de entrenamiento.
- El test de humo puede reflejar memorización de la muestra incluida y no es una señal de calidad.
- La licencia Apache-2.0 exige atribución según la sección de atribución de la model card; conviene revisar los términos exactos antes de uso comercial.
- El repositorio incluye scripts ejecutables; el autor recomienda revisar código y dependencias antes de ejecutarlos, aunque la carga del modelo no requiere código remoto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- Versión anterior (v1): https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- MobileLLM (paper de referencia): https://arxiv.org/abs/2402.14905
- Paper citado arxiv:2502.02737: https://arxiv.org/abs/2502.02737
- GQA (paper de referencia): https://arxiv.org/abs/2305.13245
- Paper citado arxiv:2405.14591: https://arxiv.org/abs/2405.14591
- RoPE (paper de referencia): https://arxiv.org/abs/2203.03466
- Paper citado arxiv:2405.18392: https://arxiv.org/abs/2405.18392
