# shibatch/tinyqwen35dense2m

## Resumen

Tiny Qwen3.5 Dense 2M es un modelo de lenguaje de texto de 2.068.944 parámetros (2,07 M) entrenado desde cero por Naoki Shibata (shibatch) sobre el corpus TinyStories. Utiliza la arquitectura `Qwen3_5ForCausalLM` con tres capas de atención lineal Gated DeltaNet seguidas de una capa de atención completa, y un MLP denso con compuerta en cada capa. No es un modelo oficial de Qwen ni reutiliza pesos originales: es una reimplementación a escala mínima orientada a la investigación y a la validación de la arquitectura Qwen3.5 en un entorno de consumo.

El modelo se distribuye con checkpoint en float32 para Transformers, una cuantización GGUF Q4_K_M para llama.cpp y un bloque NextN adicional de 542.016 parámetros para decodificación especulativa (MTP) en llama.cpp. Su contexto máximo es de 1.024 tokens y su vocabulario BPE personalizado de 1.004 tokens (matriz de embeddings de 1.024 filas con filas de relleno sin usar). La licencia es MIT y el único idioma declarado es inglés.

Es relevante ahora porque demuestra que la arquitectura híbrida de Qwen3.5 (linear attention + full attention) puede entrenarse completa en unos 25 minutos en una GPU de consumo (RTX 5060 Ti) y ejecutarse en llama.cpp con decodificación especulativa MTP, lo que sirve como banco de pruebas para validar tooling, conversores GGUF y estrategias de cuantización antes de escalar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (híbrida: 3 capas Gated DeltaNet de atención lineal + 1 capa de atención completa; MLP denso con compuerta) |
| Parametros totales | 2.068.944 (2,07 M) en el checkpoint base; +542.016 en el bloque NextN (MTP), total 2.610.960 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (`max_position_embeddings: 1024`) |
| Tipos de cuantizacion | GGUF Q4_K_M (embeddings/proyección de salida atados en Q8_0 dentro del preset Q4_K_M); checkpoint HF en float32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (Naoki Shibata) |
| Formato de pesos | safetensors (HF, float32) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es una pila de 4 capas con `hidden_size: 256`, `intermediate_size: 256`, 8 cabezas de atención (`head_dim: 32`) y 1 cabeza KV. Las tres primeras capas usan atención lineal Gated DeltaNet con 4 cabezas de clave y 8 cabezas de valor (dimensiones 32), kernel de convolución lineal 4; la cuarta capa es atención completa. Los embeddings de entrada y la proyección de salida están atados (`tie_word_embeddings: true`). El tokenizador es un BPE a nivel de byte personalizado de 1.004 tokens, compartido con un experimento local Tiny Qwen3-Next, no el tokenizador original de Qwen3.5. Para texto, las secciones M-RoPE `[4, 0, 0]` son equivalentes en todos los ejes posicionales y solo existen para satisfacer los metadatos que espera llama.cpp.

El entrenamiento se realizó en float32 con autocast BF16 sobre una NVIDIA GeForce RTX 5060 Ti, usando Flash Linear Attention para acelerar la ruta Gated DeltaNet y la convolución PyTorch de Transformers (sin `causal-conv1d`). Se procesó el corpus completo de TinyStories en 1 época: 2.119.489 historias totales (2.098.294 de entrenamiento y 21.195 de validación, 1 % retenido), empaquetadas como `BOS + historia + EOS` en bloques contiguos de 256 tokens sin relleno. Fueron 2.441.089 bloques de entrenamiento, 76.284 pasos con `batch_size` 32, 624.918.528 tokens procesados, optimizador AdamW, LR pico 4,0e-4 con warmup de 1.000 pasos y decaimiento coseno hasta el 10 %, `weight_decay` 0 y `gradient_clip` 1,0. El tiempo total incluyendo preprocesado fue de aproximadamente 25 minutos y 45 segundos. El bloque NextN de MTP se entrenó después en una pasada adicional sobre TinyStories (154.107 actualizaciones) con el checkpoint y el tokenizador congelados.

## Capacidades

- Generación de texto en inglés a nivel de historia infantil: el modelo está entrenado exclusivamente con TinyStories, por lo que produce continuaciones narrativas simples y coherentes a corto plazo.
- Razonamiento de corto alcance y coherencia local dentro de ventanas de contexto de hasta 1.024 tokens.
- No dispone de capacidades de código, matemáticas, visión, audio ni tool calling: el corpus de entrenamiento no las cubre.
- No soporta function calling ni uso como agente multi-paso.
- Capacidad multilingüe limitada al inglés; el tokenizador BPE de 1.004 tokens está ajustado al vocabulario de TinyStories.
- Decodificación especulativa mediante el bloque NextN (MTP) cuando se ejecuta en llama.cpp con `--spec-type draft-mtp`; en la prueba del autor con Q4_K_M se aceptaron 159 de 452 tokens borrador (35,2 %) y la salida greedy coincidió con la decodificación sin MTP en cinco prompts de prueba.
- Modo conversacional declarado en los metadatos del Hub, aunque el modelo no está diseñado como asistente general.

## Casos de uso

- Banco de pruebas de la arquitectura Qwen3.5: validar la implementación de `Qwen3_5ForCausalLM` con capas Gated DeltaNet y atención completa en Transformers 5.15.0 antes de portar cambios a modelos mayores.
- Validación de conversores GGUF: usar `convert_to_gguf.py` y el checkpoint de 2 M para comprobar que el pipeline HF→GGUF de llama.cpp maneja correctamente los metadatos M-RoPE y las capas lineales.
- Pruebas de decodificación especulativa MTP: medir tasas de aceptación de borradores y verificar equivalencia greedy entre decodificación con y sin MTP en un modelo que cabe en cualquier GPU.
- Docencia e investigación de modelos de lenguaje: ilustrar el ciclo completo de entrenamiento desde cero (tokenizador, dataset, pérdida de validación, cuantización) con un coste de cómputo de menos de media hora en una GPU de consumo.
- Generación de cuentos infantiles cortos en inglés: continuar prompts tipo "Once upon" con hasta 100 tokens mediante `llama-completion`, útil para demos de inferencia local.
- Test de integración en CI para servidores de inferencia: desplegar `llama-server` con el GGUF Q4_K_M y el endpoint `/completion` como smoke test ligero de pipelines de despliegue.
- Evaluación de cuantización: comparar Q4_K_M con el checkpoint float32 en pérdida de perplejidad y calidad de muestras en un modelo donde las diferencias son medibles rápidamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de diagnóstico del entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de validación final (16 lotes) | 1,4809 |
| Perplejidad de validación final | 4,3969 |
| Pérdida de validación en el paso 10.000 | 1,7282 |
| Pérdida de entrenamiento media (últimos 500 pasos) | 1,4735 |
| Tasa de aceptación MTP (Q4_K_M, llama.cpp) | 159/452 tokens (35,2 %) |

El autor advierte explícitamente de que estas cifras son diagnósticos de entrenamiento, no benchmarks de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en Q4_K_M (2,07 M de parámetros más el bloque MTP de 542 K); el checkpoint float32 ocupa aproximadamente 8 MB de pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA, ROCm o incluso CPU; el entrenamiento se hizo en una RTX 5060 Ti, pero la inferencia cabe en cualquier GPU de consumo, integrada o en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, iGPU) y en Raspberry Pi; no requiere A100 ni H100.
- Opciones de despliegue: Transformers 5.15.0 con `flash-linear-attention` 0.6.0 (ruta de referencia), llama.cpp con `llama-completion` o `llama-server` (soporta MTP con `--spec-type draft-mtp --spec-draft-n-max 3`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles como cifras publicadas; el tamaño del modelo hace que la latencia esté dominada por el overhead del runtime más que por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tiny Qwen3.5 Dense 2M | 2,07 M (+542 K MTP) | 1.024 | MIT | Hugging Face (safetensors + GGUF) | Híbrido Gated DeltaNet + atención completa, TinyStories |
| TinyStories-1M (GPT-Neo) | ~1 M | 2.048 | MIT | Hugging Face | Transformer estándar entrenado en TinyStories |
| TinyStories-8M (GPT-Neo) | ~8 M | 2.048 | MIT | Hugging Face | Misma familia, mayor escala |
| Tiny Qwen3-Next (experimento local del autor) | no disponible | no disponible | no disponible | No publicado | Comparte tokenizador BPE de 1.004 tokens |

La comparación con los modelos TinyStories de GPT-Neo es la más directa por corpus y escala; el resto de alternativas de la familia Qwen3.5 no son comparables en tamaño. No hay datos de benchmarks comunes publicados para esta ficha que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos: el corpus TinyStories contiene narrativas infantiles sintéticas en inglés; el modelo hereda sus patrones estereotipados y su vocabulario limitado.
- Riesgo de alucinación y degeneración: el autor señala que, por su tamaño, son posibles repeticiones, contradicciones y finales abruptos; no debe usarse como asistente de propósito general.
- Contexto muy corto: 1.024 tokens máximos, con entrenamiento en bloques de 256 tokens; más allá de esa longitud la coherencia se degrada.
- Idioma: solo inglés; el tokenizador de 1.004 tokens no cubre otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantías de calidad ni de seguridad para producción.
- No es un modelo oficial de Qwen: no incluye pesos originales de Qwen y no debe presentarse como tal.
- Metadatos M-RoPE `[4, 0, 0]` son un artificio para compatibilidad con llama.cpp; no implican capacidad multimodal.
- El bloque MTP solo funciona en llama.cpp; `example_generate.py` usa generación estándar de Transformers sin decodificación especulativa.
- Los checkpoints del optimizador y el log completo de entrenamiento no se distribuyen, lo que limita la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibatch/tinyqwen35dense2m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Documentación de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
- Archivos incluidos en el repo: `hf/`, `gguf/tinyqwen35dense2m-Q4_K_M.gguf`, `example_generate.py`, `convert_to_gguf.py`, `artifact_metadata.json`, `eval_text_generation.json`, `qwen3_5_config_dump.json`
