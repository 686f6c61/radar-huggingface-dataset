# NicholasKin/Nik-120M

## Resumen

Nik-120M es un archivo público y experimental de checkpoints de preentrenamiento de la primera ronda (R1) del modelo Nik-120M, publicado por el usuario NicholasKin en Hugging Face. No es un modelo terminado ni una release de inferencia: el repositorio contiene únicamente los tres checkpoints que el entrenamiento ha producido hasta el momento, el último en el paso 7.627, que equivalen aproximadamente a 1,87 millones de millones de tokens objetivo vistos (187.441.152 posiciones). El entrenamiento se detuvo tras agotar la primera partición de corpus (`part00`, 187.451.621 posiciones con EOS) y supone solo un 7,81 % del plan inicial de 97.656 pasos y 2.399.993.856 tokens.

Arquitectónicamente es un transformer decoder-only de 16 capas, anchura 768, 12 cabezas de atención y 4 cabezas KV (atención multi-query agrupada, GQA), con SwiGLU, RMSNorm, QK-Norm, RoPE, sin sesgos y con embedding compartido entre entrada y salida. El recuento real de parámetros es 129.002.240 repartidos en 130 tensores BF16, pese al nombre comercial "120M". La longitud de contexto nativa es 8.192 tokens y el vocabulario tiene 36.864 entradas.

Su relevancia ahora es de tipo experimental y de investigación: documenta de forma exhaustiva una trayectoria de entrenamiento completa y determinista (pérdidas, gradientes, learning rate, estado del optimizador Argo PEM16) sin distribuir código de inferencia, tokenizador ni garantía de calidad generativa. Sirve para estudiar dinámicas de entrenamiento tempranas y la viabilidad de un optimizador propio, no como base lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (solo decoder), 16 capas, anchura 768, 12 cabezas de atencion, 4 cabezas KV (GQA), FFN 2048 con SwiGLU, RMSNorm, QK-Norm, RoPE, sin bias, embedding compartido |
| Parametros totales | 129.002.240 (130 tensores BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | No disponible (solo se publican pesos nativos BF16; no hay versiones GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (la model card no declara idiomas; solo datos en chino en la documentacion) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch en zip (`torch.load` con `weights_only=True`, `mmap=True`); 645.152.751 bytes por archivo, con claves `config`, `model`, `optimizer`, `scheduler` y estados RNG |
| Vocabulario | 36.864 entradas |
| Precisión de entrenamiento | BF16 nativo para parámetros y gradientes |
| Optimizador | Argo PEM16 (clase interna `PEM16`), lr 1e-4, beta 0.5, rho 0.98, eps 1e-9, weight decay 0.01 en matrices 2D y 0 en normales |
| Pasos completados | 7.627 de 97.656 planificados (7.81 %) |
| Tokens objetivo vistos | 187.441.152 de 2.399.993.856 planificados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only sin bias con normativa RMSNorm y QK-Norm, activación SwiGLU con proyección fusionada Gate+Up y codificación posicional RoPE. Usa atención GQA con 12 cabezas de consulta y 4 de clave/valor, lo que reduce la memoria de caché KV frente a atención multi-cabeza completa. El tensor `embed.weight` actúa simultáneamente como embedding de entrada y cabeza de salida compartida. El repositorio separa 65 matrices bidimensionales (128.974.848 elementos) con weight decay 0.01 de 65 escalares de normalización (27.392 elementos) con weight decay 0, sumando los 129.002.240 parámetros.

El entrenamiento emplea el optimizador propietario Argo PEM16 (nombre previo interno: `wishtrain`), con estado empaquetado en buffers `packed` (int16, bit pattern uint16 opaco que el autor advierte de no reinterpretar) y `residual` (int8). La receta fija micro-batch 3, acumulación 1, secuencia 8.192 y 24.576 objetivos por paso, con calentamiento lineal de 1.000 pasos hasta 1e-4 y decaimiento coseno hasta 1e-5 al final del plan. Se activó determinismo (`deterministic=true`, solo backend SDPA `efficient`, sin reducciones BF16 aceleradas), recálculo de activaciones (`retain_blocks=0`, `keep_attention=true`) y `loss_chunk=512` para la proyección de vocabulario. El corpus se consume de forma estrictamente secuencial, sin repetición ni ciclos: solo la partición `part00` con 187.451.621 posiciones ha entrado en esta ronda.

La curva reportada es coherente: pérdida de validación fija (`dev`, 4 ventanas × 24.576 objetivos = 98.304 objetivos) de 10,6594 inicial a 4,1288 en el paso 7.627, con valores intermedios de 4,8695 (paso 4.000), 4,5528 (5.000), 4,3556 (6.000) y 4,1975 (7.000). La pérdida de entrenamiento en el paso 7.627 es 4,4017, con learning rate 9,896e-05 y norma de gradiente sin recortar 1,469758 (coeficiente de recorte 0,680384). No hay NaN, Inf, pasos faltantes ni actualizaciones duplicadas en los 7.627 pasos registrados.

## Capacidades

- Generación de texto autoregresiva: es un modelo de lenguaje decoder-only, pero al estar en el 7,81 % del plan de entrenamiento no se garantiza calidad de generación; la model card advierte explícitamente que no es un producto convergido.
- Razonamiento, código y matemáticas: no documentados; no hay evaluaciones reportadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas; la documentación está en chino y no se especifica la composición lingüística del corpus.
- Capacidades especiales: ninguna documentada (sin modo thinking, sin visión, sin audio).
- Reproducción y análisis de entrenamiento: el checkpoint incluye el estado completo del optimizador Argo PEM16, el `scheduler`, `step`, `cursor` y estados RNG de Python/CPU/CUDA, lo que permite reanudar la trayectoria o auditarla paso a paso.
- Verificación de integridad: los tres ficheros publican su SHA-256 y su número de paso, y el archivo incluye `training_config.json` con la configuración íntegra.

## Casos de uso

- Investigación de currículos y dinámicas de entrenamiento temprano: permite analizar cómo evoluciona la pérdida en los primeros 187 millones de tokens objetivo sobre datos estrictamente secuenciales sin repetición, un escenario poco documentado en modelos pequeños.
- Auditoría de optimizadores propios: la presencia de los buffers `packed` (int16) y `residual` (int8) de Argo PEM16 en el checkpoint permite instrumentar el estado del optimizador y comparar su memoria frente a AdamW en el mismo número de parámetros.
- Reanudación determinista de entrenamiento: los estados RNG y la semilla 2026 permiten reproducir bit a bit la trayectoria desde el paso 3.950, 7.600 o 7.627 si se dispone del código del modelo y del runtime de Argo PEM16.
- Estudio de atención GQA y eficiencia de caché KV: con 4 cabezas KV y contexto de 8.192 tokens, el modelo sirve de banco de pruebas para medir el ahorro de memoria de la caché KV frente a un modelo equivalente con atención completa.
- Docencia y laboratorio sobre registros de entrenamiento: la documentación detalla paso, pérdida, learning rate, norma de gradiente y coeficiente de recorte, lo que facilita construir ejercicios de reproducción o visualización de curvas de entrenamiento.
- Validación de pipelines de carga de checkpoints: el formato documentado (`torch.load(..., map_location="cpu", weights_only=True, mmap=True)`) y los tres SHA-256 publicados permiten verificar pipelines de ingestión de checkpoints PyTorch en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas publicadas son de entrenamiento y validación internas:

| Metrica | Paso 3.950 | Paso 7.600 | Paso 7.627 |
|---|---:|---:|---:|
| Perdida de validacion fija | no disponible | no disponible | 4,1288 |
| Perdida de entrenamiento | no disponible | no disponible | 4,4017 |
| Learning rate | no disponible | no disponible | 9,896e-05 |
| Norma de gradiente (sin recortar) | no disponible | no disponible | 1,469758 |

Puntos intermedios de validación reportados: 4,8695 en el paso 4.000; 4,5528 en el 5.000; 4,3556 en el 6.000; 4,1975 en el 7.000. No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia (BF16, sin cuantizar): aproximadamente 260 MB solo en pesos (129.002.240 × 2 bytes), más la caché KV. Con 16 capas, 4 cabezas KV, dimensión de cabeza 64 y contexto 8.192, la caché KV en BF16 ronda 1 GB por secuencia (4 × 64 × 2 bytes × 16 capas × 2 tensores × 8.192 posiciones).
- VRAM estimada con cuantización: no disponible, porque no existen versiones cuantizadas (GGUF ni formatos similares); las cifras de INT8/INT4 serían hipotéticas.
- GPU recomendadas: no se especifican. Por tamaño de pesos, el modelo completo cabe holgadamente en cualquier GPU con 4 GB o más; el cuello de botella es la caché KV a 8.192 tokens.
- GPU de consumo: sí, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, siempre que se reserve memoria para la caché KV; en GPUs de 8 GB habría que reducir el contexto efectivo o compartir memoria.
- Checkpoint de entrenamiento: cada fichero ocupa 645.152.751 bytes e incluye pesos, estado del optimizador (buffers int16 e int8), scheduler y RNG; el repo completo ocupa 1,9 GB.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El único procedimiento descrito es `torch.load(..., map_location="cpu", weights_only=True, mmap=True)` y reconstruir la red a partir de `config` y `model`; el repositorio no incluye servicio de inferencia ni código de tokenización.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con datos verificables en la misma categoría (transformers decoder-only de ~130 M de parámetros, contexto 8.192). No obstante, la siguiente tabla recoge la comparación estructural con una arquitectura convencional de referencia del mismo orden de tamaño, indicando qué datos no están disponibles para Nik-120M.

| Modelo | Parametros | Contexto | Licencia | Estado de release |
|---|---|---|---|---|
| Nik-120M (R1) | 129.002.240 | 8.192 | no disponible | Checkpoint experimental al 7,81 % del plan |
| Modelo de referencia ~125M tipo GPT-2 small | ~124.000.000 | 1.024 (original) | model card original de OpenAI | Release entrenado y evaluado |
| Modelo de referencia ~135M tipo SmolLM-135M | 135.000.000 | no disponible en esta fuente | no disponible en esta fuente | Release entrenado y evaluado |

La comparativa de rendimiento no se puede completar porque Nik-120M no publica resultados de benchmarks ni tiene todavía una calidad generativa convergida.

## Limitaciones y advertencias

- Modelo experimental no convergido: ha consumido el 7,81 % del plan de entrenamiento (187,4 millones de tokens objetivo frente a 2.400 millones previstos) y el autor indica explícitamente que no puede considerarse un producto terminado.
- Sin inferencia garantizada: el repositorio no incluye servicio de inferencia ni tokenizador, y no ofrece garantías de calidad de generación.
- Riesgo de alucinación: inherente a un modelo de lenguaje preentrenado y, en este caso, elevado por el bajo presupuesto de entrenamiento y la ausencia de alineación (no se reporta RLHF ni DPO).
- Licencia no disponible: no se declara licencia, por lo que no se puede asumir ningún permiso de uso comercial ni de redistribución.
- Idiomas no declarados: la model card está en chino, pero la composición lingüística del corpus no se especifica, de modo que no hay base para asumir buen rendimiento en otros idiomas.
- Sesgos: no se ha publicado ninguna evaluación de sesgo ni una descripción del corpus distinta de la partición `part00` (187.451.621 posiciones); el origen y filtrado de esos datos no se detalla.
- Restricciones de contexto: la ventana nativa es de 8.192 tokens; no se documenta extensión de contexto ni método de interpolación de RoPE.
- Compatibilidad del formato: los checkpoints usan nombres internos heredados (`optimizer.wishtrain`, `config.wishtrain`, `wish_runtime.py`, clase `optimizer/PEM16`) que no coinciden con el nombre declarado del optimizador (Argo PEM16); hay que respetarlos para restaurar el estado.
- Buffers opacos: el buffer `packed` del optimizador es int16 con bit patterns uint16 internos; el autor advierte de no convertirlo ni reinterpretarlo o se corrompe el estado del optimizador.
- Determinismo dependiente de entorno: los checkpoints se generaron con CUDA 13.0 y PyTorch 2.11.0+cu130, con `deterministic=true` y solo backend SDPA `efficient`; otros entornos pueden no reproducir la trayectoria exacta.
- Repositorio de autor individual con 0 descargas y 0 likes: sin señales de uso ni soporte de comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NicholasKin/Nik-120M
- Checkpoint más reciente: `./nik-120m-r1-step007627.pt` (paso 7.627, 187.441.152 objetivos, SHA-256 `049f9f89825232b7633f0faf9e1a7d60d3593314250b9d9726c9185a804ba540`)
- Checkpoints anteriores: `./nik-120m-r1-step7600.pt` (SHA-256 `75febc1f9d12a3fe1fe8862a842eba71b79e821228a36d216bcd7fa2927beeb9`) y `./nik-120m-r1-step003950.pt` (SHA-256 `0101c38bfb44c478c5010a8e6460af89f15bd9f66bf3bf0c606dfdcce5dc7e5b`)
- Configuración de entrenamiento: `./training_config.json`
- No se han encontrado en la información disponible papers, blogs, repositorios de código, demos ni páginas de documentación adicionales.
