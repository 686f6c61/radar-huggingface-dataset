# rohanpatra/NemoChonk-Flash-422B-A24B-OBLITERATED-Pruned-306B-MXFP4-Basalt

## Resumen

NemoChonk-Flash-422B-A24B-OBLITERATED-Pruned-306B-MXFP4-Basalt es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el usuario rohanpatra como derivado de la familia NemoChonk-Flash de Mistral. Parte del modelo base OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED (422B de parámetros, 24B activos), al que se le han eliminado neuronas muertas y podadas en los expertos enrutados, reduciendo el total a 306B de pesos en un repositorio de 185,4 GB con cuantización MXFP4 en expertos y MXFP8 en capas densas.

El modelo conserva visión y la capa de borrador MTP (multi-token prediction), y se distribuye como paquete de la librería Basalt, requiriendo una versión parcheada de esa librería: las herramientas estándar (vLLM, llama.cpp, Transformers) no pueden cargarlo sin el parche incluido. Su relevancia radica en que demuestra que es posible podar un 27,5% de los pesos de un MoE de gran escala manteniendo capacidades de búsqueda web, razonamiento científico, visión y tool calling con pérdidas acotadas (la caída más notable, SimpleQA Verified, es de 1,6 puntos con búsqueda y 3,9 sin ella).

El modelo está "abliterado" (se han eliminado las direcciones de rechazo del modelo padre), por lo que carece de comportamientos de seguridad y produce respuestas sin filtros. La licencia es la Mistral 5 Ecosystem Open Weight License, de tipo "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con capa de borrador MTP y visión; experts enrutados en MXFP4 |
| Parametros totales | 306B (original 422B; 116,2B eliminados: 68,0B neuronas muertas y 48,2B podadas) |
| Parametros activos | 24B (denominación del modelo base; el recuento activo tras poda no está especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit a bit), MXFP8 (capas densas redondeadas desde BF16) |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Basalt pack (repo de 185,4 GB); librería basalt; requiere parche |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview, con expertos enrutados en MXFP4 (512 expertos por capa), visión y capa de borrador MTP. La cadena de derivación es: base de Mistral → abliteración por OBLITERATUS (direcciones de rechazo proyectadas fuera) → poda de neuronas y empaquetado MXFP4/MXFP8 en este repositorio. No se realizó ningún entrenamiento, fine-tuning, RL, destilación ni merge en las etapas de poda y empaquetado.

La poda eliminó 68,0B de pesos en neuronas muertas (pesos de entrada o salida ya a cero, 16,1%) y 48,2B de neuronas vive podadas (11,4%), en total un 27,5% de los 422B originales. Solo se cortaron neuronas ocultas dentro de los expertos enrutados; los 512 expertos por capa, la atención, los expertos compartidos, los routers, la visión y la capa MTP permanecen intactos. La selección de neuronas se basó en la contribución de cada una (peso de ruta × activación × norma de columna de salida, al cuadrado y normalizado por token) medida sobre decenas de miles de textos e imágenes y 4.615 transcripciones del padre con razonamiento, tool calls y búsquedas, agrupadas en 21 grupos protegidos (ciencia, visión, herramientas, búsqueda, código, idiomas, hechos comunes y raros, etc.). La pérdida media de actividad fue inferior al 0,7% en todos los grupos protegidos salvo coding (1,1%) y languages (2,3%).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (thinking) presente en las transcripciones del padre.
- Capacidades de visión: comprensión de imágenes, exámenes visuales (MMMU-Pro) y localización de elementos en pantalla para clic (ScreenSpot-Pro).
- Tool calling y function calling (evaluado en BFCL).
- Búsqueda web integrada y búsqueda multi-paso (FRAMES, SuperGPQA con búsqueda offline y web en vivo).
- Generación de código (MultiPL-E).
- Matemáticas y ciencia (Omni-MATH, GPQA, SuperGPQA).
- Resolución de puzles (KORBench) y seguimiento de instrucciones (IFBench).
- 512 expertos enrutados por capa con expertos compartidos y routers; capa de borrador MTP para decodificación multi-token.
- Comportamiento sin censura: las direcciones de rechazo se eliminaron en la abliteración del padre y la poda no reintrodujo ninguna conducta de seguridad.

## Casos de uso

- Búsqueda con razonamiento y verificación de fuentes: el modelo iguala a su padre en SuperGPQA, GPQA y FRAMES con búsqueda, por lo que es adecuado para pipelines de question answering científico con acceso a web o Wikipedia offline.
- Agentes con tool calling: soporta BFCL con un rendimiento casi idéntico al padre (76,2 frente a 76,5), lo que permite integrarlo en flujos de agentes multi-paso con búsqueda, ejecución de herramientas y transcripción del razonamiento.
- Automatización de interacción con interfaces (computer use / GUI agents): ScreenSpot-Pro (47,8) le permite localizar elementos en pantalla para clics; los puzles de KORBench (80,0) respaldan tareas de navegación estructurada.
- Comprensión de documentos visuales y exámenes: MMMU-Pro (83,7) lo hace viable para escenarios de evaluación de imágenes, gráficos y documentos técnicos.
- Generación de código asistida: MultiPL-E (68,7) lo capacita para generación y completado de código en múltiples lenguajes, integrándose en editores o pipelines de CI/CD.
- Investigación de temas raros o poco documentados: FRAMES (87,6) con búsqueda multi-paso lo hace útil para síntesis de información dispersa en web.
- Aplicaciones que requieren respuestas sin censura: dado que el padre fue abliterado y la poda no añadió seguridad, puede usarse en contextos donde se necesita evitar rechazos automatizados, con la cautela ética correspondiente.
- Razonamiento matemático: Omni-MATH (83,0) y SuperGPQA con búsqueda en vivo (77,0) lo hacen apto para tutoría o verificación de soluciones matemáticas.

## Benchmarks y rendimiento

Los resultados son subconjuntos evaluados con el harness propio del autor y no son comparables con leaderboards. Se reportan como porcentaje correcto con intervalos del 95% emparejando las mismas preguntas.

| Test | n | Parent | This model | Cambio (95%) |
|---|---:|---:|---:|---|
| **Con búsqueda** | | | | |
| SuperGPQA, preguntas nuevas | 600 | 73,3 | 74,2 | +0,8 (-1,5 a +3,2) |
| SuperGPQA, primer set | 398 | 72,9 | 71,6 | -1,3 (-4,3 a +1,8) |
| SuperGPQA, web en vivo | 196 | 75,0 | 77,0 | +2,0 (-1,5 a +5,6) |
| GPQA | 99 | 88,9 | 88,9 | 0,0 (-5,1 a +6,1) |
| FRAMES, búsqueda multipaso | 550 | 87,3 | 87,6 | +0,4 (-1,6 a +2,4) |
| SimpleQA Verified | 747 | 83,3 | 81,7 | -1,6 (-2,9 a -0,4) |
| **Habilidades** | | | | |
| MultiPL-E, código | 249 | 69,1 | 68,7 | -0,4 (-3,8 a +3,0) |
| BFCL, tool calling | 400 | 76,5 | 76,2 | -0,2 (-2,4 a +2,0) |
| ScreenSpot-Pro, clic | 745 | 48,9 | 47,8 | -1,1 (-3,1 a +0,9) |
| MMMU-Pro, exámenes con imagen | 369 | 85,1 | 83,7 | -1,4 (-3,8 a +1,1) |
| KORBench, puzles | 200 | 79,5 | 80,0 | +0,5 (-2,1 a +3,0) |
| Omni-MATH | 200 | 84,5 | 83,0 | -1,5 (-5,0 a +2,0) |
| IFBench, instrucciones | 150 | 77,3 | 77,3 | 0,0 |

La única pérdida claramente significativa es SimpleQA Verified: -1,6 puntos con búsqueda (-2,9 a -0,4) y -3,9 sin ella. El resto de diferencias quedan dentro de los intervalos del 95% o no muestran una caída clara.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 185 GB y, según la ficha del autor, funciona en un par de GPU de 24 GB + 12 GB junto con 192 GB de RAM del sistema (descarga de pesos a RAM/CPU con expertos offload). No se especifica una configuración de VRAM pura para carga completa.
- GPU recomendadas: par RTX 4090 (24 GB) + RTX 3060 (12 GB) con 192 GB de RAM, según el autor; no se indican datos para A100, H100 ni otras GPU de centro de datos.
- ¿Cabe en GPU de consumo? Sí, según la ficha, en el par 24 GB + 12 GB con 192 GB de RAM; no disponible el rendimiento para una sola tarjeta de consumo.
- Opciones de despliegue: Basalt (requiere versión parcheada, parche incluido en el repo). vLLM, llama.cpp y Transformers no pueden cargar el archivo tal cual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-OBLITERATED-Pruned-306B-MXFP4-Basalt | 306B (24B activos) | no disponible | Mistral 5 Ecosystem OWL | SimpleQA 81,7; SuperGPQA 74,2 con búsqueda; MMMU-Pro 83,7 | Basalt parcheado |
| OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED (padre) | 422B (24B activos) | no disponible | Mistral 5 Ecosystem OWL | SimpleQA 83,3; SuperGPQA 73,3; MMMU-Pro 85,1 | Basalt |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (abuelo) | 422B (24B activos) | no disponible | Mistral 5 Ecosystem OWL | no disponible (no evaluado con este harness) | Basalt |

La diferencia fundamental frente al padre es el tamaño (306B reducidos frente a 422B) con pérdidas mínimas en habilidades y una caída acotada en conocimiento factual de un solo salto. No se han proporcionado datos comparativos con modelos como DeepSeek-V3, Qwen3-235B o Llama-4 para esta categoría.

## Limitaciones y advertencias

- Modelo sin censura: el padre fue abliterado y la poda no añadió seguridad; no filtra respuestas ni rechaza peticiones sensibles.
- Conocimiento factual reducido: SimpleQA Verified baja 1,6 puntos con búsqueda y 3,9 sin ella; el autor advierte que "perder un hecho es aceptable, adivinar no", pero el riesgo de respuestas erróneas persiste.
- Requiere un Binro patcheado de Basalt: vLLM, llama.cpp y Transformers no cargan este archivo sin el parche; no hay soporte estándar.
- Riesgo de alucinación: el propio autor describe un corte equivalente sin protección de hechos raros que produjo 88 respuestas incorrectas en SimpleQA con búsqueda (frente a 74 del padre); este modelo da 76, pero el riesgo existe.
- Limitaciones de contexto e idioma: no se han publicado datos sobre longitud de contexto ni sobre idiomas soportados; la pérdida de actividad en la poda fue mayor en coding (1,1%) y languages (2,3%).
- Licencia "other" (Mistral 5 Ecosystem Open Weight License): las restricciones de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- Sin benchmark comparables con leaderboards: los datos provienen de un harness propio y no deben compararse directamente con puntuaciones de ranking.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica falta de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rohanpatra/NemoChonk-Flash-422B-A24B-OBLITERATED-Pruned-306B-MXFP4-Basalt
- Modelo base (padre): https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED
- Modelo de Mistral (abuelo): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de la librería Basalt: https://github.com/jesdga95/basalt
- Licencia: archivo LICENSE en el repositorio de Hugging Face (https://huggingface.co/rohanpatra/NemoChonk-Flash-422B-A24B-OBLITERATED-Pruned-306B-MXFP4-Basalt/blob/main/LICENSE)
