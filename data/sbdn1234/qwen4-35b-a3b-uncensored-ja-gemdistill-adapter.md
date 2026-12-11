# sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-Adapter

## Resumen

GemDistill es un adaptador LoRA de ajuste supervisado (SFT) en japonés sobre el modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, cuyo origen es `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario sbdn1234 y resuelve tres problemas concretos del modelo base en japonés: la fuga de caracteres chinos simplificados en respuestas japonesas, la producción del rastro de razonamiento en inglés y la precisión del tool calling. El entrenamiento se hizo en tres etapas sobre aproximadamente 30.000 ejemplos japoneses generados de novo con Gemma 4 31B como profesor.

El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, publicado bajo licencia Apache-2.0. El adaptador se distribuye por separado y debe aplicarse sobre el modelo base sin censura; existe una versión fusionada en GGUF en un repositorio independiente del mismo autor.

Es relevante ahora porque documenta con métricas internas un problema poco tratado en adaptaciones japonesas de modelos chinos (la contaminación por simplificado) y porque advierte explícitamente de una regresión al cuantizar: en Q4_K_M y Q8_0 el razonamiento vuelve al inglés. El repositorio del adaptador ocupa 0,1 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal; arquitectura GGUF `qwen4exp` |
| Parámetros totales | 35.000 millones (modelo base) |
| Parámetros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Adaptador en safetensors (BF16); GGUF F16 (~113 GB) disponible; Q4_K_M y Q8_0 desaconsejados por el autor |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un MoE con atención lineal: las capas objetivo del LoRA son `q/k/v/o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj` y el experto compartido (`gate/up/down_proj`). Los expertos enrutados, el router y la tabla de n-gramas permanecen congelados. Los pesos de los expertos se mantienen en una cuantización INT4 propia (grupo 128, simétrica) y el resto en BF16 durante el entrenamiento; solo se aprende el adaptador. La configuración LoRA es rango 16, alpha 32, dropout 0.

El SFT consta de tres etapas. La primera cubre japonés básico con 29.994 ejemplos (29.695 de entrenamiento y 299 de validación) en categorías de conversación diaria, multiturno, keigo, redacción, comprensión lectora, resumen y traducción, con 6 ejemplos descartados por contaminación de simplificado. La segunda añade 5.427 ejemplos centrados en razonamiento y herramientas, con trazas de pensamiento en japonés generadas por racionalización inversa estilo STaR (el profesor escribe la inferencia a partir de la respuesta). La tercera reintroduce 5.752 ejemplos corregidos: se regeneraron las trazas con la misma configuración de inferencia usada en evaluación, lo que eliminó la causa principal de que el razonamiento quedara en inglés. Los hiperparámetros fueron 2e-5 en la primera etapa y 1e-5 en las dos siguientes, una época por etapa, con 1.855, 339 y 359 pasos respectivamente y batch efectivo de 16.

## Capacidades

- Generación de texto en japonés con reducción drástica de caracteres chinos simplificados (de 70 a 1 en el conjunto de validación).
- Razonamiento con traza de pensamiento en japonés, incluyendo contextos en inglés donde se fuerza el razonamiento en japonés.
- Tool calling y function calling, con 9/10 llamadas válidas en la comprobación interna.
- Conversación multiturno, keigo, redacción, resumen, comprensión lectora y traducción.
- Capacidad multilingüe limitada a japonés e inglés.
- Conserva las capacidades del modelo base sin censura, incluyendo las implicaciones de seguridad que ello conlleva.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Atención al cliente en japonés: el adaptador elimina la fuga de simplificado y mantiene el registro de keigo, lo que lo hace apto para respuestas de soporte en producción con revisión humana.
- Asistentes con tool calling en japonés: la mejora en la validez de llamadas (9/10) permite integrarlo en flujos que consultan calendarios, envían correos o consultan APIs, siempre con validación de esquema.
- Generación de documentación técnica bilingüe: traduce y redacta en japonés e inglés manteniendo el razonamiento en japonés cuando el contexto lo exige.
- Análisis y resumen de documentos largos en japonés: útil para resúmenes de contratos o informes, aunque la longitud de contexto no está documentada y debe verificarse contra el modelo base.
- Investigación sobre alineación y censura: al partir de una variante sin censura, sirve para estudiar el comportamiento del modelo en dominios restringidos, con las salvaguardas adecuadas.
- Evaluación de robustez ante cuantización: el repositorio documenta la regresión del razonamiento al inglés en Q4_K_M y Q8_0, lo que lo convierte en un caso de estudio para pipelines de despliegue con GGUF.
- Prototipado de agentes multi-paso en japonés: el razonamiento en japonés y el soporte de herramientas permiten construir agentes que planifican y ejecutan pasos, con repetition penalty entre 1,05 y 1,1.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son evaluaciones internas sobre 299 ejemplos de validación y 60 comprobaciones de razonamiento.

| Métrica | Base | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|---|
| Caracteres simplificados (total) | 70 | 1 | 0 | 1 |
| Respuestas con simplificado | 12/299 | 1/299 | 0/299 | 1/299 |
| Bucles de repetición | 0 | 3 | 2 | 3 |
| Caracteres totales generados | 72.308 | 92.935 | 80.836 | 99.717 |

| Métrica (razonamiento activado, 60 casos) | Etapa 1 | Etapa 2 | Etapa 3 |
|---|---|---|---|
| Bloque de pensamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Pensamiento predominantemente en inglés | 49 | 49 | 4 |
| Acierto en tareas de capacidad (on/off) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada de herramienta válida | 8/10 | 8/10 | 9/10 |
| Japonés mantenido y valores clave presentes | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base de 35.000 millones de parámetros requiere VRAM según cuantización.
- GGUF F16: aproximadamente 113 GB, según el autor; requiere varias GPU o una GPU de 80 GB con offload.
- En BF16 el modelo base completo necesita del orden de 70 GB de pesos, más caché KV; se recomienda A100 80 GB, H100 80 GB o múltiples GPU.
- En INT4 el modelo base podría caber en una RTX 4090 de 24 GB o en una RTX 3090, aunque el autor advierte que la cuantización degrada el razonamiento en japonés.
- Despliegue: llama.cpp con arquitectura `qwen4exp` para GGUF; para el adaptador, vLLM o TGI con soporte de LoRA. En máquinas de 16 GB de memoria se recomienda streaming desde SSD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GemDistill (este) | 35B totales / 3B activos | no disponible | SFT japonés sobre base sin censura | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Base original | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Variante sin censura | Apache-2.0 | Hugging Face |
| Gemma 4 31B | 31B | no disponible | Modelo denso, profesor del SFT | Apache-2.0 | Hugging Face |

No se dispone de comparativas de rendimiento con benchmarks estándar frente a estos modelos.

## Limitaciones y advertencias

- Bucles de repetición: 3 de 299 respuestas repiten la misma frase hasta el límite; se mitiga con repetition penalty de 1,05 a 1,1, sin eliminarse por completo.
- Persiste un carácter simplificado aislado («过») en una respuesta conversacional.
- El razonamiento puede volver al inglés si el contexto contiene muchas definiciones de herramientas o logs en inglés.
- Baja tolerancia a la cuantización: Q4_K_M y Q8_0 invierten el razonamiento al inglés; para razonamiento en japonés debe usarse F16.
- Evaluación limitada a conjuntos internos pequeños; no hay puntuación humana de fluidez ni benchmarks estándar.
- Hereda el comportamiento sin censura del modelo base; la exactitud y la seguridad de las salidas no están garantizadas.
- Idioma limitado a japonés e inglés; el rendimiento en castellano no está evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue debe cumplir las obligaciones de atribución y las políticas del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-Adapter
- Versión GGUF fusionada: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Profesor del SFT: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
