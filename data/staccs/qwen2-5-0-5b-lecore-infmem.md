# staccs/Qwen2.5-0.5B-lecore-infmem

## Resumen

staccs/Qwen2.5-0.5B-lecore-infmem es un checkpoint de investigación publicado por el usuario staccs (sin organización corporativa detrás) que convierte el modelo Qwen2.5-0.5B de Alibaba en un transformer de atención de memoria constante. La idea central es sustituir la atención softmax completa por una ventana deslizante de 256 tokens con 4 tokens de atención sumidero, complementada con una memoria recurrente de regla delta (delta-rule) entrenada dentro de los pesos. El resultado es un estado de decodificación fijo de 8,9 MB independiente de la longitud de contexto, medido de forma idéntica a 2K, 8K y 32K tokens.

El modelo parte de los pesos originales de Qwen2.5-0.5B (0 bits base modificados) y añade circuitos de memoria entrenados mediante destilación de conocimiento sobre FineWeb-Edu. La relevancia es fundamentalmente investigadora: demuestra que una memoria asociativa de regla delta puede superar a una memoria holográfica (HRR) previa que fallaba por completo en recuperación de passkeys, aunque el recall multi-hecho sobre texto real sigue muy por debajo del modelo original (11/108 frente a 95/108).

Se trata de un checkpoint de trabajo en progreso, con un presupuesto de entrenamiento inferior a una GPU-hora para las etapas de memoria, orientado a explorar alternativas de memoria constante en lugar de a un uso en producción. El repositorio ocupa 5,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-0.5B con atención híbrida: ventana deslizante softmax de 256 tokens + 4 tokens de atención sumidero + memoria recurrente de regla delta (delta-rule) |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B; los circuitos de memoria añaden matrices de 64x64 fp32 por cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado y evaluado hasta 32K tokens con estado constante; ventana de atención local de 256 tokens |
| Tipos de cuantizacion | no disponible (el repositorio distribuye safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 5,3 GB); requiere `flash-linear-attention` para `MEM=delta2` |

## Arquitectura y entrenamiento

La arquitectura conserva las proyecciones Q/K/V/O originales de Qwen2.5-0.5B en cada capa de atención y añade dos mecanismos: una ventana deslizante softmax de 256 tokens con 4 tokens de atención sumidero, y una memoria recurrente de regla delta por cabeza. La memoria mantiene una matriz S_t de 64x64 en fp32 con la recurrencia S_t = a_t S_{t-1}(I - b_t k k^T) + b_t v k^T, con claves y consultas normalizadas en L2, decaimiento a_t dependiente de los datos, fuerza de escritura b_t y una salida mezclada mediante una compuerta aprendida por cabeza. En la etapa final (delta2) se añaden proyecciones de escritura separadas para query/key/value inicializadas desde q/k/v_proj, una convolución depthwise causal de anchura 4 sobre q/k/v y un kernel fusionado `chunk_gated_delta_rule` de flash-linear-attention. El estado de decodificación es fijo en 8.945.664 bytes (delta2), frente a los 8.687.616 bytes de la versión delta anterior.

El entrenamiento se realizó en cinco etapas sobre una única RTX PRO 5000: destilación de conocimiento desde el modelo original sobre FineWeb-Edu con secuencias de 2K (etapa HRR previa); memoria delta con 50% de ejemplos sintéticos de passkey único y secuencias de 2K (24 minutos); la misma receta con 1-8 hechos clave:valor, 5 plantillas y texto real de relleno (30 minutos); delta2 con secuencias de 4K, 70% de datos de recall y peso de pérdida de respuesta 2 (35 minutos); y la etapa final con 2-12 hechos intercalados, 5 marcos x 18 palabras de relación y peso de pérdida 3 (38 minutos). El presupuesto total de las etapas de memoria es inferior a una GPU-hora y se usaron aproximadamente 15M de tokens de recall asociativo.

## Capacidades

- Generación de texto en inglés sobre la base de Qwen2.5-0.5B, con perplejidad en FineWeb-Edu de 13,79 a 2K y 13,73 a 8K, prácticamente idéntica a la del modelo original (13,6-15,2).
- Recuperación de passkey único más allá de la ventana de 256 tokens: 12/12 a 1K, 4K, 8K, 16K y 32K tokens con decodificación greedy y streaming de estado constante.
- Memoria asociativa multi-hecho limitada: 11/108 en la evaluación dura con texto real, frente a 95/108 del modelo original.
- Inferencia con estado de decodificación constante de 8,9 MB independiente de la longitud de contexto, sin caché KV creciente.
- Servido mediante vLLM con safetensors en crudo y mediante el runner `qwencoin` con API compatible con OpenAI `/v1`.
- Verificación de circuitos en pesos con `qwencoin doctor` sin descargar los pesos base.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre atención de memoria constante: el checkpoint permite reproducir y extender los experimentos de regla delta frente a HRR con un coste de entrenamiento inferior a una GPU-hora, útil para grupos que estudian alternativas a la caché KV.
- Evaluación de recuperación asociativa a longitudes extremas: sirve para medir cómo extrapola el recall de passkey único de 1K a 32K tokens con estado fijo, un escenario directamente comparable con el modelo base.
- Prototipado de streaming de contexto largo en dispositivos con memoria limitada: el estado fijo de 8,9 MB permite mantener sesiones de decodificación sin crecimiento de memoria, adecuado para pruebas de concepto en entornos embebidos.
- Docencia y divulgación: la model card documenta cinco etapas de entrenamiento con tiempos, scripts (`train3.py`, `train4.py`, `train6.py`) y resultados intermedios, lo que facilita explicar destilación, regla delta y evaluación de recall.
- Comparación de kernels: el uso de `chunk_gated_delta_rule` de flash-linear-attention permite evaluar el rendimiento del kernel fusionado frente a implementaciones naive en tareas de generación corta.
- Servido de referencia con vLLM: útil para validar pipelines de despliegue con safetensors y API compatible con OpenAI antes de portar la técnica a modelos mayores.
- Análisis de fallos de generalización: la brecha de 11/108 frente a 95/108 en texto real con múltiples hechos es un caso de estudio concreto sobre los límites de la memoria asociativa entrenada con pocos datos.

## Benchmarks y rendimiento

| Modelo | Perplejidad @2K / @8K | Passkey único 1K / 4K / 8K | Passkey único 16K / 32K |
|---|---|---|---|
| Qwen2.5-0.5B original (atención completa, caché KV creciente) | 13,6-15,2 | 12/12 en todas las longitudes | no disponible |
| HRR memory (versión previa) | 13,67 / 13,63 | 0/12, 0/12, 0/12 | no disponible |
| delta memory, etapa 2 | 13,76 / 13,71 | 12/12, 12/12, 12/12 | 12/12, 12/12 |
| delta memory, etapa 3 | 13,81 / 13,77 | 12/12, 12/12, 12/12 | no disponible |
| delta2, etapa 4 | 13,78 / 13,72 | 12/12, 12/12, 12/12 | no disponible |
| delta2, etapa 5 (este checkpoint) | 13,79 / 13,73 | 12/12, 12/12, 12/12 | no disponible |

Evaluación dura con relleno de texto real y 4 u 8 hechos clave:valor:

| Contexto / hechos | Original | Etapa 2 | Etapa 3 | Etapa 4 | Etapa 5 (este) |
|---|---|---|---|---|---|
| 4K / 4 | 10/12 | 0/12 | 2/12 | 2/12 | 3/12 |
| 4K / 8 | 21/24 | 0/24 | 0/24 | 0/24 | 2/24 |
| 16K / 4 | 11/12 | 0/12 | 2/12 | 2/12 | 3/12 |
| 16K / 8 | 21/24 | 1/24 | 1/24 | 1/24 | 1/24 |
| 32K / 4 | 10/12 | 0/12 | 2/12 | 1/12 | 1/12 |
| 32K / 8 | 22/24 | 0/24 | 0/24 | 1/24 | 1/24 |
| Total | 95/108 | 1/108 | 7/108 | 7/108 | 11/108 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5 mil millones de parámetros ocupa aproximadamente 1 GB en fp16 y unos 0,5 GB en cuantización de 8 bits; el estado de decodificación añade 8,9 MB fijos independientemente del contexto.
- GPU recomendadas: el entrenamiento se realizó en una RTX PRO 5000; para inferencia basta cualquier GPU consumer con al menos 2 GB de VRAM libre.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con suficiente RAM.
- Opciones de despliegue: vLLM (`vllm serve`) para safetensors en crudo, el runner `qwencoin run` con API compatible con OpenAI `/v1` y autoajuste de RAM/VRAM, y `uvx qwencoin doctor` para verificar los circuitos en pesos. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo. El requisito `pip install flash-linear-attention` es necesario para `MEM=delta2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Passkey multi-hecho (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen2.5-0.5B-lecore-infmem | 0,5B | 32K con estado constante | 11/108 | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 0,5B | 32K con caché KV | 95/108 | apache-2.0 | Hugging Face |
| Versión HRR previa (mismo autor) | 0,5B | no disponible | 0/36 en passkey único | apache-2.0 | no disponible en el repo actual |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación en progreso: el recall multi-hecho sobre texto real falla de forma mayoritaria (11/108 frente a 95/108 del original) y no alcanza el objetivo de 70/108 fijado por el autor.
- El éxito en passkey único es en gran medida específico del formato: la etapa 2 recuperaba perfectamente la plantilla de passkey incluso en texto real, pero producía respuestas casi correctas (por ejemplo, 41213 en lugar de 48213) con otras formulaciones.
- La etapa 5 incluye en el entrenamiento el marco de evaluación "The {relation} for {key} is" y la palabra de relación "code", por lo que solo prueba generalización a claves no vistas, no a formulaciones no vistas.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B y entrenarse sobre FineWeb-Edu, hereda los sesgos del corpus y del modelo base.
- Riesgo de alucinación: alto en tareas de recuperación asociativa, dado el bajo recall medido; no debe usarse para tareas que dependan de recordar hechos concretos del contexto.
- Limitaciones de idioma: solo inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado de investigación y los fallos de recall desaconsejan su uso en producción.
- Requiere `pip install flash-linear-attention` para la variante `MEM=delta2`; la rama HRR heredada sigue en el código bajo `MEM=hrr`.
- Presupuesto de entrenamiento muy reducido (menos de una GPU-hora en las etapas de memoria, unos 15M de tokens de recall), lo que limita la generalización de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen2.5-0.5B-lecore-infmem
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen2.5-0.5B-lecore-infmem
- Plugin de un clic: https://aichat.fyi/buzz?model=staccs/Qwen2.5-0.5B-lecore-infmem
- Script de arranque: https://aichat.fyi/run.sh
