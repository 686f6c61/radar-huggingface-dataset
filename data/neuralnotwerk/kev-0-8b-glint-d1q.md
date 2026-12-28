# NeuralNotwerk/kev-0.8b-Glint-d1q

## Resumen

`NeuralNotwerk/kev-0.8b-Glint-d1q` es una conversión cuantizada a enteros de 8 bits del modelo `jaredpalmer/kev-0.8b`, un adaptador LoRA de rango 16 con una cabeza de punteros montado sobre `Qwen/Qwen3.5-0.8B-Base`. El resultado no es un generador de texto general, sino un modelo de decisión: responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, dentro del Glint Decision Server (`gds`).

La relevancia de esta versión está en el formato: 156 matrices lineales repartidas en 150 matrices del tronco fusionado se codificaron como enteros de 8 bits, con cada código resuelto mediante GPTQ frente a estadísticas de activación de 250 peticiones reales (724 preguntas, 328.240 tokens). El paquete ocupa 2,0 GB en el repositorio y cada fichero de pesos pesa 1,0 GB, con un modelo de 0,8B parámetros y 24 capas.

El modelo solo funciona dentro del Glint Decision Server, sobre hardware de matrices enteras de Intel, AMD y NVIDIA o en CPU. Es, por tanto, una pieza de infraestructura para clasificación y decisión de baja latencia, no un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: gated-delta-net (recurrente con convolución) más atención, 24 capas, con cabeza de punteros para decisión |
| Parametros totales | 0,8B (etiqueta del modelo base; recuento exacto de la versión cuantizada no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No se especifica en la ficha; los datos de calibración y validación cubren hasta 9.554 tokens y contextos superiores no se han medido |
| Tipos de cuantizacion | W8A8 (pesos de 8 bits x activaciones de 8 bits) en formato `d1q`; dos variantes: `w8a8` y `w8a8e` (con ecualización previa de canales de entrada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (`kev-0.8b-w8a8.d1q.safetensors` y `kev-0.8b-w8a8e.d1q.safetensors`), más `release/tokenizer.json` y `release/config.json` |

## Arquitectura y entrenamiento

El tronco combinado presenta 24 capas donde las proyecciones de gated-delta-net y de atención, junto con las matrices feed-forward, se almacenan como enteros de 8 bits. Permanecen en coma flotante el embedding, las normas, la convolución y las puertas de la gated-delta-net, la recurrencia y su norma de salida, los productos de atención y la cabeza de punteros. En total, 150 matrices del tronco fusionado se re-codificaron como 156 lineales enteras.

La cuantización no emplea redondeo: cada código se obtuvo resolviendo con GPTQ contra estadísticas de activación de 250 peticiones reales de decisión (724 preguntas, 328.240 tokens). El adaptador original de rango 16 se fusionó en float32 sobre `Qwen/Qwen3.5-0.8B-Base` (revisión `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`) antes de la re-codificación, partiendo de la revisión `jaredpalmer/kev-0.8b@bf75a6a8848ea6960ff2ed108d9ed44c2941174f`. La variante `w8a8e` aplica además un escalado por canales de entrada frente a los pesos (`eq.py`) para que los canales pequeños pierdan menos en el paso de 8 bits; la función que computa el modelo es la misma. No hay información sobre RLHF, DPO ni composición del dataset de entrenamiento del modelo base.

## Capacidades

- Clasificación y decisión mediante preguntas tipadas: `noul`, `choice` y `score` sobre un estado proporcionado.
- Respuesta con opciones y márgenes entre las dos mejores alternativas, útil para detectar empates.
- Ejecución exclusiva dentro del Glint Decision Server (`gds`); no se puede cargar en transformadores estándar ni en runtimes de propósito general.
- Inferencia en matrices enteras sobre GPU Intel, AMD y NVIDIA o en CPU; los productos enteros son idénticos bit a bit entre backend CPU y la simulación Python de referencia (156 de 156 productos en una petición dorada).
- Procesamiento de contextos largos dentro de los datos medidos (hasta 9.554 tokens por petición).
- No se documentan generación libre de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Enrutado de peticiones en un servidor de decisión: el modelo responde preguntas `choice` con el margen entre las dos mejores opciones, lo que permite derivar tráfico a una u otra ruta según un umbral de confianza.
- Automatización de políticas ligeras dentro de Glint: evaluaciones repetitivas de estado con la variante `w8a8e` (0,4% de decisiones cambiadas en HIP) para reducir coste frente al modelo float32.
- Despliegue en CPU o en tarjetas sin soporte de matrices enteras dedicado: el servidor puede ejecutar el modelo en modo CPU con resultados enteros verificados bit a bit frente a la simulación de Python.
- Procesamiento de documentos largos en una sola petición: el backend HIP atiende una petición de 9.554 tokens en 648 ms, lo que permite clasificar informes o registros extensos sin troceado.
- Servicios de baja latencia con peticiones medianas: las peticiones de menos de 1.500 tokens tienen una mediana de 40 ms en HIP sobre una Radeon AI PRO R9700, adecuado para llamadas síncronas en línea.
- Inferencia en una Radeon AI PRO R9700 con backend Vulkan: aunque las decisiones pueden salir de los límites de comprobación, sirve para entornos donde no hay pilas HIP disponibles y se acepta un margen de 2,7% de decisiones cambiadas.
- Validación de regresiones: usar el `gds check` con los límites por defecto (media 0,01, percentil 99: 0,06, máximo 0,15, 1,5% de decisiones cambiadas) para comparar contra el modelo float32 antes de sustituirlo en producción.

## Benchmarks y rendimiento

Precisión frente al modelo original en float32, sobre 86 peticiones reales (261 respuestas: 203 `noul`, 58 `choice`; 219.834 tokens) reservadas de la calibración:

| Ejecución | Diferencia media | Percentil 99 | Mayor | Decisiones cambiadas | ¿Dentro de límites? |
|---|---|---|---|---|---|
| HIP (Radeon AI PRO R9700), `w8a8` | 0,0086 | 0,034 | 0,035 | 3 (1,1%) | Sí |
| Vulkan (R9700), `w8a8` | 0,0095 | 0,036 | 0,047 | 7 (2,7%) | No |
| Simulación entera exacta (40 peticiones, 132 respuestas), `w8a8` | 0,0093 | 0,034 | 0,041 | 2 (1,5%) | No |
| HIP (R9700), `w8a8e` | 0,0069 | 0,030 | 0,035 | 1 (0,4%) | Sí |
| Vulkan (R9700), `w8a8e` | 0,0077 | 0,028 | 0,029 | 4 (1,5%) | No |
| Simulación entera exacta (40 peticiones, 132 respuestas), `w8a8e` | 0,0070 | 0,019 | 0,021 | 2 (1,5%) | No |

Decisiones cambiadas según el margen del original entre sus dos mejores opciones (ejecución HIP):

| Margen del original | Respuestas | Cambiadas `w8a8` | Cambiadas `w8a8e` |
|---|---|---|---|
| Menor de 0,03 | 16 | 3 | 1 |
| De 0,03 a 0,05 | 10 | 0 | 0 |
| De 0,05 a 0,10 | 21 | 0 | 0 |
| 0,10 o más | 214 | 0 | 0 |

Concordancia con el original: `noul` 98,5% (203 respuestas) en `w8a8` y 99,5% en `w8a8e`; `choice` 100,0% (58 respuestas) en ambas. Para la pregunta `score`, con 40 peticiones inventadas (120 respuestas), la diferencia media fue 0,0100 con máximo 0,059 y 3 cambiadas en `w8a8`, y 0,0099 con máximo 0,076 y 5 cambiadas en `w8a8e`.

Velocidad con una petición cada vez y la tarjeta dedicada en exclusiva:

| Ejecución | 86 peticiones | Tokens por segundo | Mediana (<1.500 tokens) | Petición más larga (9.554 tokens) |
|---|---|---|---|---|
| HIP (Radeon AI PRO R9700) | 14,6 s | 15.052 | 40 ms | 648 ms |
| Vulkan (R9700) | 35,2 s | 6.245 | 92 ms | 1.561 ms |

Mediciones no realizadas: backends SYCL (Arc Pro B70), CUDA (RTX 4090), Vulkan (B70), Vulkan (RTX 4090) y Metal; precisión sobre preguntas con respuesta correcta conocida; contextos superiores a 9.554 tokens; benchmarks publicados del modelo original; peticiones fuera del tráfico propio.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 GB de pesos por fichero `d1q.safetensors`; memoria total no especificada.
- Aceleradores medidos: Radeon AI PRO R9700 con backend HIP y con Vulkan.
- Backends no medidos: SYCL (Arc Pro B70), CUDA (RTX 4090), Vulkan (B70 y RTX 4090) y Metal.
- CPU: soportado por el servidor, con productos enteros idénticos bit a bit a la simulación de Python (156 de 156 en la petición dorada).
- Opciones de despliegue: únicamente el Glint Decision Server (`gds`), disponible en `github.com/NeuralNotwerk/Glint-Decision-Server`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 14,6 s para 86 peticiones en HIP (15.052 tokens/s), mediana de 40 ms por petición de menos de 1.500 tokens y 648 ms para la de 9.554 tokens; en Vulkan, 35,2 s y 6.245 tokens/s, con 92 ms y 1.561 ms respectivamente.

## Comparativa con modelos similares

| Aspecto | `kev-0.8b-Glint-d1q` (`w8a8`) | `kev-0.8b` (original float32) | `Qwen/Qwen3.5-0.8B-Base` |
|---|---|---|---|
| Parámetros | 0,8B | 0,8B más adaptador LoRA de rango 16 y cabeza de punteros | 0,8B |
| Cuantización | Enteros de 8 bits en 156 lineales | Float32 | no disponible |
| Licencia | Apache 2.0 | no disponible en la ficha | no disponible |
| Formato | `d1q.safetensors` (1,0 GB por fichero) | no disponible | no disponible |
| Tarea | Decisión tipada (`noul`, `choice`, `score`) en Glint | Decisión tipada en Glint | Base de lenguaje |
| Rendimiento | 0,0086 de diferencia media y 1,1% de decisiones cambiadas frente al original en HIP | Referencia float32 | no disponible |

Comparativa frente a otros modelos de decisión cuantizados: no disponible, no se han encontrado alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona dentro del Glint Decision Server; fuera del servidor no es utilizable.
- Las decisiones próximas a un empate deben tratarse como no decididas en cualquier variante: 3 de las 16 respuestas con margen menor de 0,03 cambiaron en `w8a8` y 1 en `w8a8e`.
- El backend Vulkan sobre R9700 queda fuera de los límites de precisión del servidor (2,7% de decisiones cambiadas en `w8a8`, 1,5% en `w8a8e`).
- La simulación entera exacta queda fuera de los límites en ambos ficheros (1,5% de decisiones cambiadas).
- Dos ejecuciones correctas del mismo fichero difieren entre sí: en `w8a8`, diferencia media de 0,010 (132 respuestas, 3 decisiones); en `w8a8e`, 0,007 (2 decisiones).
- No hay datos de precisión sobre preguntas con respuesta correcta conocida; las métricas son de autonconsistencia frente al original, no de calidad absoluta.
- La pregunta `score` no aparecía en el tráfico real del autor; sus resultados provienen de peticiones inventadas.
- No se han medido los backends SYCL, CUDA, Vulkan (Arc Pro B70, RTX 4090) ni Metal, ni contextos superiores a 9.554 tokens, ni peticiones fuera del tráfico propio.
- Idiomas soportados no disponibles.
- No se han publicado benchmarks del modelo original.
- Aunque la licencia es Apache 2.0, el modelo base y el adaptador original tienen condiciones propias que conviene revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/kev-0.8b-Glint-d1q
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Base de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
