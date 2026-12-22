# vemeth/LinguaOmnibus

## Resumen

LinguaOmnibus es un transformer decoder-only de escala educativa escrito íntegramente en C portable por el autor vemeth, como parte del proyecto de lenguaje de programación Lingua Omnibus. Aprende desde cero sobre un corpus mínimo —*Alice's Adventures in Wonderland*, de dominio público— con 137.006 parámetros en float32, 2 capas, dimensión 64 y una ventana de contexto de 64 tokens. No es un modelo de producción: es una implementación didáctica completa de un transformer (atención causal multi-cabeza, LayerNorm, GELU, backprop manual, AdamW con warmup y decaimiento coseno, muestreo por temperatura y top-k).

Su relevancia es formativa: sirve para estudiar el ciclo completo de entrenamiento e inferencia de un LLM en código legible, sin dependencias de PyTorch ni de la librería `transformers`. El tokenizador es a nivel de byte (vocabulario de 256), los pesos se guardan en un formato binario plano propio del proyecto y el modelo no puede cargar pesos de Qwen, Llama ni similares. La licencia es Apache-2.0 para el código y el corpus es de dominio público.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT/Llama) |
| Parámetros totales | 137.006 (float32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantización | no disponible (pesos en float32 plano) |
| Idiomas soportados | en, ro, de, ja, es, ru, fr, ar, zh (etiquetados en la model card; el entrenamiento real es en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | binario plano propio (`lingua-omnibus-transformer-137k.bin`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Transformer decoder-only con atención causal multi-cabeza (4 cabezas, 4 cabezas KV), LayerNorm, feed-forward con GELU, pérdida de entropía cruzada, retropropagación implementada a mano y optimizador AdamW con warmup y decaimiento coseno. La anchura (`dim`) es 64 y el número de capas es 2. El tokenizador es a nivel de byte con vocabulario de 256; existe un prototipo de BPE que no se usa en la ruta del transformer.

El entrenamiento se realizó sobre *Alice's Adventures in Wonderland* con 1500 pasos, batch de 8, learning rate 0.006, warmup de 50 pasos y semilla 1234. La pérdida final fue 1.5542 (media 1.6038), frente a una línea base uniforme de aproximadamente 5.54. La implementación vive en `packages/llm/src/transformer.c` y los hiperparámetros se controlan mediante variables de entorno (`LLM_STEPS`, `LLM_BATCH`, `LLM_LR`, `LLM_SEED`, `LLM_TEMP`, `LLM_TOPK`).

## Capacidades

- Generación de texto autoregresiva con muestreo por temperatura y top-k.
- Aprendizaje desde cero sobre un corpus pequeño; no es un asistente preentrenado.
- Tokenización a nivel de byte (vocabulario 256).
- Guardado y carga de pesos en formato binario plano propio mediante `transformer_load_weights(path)` tras `transformer_init(...)`.
- Entrenamiento configurable por variables de entorno.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüismo: la model card etiqueta nueve idiomas, pero el corpus de entrenamiento es únicamente en inglés, por lo que no hay capacidad multilingüe efectiva.

## Casos de uso

- Docencia y estudio de transformers: el código en C permite leer línea a línea la atención causal, el backward manual y AdamW, algo difícil de seguir en frameworks de alto nivel.
- Prototipado de un runtime de LLM en C: sirve como base para experimentar con carga de pesos, muestreo y bucles de generación sin dependencias externas.
- Experimentos de entrenamiento desde cero: con 137.006 parámetros y 1500 pasos, se puede reproducir el entrenamiento completo en minutos y comparar curvas de pérdida cambiando hiperparámetros.
- Pruebas de tokenización a nivel de byte frente a BPE: el prototipo de BPE del proyecto permite comparar ambos enfoques sobre el mismo corpus.
- Integración en el proyecto Lingua Omnibus: el modelo es un componente del lenguaje de programación y su estudio de caso de compilación (`loc build`) y ejecución con clang.
- Validación de formatos de serialización: el formato binario plano propio es un ejemplo práctico para diseñar y depurar lectores/escritores de pesos.
- Demostraciones educativas de inferencia con temperatura y top-k: los parámetros `LLM_TEMP` y `LLM_TOPK` permiten mostrar el efecto del muestreo sobre la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida de entrenamiento: 1.5542 final (media 1.6038) frente a una línea base uniforme de aproximadamente 5.54.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en float32 (137.006 parámetros × 4 bytes ≈ 0,52 MB), más las activaciones de la ventana de 64 tokens.
- GPU recomendadas: no requiere GPU; la implementación no incluye aceleración por GPU por defecto.
- Cabe en cualquier GPU de consumo y también en CPU; se compila con clang y `-fopenmp`.
- Opciones de despliegue: compilación directa con clang (`packages/llm/examples/generate_text.c` junto con `packages/llm/src/transformer.c`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tamaño del modelo hace que la inferencia en CPU sea prácticamente instantánea, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LinguaOmnibus | 137.006 | 64 | Apache-2.0 | Hugging Face + GitHub |
| nanoGPT (Karpathy) | configurable (p. ej. 10M–124M) | configurable | MIT | GitHub |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face |
| TinyStories (modelos pequeños) | 1M–33M | 512–2048 | variable | Hugging Face |

La comparativa es orientativa: LinguaOmnibus es dos o tres órdenes de magnitud menor que los modelos de referencia y su objetivo es didáctico, no de rendimiento. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Escala educativa: el texto generado está muy por debajo de los LLM modernos.
- Entrenado desde cero sobre un único corpus pequeño (*Alice's Adventures in Wonderland*); no es un asistente preentrenado.
- Tokenizador a nivel de byte en la ruta del transformer; el BPE solo existe como prototipo.
- No carga pesos en GGUF ni safetensors, y no es compatible con la librería `transformers`.
- Sin aceleración por GPU por defecto.
- Ventana de contexto de solo 64 tokens.
- Aunque la model card etiqueta nueve idiomas, el entrenamiento es en inglés; no hay capacidad multilingüe real.
- Riesgo de alucinación y salidas incoherentes por la escala y el corpus limitado.
- Licencia Apache-2.0 para el código; el corpus es de dominio público. No hay restricciones comerciales conocidas, pero el modelo no es apto para producción.

## Enlaces

- Hugging Face: https://huggingface.co/vemeth/LinguaOmnibus
- GitHub del proyecto: https://github.com/claudiuradugroza/LinguaOmnibus
- Dataset de language packs: https://huggingface.co/datasets/vemeth/lingua-omnibus-langpacks
