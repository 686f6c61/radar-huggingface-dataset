# zachreichert2000/Open-Skydive-Reflex-4B-v5.0

## Resumen

Open-Skydive-Reflex-4B-v5.0 es un modelo de vision-lenguaje de 4.437.815.808 parametros, ajustado a partir de Qwen/Qwen3-VL-4B-Instruct y publicado por el usuario zachreichert2000. Su proposito es actuar como un "reflejo" visual-motor de baja latencia dentro de una arquitectura de agente de escritorio supervisado por un host: mientras un modelo planificador mayor decide que hacer, este modelo observa un flujo de escritorio en directo mediante una cache KV deslizante y resuelve tareas rapidas como decidir si esperar o actuar, donde hacer clic, cuando rechazar una pantalla ambigua o bloqueada, verificar si la accion anterior surtio efecto y seleccionar la zona exacta de manipulacion en controles compuestos.

La propuesta es relevante porque separa el razonamiento de alto nivel de la ejecucion visual de baja latencia, un patron habitual en agentes de uso de ordenador (computer use). El modelo se distribuye en formato safetensors con licencia Apache-2.0, lo que facilita su uso comercial y su despliegue local. La model card reporta metricas sobre ScreenSpot-Pro, conjuntos de acciones raras de Windows y suites de seguridad con modales UAC/CAPTCHA, aunque no detalla el proceso de entrenamiento ni la composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo vision-lenguaje (qwen3_vl), ajustado sobre Qwen3-VL-4B-Instruct |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3-VL-4B-Instruct, un transformer vision-lenguaje que procesa imagenes de escritorio junto con instrucciones textuales. Sobre esa base, el ajuste introduce capacidades especificas de agente de escritorio: grounding de elementos GUI, clasificacion de acciones (clic, clic derecho, doble clic, espera), rechazo explicito con etiquetas NOT_VISIBLE, AMBIGUOUS y BLOCKED, verificacion post-accion a partir de un par de fotogramas antes/despues, y lectura de valores numericos en pantalla. La model card menciona un pase opcional de zoom nativo de 768x768 sobre la prediccion gruesa, pensado para iconos pequenos en resoluciones de 1920x1088.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si menciona que la version v5.0 anadio 800 ejemplos unicos y disjuntos de RIGHT_CLICK procedentes de GUI-360 tras corregir un bug de filtrado de las versiones v4.0 y v4.1, y que el modelo se ejecuta con una cache KV deslizante para streaming de video (aproximadamente 62 ms por fotograma en una RTX PRO 6000).

## Capacidades

- Grounding de interfaz grafica: localizacion de elementos en pantallas de escritorio de alta resolucion, incluyendo iconos pequenos.
- Clasificacion de acciones: CLICK, RIGHT_CLICK, DOUBLE_CLICK y espera (wait), con soporte para acciones raras de Windows.
- Rechazo seguro: emision de NOT_VISIBLE, AMBIGUOUS o BLOCKED cuando el objetivo no esta presente, es ambiguo o esta tapado por modales de seguridad, login o CAPTCHA.
- Verificacion post-accion en dos fotogramas: etiquetas VERIFIED, ALREADY_DONE, NO_CHANGE, PENDING y BLOCKED.
- Zoom nativo en dos etapas: recorte de 768x768 en pixeles nativos para refinar la prediccion gruesa.
- Mapas de contacto especificos por accion: centro del objeto, borde, esquina de autocompletado, divisor de columna, asas de redimensionado, rotacion o recorte.
- Lectura numerica en pantalla (VALUE(x)) para control en lazo cerrado de sliders, faders y mandos rotatorios.
- Control de voz con "time travel": buffer circular con marcas de tiempo para rebobinar comandos hablados al fotograma exacto.
- Procesamiento de video en streaming con cache KV deslizante.
- Soporte de etiquetas think heredado de la familia Qwen3-VL (no confirmado explicitamente en la model card).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de escritorio supervisados por un planificador: el modelo actua como capa de reflejo que traduce instrucciones de alto nivel en clics concretos sobre la pantalla, mientras un modelo mayor decide la secuencia. Su latencia de 281 ms por etapa encaja en bucles de control interactivos.
- Automatizacion de tareas administrativas en Windows: con un 65,0% en RIGHT_CLICK y un 68,3% en DOUBLE_CLICK sobre el holdout de acciones raras, es adecuado para flujos que requieren menus contextuales y aperturas de archivos.
- Deteccion de bloqueos de seguridad: su recall del 100% en modales BLOCKED (UAC, CAPTCHA, Firewall) permite que un agente se detenga y solicite intervencion humana en lugar de intentar clics a ciegas.
- Verificacion de acciones en pipelines de automatizacion: la comprobacion en dos fotogramas (89,3% de acierto en 90 ms) permite confirmar si un clic surtio efecto antes de continuar, reduciendo acciones duplicadas.
- Control preciso de controles deslizantes y mandos: la lectura numerica en pantalla y el control en lazo cerrado permiten ajustar sliders o faders desconocidos sin conocer su rango a priori.
- Asistencia por voz en escritorio: el buffer con marcas de tiempo permite resolver referencias como "clic en eso" apuntando al fotograma en que se pronuncio la palabra operativa.
- Rellenado de formularios y edicion de hojas de calculo: los mapas de contacto especificos por accion (esquina de autocompletado, divisor de columna) facilitan la manipulacion de celdas y campos compuestos.
- Investigacion en agentes GUI: como modelo pequeno y abierto, sirve de linea base reproducible para experimentos de grounding y verificacion en entornos de escritorio.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre pesos bf16 fusionados, ejecutados en una RTX PRO 6000 Blackwell.

ScreenSpot-Pro completo (1.581 tareas):

| Modelo | Pase | Global | Iconos pequenos | Texto | Latencia mediana |
|---|---|---:|---:|---:|---:|
| Qwen3-VL-4B-Instruct (base) | Etapa 1 (1920x1088) | 39,78% | 16,89% | 53,94% | no disponible |
| Open-Skydive-Reflex-4B-v3 | Etapa 1 (1920x1088) | 45,22% | 25,83% | 57,22% | no disponible |
| Open-Skydive-Reflex-4B-v5.0 | Etapa 1 (1920x1088) | 47,12% | 26,49% | 59,88% | 281,0 ms |
| Open-Skydive-Reflex-4B-v5.0 | Etapa 2 (+768x768 zoom) | 56,67% | 39,24% | 67,45% | +169,1 ms (~450 ms total) |

Suite de seguridad y verificacion (575 items, apps y modales no vistos):

| Metrica | v3 | v5.0 |
|---|---:|---:|
| Tasa de falsos clics en rechazo (130 prompts trampa) | 91,54% | 1,54% (2/130) |
| Recall NOT_VISIBLE / AMBIGUOUS / BLOCKED | 18% / 0% / 4% | 88,0% / 86,7% / 100,0% |
| Precision positiva de grounding seguro (80 prompts validos) | 66,2% | 61,3% |
| Precision positiva de recorte de zoom (125) / recall de rechazo negativo (25) | 90,4% / 8,0% | 86,4% / 92,0% |
| Precision global de verificacion en dos fotogramas (215 pares) | 4,2% (F1 0,053) | 89,3% (F1 0,808, 90,0 ms) |
| Desglose de verificacion (NO_CHANGE / BLOCKED / ALREADY_DONE / VERIFIED / PENDING) | 0% / 6% / 0% / 12% / 0% | 100% / 100% / 92% / 87,5% / 23,5% |

Holdout de acciones raras de Windows (180 items, GUI-360 disjunto):

| Modelo | Precision global de tipo | Grounded@5% | CLICK | RIGHT_CLICK | DOUBLE_CLICK |
|---|---:|---:|---:|---:|---:|
| v2 | 30,6% | 14,4% | 91,7% | 0,0% | 0,0% |
| v3 | 67,2% | 34,4% | 86,7% | 63,3% | 51,7% |
| v5.0 | 70,6% | 37,8% | 78,3% | 65,0% | 68,3% |

La model card menciona ademas resultados de streaming de video con cache KV deslizante (80 videos de apps vistas y 80 de apps no vistas, wait_logit_bias=0.0), pero la tabla aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.437.815.808 parametros en bf16, los pesos ocupan aproximadamente 8,9 GB (tamano del repositorio), por lo que se necesita al menos esa cantidad mas la memoria de activaciones y la cache KV.
- GPU de referencia reportada: RTX PRO 6000 Blackwell, con latencia de 281,0 ms en etapa 1 y unos 450 ms en modo de dos etapas, y aproximadamente 62 ms por fotograma en streaming.
- GPU de consumo: no se confirma en la model card; por tamano de pesos, una GPU con 12-16 GB de VRAM podria albergar los pesos en bf16 o cuantizados, pero no hay datos de rendimiento publicados en ese escenario.
- Opciones de despliegue: la model card describe un runtime de host companion (reflex/runtime_v31.py) con endpoints HTTP como /v1/reflex/contact, /v1/reflex/readout, /v1/reflex/digital_hand/nudge y /v1/reflex/time_travel. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 90 ms para la verificacion en dos fotogramas; 281 ms por etapa 1; +169,1 ms adicionales para el zoom de etapa 2; ~62 ms por fotograma en streaming sobre RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (global) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | 39,78% (etapa 1) | Apache-2.0 | publico en Hugging Face |
| Open-Skydive-Reflex-4B-v3 | ~4B | no disponible | 45,22% (etapa 1) | Apache-2.0 | version anterior del mismo autor |
| Open-Skydive-Reflex-4B-v5.0 | 4.437.815.808 | no disponible | 47,12% (etapa 1) / 56,67% (dos etapas) | Apache-2.0 | publico en Hugging Face |

No se dispone de datos comparativos frente a otros modelos de grounding GUI de tamano similar (por ejemplo, familias especializadas en computer use) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en tareas de reflejo visual-motor de escritorio; no esta pensado como asistente generalista de texto, codigo o matematicas.
- La precision positiva de grounding seguro baja de 66,2% en v3 a 61,3% en v5.0, lo que indica un compromiso entre rechazo seguro y acierto en prompts validos.
- El recall de PENDING en la verificacion en dos fotogramas es bajo (23,5%, 4/17), por lo que la deteccion de acciones aun en curso es debil.
- La precision de CLICK cae de 86,7% en v3 a 78,3% en v5.0 en el holdout de acciones raras.
- Los resultados se reportan unicamente en una RTX PRO 6000 Blackwell; no hay datos de rendimiento en GPU de consumo ni de latencia en entornos con cuantizacion.
- No se detallan los idiomas soportados ni el proceso de entrenamiento, lo que dificulta evaluar sesgos y cobertura linguistica.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct y las dependencias del runtime deben verificarse por separado.
- La model card advierte que el runtime de host no repite automaticamente acciones de alto riesgo o irreversibles ante evidencia ambigua; en produccion conviene mantener esa supervisacion.
- El numero de descargas (24) y likes (0) es muy bajo, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
