# YJRyjrYJR/llama2-7b-metamath-seed42-pre-spike

## Resumen

`YJRyjrYJR/llama2-7b-metamath-seed42-pre-spike` es un checkpoint de entrenamiento (no un modelo final listo para inferencia) publicado por el usuario YJRyjrYJR. Se trata de un adaptador LoRA de rango 128 entrenado sobre el modelo base `meta-llama/Llama-2-7b-hf` (revisión `01c7f73`) con el corpus `meta-math/MetaMathQA`, y captura el estado exacto del optimizador AdamW justo antes de la actualización número 206 (paso 205 en base cero), momento en el que la pérdida en un lote fijo de 16 ejemplos saltó de 0,243486 a 7,455190.

El interés del repositorio es de investigación sobre estabilidad del entrenamiento: incluye el modelo base congelado en BF16, los parámetros LoRA, los momentos de primer y segundo orden de AdamW, el estado del scheduler, los estados RNG, el orden de muestreo, el cursor del corpus, el lote pendiente, el tokenizador, el corpus procesado, el código fuente y la configuración completa. Además del checkpoint de la semilla 42, se publican checkpoints pre-spike para otras cuatro semillas (0, 1, 3 y 4), con la semilla 2 sin spike cualificante observado.

No es un modelo destinado a uso en producción: es un artefacto de reproducibilidad que permite reanudar el entrenamiento y estudiar los picos de pérdida (*loss spikes*) en ajuste fino con LoRA sobre datos matemáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptadores LoRA de rango 128 |
| Parametros totales | 7B en el modelo base congelado (los parámetros LoRA entrenables no se detallan) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Llama-2-7B) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (base congelada `frozen.safetensors`), `state.pt` para el estado de entrenamiento y archivos tar.gz |
| Tamano del repositorio | 20,4 GB |
| Dataset de entrenamiento | meta-math/MetaMathQA (revisión `aa4f34d3d2d3231299b5b03d9b3e5a20da45aa18`) |
| Revision del modelo base | 01c7f73d771dfac7d292323805ebc428287df4f9 |

## Arquitectura y entrenamiento

El modelo base es Llama 2 7B, un transformer decoder-only con atención causal y normalización RMSNorm, congelado en precisión BF16 durante el ajuste fino. El entrenamiento se realiza mediante LoRA de rango 128, con optimizador AdamW y un scheduler de tasa de aprendizaje cuyo estado se conserva en el checkpoint. El dataset es MetaMathQA, un corpus de aumentación de problemas matemáticos generado a partir de GSM8K y MATH.

El checkpoint de la semilla 42 corresponde al estado inmediatamente anterior a la actualización 206 de AdamW. En el run original, la pérdida en un lote fijo de 16 ejemplos pasó de 0,243486 a 7,455190 en esa actualización, y el siguiente lote de entrenamiento presentó una pérdida de 7,606227. El repositorio incluye todo lo necesario para reanudar: momentos de AdamW, estado del scheduler, RNG, orden de muestreo, cursor de datos, lote pendiente, tokenizador, corpus procesado, código y configuración. Para las semillas adicionales se indica el número de actualizaciones completadas antes del primer spike cualificante: semilla 0 (222), semilla 1 (212), semilla 3 (201) y semilla 4 (198); la semilla 2 no presentó spike cualificante en el run observado.

El entorno de reproducción documentado es Python 3.10, torch 2.3.0, transformers 4.40.2, peft 0.10.0, accelerate 0.30.1 y flash-attn 2.5.8, sobre una GPU NVIDIA con soporte BF16 (el run original usó una A100 de 80 GB). La configuración original requiere 64 GiB de espacio libre para escribir checkpoints durante el entrenamiento.

## Capacidades

- Generación de texto y razonamiento matemático: el ajuste con MetaMathQA está orientado a resolución de problemas matemáticos de tipo GSM8K y MATH.
- Ajuste fino con LoRA: los adaptadores de rango 128 son aplicables sobre el base Llama-2-7B.
- Reproducción de entrenamiento: el checkpoint permite reanudar el entrenamiento con el estado completo del optimizador y del muestreo.
- Estudio de estabilidad: los checkpoints pre-spike permiten analizar el comportamiento de AdamW ante picos de pérdida.
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Capacidades multilingües: no disponibles (no documentadas).
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Investigación sobre loss spikes en ajuste fino con LoRA: reanudar el entrenamiento desde el paso 205 con `stop_on_spike=False` permite observar si el pico de pérdida se recupera de forma natural y caracterizar su dinámica.
- Reproducibilidad de experimentos: el archivo incluye estados RNG, orden de muestreo, cursor de datos y lote pendiente, lo que permite reproducir exactamente la actualización 206 con el trainer archivado.
- Análisis de sensibilidad a la semilla: los checkpoints pre-spike de las semillas 0, 1, 3 y 4 permiten estudiar si el pico de pérdida aparece en el mismo punto del entrenamiento o depende de la inicialización.
- Depuración de hiperparámetros de AdamW: al conservar los momentos de primer y segundo orden, se pueden probar variantes de optimizador o de scheduler desde el estado exacto previo al spike.
- Estudio de adaptadores LoRA de rango 128 sobre datos matemáticos: permite evaluar el impacto del rango y del corpus MetaMathQA en el rendimiento matemático del modelo base.
- Auditoría de pipelines de entrenamiento distribuido: el checkpoint y los manifiestos de integridad (SHA256SUMS) sirven para validar la corrección de procesos de guardado y restauración de estado en entrenamientos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el checkpoint está en BF16 y no se documentan cuantizaciones; como referencia, un modelo de 7B en BF16 requiere aproximadamente 14 GB solo para pesos).
- GPU recomendadas: la información indica que el run original usó una A100 de 80 GB con soporte BF16; también se menciona que se requiere una GPU NVIDIA compatible con BF16.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Espacio en disco: 20,4 GB para el repositorio; 64 GiB libres durante el entrenamiento según la configuración original.
- Opciones de despliegue: no se documentan opciones de inferencia (vLLM, llama.cpp, Ollama, TGI); el repositorio está orientado a reanudar entrenamiento con Python 3.10, torch 2.3.0, transformers 4.40.2, peft 0.10.0, accelerate 0.30.1 y flash-attn 2.5.8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YJRyjrYJR/llama2-7b-metamath-seed42-pre-spike | 7B base + LoRA r128 | no disponible | llama2 | Hugging Face (0 descargas, 0 likes) | Checkpoint de entrenamiento pre-spike, no modelo final |
| meta-llama/Llama-2-7b-hf | 7B | no disponible | llama2 | Hugging Face (oficial) | Modelo base sin ajuste matemático específico |
| Adaptadores LoRA sobre Llama-2-7B con MetaMathQA | 7B base + LoRA | no disponible | llama2 | Múltiples repositorios comunitarios | Modelos finales ajustados, no checkpoints intermedios |

La comparación directa con modelos finales no es plenamente equivalente: este repositorio es un checkpoint intermedio de entrenamiento, no un modelo evaluado para inferencia.

## Limitaciones y advertencias

- No es un modelo final: el checkpoint captura el estado previo a un spike de pérdida (de 0,243486 a 7,455190 en un lote fijo), por lo que su calidad de generación no está validada.
- No se han publicado benchmarks ni evaluaciones de rendimiento.
- No se documentan idiomas soportados ni longitud de contexto específica en la información proporcionada.
- La licencia Llama 2 Community License impone restricciones de uso comercial y obligaciones de atribución; se incluye la Acceptable Use Policy en el archivo.
- El repositorio está orientado a reproducción de entrenamiento, no a despliegue en producción; no se documentan formatos GGUF ni cuantizaciones.
- Requiere un entorno muy específico (versiones concretas de torch, transformers, peft, accelerate y flash-attn) y una GPU NVIDIA con BF16.
- El tamaño del repositorio (20,4 GB) y el requisito de 64 GiB libres durante el entrenamiento limitan su uso en máquinas con poco almacenamiento.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YJRyjrYJR/llama2-7b-metamath-seed42-pre-spike
- Modelo base Llama-2-7B (revisión): https://huggingface.co/meta-llama/Llama-2-7b-hf/tree/01c7f73d771dfac7d292323805ebc428287df4f9
- Dataset MetaMathQA (revisión): https://huggingface.co/datasets/meta-math/MetaMathQA/tree/aa4f34d3d2d3231299b5b03d9b3e5a20da45aa18
