# North-ML1/Wind-Flame-2.0-Pruned

## Resumen

Wind Flame 2.0 Pruned es un checkpoint de investigación derivado de Wind Flame 2.0 SFT, un modelo de lenguaje de difusión enmascarada (masked diffusion) desarrollado por North-ML1. Se trata de una copia podada estructuralmente en la que se han eliminado los MLP de los bloques 7 y 9, dejando intactas las normas y los mixers de dichos bloques. El resultado es un modelo de 715,6M parámetros totales (592M activos) que conserva la arquitectura de difusión del modelo original pero con capacidad reducida.

El checkpoint se publica sin entrenamiento de recuperación ("unhealed"), es decir, no ha pasado por una fase de fine-tuning que repare el daño causado por la poda. El autor lo presenta explícitamente como un punto de partida para experimentos de poda y recuperación, no como un modelo listo para producción. La pérdida de validación de difusión enmascarada pasó de 1,268 (modelo SFT) a 1,351 (podado) antes de cualquier reentrenamiento.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de difusión para texto de tamaño medio con licencia Apache-2.0; por otro, sirve como caso de estudio de poda estructural en modelos de difusión, un área menos explorada que la poda en transformers autorregresivos. El modelo solo soporta inglés y no dispone de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (masked diffusion language model) con poda estructural de MLP en bloques 7 y 9 |
| Parametros totales | 715,6M (según el script de poda); 747,1M elementos tensoriales en safetensors incluyendo buffers |
| Parametros activos | 592M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16 y fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16: 1,6 GB; fp32: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión enmascarada, una familia en la que el texto se genera mediante un proceso iterativo de desenmascarado en lugar de decodificación autorregresiva token a token. La poda elimina los MLP de los bloques 7 y 9: la rama residual de esos bloques pasa a ser `x + 0`, mientras que las normas y los mixers se conservan. El código de la arquitectura podada se encuentra en `code/x5_arch/arch/dropmlp.py`, y el cargador `load_wind_flame.py` reconstruye el modelo a partir de `code/` y `model_args.txt`, que fija `--drop_mlp 7,9` y no adjunta almacén de recuperación (el lector de recuperación del bloque 12 está construido pero sin store asociado).

No se ha realizado entrenamiento de recuperación sobre este checkpoint. La pérdida de validación de difusión enmascarada medida por el script de poda sobre el modelo SFT antes y después de la poda es de 1,268 y 1,351 respectivamente, sin fine-tuning intermedio. El tokenizer y el embedding prestado provienen de SmolLM2 (Apache-2.0). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto mediante difusión enmascarada (desenmascarado iterativo), no decodificación autorregresiva.
- Razonamiento y generación de texto en inglés, limitado por la poda y la ausencia de recuperación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades especiales como modo thinking, visión o audio.
- El modelo es un artefacto de investigación; sus capacidades prácticas están degradadas respecto al SFT original.

## Casos de uso

- Investigación en poda estructural de modelos de difusión: sirve como checkpoint de partida para estudiar cómo afecta la eliminación de MLP en bloques intermedios a la pérdida de difusión y a la calidad de generación, comparando con el modelo SFT original.
- Entrenamiento de recuperación ("healing"): el checkpoint está pensado para fine-tuning posterior que repare la degradación introducida por la poda; se usaría como inicialización en lugar de partir del modelo completo.
- Estudio de eficiencia computacional: al reducir parámetros activos a 592M, permite medir el ahorro en FLOPs y memoria frente al SFT y evaluar el compromiso calidad-coste.
- Reproducción de experimentos de poda: el código en `code/x5_arch/arch/dropmlp.py` y `model_args.txt` permite replicar la configuración `--drop_mlp 7,9` y extenderla a otros bloques.
- Docencia y divulgación sobre modelos de difusión para texto: un modelo de 715M con pesos bf16 de 1,6 GB es manejable para demostrar el paradigma de difusión enmascarada en entornos académicos.
- Base para comparativas de arquitecturas: permite contrastar difusión enmascarada podada frente a transformers autorregresivos de tamaño similar en tareas controladas, siempre que se entrene la recuperación primero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la pérdida de validación de difusión enmascarada: 1,268 en el modelo SFT y 1,351 tras la poda, sin recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en bf16 y 3,1 GB en fp32 solo para los pesos; el cargador requiere GPU CUDA y no se verificó una carga solo en CPU.
- GPU recomendadas: cualquier GPU CUDA con al menos 4-6 GB de VRAM para bf16, incluyendo RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en bf16 con GPUs de 6 GB o más; en fp32 se recomienda 8 GB o más.
- Opciones de despliegue: el autor proporciona `load_wind_flame.py` con PyTorch, transformers, safetensors y numpy; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wind Flame 2.0 Pruned | 715,6M totales / 592M activos | no disponible | Apache-2.0 | Hugging Face | Podado sin recuperación; solo inglés |
| Wind Flame 2.0 SFT | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo base sin podar; referencia de pérdida 1,268 |
| SmolLM2 | no disponible | no disponible | Apache-2.0 | Hugging Face | Fuente del tokenizer y embedding prestado; autorreferencia |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (difusión enmascarada de tamaño similar).

## Limitaciones y advertencias

- El checkpoint está "unhealed": no ha pasado por entrenamiento de recuperación, por lo que se espera que sea peor que el modelo SFT en todas las tareas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No se han medido benchmarks; la única métrica es la pérdida de difusión, que no equivale a calidad de generación percibida.
- Riesgo de alucinación y degradación de coherencia elevado por la poda sin recuperación.
- La carga requiere GPU CUDA; no se verificó en CPU.
- La licencia Apache-2.0 permite uso comercial, pero las licencias de los datos de entrenamiento se remiten a las cards de Wind-Flame-2.0-SFT y Wind-Flame-data, que deben revisarse antes de un uso en producción.
- No se documentan sesgos conocidos; al ser un modelo solo en inglés y de investigación, no se recomienda su uso en producción sin una evaluación previa.
- El lector de recuperación del bloque 12 está construido pero sin almacén asociado, lo que puede afectar al comportamiento esperado del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/North-ML1/Wind-Flame-2.0-Pruned
- Modelo base SFT: https://huggingface.co/North-ML1/Wind-Flame-2.0-SFT
- Dataset: https://huggingface.co/North-ML1/Wind-Flame-data
- SmolLM2 (tokenizer y embedding): no disponible en la información proporcionada
