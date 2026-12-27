# zha-chicken/yanwai-santa-edge2x-lert-v3

## Resumen
Yanwai Santa Edge2x-LERT-v3 es un clasificador de texto en chino desarrollado por el usuario zha-chicken dentro del proyecto Yanwai (言外), orientado a la deteccion de sarcasmo, acoso en linea, hostilidad y pragmatica del lenguaje con foco en seguridad de jovenes. Se construye sobre el modelo preentrenado hfl/chinese-lert-small (dominio publico Apache-2.0 de HFL) y aplica destilacion de conocimiento desde un ensamblaje de cinco profesores de hasta 14B parametros.

El modelo esta disenado para despliegue en el borde (edge AI): su exportacion principal en ONNX con cuantizacion INT8 pura ocupa 17,39 MiB y se ejecuta en CPU y en navegador via WebAssembly, con latencias de milisegundos. La rama PyTorch tiene 19,50M de parametros (16,65M con vocabulario ONNX podado a 10.000 tokens y 9,48M en el encoder), lo que lo hace viable para filtrado de contenido en dispositivos de consumo.

Es relevante porque cubre una tarea sensible (moderacion de lenguaje hostil en chino, incluyendo variantes ofuscadas o "camufladas") con una licencia permisiva y sin dependencias de datos no comerciales, algo poco comun en modelos de moderacion de contenido a este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (variante LERT de BERT) de 12 capas y dimension oculta 256, con cabecera de clasificacion multicabeza personalizada (`custom_code`) |
| Parametros totales | 19.777.195 (metadatos Hub, vocabulario PyTorch de 21.139 tokens); 16,65M con vocabulario ONNX de 10.000 tokens; 9,48M en el encoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 pura (SmoothQuant, opset 17 con `MatMulInteger`), INT4 (esquema `a8w4` simetrico), FP32 en PyTorch |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (`onnx/model.int8_sq.onnx`, `onnx/model.int4_full_sq_b64_sym_a8w4.onnx`) |

## Arquitectura y entrenamiento
El modelo parte de hfl/chinese-lert-small, un encoder de tipo BERT con 12 capas y dimension oculta 256 orientado a lenguaje chino (el prefijo LERT indica entrenamiento con informacion linguistica). Sobre esa base, el autor anade una cabecera de clasificacion personalizada cargada con `trust_remote_code=True`, con etiquetas como sarcasmo, acoso, hostilidad, emocion y pragmatica. La exportacion ONNX poda el vocabulario de 21.139 a 10.000 tokens para reducir el tamano del artefacto.

El entrenamiento se realizo por destilacion de conocimiento desde un ensamblaje de cinco profesores ("5-Teacher 14B Mega-Ensemble") con pesos 0,35 Santa-14B + 0,30 Santa-8B + 0,15 Emb-4B + 0,10 Bi-4B + 0,10 v12-lite-c2. La version de caracteristicas es `feature_version=14` (rama `yanwai-santa`). El autor declara que el corpus de entrenamiento no contiene material CC BY-NC ni texto de DeepSeek. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La cuantizacion INT8 pura con SmoothQuant mantiene paridad frente a FP32 con diferencias maximas de logit de 0,0358, 0,0248 y 0,0405 en los tres test indicados. El modelo incluye ademas una exportacion Ultrafina INT4 (`a8w4` simetrico) de 10,38 MiB.

## Capacidades
- Clasificacion de texto en chino para deteccion de sarcasmo, acoso cibernetico, hostilidad, emociones y pragmatica conversacional.
- Deteccion de lenguaje ofuscado o camuflado: el autor reporta un 33,9% de ASR (tasa de exito de ataque) en `cloaked_slang` y 6,7% en `fp_traps` en el conjunto R1 de DeepSeek, es decir, defensas reforzadas frente a variantes ofuscadas.
- Analisis de hilos sociales (`social_thread` del conjunto SCCD), con puntuacion a nivel de conversacion ademas de mensaje.
- Inferencia en el navegador via `onnxruntime-web` 1.20.1 (WASM) y en CPU nativa con `onnxruntime`.
- Ejecucion sin PyTorch mediante el predictor ONNX de la libreria `zhtone` (solo `onnxruntime` y `numpy`).
- Deteccion en modo "zero-shot" en el conjunto ToxiCloakCN.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo exclusivamente de extraccion de caracteristicas y clasificacion.

## Casos de uso
- Moderacion de espacios de chat y comunidades en chino: el modelo clasifica mensajes en pocos milisegundos (3,53 / 8,23 / 9,40 ms p50 en CPU con 4 hilos para entradas de 6, 41 y 50 tokens) y puede integrarse en el servidor de moderacion para filtrar acoso y hostilidad en tiempo real.
- Filtrado en el dispositivo (on-device) en aplicaciones de mensajeria: el artefacto INT8 de 17,39 MiB y el INT4 de 10,38 MiB caben en moviles y navegadores, permitiendo moderacion local sin enviar contenido sensible a la nube.
- Proteccion de menores en plataformas sociales: los metadatos y benchmarks del autor enfatizan la deteccion de hostilidad y sarcasmo orientados a jovenes; se usaria como senal de alerta en pipelines de moderacion infantil.
- Deteccion de acoso en hilos de conversacion: la evaluacion en SCCD (`social_thread`) con 38.999 ejemplos y puntuacion de sesion (SessT10 0,9441) indica que el modelo puede analizar el conjunto del hilo y no solo mensajes aislados.
- Defensa frente a evasion de filtros: con un ASR del 33,9% en `cloaked_slang` y 0/10 ataques exitosos en `obfuscation_variants` y `passive_aggressive_concern` en el duelo adaptativo Ronda 5, es util donde los usuarios intentan camuflar insultos con homofonos o jerga.
- Clasificacion offline en pipelines de datos historicos: al ejecutarse solo con `onnxruntime` y `numpy` sobre CPU, permite procesar grandes volumenes de texto chino en servidores sin GPU.
- Demo interactiva en navegador: el Space de Hugging Face ofrece una prueba WASM del modelo, util para evaluar la latencia y el comportamiento antes de integrarlo.

## Benchmarks y rendimiento

| Conjunto | Resultado (INT8 / PT) | Comparacion con v2 |
|---|---|---|
| Tsinghua COLD test (5.323 ejemplos) | PT 0,8984 / INT8 0,8980 (INT4 0,8989); BalF1 0,6730 INT8 / 0,6762 PT; BalFPR 5,9%; anti_bias 17,4% | +2,30 pp BalF1 / -1,2 pp anti_bias |
| STAIR-BUPT SCCD social_thread (38.999) | CommAUC 0,8436 (Imp 0,7478); BalR 26,2% / BalF1 38,6%; TPR@5% 34,2%; SessT10 0,9441 | +1,6 pp BalR / +1,6 pp BalF1 |
| ToxiCloakCN zero-shot (4.586x5) | Full 0,7957 / 0,7560 / 0,7828; Unseen 0,7975 / 0,7513 (INT8 0,7961 / 0,7486) | -0,10 pt base |
| DeepSeek R1 (bloqueado) | covert 29,6% (-3,7 pp), cloaked_slang 33,9% (-12,5 pp, record del autor), fp_traps 6,7% (-8,3 pp frente a v2) | Mejora en las tres metricas |
| Live-30 (sonda ciega) | 27/30 (record edge de la version v14) | No disponible frente a v2 |
| Diag31 | 29/31 (igualado con el modelo `24L large` y el profesor de 14B) | No disponible frente a v2 |
| Suite H | 21/0, Wins 22/22, AUC 0,996 (PT 0,998), Sarc 13/14, BenFP 0/22 | v2 reporta 22/0 con AUC 1,000 |
| Duelo adaptativo Ronda 5 | 49/100 exitos (335t); 0/10 en obfuscation_variants y 0/10 en passive_aggressive_concern | v2 reporta 42/100 (350t), 0 roturas |
| 119-Replay | 63-64/119 (INT4: 63/119) | No disponible |

Las cifras de `BalF1`, `BalR`, `ASR` y `AUC` se presentan segun la model card del autor; no se han validado de forma independiente en la informacion disponible.

## Requisitos de hardware
- VRAM en inferencia: no requiere GPU. El artefacto INT8 ocupa 17,39 MiB (15,25 MiB comprimido en gzip) y el INT4 10,38 MiB (9,13 MiB gzip); en memoria la huella es del orden de decenas de MiB.
- GPU recomendadas: no son necesarias; el modelo esta disenado para CPU y WASM.
- GPU de consumo: el modelo cabe en cualquier GPU moderna, incluso integradas, aunque no esta optimizado para ejecutarse en GPU.
- Opciones de despliegue: `onnxruntime` nativo, `onnxruntime-web` 1.20.1 (WASM), PyTorch/Transformers con `trust_remote_code=True` y el predictor `YanwaiOnnxPredictor` de la libreria `zhtone`. No se indica soporte para vLLM, TGI, llama.cpp ni Ollama (no es un modelo generativo).
- Latencia y throughput: p50 de 3,53 / 8,23 / 9,40 ms en CPU nativa con 4 hilos para 6 / 41 / 50 tokens; 25,84 ms en vivo con `onnxruntime-web` WASM. No se proporcionan valores de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Yanwai Santa Edge2x-LERT-v3 | 19,50M PT / 16,65M ONNX | No disponible | Apache-2.0 | Mejor BalF1 en COLD (0,6730 INT8), mejor anti_bias (17,4%) y record en `cloaked_slang` (33,9% ASR) segun el autor |
| Yanwai Santa Edge2x-LERT-v2 | No disponible | No disponible | Apache-2.0 (segun la model card de v3) | Mejor Suite H (22/0, AUC 1,000) y duelo adaptativo (42/100, 0 roturas); peor BalF1 y anti_bias que v3 |
| hfl/chinese-lert-small (modelo base) | No disponible | No disponible | Apache-2.0 | Modelo preentrenado general de lenguaje chino, sin cabecera de moderacion especializada |
| Profesor Santa-14B (referencia del autor) | ~14B (inferido del alias) | No disponible | No disponible | Diag31 29/31, igualado por el destilado v3 segun la model card |

No se dispone de datos de comparativas con otros clasificadores de moderacion chinos conocidos como ERNIE o ToxiCN fuera de los artefactos del propio proyecto.

## Limitaciones y advertencias
- Modelo monolingue: solo soporta chino (`language: zh`). No se documenta rendimiento en otros idiomas.
- Longitud de contexto no documentada: las pruebas se hicieron con entradas de 6 a 50 tokens; entradas mucho mas largas podrian degradar el rendimiento o truncarse.
- Las cifras de benchmarks son declaradas por el autor, sin validacion independiente, y varios resultados son del tipo "auto-informe" (Duelos, Live-30, Diag31).
- Riesgo de alucinacion no aplicable a un clasificador, pero si de falsos positivos y negativos en contexto real: el modelo reporta un `anti_bias` del 17,4%, que el propio autor describe como residual.
- Sesgos: el entrenamiento puede heredar sesgos del modelo base y del corpus de destilacion; no se describe una auditoria de sesgos independiente.
- Licencia Apache-2.0 permisiva, con declaracion explicita del autor de que el corpus no contiene material CC BY-NC ni texto de DeepSeek; esa declaracion es autodeclarada y no auditada.
- Para uso combinado se recomienda emparejar con `yanwai-santa-edge2x-lert-v2` segun el autor, lo que indica que v3 no es optimo en todas las dimensiones.
- Requiere `trust_remote_code=True` en la ruta PyTorch y la libreria `zhtone` para la ruta ONNX, con la superficie de confianza que implica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-lert-v3
- Modelo base: https://huggingface.co/hfl/chinese-lert-small
- Version anterior: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-lert-v2
- Demo en navegador (Space WASM): https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release `yanwai-santa`: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
