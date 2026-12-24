# xiaozhang79/CamVLM-8B

## Resumen

CamVLM-8B es un modelo de vision-lenguaje especializado en videovigilancia (CCTV) desarrollado por xiaozhang79 mediante ajuste fino del modelo base Qwen/Qwen3-VL-8B-Instruct. Su tarea principal es la generacion de texto a partir de video y texto (pipeline video-text-to-text), orientada a la deteccion y descripcion de anomalias en grabaciones de camaras de vigilancia.

El modelo cuenta con 8.767.123.696 parametros en precision completa y se distribuye en formato safetensors con un tamano de repositorio de 17,5 GB. Ha sido entrenado sobre dos datasets especificos del autor: xiaozhang79/CCTV-Anomaly y xiaozhang79/CamTrack-53K, y dispone de un paper asociado (arxiv:2609.06475). El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo.

Su relevancia radica en cubrir un nicho poco atendido por los VLM generalistas: el analisis automatico de flujos de video de vigilancia para deteccion de anomalias y seguimiento de objetos. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque el acceso gated anade una friccion operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (vision-lenguaje sobre transformer, segun tags del Hub) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CamVLM-8B parte del modelo Qwen/Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje de la familia Qwen3-VL, y se publica con arquitectura identificada como qwen3_vl en los metadatos del Hub. El ajuste fino se ha realizado sobre dos datasets del autor: CCTV-Anomaly y CamTrack-53K, orientados a anomalias en circuitos cerrados de television y a seguimiento en camaras, respectivamente.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni sobre innovaciones tecnicas especificas del ajuste. El paper asociado (arxiv:2609.06475) probablemente documenta estos detalles, pero no se ha proporcionado su contenido. Tampoco se confirma si el modelo conserva las capacidades completas del base o si el ajuste las ha especializado hacia el dominio de videovigilancia.

## Capacidades

- Generacion de texto condicionada por video (video-text-to-text) y por texto.
- Analisis de secuencias de video de vigilancia (CCTV) para deteccion de anomalias.
- Seguimiento de objetos o personas en camaras (inferido del dataset CamTrack-53K).
- Descripcion textual de escenas de video.
- Capacidades heredadas del base Qwen3-VL-8B-Instruct (razonamiento, codigo, matematicas, vision general, tool calling): no confirmadas de forma explicita en la informacion disponible, por lo que deben validarse experimentalmente.
- Soporte multilingue: no disponible; los idiomas del modelo no estan declarados en el Hub.

## Casos de uso

- Deteccion de anomalias en videovigilancia urbana: el modelo analiza flujos de camaras y genera descripciones o alertas cuando identifica comportamientos anomalos, aprovechando el ajuste sobre CCTV-Anomaly.
- Auditoria retrospectiva de grabaciones: procesado de videos almacenados para identificar eventos de interes (intrusiones, caidas, aglomeraciones) y generar informes textuales.
- Seguimiento de objetos en camaras: uso del ajuste sobre CamTrack-53K para tareas de tracking asistido por descripcion textual.
- Control de aforo y flujo en comercios: analisis de videos de entrada y salida para estimar ocupacion y detectar patrones inusuales.
- Seguridad industrial: supervision de zonas peligrosas en naves y plantas, donde el modelo describe incidentes y genera alertas textuales para los operadores.
- Monitorizacion de aparcamientos: deteccion de incidencias (vehiculos mal estacionados, accesos no autorizados) con descripcion automatica de eventos.
- Sistemas de alerta con integracion de agentes: si se confirman las capacidades de tool calling del base Qwen3-VL, el modelo podria invocar funciones de notificacion o registro al detectar anomalias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,77 mil millones de parametros en fp16 el modelo requiere aproximadamente 17,5 GB de VRAM solo para los pesos, mas el overhead de KV cache y procesamiento de video. En cuantizacion de 8 bits se estima en torno a 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, dado que el modelo no declara cuantizaciones soportadas).
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16 con margen ajustado o para cuantizacion de 8 bits.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) en fp16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI o transformers para fp16; llama.cpp/Ollama si se generan pesos GGUF (no confirmado en el repo). El pipeline oficial en el Hub es video-text-to-text.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CamVLM-8B | 8,77B | no disponible | video-text-to-text (CCTV) | Apache 2.0 | Gated en HF |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible | VLM generalista | no disponible en la informacion | publico en HF |
| Modelos CCTV especializados | no disponible | no disponible | deteccion/descripcion de anomalias | no disponible | no disponible |

No se dispone de modelos comparables adicionales documentados en la informacion proporcionada. El propio base Qwen3-VL-8B-Instruct es la referencia natural: mismo tamano, pero sin especializacion en videovigilancia.

## Limitaciones y advertencias

- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar despliegues automatizados y CI/CD.
- No hay informacion publica sobre sesgos del dataset CCTV-Anomaly ni sobre tasas de falsos positivos/negativos en deteccion de anomalias.
- Riesgo de alucinacion propio de los VLM: el modelo puede describir eventos inexistentes en el video, algo critico en aplicaciones de seguridad.
- No se declaran idiomas soportados; el rendimiento multilingue es desconocido y debe validarse antes de uso en produccion.
- La especializacion en videovigilancia puede degradar capacidades generales del base Qwen3-VL-8B-Instruct; no confirmado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentacion sobre procedencia de datos pueden plantear dudas en auditorias de cumplimiento.
- El modelo fue creado en 2026-09-30 y tiene un historial muy limitado (35 descargas, 2 likes): la fiabilidad en produccion no esta contrastada por la comunidad.
- Requiere hardware grafico considerable para procesar video en tiempo real (>=17,5 GB en fp16).

## Enlaces

- Hugging Face: https://huggingface.co/xiaozhang79/CamVLM-8B
- Paper: https://arxiv.org/abs/2609.06475
- Dataset CCTV-Anomaly: https://huggingface.co/datasets/xiaozhang79/CCTV-Anomaly
- Dataset CamTrack-53K: https://huggingface.co/datasets/xiaozhang79/CamTrack-53K
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
