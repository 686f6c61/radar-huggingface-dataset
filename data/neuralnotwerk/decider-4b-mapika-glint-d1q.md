# NeuralNotwerk/decider-4b-mapika-Glint-d1q

## Resumen

decider-4b-mapika-Glint-d1q es una conversión cuantizada a 8 bits en formato `d1q` del modelo Mapika/decider-4b (versión 4b-v2.1), publicada por NeuralNotwerk para su uso exclusivo con el Glint Decision Server (`gds`). Se trata de un modelo de decisión especializado en responder preguntas tipadas (`noul` —sí/no—, `choice` —elección entre opciones— y `score` —puntuación—) sobre un estado dado, en lugar de generar texto libre.

La relevancia de esta publicación es doble: por un lado, demuestra una pipeline de cuantización entera (W8A8) resuelta con GPTQ sobre estadísticas de activación de peticiones reales en lugar de redondeo directo; por otro, está orientada a hardware de matrices enteras de Intel, AMD y NVIDIA (o CPU), con ejecución restringida al servidor Glint. Es un modelo de nicho para sistemas de clasificación y decisión deterministas, no para generación abierta.

La versión publicada es solo texto: la torre de visión del modelo original (`vision/`) quedó fuera del artefacto. El repositorio ocupa 9,7 GB e incluye dos checkpoints `d1q.safetensors` (4,9 GB cada uno) con el tokenizador y los ficheros de configuración que lee `gds`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas gated-delta-net y atención (32 capas) |
| Parametros totales | no disponible (el nombre indica 4B; el detalle no consta en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entero 8 bits pesos x 8 bits activaciones (W8A8), en formato `d1q`; dos variantes: `w8a8` y `w8a8e` (modelo ecualizado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con extensión `d1q` (`decider-4b-mapika-w8a8.d1q.safetensors`, `decider-4b-mapika-w8a8e.d1q.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `Mapika/decider-4b` (revisión `585473dec4fa93f0325c2bf02dda7273b61f44c1`, versión 4b-v2.1) tiene 32 capas con bloques híbridos: proyecciones de gated-delta-net y de atención junto con matrices feed-forward. En esta conversión se recodifican 200 matrices del tronco (almacenadas como 208 lineales enteras) en códigos de 8 bits. Permanecen en coma flotante el embedding (que es también la matriz de salida), las normalizaciones, la convolución, compuertas, recurrencia y norm de salida de la gated-delta-net, y los productos de atención.

Cada código se obtuvo mediante GPTQ contra estadísticas de activación extraídas de 248 peticiones de decisión reales (711 preguntas, 321.350 tokens); ningún peso se cuantizó por redondeo. La variante `w8a8e` parte de un modelo ecualizado. No se indica en la información disponible si el modelo base recibió RLHF, DPO o alguna fase de ajuste por preferencias.

## Capacidades

- Clasificación y decisión tipada: respuestas `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación numérica) sobre un estado de entrada.
- Salida con temperatura configurable para las respuestas `noul`; el original fija 0,05 y documenta 2,795 como valor calibrado (`noul_temperature_note` en `release/decider_config.json`). Esta conversión conserva 0,05.
- Ejecución sobre matriz entera en tarjetas Intel, AMD y NVIDIA (SYCL, HIP, CUDA, Vulkan) o en CPU.
- Procesamiento de peticiones de más de 250 tokens de media: el conjunto de evaluación manejó 219.829 tokens en 251 respuestas.
- Capacidades multilingües: no disponible.
- Capacidad de visión: excluida explícitamente en esta publicación (solo texto).
- Generación de texto libre, tool calling y agentes: no disponibles; el modelo solo funciona bajo el servidor Glint Decision Server.

## Casos de uso

- Enrutamiento de decisiones binarias en un pipeline existente: el modelo responde preguntas `noul` sobre un estado y devuelve una probabilidad, útil para decidir si un registro cumple una condición antes de continuar un flujo.
- Sistemas de recomendación o selección entre candidatos: con la respuesta `choice`, sirve para escoger una opción entre un conjunto explícito, por ejemplo uno de varios modelos candidatos en un router de modelos.
- Banderas de estado y salud de sistema: la respuesta `score` permite puntuar un estado numéricamente, lo que encaja en monitorización donde la salida debe ser un escalar comparable contra umbrales.
- Evaluación de riesgos o moderación en lote: como las peticiones de calibración rondaban los 450 tokens de media, el modelo es apto para clasificar formularios, incidencias o comentarios enviados en lotes a `gds` sin agente ni instrucciones de lenguaje natural.
- Despliegue en infrastructura sin GPU: el servidor puede ejecutar la versión `w8a8` en CPU (se probó con EPYC 7532, 16 hilos), adecuado para entornos de decisión de baja latencia donde no hay acelerador disponible.
- Uso en hardware de matriz entera heterogéneo: al tener rutas SYCL (Arc Pro B70), HIP (Radeon AI PRO R9700), CUDA (RTX 4090) y Vulkan, encaja en flotas con tarjetas variadas donde se prefiera un único artefacto para todas.
- Migración de un modelo de decisión a producción con memoria reducida: los checkpoints de 4,9 GB sustituyen al modelo en float32 cuando la memoria es limitada, aceptando una deriva de decisiones de entre el 0,4 % y el 2,0 % según dispositivo.

## Benchmarks y rendimiento

Se evaluó frente al original en float32 con 82 peticiones retenidas de calibración (251 respuestas: 197 `noul` y 54 `choice`; 219.829 tokens). La métrica es la diferencia abs de salida y las decisiones cambiadas.

| Run | Diferencia media | Percentil 99 | Mayor | Decisiones cambiadas |
|---|---|---|---|---|
| SYCL (Arc Pro B70), `w8a8` | 0,0101 | 0,079 | 0,995 | 3 (1,2 %) fuera de límites |
| HIP (Radeon AI PRO R9700), `w8a8` | 0,0056 | 0,234 | 0,288 | 1 (0,4 %) fuera de límites |
| CUDA (RTX 4090), `w8a8` | 0,0105 | 0,081 | 0,988 | 3 (1,2 %) fuera de límites |
| Vulkan (B70), `w8a8` | 0,0135 | 0,360 | 0,995 | 3 (1,2 %) fuera de límites |
| Vulkan (R9700), `w8a8` | 0,0097 | 0,073 | 0,995 | 2 (0,8 %) fuera de límites |
| Vulkan (RTX 4090), `w8a8` | 0,0150 | 0,982 | 0,995 | 5 (2,0 %) fuera de límites |
| Simulación entera exacta (39 peticiones, 130 respuestas), `w8a8` | 0,0017 | 0,032 | 0,041 | 0 (0,0 %) |
| CPU (EPYC 7532, 16 hilos), sí/no T=2,795, `w8a8` | 0,0103 | 0,094 | 0,124 | 4 (1,6 %) fuera de límites |
| SYCL (B70), sí/no T=2,795, `w8a8` | 0,0086 | 0,067 | 0,079 | 3 (1,2 %) fuera de límites |
| HIP (R9700), sí/no T=2,795, `w8a8` | 0,0091 | 0,055 | 0,066 | 1 (0,4 %) |
| CUDA (RTX 4090), sí/no T=2,795, `w8a8` | 0,0084 | 0,063 | 0,081 | 3 (1,2 %) fuera de límites |
| Vulkan (B70), sí/no T=2,795, `w8a8` | 0,0095 | 0,076 | 0,093 | 3 (1,2 %) fuera de límites |
| Vulkan (R9700), sí/no T=2,795, `w8a8` | 0,0084 | 0,069 | 0,097 | 2 (0,8 %) fuera de límites |
| Vulkan (RTX 4090), sí/no T=2,795, `w8a8` | 0,0086 | 0,073 | 0,106 | 5 (2,0 %) fuera de límites |
| SYCL (B70), `w8a8e` | 0,0127 | 0,711 | 0,995 | 5 (2,0 %) fuera de límites |
| HIP (R9700), `w8a8e` | 0,0065 | 0,079 | 0,995 | 2 (0,8 %) fuera de límites |
| CUDA (RTX 4090), `w8a8e` | 0,0089 | 0,080 | 0,991 | 4 (1,6 %) fuera de límites |
| Vulkan (B70), `w8a8e` | 0,0060 | 0,037 | 0,994 | 3 (1,2 %) fuera de límites |
| Vulkan (R9700), `w8a8e` | 0,0069 | 0,050 | 0,995 | 2 (0,8 %) fuera de límites |
| Vulkan (RTX 4090), `w8a8e` | 0,0064 | 0,053 | 0,984 | 3 (1,2 %) fuera de límites |
| Simulación entera exacta (39 peticiones, 130 respuestas), `w8a8e` | 0,0080 | 0,446 | 0,449 | 1 (0,8 %) fuera de límites |
| CPU (EPYC 7532, 16 hilos), sí/no T=2,795, `w8a8e` | 0,0069 | 0,045 | 0,060 | 2 (0,8 %) |
| SYCL (B70), sí/no T=2,795, `w8a8e` | 0,0071 | 0,055 | 0,065 | 5 (2,0 %) fuera de límites |
| HIP (R9700), sí/no T=2,795, `w8a8e` | 0,0071 | 0,055 | 0,079 | 2 (0,8 %) |
| CUDA (RTX 4090), sí/no T=2,795, `w8a8e` | 0,0071 | 0,042 | 0,049 | 4 (1,6 %) fuera de límites |
| Vulkan (B70), sí/no T=2,795, `w8a8e` | 0,0069 | 0,053 | 0,084 | 3 (1,2 %) |
| Vulkan (R9700), sí/no T=2,795, `w8a8e` | 0,0065 | 0,050 | 0,081 | 2 (0,8 %) |
| Vulkan (RTX 4090), sí/no T=2,795, `w8a8e` | 0,0072 | 0,044 | 0,063 | 3 (1,2 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint `w8a8` son 4,9 GB de pesos en disco; la model card no desglosa memoria efectiva en inferencia. Con un modelo tangible de ~4B y 8 bits, el consumo se situará en torno a los 5-7 GB, aunque no hay medida publicada.
- Tarjetas probadas por el autor: Intel Arc Pro B70 (SYCL), AMD Radeon AI PRO R9700 (HIP), NVIDIA RTX 4090 (CUDA) y también vía Vulkan en las tres.
- CPU: probado en AMD EPYC 7532 con 16 hilos, con la máquina no ociosa.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`); no se mencionan vLLM, llama.cpp, TGI, Ollama ni otros.
- Latencia y throughput: no disponibles; los únicos datos publicados son de precisión de salida, no de velocidad.
- El tamaño de 9,7 GB del repositorio refleja ambos checkpoints más los ficheros de configuración; el despliegue solo necesita uno de ellos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecución |
|---|---|---|---|---|---|
| decider-4b-mapika-Glint-d1q | ~4B (nombre) | no disponible | W8A8 `d1q` | Apache 2.0 | Solo Glint Decision Server |
| Mapika/decider-4b (original) | ~4B (nombre) | no disponible | float, incluida torre de visión | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor marca la precisión como insuficiente para decisiones: la mayoría de combinaciones de placa y formato quedan «fuera de límites» en percentil 99, mayor o diferencias medias; solo algunas filas (por ejemplo HIP con `w8a8` a T=2,795, o CPU con `w8a8e`) quedan dentro.
- La temperatura de `noul` decide cómo se leen los errores: a 0,05 casi todas las respuestas toman valores 0 o 1 y los empates próximos pueden disparar dif fs de 0,995; el autor documenta 2,795 como valor calibrado.
- Hay pérdida de capacidad: la torre de visión no está incluida, de modo que no procesa imágenes.
- Restricción de ejecución fuerte: solo funciona en Glint, lo que impide reutilizarlo en ecosistemas estándar (por ejemplo inferencia en Python o despliegues con vLLM).
- Licencia Apache 2.0, sin restricciones comerciales documentadas; heredera del modelo base, cuya licencia no aparece en la información disponible.
- Sesgos conocidos, idiomas soportados y contexto máximo no están documentados.
- La evaluación se realizó con pocas peticiones (82 retenidas, 39 en simulación exacta), por lo que las cifras tienen poca base estadística.
- No se documenta el número de tokens de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/decider-4b-mapika-Glint-d1q
- Modelo base: https://huggingface.co/Mapika/decider-4b
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
