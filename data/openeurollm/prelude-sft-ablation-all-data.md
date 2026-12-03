# openeurollm/prelude-sft-ablation-all-data

## Resumen

prelude-sft-ablation-all-data es un checkpoint de investigación publicado por OpenEuroLLM: el modelo base Prelude-base de 9B parámetros tras un ajuste supervisado (SFT) sobre la mezcla de datos completa de un experimento de ablación leave-one-out. No es un modelo final ni un producto, sino la ejecución de referencia de un estudio que compara el efecto de eliminar cada uno de los tres conjuntos de datos de instrucción del mix de entrenamiento. Su relevancia es metodológica: permite reproducir y auditar cómo cada fuente de datos influye en el comportamiento del modelo final.

Arquitectónicamente es un transformer decoder-only de tipo `qwen3`, con 9.093.567.488 parámetros, 36 capas, tamaño oculto de 4096 y atención con 32 cabezas y 8 cabezas key-value (GQA). Usa un tokenizador propio de OpenEuroLLM de aproximadamente 256k entradas que incorpora los tokens especiales de Qwen3 y su plantilla de chat, y admite muestras de hasta 32.768 tokens.

El modelo incorpora un modo de razonamiento explícito: escribe su cadena de pensamiento en un bloque delimitado por etiquetas think antes de la respuesta, y el modo se selecciona con una instrucción al final del system prompt (`/think` o `/no_think`). Se distribuye bajo licencia Apache 2.0, igual que el modelo base, y está pensado para investigadores que quieran analizar la contribución de cada dataset en el SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo `qwen3` |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (muestra más larga de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos técnicos: 36 capas, hidden size 4096, feed-forward 12288, 32 cabezas de atención con 8 cabezas key-value (GQA), embeddings de entrada y salida no atados, tokenizador OpenEuroLLM de ~262k entradas con tokens especiales de Qwen3, plantilla de chat en formato Qwen3 (`<|im_start|>` / `<|im_end|>`) incluida en el tokenizador.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atención de consultas agrupadas (GQA), 36 capas y un feed-forward de 12288 unidades. Parte del checkpoint `openeurollm/prelude-base` en el commit `4eafcf9` y se somete a un ajuste supervisado de todos los pesos durante 2 épocas (47.942 pasos), con lotes de 32 secuencias empaquetadas de hasta 32.768 tokens cada una. El empaquetado preserva el contexto de atención independiente por muestra. Se usa learning rate de 8e-5 con decaimiento lineal y warmup del 3% de los pasos, optimizador AdamW (beta1 0.9, beta2 0.95, epsilon 1e-8, sin weight decay), clipping de gradiente 1.0, precisión bfloat16 y semilla 42. La pérdida se calcula únicamente sobre los tokens del asistente.

El entrenamiento se ejecutó con TRL `SFTTrainer`, DeepSpeed ZeRO etapa 2, Accelerate, Flash Attention 3 y Liger kernel sobre 8 nodos con 4 NVIDIA H100 (64 GB) cada uno en MareNostrum 5. La mezcla de datos de esta ejecución incluye `excellent_sft/part1`, `identity/all`, `dolci_think/part1`, `dolci_instruct/part1` y `euromultisynth/part1`; las filas de cada dataset siguen un orden aleatorio fijo y las partes son cortes consecutivos sin solapamiento. Se eliminaron conversaciones repetidas, muestras de más de 32.768 tokens y muestras sin tokens de asistente. No hay preference tuning ni safety tuning posterior al SFT.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen3.
- Razonamiento explícito en modo thinking: produce un bloque delimitado por etiquetas think antes de la respuesta final.
- Control del modo de razonamiento mediante instrucción al final del system prompt: `/think` activa razonamiento, `/no_think` lo desactiva, y sin instrucción el comportamiento por defecto es razonar.
- Ajuste supervisado sobre datos de instrucción y de razonamiento (dolci_think, dolci_instruct), lo que le permite responder tanto a peticiones directas como a problemas que requieren pasos intermedios.
- Entrenado con datos multilingües europeos (euromultisynth), aunque la model card no detalla la lista exacta de idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre mezclas de datos de SFT: el modelo sirve como ejecución de referencia para comparar, junto a sus tres variantes de ablación, cómo afecta la presencia o ausencia de cada dataset al comportamiento final. Es su uso principal y el motivo de su publicación.
- Análisis de la contribución de datos de razonamiento: comparar esta ejecución con `minus-dolci-think` permite aislar el efecto de los datos de cadena de pensamiento en tareas que requieren pasos intermedios.
- Estudio del modo thinking: al soportar `/think` y `/no_think`, permite experimentar con la activación y desactivación del razonamiento explícito sobre el mismo modelo y medir el coste en tokens y latencia.
- Evaluación de modelos intermedios de entrenamiento: al publicarse checkpoints en los pasos 6000, 11000, 17000, 22000, 28000, 42000 y 47942, se pueden trazar curvas de aprendizaje y estudiar la evolución de capacidades durante el SFT.
- Reproducción de pipelines de SFT a escala: la model card documenta con detalle hiperparámetros, software (TRL, DeepSpeed ZeRO-2, Flash Attention 3, Liger) y hardware (H100 en MareNostrum 5), lo que facilita replicar el experimento.
- Base para experimentos académicos de alineación: al carecer de preference tuning y safety tuning, es un punto de partida limpio para estudiar el efecto de etapas posteriores de DPO o RLHF.
- Generación de texto en prototipos de investigación: con 9B parámetros y contexto de 32.768 tokens, puede usarse en entornos de laboratorio para probar prompts largos y conversaciones multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica explícitamente que no incluye resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (9,09B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB para pesos; en 4 bits, en torno a 5-6 GB. Estas cifras son estimaciones a partir del número de parámetros, ya que la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: NVIDIA H100 o A100 para entrenamiento e inferencia a gran escala (el entrenamiento se hizo con H100 de 64 GB); para inferencia, A100 40/80 GB, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) usando bfloat16 con contexto moderado, o en tarjetas de 12-16 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados oficialmente para este checkpoint, aunque al ser arquitectura `qwen3` podrían requerir conversión de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| prelude-sft-ablation-all-data | 9,09B | 32.768 | Apache 2.0 | Checkpoint de ablación, sin benchmarks publicados |
| prelude-sft-ablation-minus-dolci-think | 9,09B (mismo base) | 32.768 | Apache 2.0 | Variante sin el dataset dolci_think |
| prelude-sft-ablation-minus-dolci-instruct | 9,09B (mismo base) | 32.768 | Apache 2.0 | Variante sin el dataset dolci_instruct |
| prelude-sft-ablation-minus-euromultisynth | 9,09B (mismo base) | 32.768 | Apache 2.0 | Variante sin el dataset euromultisynth |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias de tamaño similar; la comparación natural es con las otras tres ejecuciones de la misma ablación, que comparten arquitectura, base y configuración de entrenamiento.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento, no un modelo final ni un producto; la model card lo declara explícitamente.
- No ha recibido preference tuning ni safety tuning después del SFT, por lo que puede producir contenido inapropiado o no alineado con políticas de seguridad.
- No se han publicado resultados de evaluación, de modo que su calidad real en tareas concretas es desconocida.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala y no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la model card; los sesgos dependerán de los datasets de SFT utilizados (excellent_sft, identity, dolci_think, dolci_instruct, euromultisynth), cuya composición detallada no se describe.
- Idiomas soportados: no se especifica la lista exacta; aunque se entrenó con datos multilingües europeos, el rendimiento por idioma no está documentado.
- Longitud de contexto limitada a 32.768 tokens; no se documenta extensión posterior.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint de ablación sin evaluación de seguridad, no es recomendable desplegarlo en producción sin auditoría previa.
- El repositorio ocupa 127,3 GB, lo que incluye múltiples revisiones (checkpoints intermedios); conviene descargar solo la revisión necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-sft-ablation-all-data
- Modelo base: https://huggingface.co/openeurollm/prelude-base (commit `4eafcf909c431ef4fff6c84e849a58bd4cb99dc1`)
- Variante sin dolci_think: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
- Variante sin dolci_instruct: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-instruct
- Variante sin euromultisynth: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-euromultisynth
- Repositorio de revisiones del modelo base: https://huggingface.co/openeurollm/prelude-base/tree/4eafcf909c431ef4fff6c84e849a58bd4cb99dc1
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
