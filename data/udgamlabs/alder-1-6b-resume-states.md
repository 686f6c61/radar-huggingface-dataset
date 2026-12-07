# udgamlabs/alder-1.6b-resume-states

## Resumen

Alder-1.6B Resume States es un repositorio de estados de entrenamiento completos del modelo Alder-1.6B, desarrollado desde cero por Udgam Labs (fundada por Jitesh K Prasad). No contiene pesos listos para inferencia, sino el estado íntegro de la ejecución principal de preentrenamiento: pesos en fp32, estado del optimizador (AdamW y Muon) y metadatos de configuración y posición del cargador de datos, distribuidos en 25 puntos de guardado (steps 547 a 9989).

El propósito es permitir reanudar, bifurcar o estudiar el preentrenamiento de Alder-1.6B con exactitud en pesos y estado del optimizador. Quien solo necesite los pesos para inferencia o fine-tuning debe usar el repositorio hermano `udgamlabs/alder-1.6b-checkpoints`, que contiene los mismos steps en formato `safetensors` bf16 compatible con `Qwen3ForCausalLM`.

La relevancia de este artefacto es de investigación: expone el ciclo completo de entrenamiento de un modelo de 1.600 millones de parámetros con código Apache-2.0, tokenizador propio (`gpt2-ctl16`, vocabulario 50.273) y trazabilidad de hashes sha256 por fichero. Es un recurso poco habitual en el ecosistema abierto, orientado a reproducibilidad y auditoría del proceso de entrenamiento más que al despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (compatible con `Qwen3ForCausalLM` según la model card) |
| Parametros totales | 1,6 mil millones (denominación del modelo; no se detalla el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los estados se publican en fp32 PyTorch; los pesos en el repo de checkpoints, en bf16 safetensors) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | `model_<n>.pt` (state dict fp32 de PyTorch, ~6,4 GB por step); estado del optimizador en 8 ficheros `optim_<n>_rank<r>.pt` (~0,9 GB cada uno) |

## Arquitectura y entrenamiento

La model card indica que los pesos son compatibles con la clase `Qwen3ForCausalLM`, lo que sitúa a Alder-1.6B en la familia de transformers decoder-only con atención causal estándar, aunque no se detallan capas, dimensiones ocultas, cabezas ni mecanismos de atención específicos. El tokenizador es `gpt2-ctl16`: BPE de GPT-2 con 16 tokens de control reservados y un vocabulario de 50.273 entradas.

El entrenamiento se realizó desde cero (from-scratch) por Udgam Labs sobre 8 GPUs, con un optimizador combinado AdamW y Muon. El estado guardado incluye momentos y buffers de ambos, lo que permite reanudar con la misma dinámica de optimización. Cada carpeta `step_<n>/` contiene además `meta_<n>.json` (configuración del modelo y del entrenamiento, bits por byte de validación y posición exacta del cargador de datos: shard parquet, row group, offset y stage), `state_fp_<n>.json` con huellas cortas del estado, `ready.json` con el hash de identidad y los sha256 por fichero, y `panel_<n>.json` con el panel de bits por byte por fuente para 9 de los 25 steps. Los ficheros del cargador (`loader_<n>_rank<r>.pt`) no se publican porque contienen texto de entrenamiento en bruto; por ello la reanudación no es byte a byte exacta en datos, aunque sí lo es en pesos y estado del optimizador.

## Capacidades

- Este repositorio no es un modelo desplegable: no incluye pipeline de inferencia ni pesos en formato listo para servir.
- Permite reanudar el preentrenamiento desde cualquiera de los 25 steps con pesos y estado del optimizador idénticos a los de la ejecución original.
- Permite bifurcar el entrenamiento (fork) desde un step intermedio con una configuración distinta.
- Permite estudiar la evolución del entrenamiento: curvas de bits por byte, paneles por fuente de datos y fingerprints de estado.
- El script `reshard_optim.py` permite redistribuir el estado del optimizador entre 1 y 8 GPUs; sin él, la reanudación requiere exactamente 8 GPUs.
- Capacidades del modelo final (generación de texto, razonamiento, código, tool calling, multilingüismo) no están documentadas en esta model card; deben consultarse en la ficha de `udgamlabs/alder-1.6b`.

## Casos de uso

- Reproducibilidad de investigación: reanudar el preentrenamiento desde el step 9989 con los mismos pesos y estado del optimizador para verificar resultados publicados en el informe técnico.
- Estudio de dinámica de entrenamiento: analizar la evolución de los momentos de AdamW y Muon entre steps para investigar estabilidad y convergencia en modelos de 1,6B.
- Bifurcación controlada: partir del step 4466 o 6992 y continuar el entrenamiento con otro dataset o hiperparámetros, manteniendo el estado acumulado del optimizador.
- Auditoría de datos: usar `panel_<n>.json` para inspeccionar los bits por byte por fuente en 9 steps y evaluar la contribución de cada conjunto de datos.
- Docencia y formación: material real de un preentrenamiento completo con código Apache-2.0 para cursos sobre entrenamiento de LLM desde cero.
- Investigación sobre tokenizadores: estudiar el efecto de `gpt2-ctl16` (16 tokens de control reservados) en la dinámica de entrenamiento frente a tokenizadores estándar.
- Desarrollo de herramientas de checkpointing: validar implementaciones de guardado y reanudación distribuidas usando `ready.json` y los hashes sha256 como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas internas de validación (bits por byte) en `meta_<n>.json` y `panel_<n>.json`, sin valores concretos.

## Requisitos de hardware

- Almacenamiento: cada step ocupa aproximadamente 6,4 GB (pesos fp32) más 8 × 0,9 GB (estado del optimizador), en torno a 13,6 GB por step; el repositorio completo con 25 steps supera los 300 GB.
- Reanudación del entrenamiento: la ejecución original usó 8 GPUs; sin `reshard_optim.py` se requieren exactamente 8. Con el script, entre 1 y 8 GPUs.
- VRAM para reanudar: no disponible con precisión; los pesos fp32 (6,4 GB) más el estado del optimizador (~7,2 GB) y activaciones requieren GPUs de clase A100/H100 para un entrenamiento realista.
- Inferencia: este repositorio no está pensado para inferencia; para ello debe usarse `udgamlabs/alder-1.6b-checkpoints` en bf16, que reduce el peso a unos 3,2 GB y cabe en GPUs de consumo como RTX 4090 o RTX 3090.
- Opciones de despliegue: el código de entrenamiento está en `github.com/udgamlabs/alder` (Apache-2.0), con `base_train.py` y `nanochat/checkpoint_manager.py` para cargar los ficheros. No se documentan opciones de serving (vLLM, llama.cpp, Ollama, TGI) para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato publicado | Enfoque |
|---|---|---|---|---|---|
| Alder-1.6B Resume States | 1,6B | no disponible | Apache-2.0 | Estado de entrenamiento fp32 (.pt) | Repositorio de estados para reanudar preentrenamiento |
| Alder-1.6B Checkpoints | 1,6B | no disponible | Apache-2.0 | bf16 safetensors (`Qwen3ForCausalLM`) | Pesos para inferencia y fine-tuning |
| Qwen3 (familia) | no disponible en esta ficha | no disponible | no disponible | safetensors | Modelos base y chat de referencia con la misma clase de arquitectura |

La comparación directa con otros repositorios de estados de entrenamiento no está disponible en la información proporcionada; la mayoría de releases abiertos publican solo pesos finales, no el estado completo del optimizador en múltiples steps.

## Limitaciones y advertencias

- No es un modelo para inferencia: contiene estados de entrenamiento en fp32, no pesos optimizados para servir.
- La reanudación no es byte a byte exacta en datos: faltan los ficheros `loader_<n>_rank<r>.pt`, por lo que se pierde el buffer en memoria (del orden de mil documentos por GPU); `meta_<n>.json` permite reanudar desde el row group correcto.
- Sin `reshard_optim.py`, la reanudación exige exactamente 8 GPUs.
- Solo se documenta el idioma inglés (`en`); no hay información sobre capacidades multilingües.
- No se detallan sesgos, riesgo de alucinación ni comportamiento en producción del modelo final; deben evaluarse sobre `udgamlabs/alder-1.6b`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- La licencia Apache-2.0 permite uso comercial, pero el texto de entrenamiento no se redistribuye, lo que limita la reproducción completa del pipeline de datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/udgamlabs/alder-1.6b-resume-states
- Pesos (checkpoints): https://huggingface.co/udgamlabs/alder-1.6b-checkpoints
- Modelo final de chat: https://huggingface.co/udgamlabs/alder-1.6b
- Modelo base: https://huggingface.co/udgamlabs/alder-1.6b-base
- Código de entrenamiento: https://github.com/udgamlabs/alder
- Página del modelo y demo: https://udgamlabs.com/models/alder
- Informe técnico: https://udgamlabs.com/research/alder
- Registro en vivo del entrenamiento y coste: https://udgamlabs.com/live/alder
- Sitio de Udgam Labs: https://udgamlabs.com
- Autor: https://jiteshkprasad.com
