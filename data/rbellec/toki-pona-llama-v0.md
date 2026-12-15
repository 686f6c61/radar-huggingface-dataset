# rbellec/toki-pona-llama-v0

## Resumen

`rbellec/toki-pona-llama-v0` es un modelo de lenguaje de 186.560 parámetros entrenado desde cero sobre toki pona, una lengua construida con aproximadamente 130 palabras. Lo desarrolla Raphaël Bellec como primer checkpoint del proyecto Tiny Interpretability Lab, un laboratorio orientado a experiments de interpretabilidad mecanicista. La idea central es disponer de un sustrato lo bastante pequeño como para inspeccionar cada cabeza de atención individualmente, sobre una lengua cuyo gramática se conoce porque fue disenada.

El modelo emplea la arquitectura `LlamaForCausalLM` (RMSNorm, RoPE, SwiGLU) con 3 capas, 4 cabezas de atención, dimensión de modelo 64 y una ventana de contexto de 128 tokens. Se entrenó sobre 982.000 tokens de entrenamiento y 41.000 de validación, con un tokenizador a nivel de palabra de 556 entradas y una cobertura del 98,7 %. El entrenamiento completo llevó unos 15 minutos en un Apple M1 Max.

Es relevante ahora como herramienta de investigación, no como modelo de producción: su perplexity de validación (40,0) mejora claramente a la línea base de unigramas (83,2), pero la calidad del texto generado es deliberadamente secundaria. El autor lo publica como punto de partida para estudiar mecanismos internos de modelos de lenguaje en un entorno controlado y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (RMSNorm, RoPE, SwiGLU), entrenado desde cero |
| Parametros totales | 186.560 (150.976 en los bloques, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | toki pona (código `tok`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Llama, con 3 capas, 4 cabezas de atención, dimensión de modelo 64 y embeddings atados. La ventana de contexto es de 128 tokens. El tokenizador es a nivel de palabra, con 556 entradas y una cobertura del 98,7 % sobre el corpus.

El entrenamiento se realizó desde cero sobre 982.000 tokens de entrenamiento y 41.000 de validación, extraídos de la librería comunitaria de textos en toki pona [poki](https://github.com/kulupu-lapo/poki) (filtrando documentos con más del 2 % de consonantes aisladas, típicos de textos bilingües) y del dataset [finnnnnnnnnnnn/toki-pona-sentences](https://huggingface.co/datasets/finnnnnnnnnnnn/toki-pona-sentences) (CC BY-SA 4.0). Se usó AdamW con schedule coseno y early stopping en la época 33, con pérdida de entrenamiento 3,48 y de validación 3,69. No se aplicó RLHF ni DPO; es un entrenamiento puramente de modelado de lenguaje. La innovación destacable no es algorítmica sino de propósito: el checkpoint carga en TransformerLens (verificado con la versión 3.7.3) mediante `TransformerBridge.boot_transformers`, lo que expone `run_with_cache` y hooks de patrones de atención para análisis mecanicista.

## Capacidades

- Generación de texto en toki pona a nivel de palabra.
- Razonamiento y matemáticas: no disponible; el modelo no está entrenado para estas tareas.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a toki pona; no se reporta soporte de otros idiomas.
- Capacidad especial: inspección mecanística completa (cada cabeza de atención es observable) y compatibilidad con TransformerLens para `run_with_cache` y hooks de patrones de atención.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo permite analizar cada cabeza de atención y cada neurona individualmente, gracias a sus 186.560 parámetros y a la carga directa en TransformerLens con `run_with_cache`, lo que facilita estudiar circuitos y comportamientos internos sin los costes de modelos grandes.
- Estudio de lenguas construidas: al ser toki pona una lengua con gramática conocida y disenada, el modelo sirve para contrastar hipótesis sobre cómo un transformer aprende reglas sintácticas con una línea base gramatical explícita.
- Docencia y formación: su entrenamiento de 15 minutos en un Apple M1 Max y su tamano permiten reproducir el pipeline completo en un portátil, lo que lo hace adecuado para cursos de formación sobre transformers e interpretabilidad.
- Experimentos de ablación controlados: el reducido número de capas (3) y cabezas (4) permite desactivar o modificar componentes y medir el efecto sobre la perplexity de validación (40,0 frente a 83,2 de la línea base de unigramas).
- Benchmark de referencia para modelos diminutos: sirve como punto de comparación para otros modelos entrenados desde cero en lenguas de vocabulario reducido, con métricas de perplexity publicadas.
- Prototipado de tokenizadores a nivel de palabra: el tokenizador de 556 entradas y 98,7 % de cobertura permite estudiar el efecto de la tokenización en lenguas con inventario léxico cerrado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplexity de validación (línea base unigrama) | 83,2 |
| Perplexity de validación (este modelo) | 40,0 |
| Pérdida de entrenamiento | 3,48 |
| Pérdida de validación | 3,69 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en pesos completos (186.560 parámetros en precisión estándar); cabe en cualquier dispositivo.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó en un Apple M1 Max en unos 15 minutos.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: `transformers` (librería principal), TransformerLens (3.7.3 verificado) para análisis; el Hub indica compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la inferencia es prácticamente instantánea en cualquier hardware.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoría (modelos diminutos entrenados desde cero en toki pona para interpretabilidad) en la información proporcionada. No disponible.

## Limitaciones y advertencias

- Errores gramaticales frecuentes, principalmente `li e` sin predicado entre medias y repeticiones `li li`.
- La decodificación greedy colapsa a salidas muy cortas.
- Se eliminó la puntuación del corpus, de modo que los documentos largos se convirtieron en flujos sin fronteras de frase; el autor lo senala como principal sospechoso de los errores gramaticales.
- El vocabulario conserva residuos del corpus (erratas y una URL fragmentada).
- Un único entrenamiento, una única semilla y sin checkpoints intermedios.
- La entrada debe ser toki pona en minúsculas, con palabras separadas por espacios y sin puntuación; para generar sin prompt hay que partir de `<eos>`, ya que `<bos>` nunca se vio en entrenamiento.
- La licencia CC BY-SA 4.0 impone compartir igual las obras derivadas y exige atribución; revisar implicaciones para uso comercial.
- La calidad del texto no es el objetivo del proyecto y no es buena; no debe usarse en producción.

## Enlaces

- [Hugging Face: rbellec/toki-pona-llama-v0](https://huggingface.co/rbellec/toki-pona-llama-v0)
- [Tiny Interpretability Lab (GitHub)](https://github.com/rbellec/tiny_interpretability_lab)
- [Blog: LLM, Toki Pona and interpretability](https://rbellec.github.io/blog/en/posts/llm-toki-pona-and-interpretability/)
- [poki: librería comunitaria de textos en toki pona](https://github.com/kulupu-lapo/poki)
- [Dataset: finnnnnnnnnnnn/toki-pona-sentences](https://huggingface.co/datasets/finnnnnnnnnnnn/toki-pona-sentences)
- [Autor: github.com/rbellec](https://github.com/rbellec)
