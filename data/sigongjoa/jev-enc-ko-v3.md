# SigongJoa/jev-enc-ko-v3

## Resumen

jev-enc-ko-v3 es un modelo de decisión no generativo (System One) para coreano y inglés desarrollado por SigongJoa. Se construye sobre el encoder skt/A.X-Encoder-base (arquitectura ModernBERT, 149 M de parámetros, contexto de hasta 16.384 tokens) y añade un marcador `<opt>` para delimitar opciones junto con una cabeza de puntuación compartida que combina las representaciones de la opción, del span y de la clase `[CLS]`. En lugar de generar texto libre, el modelo lee un estado y una pregunta con opciones y devuelve, en una única pasada de atención bidireccional, probabilidades calibradas por opción, puntuaciones esperadas y niveles de confianza.

La propuesta resuelve tareas de enrutamiento y selección de bajo coste: elegir una opción entre varias (`choice`), seleccionar múltiples etiquetas (`multi_choice`), responder a preguntas binarias sí/no (`noul`) y asignar una puntuación ordinal (`score`). Su relevancia práctica radica en el coste de inferencia: el paquete ONNX INT8 pesa 258,5 MiB más una cabeza en fp32 de 3,4 MiB, se ejecuta solo con `onnxruntime` sin PyTorch y alcanza latencias de 13,2 ms en un caso individual y 36,2 ms en lotes de tres preguntas sobre CPU ARM64 de 8 hilos.

La licencia es `apache-2.0-with-upstream-data-notices`: el código de inferencia y el backbone preentrenado son Apache-2.0, pero algunos datasets públicos coreanos usados en el ajuste de investigación incluyen condiciones CC-BY-NC, CC-BY-SA y CC-BY-ND, lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT con cabeza de puntuación compartida (CrossOptionEncoder v3), no generativo |
| Parámetros totales | 149 M en el backbone (skt/A.X-Encoder-base); parámetros adicionales de la cabeza no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens |
| Tipos de cuantización | INT8 (MatMulNBits 8-bit, b=64, simétrico, acc4); pesos de cabeza en fp32 exacto; checkpoints PyTorch en bf16 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | apache-2.0-with-upstream-data-notices (código y backbone Apache-2.0; datos de ajuste con condiciones CC-BY-NC/CC-BY-SA/CC-BY-ND) |
| Formato de pesos | ONNX (`model_int8.onnx`), safetensors (`model.safetensors`), npz para la cabeza (`head_weights.npz`) |

## Arquitectura y entrenamiento

El modelo usa un encoder bidireccional de 22 capas sobre el que se aplica una pasada única de atención sobre una secuencia con formato `[CLS] <type> pregunta <opt> opción1 <opt> opción2 ... [SEP] {state} [SEP]`. La cabeza compartida es un MLP de dos capas (2.304 → 384 → 1) que puntúa cada opción a partir de la representación de su token `<opt>`, la media del span de la opción y la representación de `[CLS]`. Según el tipo de pregunta se aplican funciones distintas sobre las puntuaciones: `softmax` con temperatura para selección única (`choice`), `sigmoid` con sesgo para etiquetas múltiples (`multi_choice`), `softmax` binario para `noul` y `softmax` ordinal con valor esperado para `score`. Este último se entrenó con Ordinal Soft-CE, EMD y Huber.

No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset, más allá de que se usaron datasets públicos coreanos y que algunos presentan licencias CC-BY-NC, CC-BY-SA y CC-BY-ND. Tampoco se indica si hubo RLHF o DPO. Tras la conversión a ONNX INT8 se aplica un ajuste de temperatura por tipo de pregunta con parámetros en `calibration.json`, calibrado sobre una partición independiente de 2.956 casos no usada en entrenamiento ni selección de checkpoint; el ECE de `choice` y `noul` baja de 0,0274 a 0,0210 con esta corrección. La correspondencia entre la salida ONNX INT8 y PyTorch bf16 es del 97,39 % en coincidencia del máximo sobre 1.804 casos, con una diferencia media de probabilidad de 0,0159.

## Capacidades

- Decisión por elección única (`choice`): devuelve distribución `softmax` con temperatura y certeza normalizada `1 - H(p)/log(K)`.
- Selección multietiqueta (`multi_choice`) con probabilidades independientes por etiqueta.
- Preguntas binarias simétricas (`noul`) con resultado entre 0 y 1.
- Puntuación ordinal (`score`) con distribución sobre un criterio y puntuación esperada continua.
- Enrutamiento de intención y departamento en coreano y selección de herramientas, incluida la opción de rechazo ("없음" / ningún candidato).
- Selección de párrafos en RAG y verificación de presencia de evidencia.
- Filtrado multietiqueta de contenido dañino.
- Soporte de peticiones múltiples en una sola llamada (`decide_multi`) y ejecución por lotes.
- Servidor FastAPI de prueba (`serve.py`) y CLI (`infer.py`) con 13 escenarios de ejemplo.
- No es un modelo generativo: no produce texto libre, ni razonamiento en cadena, ni visión, ni audio.

## Casos de uso

- Enrutamiento de tickets de atención al cliente en coreano: clasificar cada mensaje en un departamento (facturación, técnico, ventas) con `choice`; el modelo devuelve la opción y la certeza normalizada, lo que permite derivar a revisión humana por debajo de un umbral sin coste de generación.
- Selección de herramientas en un agente: elegir entre las funciones disponibles o la etiqueta de rechazo; apto para decidir si se invoca una tool o se debe pedir aclaración.
- Rechazo y abstención: peticiones con etiqueta "해당 없음" para evitar ejecutar herramientas que no corresponden.
- Selección de párrafos en RAG: puntuar varios documentos o pasajes con `multi_choice` o `score` para escoger los fragmentos que se enviarán al generador, con el coste de una sola pasada por consulta.
- Verificación de evidencia: usar `noul` para comprobar si un pasaje soporta una afirmación antes de mostrarla en producción.
- Moderación de contenido: `multi_choice` sobre etiquetas de daño para filtrar peticiones entrantes en una pasarela de servicios.
- Enrutamiento multietiqueta de intenciones en asistentes de voz o chatbots de bajo presupuesto, ejecutado en CPU sin GPU.
- Detección de urgencia o sentimiento mediante `score` ordinal, por ejemplo para priorizar colas de soporte.

## Benchmarks y rendimiento

| Evaluación | Precisión y dispositivo | Exactitud | Skill medio | Skill ponderado | ECE (`choice`+`noul`) | Velocidad / latencia |
|---|---|---:|---:|---:|---:|---|
| `dev_v3` interno (2.904 casos, partición selectiva) | GPU PyTorch `bf16` | 76,45 % | 63,29 | 58,97 | 0,0355 | 50.912 tok/s |
| `cal_v3` independiente (2.956 casos, antes → después de calibración) | CPU ONNX `int8` | no disponible | no disponible | no disponible | 0,0274 → 0,0210 | 3.152 tok/s (`score` RPS 0,0854) |
| Transferencia a fuente no vista `holdout_dev` (1.804 casos) | CPU ONNX `int8` calibrado | 46,23 % | 23,82 | 25,80 | 0,1040 | 172–236 s (2.780 tok/s) |
| Concordancia ONNX INT8 vs PyTorch `bf16` (1.804 casos) | CPU INT8 vs GPU bf16 | 97,39 % de coincidencia del máximo | no disponible | no disponible | diferencia media de probabilidad 0,0159 | diferencia lote vs individual 0,000000 |

Latencia en CPU ARM64 de 8 hilos: carga del modelo 0,29 s, un caso aislado con L=54 en 13,2 ms y lote de 3 preguntas (B=3, L=54) en 36,2 ms. El autor informa de aproximadamente un 90 % de acierto en enrutamiento de intención y función en coreano sobre `massive_clean`, y destaca buen comportamiento en rechazo, selección de párrafos y paráfrasis con orden invertido. La degradación en `holdout_dev` indica un entre-entrenamiento apreciable respecto a las fuentes conhecidas.

## Requisitos de hardware

- CPU: el paquete ONNX INT8 (258,5 MiB de modelo más 3,4 MiB de cabeza) funciona en CPU sin PyTorch; probado en ARM64 con 8 hilos, con carga de 0,29 s y latencias de 13,2 ms por caso y 36,2 ms en lotes de 3.
- GPU: no se especifican GPU recomendadas. El checkpoint PyTorch pesa 572 MB y se midió en GPU con bf16 a 50.912 tok/s; cabe sin problema en cualquier GPU consumer actual, aunque no se indica una lista concreta.
- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño, el checkpoint safetensors ocupa 572 MB en disco y el modelo ONNX 258,5 MiB.
- Opciones de despliegue: `onnxruntime` (CPU), PyTorch (`infer.py --preset pytorch`), CLI, biblioteca Python (`jevend.decide_multi`), servidor FastAPI (`serve.py`). No se mencionan soporte directo para vLLM, TGI, Ollama o llama.cpp, coherentes con el hecho de que no es un modelo generativo.
- Latencia y throughput: 3.152 tok/s en CPU ONNX INT8 sobre `cal_v3`; RPS de 0,0854 para la tarea `score`; 50.912 tok/s en GPU bf16.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jev-enc-ko-v3 | Encoder de decisión no generativo (ModernBERT + cabeza) | 149 M en backbone (cabeza no disponible) | 16.384 tokens | apache-2.0-with-upstream-data-notices | Hugging Face, ONNX y safetensors |
| skt/A.X-Encoder-base | Encoder ModernBERT base | 149 M | 16.384 tokens | Apache-2.0 (según la model card) | Hugging Face |
| LLM generativo multilingüe de tamaño 7B como juez o enrutador | Decoder generativo | ~7.000 M | variable | variable | disponible, pero con mucho más coste por llamada |

No se dispone de resultados comparativos con otros clasificadores o modelos de enrutamiento en la información proporcionada. La comparación de parámetros determina que jev-enc-ko-v3 añade una cabeza de decisión sobre un backbone de 149 M, por lo que un LLM generativo de 7B necesitaría un coste de inferencia de uno a dos órdenes de magnitud mayor para resolver la misma tarea de selección, aunque ofrecería generación libre de la que este modelo carece.

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: aunque el código y el backbone son Apache-2.0, algunos datasets públicos coreanos usados en el ajuste de investigación tienen cláusulas CC-BY-NC, CC-BY-SA y CC-BY-ND; es necesario revisar NOTICE y THIRD_PARTY_NOTICES.md antes de desplegar en producción. Los datasets originales o transformados no se distribuyen con el modelo.
- El modelo no genera texto; solo puntúa opciones. No sirve como chatbot ni para razonamiento abierto ni para respuestas fuera de las opciones dadas.
- Degradación marcada en fuentes no vistas: en `holdout_dev` la exactitud cae al 46,23 % frente al 76,45 % en `dev_v3`. La generalización a dominios nuevos no está garantizada.
- Idiomas limitados a coreano e inglés; no hay evaluación en castellano.
- No se documenta análisis de sesgos, toxicidad residual ni comportamiento ante entradas adversarias.
- Riesgo de decisión errónea con opciones muy parecidas o estados ambiguos: la certidumbre normalizada 1 - H(p)/log(K) debería usarse para derivar a revisión humana; en `noul` y `choice`, el ECE de 0,0210 tras calibración no garantiza calibración fuera de la partición de calibración.
- La calibración de temperatura depende de `calibration.json`; ejecutar sin esos parámetros altera las probabilidades.
- El repositorio no tiene descargas ni valoraciones en el momento de la consulta (0 descargas, 0 likes), por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SigongJoa/jev-enc-ko-v3
- Aviso de licencia y terceros: https://huggingface.co/SigongJoa/jev-enc-ko-v3/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/skt/A.X-Encoder-base
- Paper, blog del autor, repositorios independientes y demos: no disponible en la información proporcionada.
