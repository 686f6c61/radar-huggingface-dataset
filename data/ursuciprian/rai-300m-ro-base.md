# ursuciprian/rai-300m-ro-base

## Resumen

RAI-300M-Ro-Base es un modelo de lenguaje base en rumano desarrollado por ursuciprian, entrenado desde inicialización aleatoria sobre la Wikipedia en rumano (`rowiki-20251229`, CC BY-SA 4.0). Emplea la arquitectura `Qwen3ForCausalLM` con 304.140.288 parámetros en `bfloat16` (unos 608 MB de pesos), tokenizador BPE propio de 32.768 entradas con normalización de diacríticos rumanos y una ventana de contexto de 1.024 tokens. No ha recibido SFT ni alineación de chat: es un modelo base puro orientado a experimentación e investigación.

El entrenamiento consumió 655.360.000 tokens (20.000 pasos de 32.768 tokens, aproximadamente 2,43 épocas) sobre 378.411 artículos de Wikipedia rumana, en una única NVIDIA GeForce RTX 5090 durante 2,77 horas. La pérdida de validación final sobre el conjunto retenido es de 0,53453 nats/byte (0,7712 bits/byte). Su relevancia actual reside en ser un ejemplo reproducible y de bajo coste de pretraining monolingüe con arquitectura moderna (GQA, QK-Norm, SwiGLU, RoPE), útil para estudiar dinámicas de entrenamiento a escala pequeña y como base para post-entrenamiento posterior.

El autor advierte explícitamente de que el código de entrenamiento no ha sido auditado de forma independiente y de que el modelo, al haberse entrenado solo sobre prosa enciclopédica, alucina hechos y no está pensado para producción ni para preguntas y respuestas factuales sin recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` (transformer decoder-only): 24 capas, dimensión 1.024, 16 cabezas de consulta y 4 de clave/valor (GQA), FFN de 2.816, Pre-RMSNorm con epsilon 1e-6, QK-Norm por cabeza, RoPE con theta 10000, SwiGLU, embeddings atados, sin `trust_remote_code` |
| Parametros totales | 304.140.288 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no se documentan cuantizaciones publicadas en el repositorio (solo pesos `bfloat16` en safetensors); el modelo puede cuantizarse con herramientas externas equivalentes a GGUF/INT8, pero no hay ficheros publicados |
| Idiomas soportados | rumano (`ro`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, `bfloat16`, aprox. 608 MB; repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de Qwen3 en configuración estándar de transformers, sin código remoto: 24 bloques de atención causal con agrupación de consultas (GQA) de ratio 16:4, normalización QK por cabeza, RMSNorm previo a cada subcapa, RoPE con theta 10000 y FFN SwiGLU de dimensión intermedia 2.816. Los embeddings de entrada y de salida están atados. El tokenizador es un BPE de nivel de byte de 32.768 entradas implementado en Rust, con normalización NFC y unificación de cedilla a coma (ş/ţ a ș/ț); produce 1,625 tokens por palabra en rumano retenido.

El pretraining arranca de inicialización aleatoria y usa exclusivamente el volcado de contenido de Wikipedia rumana `rowiki-20251229` (378.411 artículos, 1,16 GB en UTF-8, 269,8 millones de tokens). Se han visto 655,36 millones de tokens en 20.000 pasos, unas 2,43 épocas. La planificación de learning rate es WSD con pico de 4e-4, decaimiento de peso de 0,1 y `z_loss` de 1e-4, con AdamW fusionado en `bfloat16` y `torch.compile`. Todo el entrenamiento se ejecutó en una RTX 5090 (32 GB) en 9.961,6 segundos. La pérdida de validación final es 0,53453 nats/byte (0,7712 bits/byte) sobre el conjunto retenido; en la variante sin diacríticos es 0,77531 nats/byte. El autor indica que el código de entrenamiento (`overnight/train_rai100m.py`) no ha sido revisado de forma independiente.

## Capacidades

- Generación de texto continuando un prefijo en rumano con sintaxis enciclopédica fluida.
- Modelado del lenguaje y puntuación de secuencias (apto para evaluar perplejidad o medir calidad de texto rumano).
- Capacidad de completar patrones de texto, listas y artículos enciclopédicos a partir de un contexto breve.
- No tiene modo de razonamiento, cadena de pensamiento, tool calling ni function calling: es un modelo base sin post-entrenamiento.
- No dispone de capacidades multimodales ni de visión o audio.
- El vocabulario está diseñado para el rumano con diacríticos; también maneja el rumano sin diacríticos, según los datos de validación del autor.
- No tiene alineación de chat ni instrucciones; no sigue consignas complejas de forma fiable.

## Casos de uso

- Investigación sobre pretraining a pequeña escala: replicar curvas de entrenamiento de un transformer moderno (GQA, QK-Norm, RoPE) en una sola GPU de consumo y comparar hiperparámetros de schedule WSD con el resultado de validación documentado.
- Investigación sobre tokenizadores: medir la eficiencia de tokenización (1,625 tokens/palabra) y la normalización de diacríticos del vocabulario BPE en rumano frente a tokenizadores multilingües de referencia.
- Base para experimentos de post-entrenamiento: partir de estos pesos para probar SFT, DPO o adaptadores LoRA en tareas de dominio rumano sin entrenar desde cero.
- Fine-tuning para dominio específico: ajustar el modelo para clasificación o generación de texto sobre documentación, noticias o corpus legales rumanos, aprovechando que los pesos caben en 0,6 GB.
- Evaluación de modelos de seguridad y sesgos en rumano: el autor publica el conjunto `rai-eval-sec` (Apache 2.0), que se puede usar junto a este modelo base para pruebas reproducibles.
- Generación de completados de texto en entornos de bajo presupuesto: con 304 millones de parámetros y 1.024 tokens de contexto se puede desplegar en GPUs de consumo y medir latencia o throughput para calibrar pipelines de inferencia.
- Experimentos de cuantización y destilación: servir como modelo "teacher" o alumno controlado en estudios de compresión sobre un modelo monolingüe con licencia abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta la pérdida de validación final sobre Wikipedia rumana: 0,53453 nats/byte (0,7712 bits/byte) en el conjunto retenido y 0,77531 nats/byte en la variante sin diacríticos.

| Metrica | Valor |
|---|---|
| Final Validation Loss (rowiki held-out) | 0,53453 nats/byte (0,7712 bits/byte) |
| Validation Loss sin diacríticos (`val_plain`) | 0,77531 nats/byte |
| Tokens de entrenamiento totales | 655.360.000 |
| Épocas aproximadas | 2,43 |
| Duración del entrenamiento | 9.961,6 s (2,77 h) en 1× RTX 5090 |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: unos 0,7-1 GB (pesos de 608 MB más caché KV para la ventana de 1.024 tokens y 24 capas con 4 cabezas KV), muy ligero para cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la documentación del entrenamiento referencia una NVIDIA GeForce RTX 5090 (32 GB), pero la inferencia cabe holgadamente en RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con soporte de `bfloat16` o `float16`, incluso en GPUs de gama de entrada con 4-8 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, Text Generation Inference (TGI, el tag del repositorio incluye `text-generation-inference`), Hugging Face Inference Endpoints (`endpoints_compatible`) y cualquier runtime que soporte safetensors + arquitectura Qwen3. La model card no publica ficheros GGUF ni scripts de llama.cpp u Ollama, aunque la conversión es viable.
- Latencia y throughput estimados: no disponible. El autor solo informa de 9.961,6 segundos de entrenamiento en RTX 5090, sin mediciones de inferencia.

## Comparativa con modelos similares

No se han publicado datos de benchmarks ni una tabla comparativa en la información disponible. Los competidores directos serían modelos de tamaño parecido o entrenados en rumano (por ejemplo, otros modelos base de 300-400 millones de parámetros), pero la ficha no dispone de resultados comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RAI-300M-Ro-Base | 304.140.288 | 1.024 | CC BY-SA 4.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin SFT ni alineación de chat: no sigue instrucciones ni mantiene diálogos de forma fiable.
- Alucinación factual elevada: entrenado solo sobre Wikipedia rumana, el autor indica que no es apto para preguntas y respuestas factuales sin recuperación o post-entrenamiento.
- Código de entrenamiento no auditado: el autor marca el estado de revisión como "unreviewed", con la advertencia de que `overnight/train_rai100m.py` no ha sido revisado de forma independiente; los resultados deben considerarse experimentales.
- Contexto corto: 1.024 tokens limitan tareas que requieran documentos o conversaciones largas.
- Solo rumano: no hay datos de entrenamiento documentados en otros idiomas.
- Sesgos: correlato de los sesgos de Wikipedia rumana (cobertura y puntos de vista del corpus); no se documentan evaluaciones específicas de sesgo.
- Licencia CC BY-SA 4.0: requiere atribución a los contribuyentes de Wikipedia rumana y compartición bajo la misma licencia de las obras derivadas; hay que revisar las obligaciones para uso comercial y distribución de pesos ajustados.
- Fecha de corte de datos limitada al volcado `rowiki-20251229` del 29 de diciembre de 2025.
- Repositorio nuevo y pequeño (249 descargas, 1 like en la fecha de los metadatos), sin historial público de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ursuciprian/rai-300m-ro-base
- Código de entrenamiento y conversión (Apache 2.0): https://github.com/ursuciprian/rai-lab
- Conjunto de evaluación de seguridad en rumano (`rai-eval-sec`, Apache 2.0): https://huggingface.co/datasets/ursuciprian/rai-eval-sec
- Conjunto de diacríticos rumanos (`rai-diacritics-108`, Apache 2.0): https://huggingface.co/datasets/ursuciprian/rai-diacritics-108
- Leaderboard interactivo: https://huggingface.co/spaces/ursuciprian/rai-eval-sec-leaderboard
- Conjunto de datos de Wikipedia rumana: https://huggingface.co/datasets/wikimedia/wikipedia
