# Profundal/Wind-Flame-2.0-Pruned

## Resumen

Wind-Flame-2.0-Pruned es una copia podada estructuralmente del modelo Wind-Flame-2.0-SFT, publicada por Profundal como material de investigación. La poda consiste en la eliminación de los MLP de los bloques 7 y 9 (la rama residual de esos bloques pasa a ser `x + 0`, manteniéndose las normas y los mixers). El checkpoint resultante tiene 715,6M parámetros totales (747,1M elementos tensoriales contando buffers) y 592M parámetros activos, según el recuento del script de poda.

El modelo emplea una arquitectura de difusión enmascarada (masked diffusion language model), no un transformer autorregresivo convencional, y está orientado a generación de texto en inglés. Es relevante como punto de partida para experimentos de recuperación ("healing") tras poda, no como modelo listo para producción: el checkpoint publicado no ha recibido entrenamiento de recuperación alguno.

La pérdida de validación de difusión enmascarada medida por el script de poda pasó de 1,268 en el modelo SFT a 1,351 tras la poda, sin fine-tuning intermedio. No se han medido benchmarks para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion language model (difusion enmascarada); bloques con normas y mixers, MLP eliminados en bloques 7 y 9 |
| Parametros totales | 715,6M (recuento de la poda); 747,1M elementos tensoriales en safetensors incluyendo buffers |
| Parametros activos | 592M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y fp32 (mismos pesos en dos precisiones); no se documentan cuantizaciones de menor precision |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-bf16.safetensors`, 1,6 GB; `model-fp32.safetensors`, 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un diffusion language model con enmascaramiento (masked diffusion), entrenado originalmente como Wind-Flame-2.0-SFT y posteriormente podado de forma estructural. La poda elimina los MLP de los bloques 7 y 9 mediante la opción `--drop_mlp 7,9`; las normas y los mixers de esos bloques se conservan, pero la rama residual queda como `x + 0`. La implementación de los bloques podados está en `code/x5_arch/arch/dropmlp.py`. El bloque 12 incluye un lector de recuperación (retrieval reader) que se construye pero sin almacén adjunto (`no retrieval store`).

No se ha realizado entrenamiento de recuperación tras la poda: el checkpoint es "unhealed". La pérdida de validación de difusión enmascarada registrada por el script de poda es de 1,268 para el modelo SFT y 1,351 para el modelo podado, sin fine-tuning intermedio. El tokenizer y el embedding prestado provienen de SmolLM2 (Apache-2.0). Los detalles de datos de entrenamiento y licencias de los mismos se remiten a las model cards de `Wind-Flame-2.0-SFT` y `Wind-Flame-data`. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto en inglés mediante difusión enmascarada (no autorregresiva).
- Punto de partida para experimentos de poda y entrenamiento de recuperación.
- No se documentan capacidades de razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés según la model card.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Investigación en poda de modelos de difusión: el checkpoint sirve para estudiar el impacto de eliminar MLP completos en bloques intermedios y medir la degradación de la pérdida de validación (1,268 a 1,351) antes de aplicar recuperación.
- Entrenamiento de recuperación ("healing"): se puede partir de este checkpoint para fine-tuning posterior y comparar curvas de recuperación frente al modelo SFT original.
- Estudio de eficiencia de inferencia: con 592M parámetros activos y pesos en bf16 (1,6 GB), permite medir el ahorro de cómputo y memoria respecto al modelo sin podar en un entorno de investigación.
- Experimentos de destilación o pruning iterativo: como base para pipelines que combinen poda estructural con recuperación parcial.
- Evaluación de arquitecturas de difusión enmascarada: útil para comparar la calidad de generación de modelos de difusión frente a transformers autorregresivos de tamaño similar en tareas controladas.
- Reproducción de resultados de poda: el script de carga (`load_wind_flame.py`) y `model_args.txt` permiten reproducir la configuración exacta (`--drop_mlp 7,9`) en experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de validación de difusión enmascarada: 1,268 (SFT) frente a 1,351 (podado), sin fine-tuning intermedio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en bf16 y 3,1 GB en fp32 solo para los pesos; el consumo real es mayor por activaciones y buffers.
- GPU recomendadas: no se especifican; la model card indica que se necesita una GPU CUDA y que la carga solo en CPU no fue verificada.
- Cabe en GPU de consumo: sí, por tamaño de pesos (1,6 GB en bf16), aunque no se ha verificado en hardware concreto.
- Opciones de despliegue: carga mediante `load_wind_flame.py` con PyTorch, transformers, safetensors y numpy; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wind-Flame-2.0-Pruned | 715,6M totales / 592M activos | no disponible | Pérdida de validación 1,351 (sin benchmarks) | Apache-2.0 | Hugging Face |
| Wind-Flame-2.0-SFT | no disponible | no disponible | Pérdida de validación 1,268 (sin benchmarks) | no disponible en esta ficha | Hugging Face (referenciado) |
| SmolLM2 (tokenizer/embedding prestado) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de difusión enmascarada de tamaño similar; la comparativa se limita al modelo SFT del que deriva.

## Limitaciones y advertencias

- El checkpoint es "unhealed": no ha recibido entrenamiento de recuperación tras la poda, por lo que se espera que rinda peor que el modelo SFT en todas las tareas.
- No se han medido benchmarks; no hay evidencia cuantitativa de calidad más allá de la pérdida de validación.
- Solo soporta inglés.
- La carga requiere GPU CUDA; la carga solo en CPU no está verificada.
- El bloque 12 construye un lector de recuperación sin almacén adjunto, lo que puede afectar al comportamiento esperado si se asume recuperación activa.
- Licencia Apache-2.0 permite uso comercial, pero las licencias de los datos de entrenamiento se remiten a las cards de `Wind-Flame-2.0-SFT` y `Wind-Flame-data` y deben revisarse antes de uso en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Profundal/Wind-Flame-2.0-Pruned
- Model card de referencia: `Wind-Flame-2.0-SFT` (referenciado en la card, sin URL directa en la información disponible)
- Dataset de referencia: `Wind-Flame-data` (referenciado en la card, sin URL directa en la información disponible)
- Repositorio de código: `code/` dentro del repo de Hugging Face (incluye `load_wind_flame.py`, `model_args.txt` y `code/x5_arch/arch/dropmlp.py`)
