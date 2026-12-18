# UralMash777/Syntropy-1

## Resumen

Syntropy-1 es un modelo de lenguaje en ruso de aproximadamente 291 millones de parámetros, desarrollado por UralMash777 y entrenado completamente desde cero sobre un corpus 100 % en ruso. Se publica como modelo base (pretrained), es decir, orientado a continuación de texto y sin ajuste conversacional SFT, con el objetivo declarado de servir de punto de partida para un posterior fine-tuning en diálogos.

La arquitectura sigue el esquema `Qwen3ForCausalLM`: 30 capas, dimensión de vector 896, SwiGLU de 2560, atención con GQA y QK-Norm, y una ventana de contexto de 16 384 tokens. Emplea un tokenizador propio Byte-Level BPE ruso de 32 768 tokens con pre-tokenizer `llama-bpe` y reserva de tokens especiales ChatML para el futuro SFT.

Su relevancia radica en que es un modelo pequeño (clase ~300M) entrenado desde cero específicamente en ruso y sin Wikipedia, lo que lo hace interesante para experimentación con modelos compactos en ese idioma, fine-tuning posterior y despliegue local mediante GGUF. El repositorio incluye pesos completos en BF16 y cuantizaciones GGUF listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), GQA + QK-Norm, SwiGLU, NeoX RoPE (`rope_theta=500000.0`) |
| Parametros totales | 290.907.264 (~291M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF) y BF16 (safetensors) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) y GGUF |

Detalles adicionales de arquitectura: 30 capas, dimensión de vector 896, dimensión SwiGLU 2560, 14 cabezas Q y 2 cabezas KV con `head_dim=64`. Tokenizador Byte-Level BPE propio de 32 768 tokens, pre-tokenizer `llama-bpe`, con tokens especiales ChatML reservados.

## Arquitectura y entrenamiento

Syntropy-1 es un transformer decoder-only de 30 capas con atención por grupos de consultas (GQA), normalización de consultas y claves (QK-Norm), activación SwiGLU de dimensión 2560 y embeddings rotacionales NeoX RoPE con `rope_theta=500000.0`, lo que permite sostener la ventana de 16 384 tokens. La implementación sigue la clase `Qwen3ForCausalLM` de Hugging Face, por lo que es compatible con el ecosistema `transformers` estándar.

El entrenamiento se realizó desde cero sobre un corpus 100 % en ruso y sin Wikipedia, con la siguiente composición declarada: 52 % runet temático limpio distribuido en 24 temáticas, 38 % libros contemporáneos de 1995 en adelante y 10 % películas, series y subtítulos. No se indica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al ser un modelo base, no se ha aplicado SFT conversacional. El tokenizador es propio (Byte-Level BPE ruso de 32 768 tokens) y reserva tokens especiales ChatML para facilitar un futuro ajuste de diálogo.

## Capacidades

- Generación de texto en ruso: continuación de texto y completado de párrafos, al ser un modelo base.
- Modelado de lenguaje y perplejidad: adecuado para evaluación y experimentación en modelado del ruso.
- Base para fine-tuning: los pesos BF16 y la reserva de tokens ChatML están pensados para SFT posterior en diálogos.
- Capacidad multilingüe: limitada al ruso según la etiqueta de idioma declarada; no se documentan capacidades en otros idiomas.
- No dispone de modo de razonamiento (thinking), visión, audio, tool calling ni soporte de agentes, al no ser un modelo instruido ni multimodal.
- Compatibilidad con `llama.cpp`, LM Studio, Ollama y PocketPal AI mediante los ficheros GGUF publicados.

## Casos de uso

- Fine-tuning conversacional en ruso: partir de los pesos BF16 y aprovechar los tokens ChatML reservados para entrenar un asistente de diálogo sobre un modelo pequeño y de bajo coste.
- Despliegue local en equipos modestos: usar las cuantizaciones Q4_K_M o Q8_0 con llama.cpp, LM Studio u Ollama para generar texto en ruso en CPU o GPU de gama media.
- Experimentación académica con modelos compactos: estudiar el efecto de entrenar desde cero un modelo de ~291M sobre un corpus ruso sin Wikipedia y con composición temática controlada.
- Generación de texto temático en ruso: completar textos de temáticas concretas (las 24 del corpus) gracias a la distribución del dataset de entrenamiento.
- Evaluación de tokenizadores rusos: comparar el tokenizador Byte-Level BPE propio de 32 768 tokens frente a otros tokenizadores multilingües en tareas de perplejidad y compresión.
- Prototipado de pipelines de NLP en ruso: servir como base rápida para clasificación, resumen o generación condicionada tras un fine-tuning ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/F16, aproximadamente 0,6 GB de pesos (291M × 2 bytes) más overhead de activaciones y KV-cache; en Q8_0, en torno a 0,3 GB; en Q4_K_M, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida) y también en CPU.
- Opciones de despliegue: `transformers` (BF16), `llama.cpp`, LM Studio, Ollama, PocketPal AI y text-generation-inference (el repositorio incluye la etiqueta `text-generation-inference`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamaño del modelo se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Syntropy-1 | ~291M | 16 384 | Ruso | MIT | Hugging Face (safetensors + GGUF) |
| Qwen3 (variantes pequeñas) | No disponible en la informacion | No disponible | Multilingüe | No disponible | Hugging Face |
| Modelos rusos de ~300M comparables | No disponible | No disponible | Ruso | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de modelos comparables concretos de la misma categoría (modelos rusos de ~300M entrenados desde cero), por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un modelo base sin SFT: no está alineado para instrucciones ni para conversación; las respuestas pueden ser incoherentes fuera de la continuación de texto.
- Riesgo de alucinación: al ser un modelo pequeño (~291M) y entrenado sin Wikipedia, su conocimiento factual es limitado y puede generar contenido incorrecto.
- Sesgos: el corpus procede de runet temático, libros contemporáneos y subtítulos, lo que puede introducir sesgos temáticos y estilísticos; no se documenta análisis de sesgos.
- Limitación de idioma: solo ruso según la etiqueta declarada; no se garantiza un comportamiento correcto en otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: no hay benchmarks publicados, el número de descargas es bajo (172) y el modelo no ha sido validado en entornos de producción; se recomienda evaluación propia antes de usarlo.
- El contexto de 16 384 tokens está soportado por la arquitectura (RoPE con theta 500000), pero no se documenta su comportamiento efectivo en secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/UralMash777/Syntropy-1
