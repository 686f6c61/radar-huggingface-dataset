# prithivMLmods/CamVLM-8B-GGUF

## Resumen

CamVLM-8B-GGUF es la distribucion cuantizada en formato GGUF de CamVLM-8B, un modelo video-lenguaje de 8.000 millones de parametros (unos 9.000 millones contando el codificador visual) desarrollado por xiaozhang79 y publicado en septiembre de 2026 (arXiv:2609.06475). Esta pensado para comprension de video en vigilancia activa y control dinamico de camara: no solo describe lo que ve en un flujo de video, sino que razona sobre la escena y emite acciones de control de punto de vista (pan, tilt y zoom) mapeables a hardware PTZ real.

El modelo parte de Qwen/Qwen3-VL-8B-Instruct y se afina en dos etapas (SFT y aprendizaje por refuerzo) con los conjuntos xiaozhang79/CCTV-Anomaly (1.370 muestras) y xiaozhang79/CamTrack-53K (53.100 trayectorias de control de punto de vista). La version GGUF que nos ocupa la mantiene prithivMLmods y ofrece cuantizaciones de Q4_K_S a Q8_0, ademas de los ficheros mmproj para el proyector multimodal, lo que permite ejecutarlo con llama.cpp y llama-cli en equipos sin GPU de datacenter.

Su relevancia actual radica en que cubre una tarea poco frecuente en modelos abiertos: el bucle de percepcion-accion sobre video panoramico de 360 grados, con licencia Apache 2.0 y pesos descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3-VL-8B-Instruct) con codificador visual y proyector multimodal |
| Parametros totales | 8.190.735.360 (segun metadatos del Hub); aproximadamente 9B incluyendo el codificador visual segun la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S (4,8 GB), Q4_K_M (5,03 GB), Q5_K_S (5,72 GB), Q5_K_M (5,85 GB), Q6_K (6,73 GB), Q8_0 (8,71 GB); proyector mmproj en BF16 (1,16 GB) y Q8_0 (752 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); el modelo base se distribuye en 4 shards BF16 Safetensors (~17,5 GB) |

## Arquitectura y entrenamiento

CamVLM-8B es un modelo video-lenguaje construido sobre Qwen/Qwen3-VL-8B-Instruct, con un codificador visual acoplado mediante un proyector multimodal (en esta distribucion GGUF, los ficheros mmproj-bf16 y mmproj-q8_0). El entrenamiento se realizo en dos fases: primero un ajuste supervisado (SFT) y despues aprendizaje por refuerzo (RL), sobre dos conjuntos especificos del dominio de vigilancia: CCTV-Anomaly, con 1.370 muestras de anomalias en CCTV, y CamTrack-53K, con 53.100 trayectorias de control de punto de vista de camara.

La innovacion principal es el bucle activo de adquisicion de evidencia: el modelo observa un espacio panoramico de 360 grados, razona sobre el video y genera parametros de pan, tilt y zoom que se traducen a acciones de camara PTZ, de forma iterativa, hasta obtener evidencia visual suficiente para responder. La model card afirma resultados de estado del arte en codigo abierto en tres regimenes: vistas pasivas de fotograma completo, vistas pasivas locales simuladas y vistas activas dinamicas. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa de los datasets.

## Capacidades

- Comprension de video y generacion de texto a partir de flujos de video (pipeline video-text-to-text).
- Razonamiento sobre escenas de vigilancia CCTV, incluida la deteccion de anomalias.
- Control dinamico de camara: generacion de acciones de pan, tilt y zoom mapeables a hardware PTZ.
- Razonamiento iterativo de varios pasos sobre un espacio de observacion panoramico de 360 grados para adquirir evidencia visual.
- Capacidades de vision e imagen heredadas del modelo base Qwen3-VL-8B-Instruct (via ficheros mmproj).
- Conversacion multi-turno (tag conversational) en ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de grabaciones de CCTV para deteccion de anomalias: el modelo puede procesar flujos de video y describir eventos inusuales, apoyandose en el ajuste sobre CCTV-Anomaly para tareas de seguridad y auditoria.
- Operacion de camaras PTZ automatizada: a partir de una vista panoramica, el modelo emite parametros de pan, tilt y zoom que un controlador puede traducir a comandos de hardware, permitiendo barridos y acercamientos guiados por el contenido.
- Vigilancia activa con adquisicion de evidencia: en lugar de analizar un fotograma fijo, el modelo itera sobre el espacio de 360 grados hasta obtener la vista que confirma o descarta un evento, util en monitorizacion de recintos industriales.
- Revision de incidentes en transporte y espacios publicos: dado un video de camara fija o movil, generar informes textuales de lo ocurrido y localizar el instante y la zona relevantes.
- Integracion en pipelines de llama.cpp para despliegue en el borde: las cuantizaciones Q4_K_M y Q4_K_S (5,03 GB y 4,8 GB) permiten ejecutar el modelo en equipos con GPU de consumo junto a la camara, sin depender de la nube.
- Asistencia a operadores de seguridad: conversacion multi-turno en ingles donde el operador pregunta por zonas concretas y el modelo responde describiendo el contenido y proponiendo movimientos de camara.
- Prototipado de investigacion en video-lenguaje activo: la disponibilidad de pesos GGUF y del codigo de evaluacion xiaozhang79/CamVLM facilita reproducir y extender experimentos de vision activa.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card afirma de forma cualitativa resultados de estado del arte en codigo abierto en comprension de vigilancia en vistas pasivas de fotograma completo, vistas pasivas locales simuladas y vistas activas dinamicas, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de benchmarks de video.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB con Q4_K_M (5,03 GB) y 4,8 GB con Q4_K_S, mas el proyector multimodal (1,16 GB en BF16 o 752 MB en Q8_0) y el espacio de contexto y cache KV. Con Q8_0 se necesitan unos 8,7 GB para los pesos.
- GPU recomendadas: para cuantizaciones Q4 y Q5, GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); para Q6_K y Q8_0, GPU con 12-16 GB o superiores. En datacenter, A100 o H100 permiten ejecutar el checkpoint BF16 completo (~17,5 GB) con holgura.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_S, Q4_K_M y Q5_K_S en tarjetas de 8 GB o mas, sumando el proyector multimodal.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el modelo base admite transformers y text-generation-inference.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CamVLM-8B-GGUF | 8,19B (aprox. 9B con codificador visual) | No disponible | Video-lenguaje para vigilancia y control PTZ activo | Apache 2.0 | GGUF en Hugging Face; base en Safetensors |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible | Vision-lenguaje general | No disponible en la informacion proporcionada | Hugging Face |
| Modelos video-lenguaje abiertos de 7-9B (alternativas genericas) | 7-9B | No disponible | Comprension de video pasiva | Variable | No disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a tamano, enfoque y licencia. CamVLM-8B se diferencia de los modelos de vision-lenguaje generales por su ajuste especifico en CCTV y por la salida de acciones de control de camara.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El ajuste se realizo sobre datasets de dominio muy concreto (CCTV-Anomaly y CamTrack-53K), por lo que el rendimiento fuera de vigilancia y control de camara puede degradarse respecto al modelo base.
- Riesgo de alucinacion en descripciones de escenas y en la deteccion de anomalias: no se han publicado tasas de error ni evaluaciones independientes.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de videos largos.
- Las acciones PTZ generadas deben validarse antes de enviarse a hardware real; la model card no detalla limites de seguridad ni rangos mecanicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene sus propias condiciones que conviene revisar.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta, por lo que la cuantizacion no cuenta con validacion comunitaria extensa.
- El modelo base Safetensors se distribuye como checkpoint restringido (gated) segun la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/CamVLM-8B-GGUF
- Modelo base: https://huggingface.co/xiaozhang79/CamVLM-8B
- Dataset CCTV-Anomaly: https://huggingface.co/datasets/xiaozhang79/CCTV-Anomaly
- Dataset CamTrack-53K: https://huggingface.co/datasets/xiaozhang79/CamTrack-53K
- Paper: arXiv:2609.06475
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
