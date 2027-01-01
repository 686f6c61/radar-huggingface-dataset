# zooai/zen7-35b-a3b-ternary-loop-lora

## Resumen

`zooai/zen7-35b-a3b-ternary-loop-lora` es un paquete de adaptadores (LoRA y adaptador de recurrencia) para el modelo base `zenlm/zen7-35b-a3b-ternary-loop-lora`, una variante ternaria y con transformador en bucle de la familia Zen 7 35B-A3B. Lo publica `zooai` como «Zoo Edition» derivada del maestro canónico de Zen LM, con el objetivo de investigación abierta y evolución federada sobre `zoo.network`. El repositorio no contiene los pesos base: solo incluye dos ficheros de adaptadores que suman 44.592.110 bytes (unos 44,6 MB).

La relevancia del paquete está en que combina dos técnicas poco habituales: cuantización ternaria (entrenamiento y despliegue con pesos de baja precisión) y un transformador en bucle (recurrencia aplicada sobre capas del modelo, en lugar de profundizarlas de forma estática). Además, amplía el modelo base mediante LoRA entrenado sobre el dataset `hanzoai/zen-agentic-dataset`, orientado a uso agéntico. Por su tamaño, es un artefacto ligero que se aplica sobre los pesos del modelo padre para ajustar comportamiento sin reinstanciar todo el modelo.

Conviene tener presente que la información pública disponible es mínima: no se declaran idiomas, no hay benchmarks propios y el propio autor advierte de que la certificación de formato emparejado está sin verificar. Esta ficha refleja estrictamente lo declarado en la model card y en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador en bucle (looped transformer) con adaptadores LoRA y adaptador de recurrencia; modelo base de arquitectura MoE (A3B: 35B totales y ~3B activos según la nomenclatura) |
| Parametros totales | 35B en el modelo base (según nomenclatura 35B-A3B); tamaño exacto no disponible |
| Parametros activos | ~3B en el modelo base (según nomenclatura A3B); valor exacto no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base con conversión ternaria (3 valores de peso) y checkpoint MLX de 3 bits (zen7-35b-a3b-mlx-3bit); adaptadores en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador); el adaptador de recurrencia proviene de `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT |
| Formato de pesos | `adapters.safetensors` (20.076.542 bytes) y `loop_adapter_mlx.safetensors` (24.515.568 bytes); sin pesos base incluidos |

## Arquitectura y entrenamiento

El paquete se apoya en un modelo base etiquetado como ternario y «looped transformer». La recurrencia implica reutilizar un mismo bloque de capas varias veces en lugar de apilar profundidad fija, lo que permite aumentar la profundidad efectiva sin añadir parámetros nuevos. Sobre esa base, este repositorio aporta dos adaptadores: un LoRA (`adapters.safetensors`) entrenado sobre el dataset agéntico `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`) y un adaptador de recurrencia en formato MLX (`loop_adapter_mlx.safetensors`) atribuido a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo licencia MIT.

La model card declara una procedencia concreta: el modelo padre es `zenlm/zen7-35b-a3b-mlx-3bit` en la revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`, mencionando que existe una conversión ternaria separada de ese checkpoint para entrenamiento (documentada en `ternary_manifest.json`). Al ser adaptadores, no se proporcionan detalles de número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La librería de despliegue asociada es MLX (Apple Silicon), lo que sugiere flujos de inferencia en hardware de Apple.

## Capacidades

- Generación de texto en el modelo base (pipeline `text-generation`).
- Ajuste fino de comportamiento mediante LoRA sobre un dataset agéntico, orientado a tareas con herramientas y multi-paso.
- Modulación de profundidad efectiva mediante el adaptador de recurrencia (añade pasos iterativos sobre el bloque looped).
- Capacidad cuantizada ternaria en el modelo base, reduciendo huella de memoria frente a precisión completa.
- Ejecución en MLX; no se declaran capacidades adicionales (visión, audio, tool calling explícito) en la información proporcionada.

## Casos de uso

- Inferencia en Apple Silicon: el paquete está preparado para MLX y se aplica sobre el modelo base cuantizado a 3 bits, permitiendo ejecutar un 35B-A3B en equipos con memoria unificada (Mac Studio/MacBook Pro) sin GPU CUDA.
- Ajuste de agentes conversacionales: el LoRA entrenado sobre `zen-agentic-dataset` está pensado para mejorar seguimiento de instrucciones multi-turno y ejecución de pasos encadenados. Adecuado para asistentes de tareas dentro de pipelines controlados.
- Experimentación en investigación abierta: al distribuirse bajo la Zoo Edition orientada a DeAI/DeSci, sirve como pieza de modelos federados sobre `zoo.network` para probar técnicas de recurrencia (loop) y cuantización ternaria.
- Evaluación comparativa de cuantización ternaria: permite medir pérdida de calidad frente al checkpoint MLX de 3 bits y al modelo en precisión superior, aplicando los adaptadores sobre distintas revisiones del padre.
- Prototipado rápido de profundidad dinámica: el adaptador de recurrencia permite probar el efecto del número de iteraciones (loops) sobre la calidad y la latencia sin rediseñar el modelo base.
- Distribución ligera de ajustes: al pesar solo ~44,6 MB, los adaptadores son fáciles de versionar y compartir entre equipos de investigación que ya dispongan del modelo padre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que «this package includes no independent benchmark for the combined model».

## Requisitos de hardware

- No se dispone de pesos base en el repositorio; la VRAM/Unified Memory requerida corresponde al modelo base `zenlm/zen7-35b-a3b-mlx-3bit` (35B de parámetros en cuantización de 3 bits). Estimación orientativa: ~13-16 GB de memoria para los pesos en 3 bits, más overhead de contexto/KV cache. No es un dato declarado por el autor.
- Diseñado para ejecución con MLX, lo que implica Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra con memoria unificada suficiente). No se declara compatibilidad con CUDA/ROCm.
- Opciones de despliegue: MLX (librería declarada). No se ha confirmado soporte de llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.
- Cabe en hardware de consumidor solo en el ecosistema Apple Silicon que cumpla el requisito de memoria unificada; para GPUs convencionales no hay guía declarada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zooai/zen7-35b-a3b-ternary-loop-lora` | Adaptadores sobre base 35B-A3B | No disponible | LoRA + recurrencia sobre ternario | Apache-2.0 / MIT (recurrencia) | HF (repo ligero) |
| `zenlm/zen7-35b-a3b-mlx-3bit` | 35B-A3B (3 bits) | No disponible | Base cuantizado MLX | No disponible en esta búsqueda | HF |
| `zenlm/zen7-35b-a3b-ternary-loop-lora` | 35B-A3B con loRA y loop | No disponible | Adaptadores canónicos | No disponible en esta búsqueda | HF |
| `sliderforthewin/Looped-Zen 7 35B-A3B` | 35B-A3B (looped) | No disponible | Looped transformer | MIT | HF |

No hay datos de benchmark comparativos en la información proporcionada para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- No incluye pesos base: solo servirán aplicados sobre el modelo padre correcto; la model card advierte de resolver la revisión exacta (`0616102…`) antes de aplicar los adaptadores, ya que revisiones posteriores pueden tener pesos distintos.
- «Paired-format certification remains unverified»: la certificación de formato emparejado entre el checkpoint ternario y el modelo base no está verificada.
- No hay benchmarks propios del modelo combinado; el rendimiento real es incierto.
- El repositorio no tiene fichero LICENSE independiente; la licencia declarada en metadatos es Apache-2.0, con la recurrencia bajo MIT, pero la relación de licencias en un paquete combinado no está aclarada más allá del NOTICE.
- Sesgos, riesgo de alucinación, idiomas soportados y límites de contexto no están documentados.
- Al ser un artefacto de investigación DeAI/DeSci con 0 descargas, no hay validación comunitaria; el uso en producción requeriría evaluación propia.
- El número de loops de recurrencia y su efecto sobre latencia/calidad no se documenta en la información disponible.

## Enlaces

- Repositorio HF del modelo: https://huggingface.co/zooai/zen7-35b-a3b-ternary-loop-lora
- Modelo base canónico: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Checkpoint base MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Adaptador de recurrencia original: https://huggingface.co/sliderforthewin/Looped-Zen 7 35B-A3B
- Dataset: `hanzoai/zen-agentic-dataset` (https://huggingface.co/datasets/hanzoai/zen-agentic-dataset)
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red/plataforma: https://zoo.network
