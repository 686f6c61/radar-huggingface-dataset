# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-20 es una versión podada de forma estructurada del modelo de difusión de texto Dream-org/Dream-v0-Instruct-7B, publicada por el usuario vanshnawander el 26 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de un experimento de compresión: se han eliminado (dejado a cero, manteniendo la forma densa de las matrices) filas y columnas de todas las capas lineales del decodificador hasta alcanzar el 20 % de esos pesos, según el método Structured LLM Surgeon descrito por van der Ouderaa et al. (ICLR 2024).

El interés del modelo es metodológico: demuestra cómo adaptar una técnica de poda basada en curvatura KFAC a modelos de lenguaje de difusión con objetivo de *masked diffusion*. La curvatura se calcula con el propio objetivo del modelo (t ~ U(eps, 1), entropía cruzada sobre tokens enmascarados dividida por t) y la calibración usa 128 ventanas de 2048 tokens de WikiText-2 con semilla 42, idénticas a las empleadas por las líneas base SparseGPT, SinkAware y SliceGPT.

Con 7.615.616.512 parámetros en los metadatos del Hub y 15,2 GB de repositorio, es un checkpoint orientado a investigación más que a despliegue productivo. Su valor principal es servir como punto de referencia comparable dentro de un estudio de poda de modelos de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de difusión (masked diffusion LM), sin tipo específico documentado |
| Parametros totales | 7.615.616.512 (metadatos del Hub; forma densa mantenida tras la poda) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la calibración usa ventanas de 2048 tokens) |
| Tipos de cuantizacion | No disponible (checkpoint guardado en BF16; podado en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Dream-v0-Instruct-7B, un modelo de lenguaje de difusión que genera texto mediante un proceso de enmascarado iterativo en lugar de decodificación autorregresiva. Sobre esa base se aplica la poda estructurada del método LLM Surgeon: se eliminan filas y columnas de cada capa lineal del decodificador con un umbral global guiado por la curvatura KFAC, siguiendo un calendario lineal de 40 disparos hasta retener el 20 % de los pesos (medido como 0.2000). Las entradas podadas se dejan a cero en lugar de reducir las dimensiones, por lo que el número de parámetros declarado no cambia.

La adaptación clave al paradigma de difusión está en la función de pérdida empleada para estimar la curvatura: en vez de la entropía cruzada autorregresiva habitual, se usa el objetivo de masked diffusion del propio modelo, con un tiempo t muestreado uniformemente entre eps y 1 y una entropía cruzada sobre los tokens enmascarados normalizada por t. La calibración se realizó con 128 ventanas de 2048 tokens de WikiText-2 (semilla 42), las mismas que usan las líneas base SparseGPT, SinkAware y SliceGPT. El proceso de poda se ejecutó en FP32, el resultado se guardó en BF16 y se verificó la recarga del checkpoint. Los ajustes utilizados se documentan en `pruning_statistics.json`.

Adicionalmente, la model card enlaza un checkpoint de recuperación con LoRA adapters (Dream-v0-Instruct-7B-LLMSurgeon-20-LoRA) entrenado en el orden wikitext2, c4 y alpaca, presentado como «Fine-tuned SliceGPT checkpoint».

## Capacidades

- Generación de texto mediante difusión enmascarada (decodificación iterativa no autorregresiva), heredada de Dream-v0-Instruct-7B.
- Instrucciones conversacionales: el modelo base es una variante Instruct, aunque las capacidades concretas tras la poda al 20 % no están documentadas.
- Razonamiento, código, matemáticas y multilingüismo: no disponible de forma verificable en la información proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo think, visión, audio): no disponible.

## Casos de uso

- Investigación en compresión de modelos: sirve como línea base experimental para comparar métodos de poda (LLM Surgeon frente a SparseGPT, SinkAware y SliceGPT) sobre modelos de difusión, usando exactamente la misma calibración (128 ventanas de WikiText-2, semilla 42) y permitiendo reproducir el 20 % de retención.
- Estudio de la interacción entre poda y objetivos de difusión: permite analizar cómo responde la curvatura KFAC del objetivo masked diffusion frente a la de un objetivo autorregresivo, con las fórmulas y ajustes documentados en la model card.
- Recuperación tras poda agresiva: combinado con el checkpooint LoRA enlazado (entrenado en wikitext2 → c4 → alpaca), sirve para medir cuánta capacidad se recupera tras eliminar el 80 % de los pesos de las capas lineales.
- Evaluación de robustez de la decodificación iterativa: al mantener la forma densa con pesos a cero, se puede instrumentar el proceso de difusión para observar cómo el enmascarado iterativo compensa la pérdida de pesos en distintas capas.
- Referencia para pipelines de compresión en entornos con restricciones de memoria: aunque el checkpoint mantiene la forma original, el estudio sirve para cuantificar cuánto se puede reducir sin colapso antes de aplicar cuantización adicional.
- Reproducción de experimentos académicos: los datos de configuración (`pruning_statistics.json`, semilla, ventanas de calibración, precisión de poda FP32 y guardado BF16) permiten replicar el procedimiento con el commit `05334cb9faaf763692dcf9d8737c642be2b2a6ae` del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.615.616.512 parámetros, en BF16 los pesos ocupan aproximadamente 15,2 GB (coincide con el tamaño del repositorio); en FP16 serían unos 15,2 GB también. La poda no reduce el tamaño en memoria porque se conserva la forma densa.
- GPU recomendadas: una GPU con 24 GB o más de VRAM (RTX 4090, L40S, A100 40/80 GB, H100) para cargar el modelo en BF16 sin cuantizar.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) con margen ajustado para el contexto; en GPUs de 16 GB requeriría cuantización, no documentada para este checkpoint.
- Opciones de despliegue: inferencia con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)` según la model card. No hay mención a GGUF, vLLM, llama.cpp, Ollama ni TGI; la decodificación iterativa de difusión suele requerir soporte específico, por lo que habría que verificar compatibilidad antes de asumir estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-LLMSurgeon-20 (este) | 7.615.616.512 (20 % retenido en capas lineales, forma densa) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, safetensors, `custom_code` |
| Dream-org/Dream-v0-Instruct-7B | No disponible en esta ficha | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| Líneas base SparseGPT / SinkAware / SliceGPT (misma configuración) | No disponible | No disponible | No disponible | No disponible | No disponibles como checkpoints en esta información |
| Dream-v0-Instruct-7B-LLMSurgeon-20-LoRA | Adaptadores LoRA sobre la versión podada | No disponible | No disponible | No disponible | Hugging Face (enlazado desde la model card) |

## Limitaciones y advertencias

- La poda elimina el 80 % de los pesos de las capas lineales del decodificador; la model card no aporta métricas de calidad, por lo que el impacto en generación, razonamiento o instrucciones no está cuantificado.
- Los pesos podados se dejan a cero manteniendo la forma densa: no se obtiene ahorro real de VRAM ni de almacenamiento respecto al modelo base salvo por la precisión BF16.
- El procedimiento solo adapta la pérdida de curvatura al objetivo de masked diffusion; no se documentan ajustes en otras partes del pipeline, lo que limita la generalización a otros modelos de difusión.
- No se declara licencia en los metadatos ni en la model card; no es posible asumir uso comercial sin consultar la licencia de Dream-org/Dream-v0-Instruct-7B.
- No se declaran idiomas soportados ni longitud de contexto; la única referencia es el uso de ventanas de 2048 tokens en la calibración.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y verificar su procedencia antes de usarlo en producción.
- Riesgo de alucinación: no evaluado en la información disponible.
- No hay benchmarks publicados que permitan recomendar el modelo para tareas productivas concretas; su uso razonable es como referencia de investigación.
- El checkpoint de recuperación LoRA enlazado cambia la naturaleza del modelo: se describe como «SliceGPT checkpoint» con ajuste en wikitext2, c4 y alpaca, por lo que sus resultados no son intercambiables con el checkpoint principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20
- Checkpoint con LoRA: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20-LoRA
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Método Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024): referencia citada en la model card, sin URL proporcionada.
