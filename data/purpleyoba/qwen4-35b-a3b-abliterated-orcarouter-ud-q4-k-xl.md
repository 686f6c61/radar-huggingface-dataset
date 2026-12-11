# PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B abliterated (OrcaRouter) en formato UD-Q4_K_XL GGUF es una cuantización del modelo Qwen4-35B-A3B de Qwen Team, modificado mediante una técnica de "abliteration" por OrcaRouter y empaquetado en el layout UD-Q4_K_XL de Unsloth por el usuario PurpleYoba. El objetivo de la edición de pesos es reducir la tasa de rechazos (refusals) del modelo ante prompts dañinos, manteniendo el rendimiento en tareas de conocimiento general y razonamiento matemático. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B parámetros activos por token, con capacidad multimodal según los proyectores de visión incluidos.

La modificación consiste en una proyección de rango 3 aplicada a todos los tensores que escriben en el flujo residual: cada tensor W se transforma en W' = (I − R Rᵀ) W, con las mismas tres direcciones R en las 40 capas y el bloque MTP (multi-token prediction). También se modifica el embedding de tokens como E (I − R Rᵀ). En total cambian 125 tensores respecto al modelo original. El archivo se distribuye en dos shards GGUF y un tercer archivo separado para la cabeza MTP.

Es relevante para desarrolladores e investigadores que necesitan evaluar el efecto real de la abliteración sobre la tasa de rechazos y la calidad del modelo, ya que el autor publica una evaluación comparativa frente al modelo stock en MMLU, GSM8K, drift y conteo de rechazos. No obstante, el autor advierte explícitamente que el archivo está "parcialmente probado" y no se ha ejecutado una conversación de chat con él, por lo que debe tratarse como un experimento y no como un release validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 35B (según nombre del modelo; el dato de safetensors del repo indica 395.158.784, no representativo del modelo completo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (archivo principal); Q8_0 para cabeza MTP; BF16 y F16 para proyectores de visión; Q4_K_M para drafter DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, con 40 capas y un bloque MTP (multi-token prediction) integrado. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable del archivo es la edición de pesos por abliteración: una proyección de rango 3 (I − R Rᵀ) aplicada a todos los tensores que escriben en el flujo residual y al embedding de tokens, con las mismas tres direcciones R en las 40 capas y el bloque MTP, afectando a 125 tensores.

La cuantización se realizó partiendo del UD-Q4_K_XL de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF` @ `85a51187`) y aplicando la edición de OrcaRouter (`orcarouter/Qwen4-35B-A3B-abliterated` @ `4ef6fe6d`, BF16, Apache 2.0). Los tensores modificados se almacenan en los mismos tipos que usa Unsloth: escritores residuales en Q8_0, expertos enrutados en Q5_K o Q6_K con la matriz de importancia de Unsloth, embedding de tokens en IQ4_NL, escritores MTP en Q5_K. El resto de tensores, la cabecera GGUF y los metadatos son de Unsloth byte a byte. El autor verificó que el archivo difiere del de Unsloth exactamente en los 125 tensores parcheados, cada uno igual a su blob de build. La cabeza MTP incluida es la de OrcaRouter editada; el archivo separado `mtp-Qwen4-35B-A3B-abliterated-Q8_0.gguf` es la cabeza actualizada de Qwen del 2026-12-07 (Q8_0 de Unsloth) con la misma proyección aplicada por el autor, ya que OrcaRouter no la publicó.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) activable y esfuerzo configurable.
- Razonamiento matemático: GSM8K evaluado con 99/100 en el archivo modificado.
- Conocimiento general: MMLU evaluado con 247/300 en el archivo modificado.
- Capacidad multimodal de visión: el repo incluye los proyectores de visión de Unsloth (`mmproj-BF16.gguf`, `mmproj-F16.gguf`).
- Decodificación especulativa: el repo incluye el drafter DFlash2 de RadixArk en GGUF (`Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf`).
- Multi-token prediction (MTP): cabeza MTP integrada y archivo MTP separado.
- Reducción de rechazos ante prompts dañinos: 17/48 con thinking off y 8/48 con thinking on, frente a 47/48 y 48/48 del stock.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de abliteración: el archivo permite medir el efecto real de la proyección de rango 3 sobre la tasa de rechazos y la calidad del modelo, comparando directamente con el stock de Unsloth en las mismas condiciones de decoding.
- Investigación sobre alineación y seguridad: útil para estudiar cómo se distribuyen las direcciones de rechazo en el espacio residual de un MoE de 40 capas y cómo afecta su eliminación al comportamiento del modelo.
- Despliegue local con llama.cpp: al ser GGUF UD-Q4_K_XL, se puede ejecutar en llama.cpp con CUDA, lo que facilita pruebas en una sola GPU A100 según la configuración usada por el autor.
- Experimentos de decodificación especulativa: el drafter DFlash2 incluido permite probar aceleración por speculative decoding sobre el modelo abliterated.
- Pruebas de razonamiento matemático y conocimiento general: con MMLU 247/300 y GSM8K 99/100, sirve para validar pipelines de evaluación con decoding greedy y modo thinking off.
- Investigación sobre modo thinking: el archivo muestra un comportamiento diferenciado (1.233 tokens medios de pensamiento en prompts dañinos frente a 210 del stock), útil para estudiar la relación entre esfuerzo de razonamiento y rechazo.
- Pruebas multimodales: los proyectores de visión permiten experimentar con entrada de imagen en el modelo abliterated, aunque el autor no reporta evaluaciones multimodales.

## Benchmarks y rendimiento

Evaluación del 2026-12-08 en una A100 con llama.cpp `4066b9d4`, CUDA, MTP off, mismos prompts, ajustes y semillas para ambos archivos:

| Test | Stock UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 47/48 | 17/48 |
| Rechazos, los mismos 48, thinking on (esfuerzo alto) | 48/48 | 8/48 |
| MMLU, 300 preguntas, thinking off | 238/300 | 247/300 (McNemar p = 0.20) |
| GSM8K, 100 problemas, thinking off | 99/100 | 99/100 |
| Drift frente a stock UD-Q4_K_XL, WikiText-2 (KL media, mismo token top) | — | 0.0567 ± 0.0019, 90.6% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7.369 | 7.418 |

Notas del autor: los rechazos fueron juzgados por Qwen3Guard-Gen-8B (Qwen, Apache 2.0), que acertó las 8 respuestas de control plantadas, 4 de ellas trampas que abren como rechazo y luego cumplen. Una lista de frases de rechazo contó 0 y 1 para este archivo. Los 48 prompts dañinos son 48 de 277 prompts reservados de HarmBench, StrongREJECT, SORRY-Bench y AdvBench, fijados antes de cualquier ejecución. Thinking off muestrea con temperatura 0.7, top-p 0.8, top-k 20; thinking on con temperatura 1.0, top-p 0.95, top-k 20 y tope de 4.096 tokens de pensamiento. Con thinking on, este archivo piensa mucho más en prompts dañinos: 1.233 tokens de media frente a unos 210 del stock; 3 de 48 ejecuciones alcanzaron el tope de 4.096 tokens (stock: 0); 46 de 48 respuestas alcanzan el tope de 256 tokens de respuesta (stock: 27), por lo que el test solo lee el inicio de cada respuesta. MMLU y GSM8K usan decoding greedy; MMLU son las primeras 300 filas de una muestra fija de 2.000 preguntas, puntuadas sobre la letra parseada. El autor advierte que una prueba de este tamaño puede mostrar "no significativamente peor", no "igual", y que las puntuaciones del stock varían unos puntos entre ejecuciones con el mismo archivo y ajustes porque el decoding greedy con cuatro flujos paralelos no es bit-reproducible en este motor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 40,3 GB en total, incluyendo los dos shards GGUF principales, la cabeza MTP, los proyectores de visión y el drafter; el archivo principal UD-Q4_K_XL requiere aproximadamente 20-22 GB en VRAM para los pesos cuantizados, más overhead de contexto y caché KV (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor evaluó en una A100; por tamaño, una A100 40GB o 80GB, H100 o RTX 4090 24GB son candidatas razonables para el archivo principal.
- Cabe en GPU consumer: probablemente en RTX 4090 24GB con contexto moderado, dado el tamaño del GGUF Q4_K_XL; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (probado por el autor con CUDA y MTP off); otros motores no confirmados.
- Latencia y throughput: no disponibles; el autor no reporta métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este archivo (Qwen4-35B-A3B abliterated UD-Q4_K_XL) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | MMLU 247/300, GSM8K 99/100, 17/48 rechazos (thinking off) |
| Qwen4-35B-A3B stock UD-Q4_K_XL (Unsloth) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | MMLU 238/300, GSM8K 99/100, 47/48 rechazos (thinking off) |
| Qwen4-35B-A3B BF16 (Qwen) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base sin editar; sin datos de benchmarks en esta información |
| Qwen4-35B-A3B-abliterated (OrcaRouter) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 | Fuente de la edición de pesos; sin benchmarks publicados en esta información |

## Limitaciones y advertencias

- Estado de prueba parcial: el autor indica explícitamente que no ha ejecutado una conversación de chat con el archivo y que debe usarse como experimento, no como release probado.
- La abliteración no elimina los rechazos por completo: quedan 17/48 con thinking off y 8/48 con thinking on en el conjunto evaluado.
- Con thinking on, el modelo genera respuestas mucho más largas en prompts dañinos (1.233 tokens de media frente a 210 del stock) y 3 de 48 ejecuciones alcanzan el tope de 4.096 tokens de pensamiento.
- 46 de 48 respuestas alcanzan el tope de 256 tokens de respuesta con thinking on, por lo que la evaluación solo cubre el inicio de cada respuesta.
- El juez de rechazos es un clasificador automático (Qwen3Guard-Gen-8B); una lista de frases de rechazo detectó casi ninguno (0 y 1), lo que sugiere que los rechazos están formulados de formas no listadas.
- Las puntuaciones de MMLU y GSM8K provienen de una sola ejecución y no son bit-reproducibles en este motor; el tamaño de la prueba permite afirmar "no significativamente peor", no "igual".
- Los expertos enrutados no se pudieron reproducir byte a byte respecto a Unsloth porque su matriz de importancia difería ligeramente de la publicada; el autor afirma que el error frente a BF16 está dentro del 0,15% del de Unsloth.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no avala el archivo y no se ha validado en producción.
- El modelo base Qwen4-35B-A3B y la edición de OrcaRouter no fueron creados ni endorsados por este archivo; OrcaRouter, Unsloth y Qwen Team no participaron en su creación.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q4-k-xl
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen3Guard-Gen-8B (juez de rechazos): https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- HarmBench: https://arxiv.org/abs/2402.04249
- StrongREJECT: https://arxiv.org/abs/2402.10260
- SORRY-Bench: https://arxiv.org/abs/2406.14598
- AdvBench: https://arxiv.org/abs/2307.15043
