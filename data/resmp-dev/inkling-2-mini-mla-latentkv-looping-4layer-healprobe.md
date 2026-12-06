# RESMP-DEV/Inkling-2-Mini-MLA-LatentKV-Looping-4Layer-HealProbe

## Resumen

Inkling-2-Mini-MLA-LatentKV-Looping-4Layer-HealProbe es un artefacto de investigación publicado por RESMP-DEV que aplica una retrofricación de tipo MLA (multi-head latent attention) sobre los pesos oficiales del modelo multimodal `thinkingmachines/Inkling-2-Mini`. El modelo base es un transformer MoE multimodal (image-text-to-text) con 24 capas físicas, un núcleo de bucle que recorre las capas 6 a 17 tres veces por forward y un total de 26.395.327.584 parámetros. La modificación sustituye las proyecciones de clave y valor de las cuatro capas de atención completa (5, 11, 17 y 23) por una factorización de rango 512, reduciendo el coste de caché KV por token de 4096 a 1152 bytes en BF16.

El checkpoint no está entrenado de forma completa: solo se ha aplicado una sonda de curación (heal probe) de 16.384 tokens con 32 pasos de optimizador sobre un corpus agéntico propio, además de 26.738.688 parámetros LoRA de rango 64 sobre las proyecciones de atención. Según la model card, esta sonda recupera el 98,0 % del daño de inicialización medido en una porción de validación pequeña, pero no constituye un benchmark ni un proceso de SFT o RL. El autor lo describe explícitamente como un artefacto de investigación que demuestra una ruta de reparación medida, no como un modelo listo para producción.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de reducción de caché KV en modelos con bucle de capas, donde las capas repetidas dominan el término de memoria; por otro, sirve de ejemplo metodológico de cómo medir el daño estructural de un parche y su reparación con una cantidad mínima de cómputo. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors BF16, con un tamaño de repositorio de 53,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer MoE multimodal con 24 capas físicas, núcleo de bucle en capas 6..17 con 3 pasadas por forward; atención completa en capas 5, 11, 17 y 23, ventana deslizante en el resto |
| Parametros totales | 26.395.327.584 (26,4 mil millones) |
| Parametros activos | no disponible (es MoE, pero la model card no publica el recuento de expertos activos ni la proporción de activación) |
| Longitud de contexto | no disponible de forma explícita; la model card calcula escenarios a 1M de tokens como extrapolación del diseño de caché, no como contexto entrenado |
| Tipos de cuantizacion | el artefacto se distribuye en BF16 (descuantizado desde el checkpoint base, que está en NVFP4/MXFP8); no se enumeran otras cuantizaciones publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con código personalizado `custom_code` para el operador `latent_kv` |
| Parametros nuevos del parche | 8.915.040 en total, 2.228.760 por capa parcheada |
| Parametros LoRA de la sonda | 26.738.688 (rango 64, alpha 64, sobre proyecciones de atención) |
| Capas reemplazadas | 5, 11, 17 y 23 (todas las de atención completa) |
| Capas intactas | ventana deslizante, torre de visión, expertos enrutados, cabeza MTP |
| Rango latente KV | 512 |
| Coste de caché KV | 1152 bytes/token BF16 por ranura parcheada frente a 4096 del base; término creciente total de 9216 frente a 32768 bytes/token |
| Tamaño del repositorio | 53,2 GB |
| Descargas | 76 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` emplea una arquitectura `inkling2_loop` con 24 capas físicas donde el núcleo de bucle (capas 6 a 17) se ejecuta tres veces por forward. Cuatro capas realizan atención completa con softmax y el resto usa ventana deslizante. La modificación de RESMP-DEV sustituye en esas cuatro capas las proyecciones `k_proj` y `v_proj` por un operador `latent_kv`: una proyección `kv_a_proj` del tamaño oculto a rango 512 con escala por canal `kv_a_scale`, seguida de `kv_b_k` y `kv_b_v` que expanden de vuelta a las dimensiones de cabeza de clave y valor. Los factores latentes se inicializan mediante SVD truncada de las proyecciones base concatenadas, lo que hace que el operador arranque cerca del modelo original, a diferencia de variantes con recurrencia de puerta cero. Se conservan bit a bit `q_proj`, `o_proj`, el sesgo de posición relativa, los sumideros de atención aprendidos, las convoluciones cortas y la salida con puerta.

El entrenamiento aplicado es mínimo: una sonda de curación de 16.384 tokens (32 pasos de 512 tokens), semilla 20261130, AdamW con dos grupos de parámetros (parámetros del parche a 1,444e-4 y adaptadores LoRA a 5,174e-4), decaimiento coseno desde el primer paso, sin warmup, recorte de gradiente a 1,0, sobre un corpus agéntico propio. No se ha ejecutado preentrenamiento continuado completo, SFT ni RL. La innovación técnica principal es el propio operador `latent_kv` sin RoPE y el análisis cuantificado de cómo el bucle de capas amplifica el coste de caché: las capas 11 y 17 se visitan tres veces, por lo que parchearlas es lo que reduce de forma efectiva el término creciente de caché de 32.768 a 9.216 bytes por token.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base multimodal.
- Procesamiento de imagen y texto conjuntamente (`image-text-to-text`), con torre de visión intacta.
- Mezcla de expertos (MoE) con expertos enrutados preservados del base.
- Cabeza MTP (multi-token prediction) conservada del checkpoint original.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; debe validarse empíricamente antes de asumirlo.
- Razonamiento agéntico multi-paso: el corpus de la sonda es agéntico, pero el modelo no ha recibido SFT específico de agentes.
- Capacidades multilingües: no disponibles; la model card no documenta idiomas.
- Modo de pensamiento (thinking): el nombre del modelo base (`thinkingmachines/Inkling-2-Mini`) sugiere linaje con modelos de razonamiento, pero no se documenta el uso de etiquetas think en esta ficha.
- Eficiencia de caché KV mejorada: 1152 bytes/token por ranura parcheada frente a 4096 del base, lo que multiplica la concurrencia teórica a contexto largo.

## Casos de uso

- Investigación sobre eficiencia de caché KV en modelos con bucle de capas: el artefacto sirve para reproducir y medir el efecto de factorizar las proyecciones K/V en las capas que el bucle visita varias veces, comparando el coste de 1152 frente a 4096 bytes por token.
- Estudio metodológico de reparación de parches estructurales: la sonda de curación de 16.384 tokens y su protocolo de medición de entropía cruzada en ventanas disjuntas de 512 tokens son un ejemplo replicable para cuantificar el daño de inicialización y su recuperación.
- Evaluación de concurrencia a contexto largo en servidores con presupuesto de KV limitado: el cálculo de 4,58 sesiones concurrentes frente a 1,30 en un presupuesto de 40 GiB es útil para dimensionar despliegues experimentales con vLLM o TGI que soporten el operador personalizado.
- Base para experimentos de destilación o continued pretraining: al estar en BF16 y ser entrenable, puede servir como punto de partida para quien quiera entrenar de verdad el operador `latent_kv` con un corpus mayor.
- Análisis de atención multimodal con caché reducida: la torre de visión intacta permite estudiar si la factorización latente degrada la comprensión de imagen en tareas image-text-to-text.
- Docencia y divulgación sobre arquitecturas MoE con bucle: el contraste entre el artefacto de cuatro capas y su hermano de tres capas (0,0398 nats de diferencia en la porción pequeña, 0,0272 en la grande) ilustra el compromiso entre ahorro de caché y calidad.
- Pruebas de integración de `custom_code` en transformers: útil para validar pipelines que cargan modelos con operadores no estándar y pesos safetensors BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta entropía cruzada en nats sobre un corpus agéntico propio, con dos porciones de evaluación:

| Variante | CE porción 8 ventanas (4096 tokens) | CE porción 64 ventanas (32.768 tokens) |
|---|---|---|
| Base `thinkingmachines/Inkling-2-Mini` | 1,5088 | 1,1644 |
| Este artefacto, sin entrenar | 1,9731 (+0,4643) | no disponible |
| Este artefacto tras sonda de curación | 1,5183 (+0,0095, p = 0,673) | 1,1495 (−0,0149 frente a base, p = 0,0487) |
| Hermano de tres capas (referencia) | 1,4785 (0,0398 mejor, SE 0,0095) | 1,1224 (0,0272 mejor, t(63) = −9,493) |

La sonda recupera el 98,0 % del daño de inicialización en la porción pequeña. En la porción grande, el artefacto queda 0,0149 nats por debajo del base (mejor) pero 0,0272 nats por encima del hermano de tres capas, con 58 de 64 ventanas favoreciendo a este último y un tamaño de efecto de 1,19. La model card advierte que la porción pequeña es una medición de daño, no un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parámetros en BF16, los pesos ocupan aproximadamente 52,8 GB; a 8 bits bajaría a unos 26,4 GB y a 4 bits a unos 13,2 GB, aunque no se publican cuantizaciones oficiales y el operador `latent_kv` requiere `custom_code`.
- GPU recomendadas: para BF16 sin cuantizar, A100 80 GB, H100 80 GB o H200; para cuantización 8 bits, A100 40 GB o L40S 48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; en 4 bits podría intentarse en RTX 4090 o RTX 3090 (24 GB), pero sin garantías de que el código personalizado y la torre de visión funcionen correctamente.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; vLLM, llama.cpp, Ollama y TGI no están confirmados para este operador personalizado y requerirían portar `latent_kv`.
- Caché KV: 8,739 GiB por sesión a 1M de contexto en BF16 frente a 30,674 GiB del base; las 20 capas de ventana deslizante aportan 0,156 GiB por sesión a ese contexto.
- Latencia y throughput: no disponibles; la model card solo ofrece un límite superior de concurrencia (4,58 sesiones en 40 GiB de presupuesto KV) que excluye pesos, expertos, activaciones y overhead de runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV/token (BF16) | Licencia | Estado |
|---|---|---|---|---|---|
| Este artefacto (4 capas MLA) | 26,4 mil M | no disponible (escenarios a 1M) | 9216 bytes (término creciente) | Apache 2.0 | Artefacto de investigación, no entrenado |
| Hermano de tres capas (mismo autor) | no disponible | no disponible | menor que este artefacto | Apache 2.0 (presumible) | Artefacto de investigación |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,4 mil M | no disponible | 32768 bytes (término creciente) | no disponible en la información | Modelo base oficial |
| Alternativas MLA de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de otros autores no está disponible en la información proporcionada. La referencia más directa es el hermano de tres capas del mismo autor, que obtiene mejor entropía cruzada (1,1224 frente a 1,1495 en la porción grande) a costa de un ahorro de caché presumiblemente menor.

## Limitaciones y advertencias

- El checkpoint no está entrenado: solo ha recibido 32 pasos de optimizador sobre 16.384 tokens; no ha pasado por preentrenamiento continuado, SFT ni RL, y el autor lo declara no apto para uso directo.
- La sonda de curación mide daño de inicialización en un corpus propio, no rendimiento en benchmarks estándar; las cifras de entropía cruzada no son comparables con MMLU, HumanEval o GSM8K.
- En la porción pequeña, el artefacto no se separa estadísticamente del base (p = 0,673); en la grande, la mejora de 0,0149 nats está en el límite de detección (p = 0,0487).
- El hermano de tres capas es mejor en 58 de 64 ventanas con tamaño de efecto 1,19, lo que sugiere que parchear las cuatro capas tiene un coste de calidad frente a parchear tres.
- Los escenarios a 1M de contexto son extrapolaciones exactas del diseño de caché medidas tras un forward de 16 tokens, no forwards reales a 1M.
- El límite de concurrencia (4,58 sesiones) excluye pesos, expertos enrutados, activaciones y overhead, por lo que es una cota superior, no una capacidad de servicio medida.
- Requiere `trust_remote_code=True` y un operador `latent_kv` personalizado; la compatibilidad con vLLM, llama.cpp, Ollama y TGI no está confirmada.
- Sesgos conocidos: no documentados en la model card; deben evaluarse empíricamente antes de cualquier uso.
- Riesgo de alucinación: no cuantificado; al no haber SFT ni RL, el comportamiento conversacional puede degradarse respecto al base.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado no entrenado del artefacto hace desaconsejable su despliegue en producción.
- La cabeza MTP y los expertos enrutados se conservan, pero no se documenta si el parche afecta a su calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RESMP-DEV/Inkling-2-Mini-MLA-LatentKV-Looping-4Layer-HealProbe
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del modelo base citada: `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog, repositorio o demo del operador `latent_kv`: no disponibles en la información proporcionada.
