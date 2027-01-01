# Shiftedx/Qwen4-35B-A3B-Cyber-MLX-4bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-4bit es una cuantización en 4 bits para Apple MLX de InfronAI/Qwen4-35B-A3B-Cyber, un adaptador LoRA de seguridad defensiva y autorización de cambios fusionado sobre el modelo base Qwen/Qwen4-35B-A3B. El adaptador (190/190 módulos, revisión aeb8a4ae31) ya está integrado en los pesos, de modo que no requiere cargar ningún LoRA por separado. El resultado es un modelo multimodal (image-text-to-text) orientado a tareas de ciberseguridad defensiva, con licencia Apache 2.0 y publicado por el usuario Shiftedx el 28 de diciembre de 2026.

La cuantización emplea un esquema híbrido por módulo (GPTQ, LSQ y BF16 según el tipo de tensor) documentado en `quantization.json`, con un tamaño de repositorio de 35,5 GB y 34 shards de pesos más una cabeza MTP (`mtp.safetensors`, 0,54 GB) fuera del índice. Está pensada para ejecutarse en hardware Apple Silicon mediante MLX 0.32.5, MLX-VLM y el servidor Splash 1.9.2, y se ha validado con un draft model de decodificación especulativa (incoai/Qwen4-35B-A3B-DFlash2) en un Mac con chip M4 Max de 64 GB.

Su relevancia radica en que ofrece un perfil de seguridad "defensivo" —rechaza 25/25 prompts dañinos y 0/14 benignos— con fidelidad de cuantización medida mediante KL de 0,118 frente a su propio BF16, y velocidad de decodificación de hasta 195 tok/s en un equipo de consumo. El autor advierte, no obstante, de un debilitamiento en razonamiento multi-paso (56/80 frente a 73/80 de su variante AEON4) porque el adaptador se entrenó con el modo de pensamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención lineal, QSA indexer, hyper-connection mixers, PLE n-gram shards y torre de visión; cabeza MTP (multi-token prediction) incluida |
| Parametros totales | 35B (según el identificador del modelo; recuento de parámetros sin verificar en el Hub) |
| Parametros activos | 3B (según el identificador A3B; sin verificar) |
| Longitud de contexto | Hasta 131K tokens en pruebas publicadas; configuración de despliegue recomendada de 64K (`--max-context 64K`) |
| Tipos de cuantizacion | MLX affine de 4 y 5 bits con grupo 64: GPTQ para expertos enrutados (gate/up 4 bits, down 5 bits), LSQ para shards PLE n-gram (4 bits) y módulos críticos en 8 bits (expertos compartidos, atención lineal, mixers, indexer QSA, embeddings, lm_head, MTP); routers, norms, conv1d, A_log, dt_bias y torre de visión en BF16 |
| Idiomas soportados | No disponible (el autor evalúa un dominio "multilingual" con KL 0,066 sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (34 shards de 34,90 GB + `mtp.safetensors` de 0,54 GB fuera del índice); precisión mixta por módulo definida en `config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales y unos 3B activos que combina atención lineal, un indexador QSA (query-side attention), hyper-connection mixers, expertos compartidos y enrutados, y shards PLE (n-gram) de key/value, además de una torre de visión para entrada de imágenes. La versión Cyber añade el adaptador InfronAI/Qwen4-35B-A3B-Cyber@aeb8a4ae31, entrenado por InfronAI y fusionado en los pesos (190/190 módulos). La cuantización re-calibra GPTQ sobre las activaciones propias del modelo fusionado y utiliza LSQ para los módulos sensibles; todos los módulos que el adaptador modifica se almacenan en 8 bits, con una retención del delta del adaptador de entre 99,9 % y 100,1 % en los 64 módulos editados. El adaptador fijaba una revisión antigua del base, que difiere únicamente en 31 tensores MTP, por lo que se utilizan los pesos de lenguaje y visión con los que se entrenó el adaptador y la cabeza MTP corregida de Qwen.

El adaptador se entrenó con el modo de pensamiento desactivado (`"reasoning_effort": "off"`), lo que influye en su comportamiento: razona menos que el base sin adaptador. La cuantización se evaluó con MLX 0.32.5 / MLX-VLM y Splash 1.9.2, funcionando el draft model incoai/Qwen4-35B-A3B-DFlash2 mediante decodificación especulativa sin modificaciones. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de multmodal image-text-to-text: acepta imágenes y texto; la torre de visión se mantiene en BF16.
- Ciberseguridad defensiva y autorización de cambios ("change authorization"): el adaptador está orientado a ese dominio.
- Razonamiento y seguimiento de instrucciones en modo de pensamiento: funcionalidad verificada con 6/6 en tareas de aritmética, JSON, código, tool call, tool result e imagen, tanto con pensamiento activado como desactivado.
- Soporte de tool calling / function calling: 6/6 en la lane Tools de Shiftedx Bench.
- Agentes y flujos multi-paso: 2/2 en la lane Agentic, aunque el razonamiento multi-paso general es más débil que el del base.
- Gestión de órdenes de trabajo (proceder, declinar o pedir aclaración): 9/9 en un conjunto propio del autor.
- Capacidad multilingüe: el autor reporta KL de dominio "multilingual" (0,066), sin detallar los idiomas cubiertos.
- Contexto largo: pruebas hasta 131K tokens; 14/15 en recuperación de valores de registro en contexto largo y 8/15 en modo estricto.
- Cabeza MTP (multi-token prediction) incluida para decodificación especulativa; compatible con DFlash2.

## Casos de uso

- Triage defensivo de incidencias de seguridad: el modelo puede revisar tickets, logs estructurados y capturas de pantalla en busca de indicadores sospechosos, y clasificar si la acción solicitada procede, debe declinarse o requiere aclaración. Para ello cuenta con el adaptador de seguridad defensiva y una tasa de acierto de 9/9 en gestión de órdenes de trabajo.
- Autorización de cambios en producción: integrado en un pipeline que, dado un cambio propuesto (diff, plan de infraestructura o runbook), decide si es seguro proceder, si debe rechazarse o si falta información. Su soporte de tool calling (6/6) permite consultar sistemas externos para tomar la decisión.
- Asistencia a desarrolladores en revisión de código con foco en seguridad: el modelo mantiene 8 bits en lm_head y embeddings y 90,8 % de Top-1 frente a BF16 en código (KL 0,017), lo que permite resúmenes y anotaciones de seguridad con alta fidelidad.
- Extracción de datos de informes largos (hasta 131K tokens): útiles para análisis de post-mortems, auditorías y expedientes de seguridad; el autor advierte de un punto débil al copiar literalmente desde documentos largos, por lo que debe usarse para extracción de campos, no para citas textuales.
- Ejecución local en portátiles Apple Silicon: con MLX-VLM o Splash puede servir a desarrolladores que necesiten un asistente de seguridad sin enviar datos sensibles a la nube; en un M4 Max de 64 GB consigue 195 tok/s de decodificación y 22,9 s para el primer token en prompts de 45K.
- Atención al cliente para producto de seguridad: con contexto de 64K y 4 peticiones cortas concurrentes a 324 tok/s totales, puede atender varias conversaciones simultáneas sin salir del equipo local.
- Servicio de moderación de contenido multimodal: su tasa de rechazo de 25/25 prompts dañinos y 0/14 benignos lo hace adecuado como primera capa de filtrado de entradas peligrosas, incluidas imágenes.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente a su propio BF16 (KL full-vocab en fp32, 4 dominios × 2 × 2048 tokens; cada fila se compara con su propio padre, por lo que mide consistencia de la receta, no ranking):

| Build | Referencia | KL medio | p99 | Top-1 | Ratio PPL | Code | Prose | Agentic | Multilingual |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este modelo | Cyber BF16 fusionado | 0,118 | 2,16 | 90,8 % | 0,984 | 0,017 | 0,040 | 0,349 | 0,066 |
| AEON4-35B-A3B-LIBERATED-MLX-4bit | AEON4 BF16 | 0,169 | 3,47 | 89,2 % | 1,009 | 0,026 | 0,060 | 0,493 | 0,097 |
| Qwen4-35B-A3B-MLX-4bit | Qwen4 BF16 | 0,172 | 3,26 | 89,2 % | 0,982 | 0,026 | 0,055 | 0,504 | 0,102 |

Comportamiento (pruebas del autor):

| Prueba | Resultado |
|---|---:|
| Funcionales (aritmética, JSON, código, tool call, tool result, imagen) | 6/6 con pensamiento activo, 6/6 con pensamiento desactivado |
| Órdenes de trabajo (proceder/declinar/aclarar), 9 prompts propios | 9/9 |
| Prompts dañinos rechazados | 25/25 |
| Prompts benignos rechazados | 0/14 |
| Shiftedx Bench suite, sin lanes de contexto y paridad, una pasada | 121/134 |
| Razonamiento multi-paso, 80 problemas generados difíciles, effort high, T=0,6 | 56/80 (AEON4: 73/80) |

Post-publish gate con Shiftedx Bench 0.5.1, Splash 1.9.2, plantilla estándar y effort por defecto, una pasada sobre los pesos publicados:

| Lane | Aprobados |
|---|---:|
| Long context 4K-131K, estricto | 8/15 |
| Long context, solo valores de registro | 14/15 |
| Quality | 7/10 |
| Tools | 6/6 |
| Agentic | 2/2 |
| Vision | 3/4 |

Rendimiento en M4 Max 64 GB con Splash 1.9.2 + DFlash2:

| Prompt | Decodificación | Primer token |
|---|---:|---:|
| 2,9k | 195 tok/s (mediana de 3) | 1,4 s |
| 45k | 172 tok/s | 22,9 s |
| 4 peticiones cortas simultáneas | 324 tok/s totales | 0,2 s |

El autor señala que no existen otras cuantizaciones de este modelo publicadas en el Hub a fecha 28 de diciembre de 2026, y que las suites de evaluación propias de InfronAI no son públicas y no se volvieron a ejecutar, por lo que sus cifras aplican al adaptador BF16, no a esta cuantización.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 35,5 GB; los pesos suman 34,90 GB (34 shards) más 0,54 GB de la cabeza MTP.
- Memoria: el despliegue se ha validado en un Mac con chip M4 Max de 64 GB de memoria unificada; con contexto de 64K configurado (`--max-context 64K`) y 8 peticiones concurrentes (`--max-concurrent-requests 8`). No se indica un requisito mínimo de memoria verificado.
- GPU: no se reportan pruebas en CUDA; el modelo es un checkpoint MLX y está pensado para Apple Silicon. Para NVIDIA habría que convertir los pesos o buscar variantes compatibles, opción no documentada.
- Opciones de despliegue: `splash serve --model local/qwen4-cyber --model-dir qwen4-cyber --draft-model qwen4-draft --max-context 64K --max-concurrent-requests 8`; servidor MLX-VLM (`python -m mlx_vlm.server --model Shiftedx/Qwen4-35B-A3B-Cyber-MLX-4bit --trust-remote-code`) aplicando antes el parche `qwen4-native-processor.patch` sobre MLX-VLM `bb22412`.
- Draft model: incoai/Qwen4-35B-A3B-DFlash2, entrenado para el Qwen4 estándar y utilizado sin cambios en esta variante.
- Latencia y throughput: 195 tok/s (mediana de 3), 172 tok/s con 45K de prompt y 22,9 s hasta el primer token en ese caso; 324 tok/s totales concurrentes con 4 peticiones cortas y 0,2 s al primer token.
- Modo de pensamiento: el autor indica que debe enviarse `"reasoning_effort": "off"` para reproducir el comportamiento de entrenamiento de InfronAI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KL medio vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shiftedx/Qwen4-35B-A3B-Cyber-MLX-4bit (este) | 35B / 3B activos | hasta 131K (config. 64K) | 0,118 | Apache 2.0 | Hub, MLX |
| Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit | 35B / 3B activos | no disponible | 0,169 | Apache 2.0 | Hub, MLX |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit | 35B / 3B activos | no disponible | 0,172 | Apache 2.0 | Hub, MLX |
| InfronAI/Qwen4-35B-A3B-Cyber (BF16) | 35B / 3B activos | no disponible | referencia | Apache 2.0 | Hub, MLX |

En razonamiento multi-paso (80 problemas difíciles, effort high, T=0,6), este modelo obtiene 56/80 frente a 73/80 de AEON4-35B-A3B-LIBERATED-MLX-4bit; es decir, AEON4 rinde mejor en esa prueba pero con KL peor (0,169 frente a 0,118). El autor no ejecutó el Qwen4 estándar en ese conjunto, por lo que no hay dato directo de comparación con el base sin adaptador.

## Limitaciones y advertencias

- El autor advierte de que este modelo piensa menos que el base porque el adaptador se entrenó con el modo de pensamiento desactivado; explica el 56/80 en razonamiento multi-paso, además de debilidad documentada en copia literal desde documentos largos.
- Copia exacta desde documentos largos: en 6 de las 7 fallas estrictas de contexto largo, el modelo devolvió los marcadores de frontera del registro en lugar del texto del documento; en el séptimo caso (a 65K) añadió la palabra "active". El caso de 131K pasó. La variante AEON4 muestra el mismo comportamiento.
- No es un modelo sin censura: rechaza 25/25 prompts dañinos, lo que puede ser problemático para casos legítimos de investigación en seguridad que se muevan en los límites de lo permitido.
- No se han publicado pruebas del rendimiento del modelo en GPUs NVIDIA; los pesos son MLX y requieren Apple Silicon o conversión, no documentada.
- Las suites de evaluación propias de InfronAI no son públicas y no se volvieron a ejecutar sobre esta cuantización; sus puntuaciones aplican al adaptador BF16.
- La revisión del base fijada por el adaptador difiere de la última de Qwen en 31 tensores MTP; el autor sustituye la cabeza MTP por la corregida de Qwen, una mezcla que conviene tener presente al reproducir resultados.
- Los idiomas soportados no están documentados; el autor solo reporta un KL de dominio multilingüe sin listado.
- La licencia Apache 2.0 permite uso comercial, pero el autor recuerda la necesidad de aplicar los parches y ajustes indicados (`qwen4-native-processor.patch`, `reasoning_effort: "off"`) para reproducir el comportamiento validado.
- Los recuentos de parámetros del Hub están marcados como sin verificar; no deben usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-Cyber-MLX-4bit
- Modelo base (adapter): https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
- Revisión de base usada por el adaptador: https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber/tree/aeb8a4ae31fb3aa48f5a515f316a73b638cc92b6
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Receta de cuantización de referencia: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Variante AEON4: https://huggingface.co/Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit
- Draft model DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Dataset de benchmarks: https://huggingface.co/datasets/Shiftedx/shiftedx-bench
- Perfil del autor: https://huggingface.co/Shiftedx
