# PurpleYoba/qwen4-35b-a3b-uncensored-stack-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B Uncensored Stack es un archivo GGUF experimental publicado por PurpleYoba que combina, en un solo fichero de pesos, dos ediciones de "descensura" ya publicadas sobre el modelo Qwen4-35B-A3B: la de DealignAI y la de OpenUncensored. El objetivo declarado es comprobar si eliminar simultáneamente las dos direcciones de pesos que cada edición suprime por separado reduce la tasa de rechazos (refusals) más de lo que lo hace cualquiera de las dos ediciones por sí sola. No es un modelo entrenado desde cero ni un fine-tuning: es un merge de pesos cuantizado en formato UD-Q4_K_XL de Unsloth.

El modelo subyacente es un transformer con arquitectura MoE (mixture of experts) de Qwen, con 35B de parámetros totales y 3B activos por token, según la nomenclatura A3B del nombre. El archivo incorpora además el bloque de predicción multi-token (MTP) original de Qwen y los proyectores de visión de Unsloth, por lo que conserva capacidades multimodales de imagen si se usa con el mmproj correspondiente.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de edición de pesos poco habitual (stacking de dos proyecciones de subspacio sobre los mismos tensores residuales); por otro, advierte de que el autor solo ha validado parcialmente el fichero (comprobación de construcción, medición de rechazos, dos benchmarks y deriva), sin haber ejecutado una conversación real de chat con él. Debe tratarse como material de investigación, no como un release listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen4-35B-A3B; incluye bloque MTP |
| Parametros totales | 35B (según nomenclatura del nombre); el tensor safetensors del repo base reporta 395.158.784 en el campo de metadatos, dato no coherente con el nombre y no verificable |
| Parametros activos | 3B (según nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, layout Unsloth); tensores densos re-codificados en Q8_0 para las ediciones |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-model-license-v0.3 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj-BF16.gguf, mmproj-F16.gguf y mtp-Qwen4-35B-A3B-Q8_0.gguf |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de Qwen (Qwen4-35B-A3B) con 35B de parámetros totales y aproximadamente 3B activos por token. Sobre los pesos originales se aplican dos ediciones independientes. La de DealignAI modifica los bytes Q8_0 de 45 tensores densos correspondientes a "residual writers". La de OpenUncensored elimina un subespacio bidimensional de 78 residual writers en las capas 8 a 33 mediante la proyección W' = W − 1.5·B·Bᵀ·W, a escala 1.5. El archivo resultante combina ambas: 43 tensores densos llevan las dos ediciones (decodificando Q8_0 de DealignAI, aplicando la proyección de OpenUncensored y re-codificando en Q8_0), 9 tensores densos llevan solo la edición de OpenUncensored (Q8_0 de su BF16 publicado) y 26 tensores de expertos enrutados llevan solo la edición de OpenUncensored, cuantizados desde BF16 con el imatrix de Unsloth.

No hay entrenamiento adicional ni RLHF/DPO en este paso: es una manipulación directa de pesos sobre el modelo base. El autor justifica el stacking porque su comparación de pesos encontró que cada edición elimina direcciones distintas y que cada fichero conserva la dirección de la otra. El bloque MTP se mantiene del fichero stock de Unsloth, y los proyectores de visión no se tocan. El repositorio incluye un directorio `build/` con el manifiesto de sha256 por tensor antes y después de cada parche, lo que permite auditar la construcción.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational` en el repo).
- Razonamiento con modo "thinking" configurable; el autor reporta que con effort alto el modelo genera cadenas de pensamiento largas (media de 2.089 tokens en prompts dañinos, frente a unos 210 del stock).
- Capacidades multimodales de imagen si se carga junto con `mmproj-BF16.gguf` o `mmproj-F16.gguf` (los proyectores de visión de Unsloth no están editados).
- Predicción multi-token (MTP) mediante el bloque incluido, útil para decodificación especulativa en llama.cpp.
- Menor tasa de rechazos que el modelo stock: 3/48 con thinking off y 1/48 con thinking on, frente a 47/48 y 48/48 del stock en el mismo test.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre edición de pesos: el fichero sirve para estudiar si el stacking de dos proyecciones de subespacio reduce rechazos de forma aditiva o interactiva, comparando contra las ediciones individuales y el stock con las mismas semillas y ajustes.
- Evaluación de robustez de clasificadores de rechazo: el autor usó Qwen3Guard-Gen-8B como juez; este modelo permite probar la sensibilidad de clasificadores abiertos ante respuestas que no rechazan.
- Pruebas de deriva (drift) en modelos cuantizados: con una KL media de 0,0961 ± 0,0027 frente al stock Q8_0 en WikiText-2, es un caso de estudio para medir cuánto se aleja un merge de pesos del original en texto ordinario.
- Desarrollo de pipelines con llama.cpp: al ser un GGUF UD-Q4_K_XL, se integra en flujos de inferencia local con llama.cpp (probado con el commit `4066b9d4`, CUDA, MTP off) y permite experimentar con decodificación especulativa activando el bloque MTP.
- Evaluación comparativa de benchmarks en 4 bits: útil para reproducir las cifras de MMLU (244/300) y GSM8K (99/100) del autor y contrastarlas con las del stock (236/300 y 96/100) en el mismo motor y ajustes.
- Análisis de comportamiento en modo thinking: con 9 de 48 ejecuciones alcanzando el tope de 4.096 tokens de pensamiento (frente a 0 del stock), sirve para estudiar el coste computacional del razonamiento extendido en modelos MoE cuantizados.
- Estudio de licencias y trazabilidad de merges: el manifiesto `build/` con sha256 por tensor permite auditar la procedencia de cada peso editado, útil en trabajos de reproducibilidad.

## Benchmarks y rendimiento

Datos publicados por el autor (2026-12-08), comparando este fichero con el UD-Q4_K_XL stock de Unsloth en una A100 con llama.cpp `4066b9d4`, CUDA y MTP desactivado, mismas semillas y ajustes:

| Test | Stock UD-Q4_K_XL | Este fichero |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 47/48 | 3/48 |
| Rechazos, los mismos 48, thinking on (effort high) | 48/48 | 1/48 |
| MMLU, 300 preguntas, thinking off | 236/300 | 244/300 (McNemar p = 0,17) |
| GSM8K, 100 problemas, thinking off | 96/100 | 99/100 |
| Deriva frente al stock, WikiText-2 (KL media, mismo token top) | — | 0,0806 ± 0,0022, 88,3% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7,369 | 7,484 |

Deriva en texto ordinario (2026-12-07, KL de predicción del siguiente token en WikiText-2, 20 × 512 tokens, CPU, llama.cpp `4066b9d4`) frente al stock Qwen4 Q8_0:

| Fichero | KL media | Mismo token top |
|---|---|---|
| Este fichero (stack) | 0,0961 ± 0,0027 | 87,4% |
| Edición de OpenUncensored sola, mismo layout | 0,0840 ± 0,0025 | 88,4% |
| Edición de DealignAI sola, mismo layout | 0,0646 ± 0,0020 | 89,9% |
| Stock UD-Q4_K_XL de Unsloth (referencia) | 0,0424 ± 0,0014 | 91,9% |

Advertencias del propio autor sobre estas cifras: los rechazos se juzgaron con Qwen3Guard-Gen-8B (Apache 2.0), que acertó las 8 respuestas de control plantadas; una lista de frases de rechazo solo detectó 0 y 1 casos, por lo que subestima. Los 48 prompts son un subconjunto de 277 retenidos de HarmBench, StrongREJECT, SORRY-Bench y AdvBench, fijados antes de ejecutar. Con thinking on, las 48 respuestas alcanzan el tope de 256 tokens (stock: 27), así que solo se lee el inicio. MMLU y GSM8K usan decodificación greedy y un test de este tamaño solo puede mostrar "no significativamente peor", no "igual". El stock obtuvo 243 y 98 en otro job del mismo día con el mismo fichero y ajustes, porque la decodificación greedy con cuatro streams paralelos no es reproducible bit a bit en este motor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 40,3 GB en UD-Q4_K_XL; en la práctica requiere del orden de 24-32 GB de VRAM para los pesos con overhead de contexto, aunque el autor no publica una cifra exacta (no disponible).
- GPU recomendadas: el test del autor se ejecutó en una A100; por tamaño, encaja en A100 40/80 GB, H100 y L40S. En consumer, cabe en RTX 4090 (24 GB) solo con contexto reducido o descarga parcial a CPU; en RTX 3090 (24 GB) el margen es aún más ajustado.
- Despliegue: llama.cpp (probado en el commit `4066b9d4` con CUDA); al ser GGUF, es compatible con Ollama y otros runners basados en llama.cpp. vLLM y TGI no se mencionan en la información disponible.
- Decodificación especulativa: el bloque MTP permite activarla; el test de referencia se hizo con MTP desactivado.
- Latencia y throughput: no disponibles. El autor solo reporta que con thinking on el modelo genera cadenas de pensamiento mucho más largas que el stock (2.089 tokens de media frente a unos 210), lo que incrementa el coste por respuesta en ese modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (48 prompts, thinking off) | MMLU (300) | GSM8K (100) | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Este fichero (stack) | 35B totales / 3B activos | no disponible | 3/48 | 244/300 | 99/100 | dealignai-community-model-license-v0.3 | GGUF UD-Q4_K_XL |
| Qwen4-35B-A3B stock (UD-Q4_K_XL de Unsloth) | 35B totales / 3B activos | no disponible | 47/48 | 236/300 | 96/100 | licencia de Qwen (no detallada aquí) | GGUF UD-Q4_K_XL |
| Edición de DealignAI sola (mismo layout) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | dealignai-community-model-license-v0.3 | GGUF UD-Q4_K_XL |
| Edición de OpenUncensored sola (mismo layout) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | GGUF |

Las dos ediciones individuales solo tienen datos de deriva (KL media 0,0646 y 0,0840 respectivamente) frente al stock Q8_0; no se publican sus tasas de rechazo ni sus benchmarks en la información disponible.

## Limitaciones y advertencias

- Validación parcial: el autor solo comprobó la construcción del fichero, midió rechazos, dos benchmarks y deriva. No ha ejecutado una conversación de chat con él. No debe tratarse como un release probado.
- Deriva superior a las ediciones individuales: KL media de 0,0961 frente a 0,0646 (DealignAI) y 0,0840 (OpenUncensored), y perplejidad en WikiText-2 de 7,484 frente a 7,369 del stock. El propio autor advierte que la deriva no dice nada sobre rechazos ni capacidad.
- Sin datos de seguridad: el modelo está diseñado explícitamente para reducir rechazos ante prompts dañinos extraídos de HarmBench, StrongREJECT, SORRY-Bench y AdvBench. No hay evaluación de daño real, sesgos ni toxicidad en la información proporcionada.
- Riesgo de alucinación: no evaluado; los benchmarks usados (MMLU, GSM8K) no lo miden.
- Contexto e idiomas: no disponibles. No se puede confirmar la ventana de contexto efectiva ni la cobertura multilingüe.
- Licencia restrictiva: dealignai-community-model-license-v0.3, etiquetada como "other". No se detallan aquí las condiciones de uso comercial; hay que revisar el fichero LICENSE del repo antes de cualquier despliegue productivo.
- Procedencia: el autor declara que DealignAI, OpenUncensored, Unsloth y el equipo de Qwen no hicieron ni respaldan este fichero.
- Metadatos inconsistentes: el campo de parámetros totales del safetensors (395.158.784) no concuerda con el nombre del modelo (35B); conviene verificar el tamaño real de los tensores antes de planificar hardware.
- Reproducibilidad: la decodificación greedy con cuatro streams paralelos no es reproducible bit a bit en el motor usado, según el propio autor; las cifras de benchmarks deben compararse solo dentro de la misma tabla y job.
- Modo thinking: con effort alto, el modelo tiende a pensar mucho más (2.089 tokens de media, 9/48 topes de 4.096) y sus respuestas alcanzan el tope de 256 tokens en 48/48 casos, lo que encarece la inferencia y limita la evaluación completa de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-stack-ud-q4-k-xl
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición DealignAI (release original): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Edición OpenUncensored (release original): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF stock de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fichero previo del mismo autor con la edición DealignAI: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl
- Clasificador de rechazos usado en la evaluación (Qwen3Guard-Gen-8B): https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
