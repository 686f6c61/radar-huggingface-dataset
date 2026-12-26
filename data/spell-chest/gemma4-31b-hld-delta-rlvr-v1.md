# Spell-chest/gemma4-31b-hld-delta-rlvr-v1

## Resumen

`gemma4-31b-hld-delta-rlvr-v1` es un checkpoint delta publicado por Spell-chest (usuario de Hugging Face) que añade una rama de decodificación latente jerárquica adaptativa (Adaptive Hierarchical Continuous Latent Stream, HLD) sobre el modelo base `google/gemma-4-31B` de Google. El autor mantiene completamente congelado el tronco principal (30,7B parámetros) y entrena únicamente los tensores de la rama auxiliar: 142 tensores que suman 10,25 GB en el repositorio.

La rama HLD consta de 10 bloques clonados de Gemma 4 (6 globales y 4 de sliding window intermedio) que se bifurcan tras la capa 18 y se fusionan antes de la capa 42, con un residuo de fusión `merge_alpha` inicializado a cero, un RMSNorm previo a la fusión y un enrutador `AdaptiveLatentRouter` con `R_max=3`. El entrenamiento indicado en la model card corresponde a una fase 2 de SFT off-policy sobre datos Fable 5.1 decontaminados, con validación en `val_code_clean` y `val_general_clean`.

Su relevancia reside en el enfoque de bajo coste computacional: al congelar el backbone y entrenar solo una rama delta, se puede experimentar con mecanismos de decodificación latente sobre un modelo de 31B sin reclutarlo por completo. Es un experimento de investigación reproducido en TPU con JAX/Flax, con 0 descargas y 0 likes en el momento de la ficha, y con muy poca información pública más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con rama auxiliar HLD (10 bloques clonados: 6 globales + 4 sliding window; bifurcación tras capa 18, fusión antes de capa 42) |
| Parametros totales | No disponible de forma explícita; el tronco congelado es de 30,7B y la rama delta suma 10,25 GB en 142 tensores |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato de pesos en JAX/Flax, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Flax/Flax NNX (checkpoint delta para JAX; no se distribuye en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B` con el tronco íntegramente congelado y le añade una rama latente jerárquica: 10 bloques clonados de Gemma 4, repartidos en 6 bloques globales y 4 bloques con sliding window intermedio. La rama se bifurca después de la capa 18 y se fusiona antes de la capa 42 mediante un residuo `merge_alpha` inicializado a cero, un RMSNorm previo a la fusión y un enrutador `AdaptiveLatentRouter` con `R_max=3`. Esta configuración permite que la decodificación latente añada capacidad sin alterar los pesos originales del backbone.

El entrenamiento corresponde a la fase 2 del proceso (SFT off-policy) sobre el dataset `saidutta69/fable-5.1-premium-v2`, configuración `fable_code`, decontaminado, usando el tokenizador de `google/gemma-4-31B`. La validación se realiza con `val_code_clean` como conjunto reservado y `val_general_clean` derivado de FineWeb-Edu. El optimizador es AdamW puro (`b1=0.9`, `b2=0.95`, `wd=0.01`), aplicando gradientes solo a la rama delta (142 tensores, 10,25 GB). Los entrenamientos se ejecutaron en TPU y se registraron dos runs en Weights & Biases: `f089unle` (pasos 1–450) y `xbc26a3z` (reanudación pasos 450–700). El sufijo `rlvr` del nombre del repositorio sugiere una etapa de RL con verificación, pero la model card solo describe la fase 2 de SFT off-policy y no detalla dicha etapa.

## Capacidades

- Generación de texto autoregresiva heredada del backbone `google/gemma-4-31B`.
- Decodificación latente jerárquica adaptativa añadida por la rama HLD, con enrutador que selecciona hasta `R_max=3` niveles latentes.
- Entrenamiento específico orientado a código (dataset `fable_code`), lo que en principio favorece tareas de programación.
- No se documentan capacidades de visión, audio, tool calling, agentes, función calling ni modo "thinking" en la información disponible.
- Los idiomas soportados no aparecen listados en la model card.

## Casos de uso

- Investigación en decodificación latente: el checkpoint permite replicar y experimentar con la arquitectura HLD sobre un backbone congelado sin tener que reentrenar el modelo completo.
- Análisis de checkpoints delta: útil para evaluar cómo se comporta una rama auxiliar de 10,25 GB añadida sobre un modelo de 31B en términos de calidad y coste.
- Generación de código experimental: el entrenamiento sobre `fable_code` sugiere que el modelo está orientado a tareas de programación, aunque no hay benchmarks públicos que lo confirmen.
- Reproducción de experimentos en TPU: los runs de W&B publicados y la librería Flax/JAX permiten retomar el entrenamiento en hardware similar.
- Base para ablaciones: al mantener el tronco congelado, es posible comparar variantes del enrutador (`R_max`) o de la fusión sin alterar el modelo de partida.
- Estudio de la fusión residual con inicialización cero: el diseño con `merge_alpha=0` es un patrón interesante para añadir módulos auxiliares de forma segura a un backbone ya entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona la existencia de conjuntos de validación (`val_code_clean` y `val_general_clean`) y los runs de W&B, pero no incluye métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio contiene 10,25 GB de tensores delta en formato Flax; se requiere además cargar el backbone `google/gemma-4-31B` completo para la inferencia, cuyo tamaño de pesos no está indicado en la model card (el tronco se cita como 30,7B parámetros).
- No se ha publicado estimación de VRAM para inferencia.
- No hay GPU recomendadas publicadas; el entrenamiento se realizó en TPU con JAX/Flax.
- No hay datos sobre latencia ni throughput.
- No se ofrecen variantes GGUF ni cuantizadas, por lo que el uso en GPU consumer no está documentado.
- Opciones de despliegue: exclusivamente JAX/Flax NNX según la información disponible; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Spell-chest/gemma4-31b-hld-delta-rlvr-v1` | Delta de 10,25 GB sobre backbone 30,7B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| `google/gemma-4-31B` (modelo base) | 30,7B (tronco congelado citado en la card) | No disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints delta HLD de Spell-chest | No disponible | No disponible | No disponible | No disponible |

Comparativa adicional con modelos de la misma categoría no disponible: la información proporcionada solo incluye el modelo base y referencias internas al propio autor.

## Limitaciones y advertencias

- La model card es muy escueta: no hay resultados de evaluación, ni descripción de idiomas, ni longitud de contexto, ni guía de uso.
- Es un checkpoint delta: no es autocontenido, requiere cargar también `google/gemma-4-31B` para funcionar.
- No hay cuantizaciones publicadas en formato GGUF ni safetensors, lo que limita su uso fuera de JAX/Flax.
- El sufijo `rlvr` del nombre no está explicado en la documentación; no se confirma que el checkpoint incluya realmente una etapa de RL con verificación.
- El estado es experimental y recién creado (0 descargas, 0 likes al fecha de la ficha), sin señales de validación por terceros.
- Riesgo de alucinación: no se ha medido.
- Sesgos: no se documentan.
- Aunque la licencia indicada es Apache 2.0, el modelo base `google/gemma-4-31B` tiene su propia licencia que debe respetarse al combinarlo con este delta.

## Enlaces

- Hugging Face: https://huggingface.co/Spell-chest/gemma4-31b-hld-delta-rlvr-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Dataset de entrenamiento: `saidutta69/fable-5.1-premium-v2` (referenciado en la model card)
- W&B run 1 (pasos 1–450): https://forge.coreweave.com/wandb/sp4ss-self/gemma4-31b-hld/runs/f089unle
- W&B run 2 (pasos 450–700): https://forge.coreweave.com/wandb/sp4ss-self/gemma4-31b-hld/runs/xbc26a3z
