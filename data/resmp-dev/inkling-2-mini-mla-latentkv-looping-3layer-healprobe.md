# RESMP-DEV/Inkling-2-Mini-MLA-LatentKV-Looping-3Layer-HealProbe

## Resumen

Inkling-2-Mini-MLA-LatentKV-Looping-3Layer-HealProbe es un artefacto de investigación publicado por RESMP-DEV que aplica una retrofirma estructural MLA (multi-head latent attention) sobre los pesos oficiales de thinkingmachines/Inkling-2-Mini, un modelo multimodal MoE con arquitectura `inkling2_loop`. El cambio factoriza las proyecciones de clave y valor de tres capas de atención completa (5, 11 y 17) a través de un latente de rango 512, reduciendo el coste del KV cache por token de 4096 a 1152 bytes en BF16. La capa 23 se deja intacta deliberadamente por ser el slot más caro del bucle.

El checkpoint incorpora además una sonda de curación (heal probe) de 16.384 tokens: 32 pasos de optimizador sobre un corpus agéntico propio, con 26.738.688 parámetros LoRA de rango 64 sobre las proyecciones de atención. No se ha ejecutado pretraining continuado completo, SFT ni RL. El autor lo declara explícitamente como no entrenado y no apto para uso en producción.

La relevancia técnica reside en la medición cuantitativa del daño estructural y su reparación parcial: la retrofirma sin entrenar introduce +0.0370 nats de entropía cruzada sobre el checkpoint base, y la sonda de curación la sitúa 0.0302 nats por debajo en la porción de 8 ventanas, y 0.0421 nats por debajo en la de 64 ventanas (p ≈ 3e-8). Es un experimento sobre eficiencia de caché y concurrencia en contextos largos, no un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer MoE con bucle de capas; 24 capas físicas, núcleo de bucle 6..17, 3 pasadas) |
| Parametros totales | 26.393.098.824 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.000.000 de tokens (extrapolación del layout de caché medido, no forward real) |
| Tipos de cuantizacion | BF16 en este artefacto (el base es NVFP4/MXFP8; este está dequantizado y es entrenable) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo base `inkling2_loop` consta de 24 capas físicas con un núcleo de bucle entre las capas 6 y 17 que se recorre tres veces, además de 20 capas de ventana deslizante, una torre de visión y una cabeza MTP. Sobre esa base, este artefacto sustituye las proyecciones `k_proj` y `v_proj` de las capas 5, 11 y 17 por un operador `latent_kv`: una proyección `kv_a_proj` (hidden size a rango 512) con escala por canal `kv_a_scale`, seguida de `kv_b_k` y `kv_b_v` (rango 512 a las dimensiones de cabeza de clave y valor). Los factores latentes se inicializan por SVD truncada de las proyecciones concatenadas originales, de modo que el operador arranca cerca del modelo base. Se preservan bit a bit `q_proj`, `o_proj`, el sesgo de posición relativa, los sumideros de atención aprendidos, las convoluciones cortas y la salida con puerta. El operador no usa RoPE.

La caché de cada slot parcheado almacena un latente de 512 dimensiones más 64 taps de convolución corta dinámica por token: 1152 bytes por token en BF16 frente a 4096 del base. Como las capas 11 y 17 se visitan tres veces y la 5 una vez, el término creciente de caché baja de 32.768 a 12.160 bytes por token. A 1M de contexto esto supone 11,481 GiB de KV cache BF16 por sesión frente a 30,674 GiB del base, lo que permite unas 3,48 sesiones concurrentes en un presupuesto de 40 GiB frente a 1,30. Las 20 capas de ventana deslizante aportan 0,156 GiB por sesión a ese contexto. Estas cifras son extrapolaciones exactas del layout medido tras un forward de 16 tokens, no un forward real de 1M.

El entrenamiento se limita a la sonda de curación: 16.384 tokens, 32 pasos de optimizador, LoRA de rango 64 y alpha 64 sobre las proyecciones de atención, sobre un corpus agéntico propio. No hay pretraining continuado, SFT ni RL. La capa 23 se deja sin parchear porque, siendo visitada una sola vez por el bucle, cuesta 0,4306 nats de daño por los mismos 2,9 GiB de ahorro que la capa 5.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `thinkingmachines/Inkling-2-Mini` (no verificados de forma independiente en este artefacto).
- Procesamiento multimodal imagen-texto: pipeline `image-text-to-text`, con torre de visión intacta.
- Soporte de contexto largo: layout de caché diseñado para sesiones de hasta 1M de tokens con menor huella de memoria.
- Concurrencia mejorada: el ahorro de KV cache permite más sesiones simultáneas por presupuesto de memoria.
- Capacidades agénticas: el corpus de curación es agéntico y la cabeza MTP se conserva.
- No se documentan tool calling, function calling ni modo thinking específicos en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre eficiencia de KV cache: sirve como referencia reproducible para medir el impacto de factorizar K y V en un latente de rango 512 sobre un transformer con bucle de capas, comparando entropía cruzada antes y después del parche.
- Estudio de concurrencia en serving de contexto largo: con 11,481 GiB por sesión a 1M de contexto frente a 30,674 GiB del base, permite simular escenarios de 3-4 sesiones concurrentes en un presupuesto de 40 GiB sin desplegar el modelo completo.
- Análisis de inicialización por SVD truncada: el operador arranca cerca del base, lo que lo convierte en banco de pruebas para técnicas de retrofirma que preservan el comportamiento inicial.
- Evaluación de sondas de curación de bajo coste: 32 pasos sobre 16.384 tokens como técnica de reparación de daño estructural, medible en nats sobre corpus propio.
- Reproducción de experimentos de ablación de capas: la comparación entre el parche de 3 capas y el de 4 capas (documentada en la model card) permite estudiar qué capas admiten factorización sin degradación severa.
- Docencia e investigación en arquitecturas MoE con bucle: el checkpoint ilustra cómo interactúan el bucle de capas, las capas de ventana deslizante y la atención latente en un modelo de 26.393 millones de parámetros.
- No es adecuado para producción, atención al cliente, generación de código ni despliegue real: el propio autor lo declara no entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona mediciones de entropía cruzada sobre un corpus agéntico propio:

| Variante | CE holdout 8 ventanas | CE holdout 64 ventanas | Diferencia vs base (64 ventanas) |
|---|---|---|---|
| Base `thinkingmachines/Inkling-2-Mini` | 1,5088 | 1,1644 | 0 |
| Este artefacto, sin entrenar | 1,5458 | no disponible | +0,0370 (8 ventanas) |
| Este artefacto, tras heal probe | 1,4786 | 1,1224 | -0,0421 (p ≈ 3e-8) |
| Artefacto de 4 capas, tras heal probe | no disponible | 1,1495 | -0,0149 |

En la porción de 64 ventanas, este artefacto es 0,0272 nats mejor que el de 4 capas (t(63) = -9,493, 58 de 64 ventanas, tamaño del efecto 1,19). La porción de 8 ventanas tenía una diferencia mínima detectable de 0,0387 nats, mayor que el daño de inicialización de 0,0370 nats, por lo que no podía separar el artefacto del base (p = 0,107). El autor advierte que la configuración se seleccionó sobre esas mismas ventanas.

## Requisitos de hardware

- VRAM para pesos en BF16: aproximadamente 52,8 GB solo para parámetros (26.393 millones × 2 bytes), más el repo de 53,2 GB en disco.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en BF16 sin cuantización adicional; requeriría cuantización a 4 bits para aproximarse a 13-14 GB, no documentada en la información disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 141 GB o múltiples GPUs para servir el modelo completo en BF16.
- KV cache a 1M de contexto: 11,481 GiB por sesión en BF16 (frente a 30,674 GiB del base), más 0,156 GiB de las capas de ventana deslizante.
- Opciones de despliegue: transformers con `custom_code` (requerido por la arquitectura `inkling2_loop`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Este artefacto | 26.393 M | hasta 1M (extrapolado) | Apache 2.0 | No entrenado, experimental | KV cache 1152 B/token en capas parcheadas |
| `thinkingmachines/Inkling-2-Mini` (base) | 26.393 M | no disponible | Apache 2.0 | Modelo oficial | KV cache 4096 B/token; referencia de daño |
| Artefacto de 4 capas (mismo autor) | no disponible | no disponible | Apache 2.0 | Experimental | CE 1,1495 en 64 ventanas |
| Otros modelos MoE de ~26B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas en la información |

## Limitaciones y advertencias

- Checkpoint no entrenado: el autor lo declara explícitamente no apto para uso en producción. Solo ha recibido 32 pasos de optimizador sobre 16.384 tokens.
- Sin pretraining continuado, SFT ni RL: las capacidades del modelo base no están garantizadas tras la retrofirma.
- La mejora medida (-0,0421 nats) puede reflejar adaptación in-domain, no solo reparación del parche; la configuración se seleccionó sobre el mismo corpus de evaluación.
- Las cifras de 1M de contexto y de concurrencia son extrapolaciones del layout de caché medido tras un forward de 16 tokens, no mediciones reales a esa longitud.
- El cálculo de concurrencia excluye pesos, expertos enrutados, activaciones y overhead de runtime: es una cota superior, no capacidad de serving medida.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Requiere `custom_code` y la arquitectura `inkling2_loop`; el soporte en runtimes de inferencia estándar no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del artefacto desaconseja cualquier despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RESMP-DEV/Inkling-2-Mini-MLA-LatentKV-Looping-3Layer-HealProbe
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio del autor: https://huggingface.co/RESMP-DEV
