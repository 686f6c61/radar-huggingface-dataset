# TDV/anti-deepfake-dinov3-vit-pruned

## Resumen

El modelo `TDV/anti-deepfake-dinov3-vit-pruned` es un conjunto de artefactos de deteccion de deepfakes desarrollado por TDV, construido sobre el backbone Meta DINOv3 ViT-S/16 Plus A1. No se trata de un modelo generativo, sino de un clasificador binario forense (real frente a falso) afinado a partir de un Vision Transformer de 28,69 millones de parametros, con MLP de tipo SwiGLU y atencion SDPA de 6 cabezas en 12 bloques. El repositorio recoge el experimento EXP-05, centrado en poda estructurada fisica mediante el criterio de Taylor de primer orden, barriendo ratios del 5 % al 90 %.

La relevancia del artefacto reside en que ofrece una escalera de despliegue de tres niveles preinscritos que equilibran precision forense y coste computacional: desde un modelo casi sin perdida (poda del 20 %) hasta un cribador ultraligero (poda del 60 %). Todos los checkpoints se empaquetan en formato de solo inferencia, con pesos EMA preferidos y umbrales calibrados en validacion (`tau_youden` y `tau_fpr_1pct`), lo que facilita su integracion en produccion.

El modelo se publica bajo licencia MIT y esta pensado para tareas de moderacion de contenido, verificacion de autenticidad de imagenes y pipelines de analisis forense. La evaluacion se ha disenado con separacion estricta de conjuntos (validacion de 6.000 imagenes y test ciego de 21.446, con 18.692 estrictamente disjuntas a nivel de video) para evitar fugas de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-S/16 Plus A1), MLP SwiGLU, atencion SDPA de 6 cabezas, 12 bloques, `embed_dim=384` |
| Parametros totales | 28,69 M (baseline sin podar); 22,94 M en la variante de poda del 20 %; 17,23 M en la del 40 %; 11,48 M en la del 60 % |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no se especifica resolucion de entrada mas alla del patch de 16) |
| Tipos de cuantizacion | No se documentan cuantizaciones explicitas; se ofrecen pesos en FP32 y FP16 |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`weights_only=True`), con `arch_config` y umbrales calibrados incluidos; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Meta DINOv3 ViT-S/16 Plus A1, un transformer de vision con 12 bloques, dimension de embedding de 384, atencion de 6 cabezas y MLP con activacion SwiGLU. Sobre este backbone se realiza un afinado para clasificacion binaria de deepfakes y, posteriormente, una poda estructurada fisica mediante el criterio de Taylor de primer orden. La poda opera a nivel de bloque: recorta canales ocultos del SwiGLU (redondeados a multiplos de 8 con suelo de 64), elimina cabezas de atencion completas (con `head_dim=64` y suelo de una cabeza por bloque) y preserva el flujo residual con `embed_dim=384`.

El proceso de seleccion se ancla a un conjunto de validacion estratificado de 6.000 imagenes frente al control sin podar afinado (`prune_baseline_ft_0pct`), mientras que el test ciego se mantiene estrictamente separado. El test balanceado comprende 21.446 imagenes, de las cuales 18.692 son estrictamente disjuntas a nivel de video, cubriendo 38 metodos de falsificacion mas imagenes reales. Los checkpoints se empaquetan en formato de solo inferencia, con pesos EMA preferidos y estado de optimizador, scheduler y RNG eliminado. No se detalla en la informacion disponible el volumen exacto de tokens ni la composicion completa del dataset de entrenamiento, mas alla de la mencion a WeakFix v3 en el control de afinado.

## Capacidades

- Clasificacion binaria de imagenes como reales o falsas (deteccion de deepfakes) con puntuacion de probabilidad y umbrales calibrados (`tau_youden`, `tau_fpr_1pct`).
- Deteccion forense sobre 38 metodos de falsificacion distintos, segun la composicion del test ciego.
- Evaluacion robusta a nivel de video (conjunto disjunto de 18.692 imagenes), lo que sugiere capacidad de generalizacion entre fotogramas de un mismo video.
- Salidas con metricas de calibracion (TPA y SPA) orientadas a control de falsos positivos en produccion.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador de vision, no un modelo de lenguaje.
- No dispone de capacidades multilingues, de agente ni de modo thinking.
- Variantes podadas con distintos compromisos precision-coste, seleccionables segun el tier de despliegue.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar imagenes subidas por usuarios como reales o generadas, usando la variante de poda del 20 % para mantener una precision forense casi sin perdida (99,43 % de exactitud en test ciego) con un coste reducido.
- Verificacion de autenticidad en medios de comunicacion: integrado en un pipeline de revision previa a publicacion, permite descartar imagenes sinteticas antes de la validacion humana, apoyandose en los umbrales calibrados para limitar falsos positivos.
- Cribador ultraligero en el borde: la variante de poda del 60 % (11,48 M de parametros, 21,98 MB en FP16) puede ejecutarse en dispositivos con recursos limitados para un primer filtrado masivo antes de un analisis mas profundo.
- Analisis forense por lotes: procesar grandes volumenes de imagenes de un caso con la variante del 40 % (17,23 M de parametros) para obtener un primer conjunto de candidatas sospechosas, revisadas despues manualmente.
- Deteccion en tiempo casi real sobre video: con rendimientos medidos de hasta 3.378 FPS en L4 (variante del 90 %) o 1.686 FPS en la del 40 %, es viable el analisis por fotograma en flujos de video.
- Control de calidad en datasets de entrenamiento: filtrar imagenes sinteticas que pudieran contaminar corpus de entrenamiento de otros modelos, usando la variante del 20 % como referencia de alta precision.
- Integracion en pipelines MLOps: los checkpoints en formato de solo inferencia con `arch_config` y umbrales incluidos permiten un despliegue reproducible en PyTorch sin pasos de postprocesado adicionales.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. La tabla resume los tres tiers preinscritos y el control sin podar.

| Modelo | Poda | Parametros | FP16 (MB) | FPS RTX 4060 BS32 | FPS L4 BS32 | Val Acc / pAUC | Test Acc / Disjoint | Test AUC / pAUC |
|---|---|---|---|---|---|---|---|---|
| `prune_baseline_ft_0pct` | 0 % | 28,69 M | 54,80 | 652,5 | 1237,5 | 98,73 % / 98,63 % | 99,46 % / 99,51 % | 99,96 % / 99,29 % |
| `prune_taylor_20pct` | 20,04 % | 22,94 M | 43,83 | 736,6 | 1349,5 | 98,58 % / 98,20 % | 99,43 % / 99,52 % | 99,95 % / 99,16 % |
| `prune_taylor_40pct` | 39,97 % | 17,23 M | 32,93 | 891,3 | 1686,6 | 97,38 % / 95,03 % | 99,22 % / 99,28 % | 99,93 % / 98,74 % |
| `prune_taylor_60pct` | 59,98 % | 11,48 M | 21,98 | 854,0 | 2299,0 | 94,55 % / 88,35 % | 98,48 % / 98,71 % | 99,87 % / 97,84 % |
| `prune_taylor_90pct` | 90,02 % | 2,87 M | 5,54 | 745,0 | 3378,6 | 77,85 % / 43,65 % | 91,23 % / 93,47 % | 98,39 % / 83,45 % |

Los tiers preinscritos se definen por puertas de validacion: Tier 1 (perdida casi nula) admite deltas de exactitud de validacion de hasta -0,50 y selecciona la poda del 20 %; Tier 2 (equilibrado para el borde) admite hasta -2,00 y selecciona la del 40 %; Tier 3 (cribador ultraligero) admite hasta -5,00 y selecciona la del 60 %. No se han publicado comparaciones con modelos externos de deteccion de deepfakes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el control sin podar ocupa 109,53 MB en FP32 y 54,80 MB en FP16; la variante del 60 % baja a 43,88 MB en FP32 y 21,98 MB en FP16; la del 90 % a 11,00 MB en FP32 y 5,54 MB en FP16. Cualquier GPU consumer moderna puede albergarlo con holgura.
- GPU recomendadas: RTX 4060 (mediciones a BS32), L4 (mediciones a BS32), y por tamano tambien cabria en GTX 16xx, RTX 20xx y superiores. Se han medido rendimientos en L4 de hasta 3.378 FPS con la variante del 90 %.
- Cabe en GPU consumer: si, en todas las variantes; el modelo completo en FP16 requiere menos de 55 MB de pesos.
- Opciones de despliegue: al ser un checkpoint PyTorch de solo inferencia, el despliegue natural es via PyTorch/TorchScript; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aqui). Cabria exportacion a ONNX o TensorRT, aunque no se menciona en la model card.
- Latencia y throughput: medidos a BS32; por ejemplo, 891,3 FPS en RTX 4060 con la variante del 40 % y 3.378,6 FPS en L4 con la del 90 %. El control sin podar rinde 652,5 FPS en RTX 4060 y 1.237,5 FPS en L4.

## Comparativa con modelos similares

No se dispone de comparaciones con otros modelos de deteccion de deepfakes en la informacion proporcionada. La unica comparacion interna posible es entre las propias variantes podadas y el control sin podar, resumida a continuacion.

| Variante | Parametros | FP16 (MB) | Test Acc | Test AUC | Licencia |
|---|---|---|---|---|---|
| Baseline sin podar afinado | 28,69 M | 54,80 | 99,46 % | 99,96 % | MIT |
| Poda 20 % (Tier 1) | 22,94 M | 43,83 | 99,43 % | 99,95 % | MIT |
| Poda 40 % (Tier 2) | 17,23 M | 32,93 | 99,22 % | 99,93 % | MIT |
| Poda 60 % (Tier 3) | 11,48 M | 21,98 | 98,48 % | 99,87 % | MIT |

## Limitaciones y advertencias

- El modelo es un clasificador binario de imagenes; no genera texto ni admite instrucciones, por lo que no debe confundirse con un modelo de lenguaje.
- La deteccion se limita a los 38 metodos de falsificacion representados en el test; la generalizacion a tecnicas nuevas o no vistas no esta garantizada.
- El rendimiento cae de forma marcada en podas agresivas: con el 90 % de poda la exactitud de validacion baja al 77,85 % y el pAUC al 43,65 %, lo que desaconseja su uso en escenarios de alta exigencia.
- Riesgo de sesgo no cuantificado: no se documenta la composicion demografica ni la diversidad del dataset de entrenamiento, lo que puede afectar a la equidad entre distintos tipos de imagenes.
- Riesgo de alucinacion no aplica en sentido estricto (no es generativo), pero si existe riesgo de falsos positivos y falsos negativos; los umbrales `tau_youden` y `tau_fpr_1pct` permiten ajustar el compromiso.
- No se detalla la resolucion de entrada ni el preprocesado exacto, lo que puede complicar la reproducibilidad fuera del codigo original del autor.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de evaluacion.
- Solo dos checkpoints (`prune_baseline_0pct` y `prune_taylor_5pct`) estan subidos a Hugging Face; el resto esta pendiente de publicacion en Google Drive, lo que limita la reproducibilidad inmediata de los tiers recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TDV/anti-deepfake-dinov3-vit-pruned
- DINOv3 (Meta): no se proporciona enlace directo en la informacion disponible
- Repositorio de codigo: no disponible
- Paper o blog del autor: no disponible
- Demos: no disponible
