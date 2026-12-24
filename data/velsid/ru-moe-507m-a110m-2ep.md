# Velsid/ru-moe-507m-a110m-2ep

## Resumen

`ru-moe-507m-a110m-2ep` es un modelo de lenguaje en ruso entrenado desde cero por el autor independiente Velsid (usuario de Hugging Face) como parte de un experimento controlado que compara una arquitectura densa con una arquitectura de mezcla de expertos (MoE) a igual cómputo por token. El modelo pertenece a la familia MoE-64 y este checkpoint concreto corresponde a la segunda época de preentrenamiento sobre el mismo corpus de aproximadamente 3.000 millones de tokens, seguida de un ajuste supervisado (SFT v3) y un ajuste con DPO.

Con 507 millones de parámetros totales y unos 110 millones activos por token, el modelo usa 12 capas, dimensión 768, 12 cabezas de atención, RoPE, QK-norm, activación ReLU² y embeddings atados, con 64 expertos y enrutamiento top-8. La longitud de contexto es de 1.024 tokens y el tokenizador es un BPE propio de 32.000 entradas. Se distribuye en dos variantes: `base/` (solo preentrenamiento) y `chat/` (tras SFT y DPO).

Su relevancia es fundamentalmente de investigación: sirve para estudiar el efecto del enrutamiento disperso en modelos pequeños multilingües, y ofrece una comparativa pública, reproducible y con código abierto frente a un modelo denso de igual cómputo. No está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloques MoE: 12 capas, d=768, 12 cabezas, RoPE, QK-norm, ReLU², embeddings atados; 64 expertos, top-8, dimensión oculta de experto 384 |
| Parametros totales | 507.053.569 |
| Parametros activos | 110.691.841 por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en fp32 para embeddings y bf16 para las capas lineales; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ruso (ru); inglés y código quedan fuera de distribución |
| Licencia | Apache-2.0 (pesos); los datos de entrenamiento conservan sus licencias propias |
| Formato de pesos | safetensors (embeddings en fp32, capas lineales en bf16); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas y dimensión 768 con 12 cabezas de atención, normalización QK, RoPE y activación ReLU². La diferencia respecto al modelo denso de referencia es únicamente el bloque MLP: en lugar de un MLP denso, cada capa contiene 64 expertos con dimensión oculta 384, de los que se activan 8 por token (8 × 384 = 3.072, equivalente a la anchura activa del MLP denso). Los embeddings están atados a la cabeza de salida. El modelo usa un tokenizador BPE propio de 32.000 tokens con tokens de chat `<|user|>`, `<|assistant|>` y `<|endoftext|>`.

El preentrenamiento usó 3.000 millones de tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl), en una versión filtrada por clústeres (`ru110_clean`, que elimina 178.710 documentos de FineWeb-2 pertenecientes a clústeres temáticos excluidos). Este checkpoint completa una segunda época sobre el mismo corpus con un nuevo calendario coseno, lr máximo 1e-3 y 15.258 pasos. Después se aplicó SFT v3 sobre 110.488 ejemplos (alpaca-cleaned-ru, T-Wix y 20.497 preguntas factuales cortas destiladas de la API de DeepSeek, excluyendo los 500 hechos de evaluación), con el router congelado y un 12,5 % de lotes de preentrenamiento intercalados. Finalmente, DPO con 4.079 pares de preferencia, β=0,1, lr=1e-6, 254 pasos y router congelado. La pérdida de validación es 2,6945 en el conjunto original y 2,6487 en el filtrado.

## Capacidades

- Generación de texto en ruso: completado de frases y respuestas cortas en modo chat (hasta 48 tokens en la evaluación).
- Respuesta a preguntas factuales en ruso, con acierto aproximado del 30 % (151 de 500 preguntas) en la variante `chat`.
- Modo chat con roles delimitados por los tokens `<|user|>` y `<|assistant|>`.
- Razonamiento multilingüe: no disponible; el modelo está entrenado solo en ruso y el inglés y el código quedan fuera de distribución.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio y otras modalidades: no disponible.
- Capacidades especiales: no se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo forma parte de una comparativa controlada densa frente a MoE a igual cómputo por token, con el mismo tokenizador, corpus, profundidad, anchura, optimizador y presupuesto de tokens; sirve para medir el efecto del enrutamiento disperso en modelos pequeños.
- Reproducción de experimentos de preentrenamiento: el código de entrenamiento y evaluación está publicado en GitHub, de modo que un grupo puede replicar el pipeline completo (preentrenamiento, SFT, DPO) con presupuesto reducido.
- Evaluación de destilación de datos sintéticos: el pipeline de SFT usa preguntas factuales generadas con la API de DeepSeek, por lo que el modelo permite estudiar el impacto de datos destilados en un modelo de menos de 1.000 millones de parámetros.
- Estudio de ajuste con DPO en modelos pequeños: los pares de preferencia se construyeron con respuestas correctas de referencia y respuestas erróneas del propio modelo, lo que permite analizar la corrección de errores factuales mediante DPO.
- Banco de pruebas de cuantización y despliegue: al ser un módulo PyTorch propio con kernel Triton para GEMM agrupado en GPU y ruta pura en PyTorch en CPU, sirve para validar implementaciones de inferencia MoE en entornos con recursos limitados.
- Docencia y divulgación técnica: por su tamaño (507 millones de parámetros totales, 110 millones activos) y su contexto de 1.024 tokens, es adecuado como ejemplo didáctico de arquitectura MoE y de su entrenamiento desde cero.

## Benchmarks y rendimiento

Evaluación sobre 500 preguntas factuales en ruso. En negrita, las respuestas evaluadas por significado (corrección ciega con LLM y revisión manual de las discrepancias), con el resultado de la comprobación por palabra clave entre paréntesis. `cloze` corresponde al modelo preentrenado completando una frase; `t48` es la respuesta de chat en modo greedy con hasta 48 tokens.

| Modelo | Parámetros | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat (DPO) t48 |
|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 83 (89) | 96 (104) | 106 (111) |
| MoE-24 (224M total, ~110M activos) | 224M | 2,7898 | 2,7450 | 112 (118) | 123 (127) | 122 (130) |
| MoE-64 (507M total, ~110M activos) | 507M | 2,7765 | 2,7308 | 111 (118) | 109 (114) | 115 (121) |
| MoE-64, segunda época de preentrenamiento (este checkpoint) | 507M | 2,6945 | 2,6487 | 128 (137) | 127 (134) | 151 (157) |

Un solo valor de semilla por modelo; el ruido de generación es de aproximadamente ±5 respuestas entre ejecuciones. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 507 millones de parámetros totales, un despliegue en bf16 requiere aproximadamente 1 GB para los pesos, más la memoria de activación y de caché KV (contexto máximo de 1.024 tokens con 12 capas y 12 cabezas).
- GPU recomendadas: no se especifican. El código usa un kernel Triton de GEMM agrupado en GPU y una ruta de PyTorch puro en CPU, por lo que requiere GPU con soporte de Triton (NVIDIA) para el camino acelerado.
- Cabe en GPU de consumidor: por el tamaño de pesos inferior a 1 GB en bf16, cabría en tarjetas de consumo con al menos 4 GB de VRAM; el autor no indica modelos concretos.
- Opciones de despliegue: no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El uso previsto es mediante el script `generate.py` del repositorio `https://github.com/vel5id/ru-moe-vs-dense`; el modelo es un módulo PyTorch propio (`arch/model_arch.py`), no una arquitectura de `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La comparativa relevante es la que el propio autor publica dentro del experimento, donde todos los modelos comparten tokenizador, corpus, profundidad, anchura, optimizador y presupuesto de cómputo, y solo cambia el bloque MLP.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Acierto Chat (DPO) t48 en 500 preguntas factuales |
|---|---|---|---|---|---|
| Dense 110M | 110M | 110M | 1.024 | Apache-2.0 | 106 (111) |
| MoE-24 | 224M | ~110M | 1.024 | Apache-2.0 | 122 (130) |
| MoE-64 | 507M | ~110M | 1.024 | Apache-2.0 | 115 (121) |
| MoE-64, segunda época (este checkpoint) | 507M | ~110M | 1.024 | Apache-2.0 | 151 (157) |

No se dispone de comparación con otros modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que estos modelos pequeños de investigación alucinan hechos con seguridad y no son aptos para ningún uso en producción.
- El modelo solo funciona en ruso; el inglés y el código están fuera de distribución y no hay garantías de comportamiento correcto en otros idiomas.
- La ventana de contexto es de solo 1.024 tokens, lo que limita tareas de conversación larga, resumen de documentos extensos y razonamiento encadenado.
- El acierto en preguntas factuales es de 151 sobre 500 (variante chat), con un ruido de generación de aproximadamente ±5 respuestas entre ejecuciones y una única semilla por modelo, por lo que las diferencias pequeñas entre variantes no son concluyentes.
- La métrica por palabra clave sobreestima el acierto al contar afirmaciones erróneas que contienen el término correcto; debe usarse la evaluación por significado.
- El model card documenta implementación propia y no compatibilidad con `transformers` ni con ecosistemas estándar de inferencia, lo que complica su integración en producción.
- Licencia de los pesos: Apache-2.0, permisiva para uso comercial. No obstante, los datos de entrenamiento conservan sus licencias propias: FineWeb-2 y T-Wix bajo ODC-By, alpaca-cleaned-ru bajo CC BY 4.0 y Wikipedia bajo CC BY-SA; parte de los datos de SFT se generaron con la API de DeepSeek, lo que conviene revisar antes de cualquier uso derivado.
- Los datos no reflejan descargas ni valoraciones (0 descargas, 0 likes en la fecha de consulta), lo que indica una validación independiente mínima.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Velsid/ru-moe-507m-a110m-2ep
- Repositorio de código del experimento: https://github.com/vel5id/ru-moe-vs-dense
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de SFT: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Dataset de SFT: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset de preentrenamiento: https://huggingface.co/datasets/danasone/wikipedia_ru
