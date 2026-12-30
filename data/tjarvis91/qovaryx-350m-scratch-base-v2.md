# tjarvis91/qovaryx-350m-scratch-base-v2

## Resumen

Qovaryx 350M Scratch Base v2 es un paquete de inicialización para pretraining from-scratch publicado por el usuario tjarvis91 en Hugging Face. No es un modelo entrenado: el repositorio contiene pesos aleatorios reproducibles de un transformer decoder-only de 345.355.200 parámetros, junto con un tokenizador byte-level BPE de 32.000 entradas, un script de entrenamiento inicial (`train.py`), un script de verificación (`verify_base.py`) y una configuración (`train_config.json`). Su propósito es servir como punto de partida documentado para proyectos que quieren entrenar un modelo pequeño de lenguaje desde cero con una arquitectura estándar y sin código remoto durante la carga.

La versión v2 sustituye el wrapper personalizado de v1 (que requería `trust_remote_code=True` y pesos en `pytorch_model.bin`) por una `LlamaForCausalLM` estándar de la librería `transformers`, con pesos en safetensors float32. La arquitectura emplea 32 capas, anchura 960, cabezas de atención agrupadas (15 cabezas de consulta y 5 de clave/valor, con tamaño de cabeza 64), anchura de feed-forward de 2.560 con SwiGLU y contexto de 4.096 tokens con base RoPE de 100.000. El diseño sigue de cerca SmolLM2-360M para las dimensiones de capas y width y la propuesta deep-thin de MobileLLM.

La relevancia actual es de tipo metodológico: ofrece una base reproducible, pequeña y verificable para estudiar inicialización, tokenización y recetas de entrenamiento en modelos de 350M, así como un ejemplo limpio de cómo distribuir pesos sin pickle y sin código ejecutable en el repositorio. No debe usarse para inferencia real, porque los pesos no han sido entrenados y no producen lenguaje coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (pre-norm RMSNorm, RoPE, SwiGLU, grouped-query attention, embeddings atados) |
| Parametros totales | 345.355.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (base RoPE 100.000) |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32; no se indica ni recomienda cuantización) |
| Idiomas soportados | inglés (`en`); el tokenizador es byte-level BPE con entradas reservadas para chat y herramientas |
| Licencia | Apache-2.0 con atribución |
| Formato de pesos | safetensors (float32); diseño de 32 capas, width 960, cabezas 15/5, FFN 2.560 |

Datos adicionales: repo de 1,4 GB; biblioteca `transformers` (probado con 5.27.1 y Python 3.11+); pipeline `text-generation`; 80 descargas y 0 likes en el Hub; fechas de creación 12-12-2026 y actualización 30-12-2026. Los embeddings atados suman 30.720.000 parámetros (8,9 % del modelo).

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estándar sin modificaciones propietarias. Usa atención grouped-query (15 cabezas de consulta, 5 de clave/valor, tamaño de cabeza 64), pre-norm con RMSNorm, SwiGLU en el bloque feed-forward y embeddings atados entre entrada y salida. El contexto configurado es de 4.096 tokens con base RoPE 100.000, frente a los 2.048/10.000 de v1. La inicialización de v2 se basa en 1/√fan-in, con los escritores residuales escalados por 1/√(2 × capas) y el embedding a 0,5/√width, siguiendo la referencia arXiv:2402.14905 (MobileLLM). En v1 la desviación estándar era fija en 0,02 en todas las capas.

No hay entrenamiento: los pesos son de inicialización aleatoria reproducible y el autor declara explícitamente que no se han realizado evaluaciones de calidad ni benchmarks. El repositorio incluye una receta de entrenamiento de partida con AdamW en fp32-master y un comando de humo de 20 pasos sobre `sample_data/tiny.txt`; la guía para una ejecución real está en `TRAINING.md`. Las decisiones de diseño y las alternativas descartadas (QK-norm, MoE, multi-head latent attention, optimizadores de la familia Muon, cabezas de predicción multi-token y campos de configuración para una cabeza de decisión de trading o un codificador de gráficos presentes en v1) se documentan en `DESIGN.md`. El tokenizador nuevo tiene 32.000 entradas byte-level BPE e incluye marcadores de chat y de herramientas, con 8 ids reservados, y es compartido por las cuatro tallas de la familia v2 (50M, 350M, 1B, 3B).

## Capacidades

- Ninguna capacidad de generación útil: los pesos son aleatorios y no han sido entrenados. La salida es ruido estadístico, no lenguaje.
- La arquitectura soporta estructuralmente generación de texto autoregresiva, pero sin entrenamiento no produce respuestas coherentes.
- El tokenizador incluye marcadores de chat y de herramientas, de modo que el pipeline de datos puede formatear conversaciones y llamadas a herramientas una vez entrenado.
- La configuración está pensada para ser entrenada: `train.py` acepta `--config`, `--data`, `--out`, pasos, tamaño de batch y longitud de secuencia.
- `verify_base.py` permite validar la carga, el recuento de parámetros y el forward inicial antes de lanzar un entrenamiento.
- No hay modo razonamiento, visión, audio ni capacidades multilingües; el único idioma etiquetado es inglés.

## Casos de uso

- Investigación en inicialización y estabilidad de entrenamiento: el modelo permite reproducir el mismo punto de partida y comparar recetas de inicialización (1/√fan-in con escalado residual frente a σ=0,02) bajo condiciones controladas, midiendo pérdida de validación tras un número fijo de pasos.
- Ablaciones de tokenización: al compartir tokenizador con la familia v2, se pueden comparar modelos de 50M, 350M, 1B y 3B entrenados con el mismo vocabulario byte-level BPE de 32.000 entradas y medir el efecto de escala sin cambiar la segmentación.
- Prototipado de pipelines de datos: usar `train.py` y la muestra `tiny.txt` para validar la carga de corpus, el empaquetado de secuencias de hasta 4.096 tokens y el pipeline de checkpoints antes de invertir en un entrenamiento completo.
- Estudio de arquitecturas deep-thin en 350M: la combinación de 32 capas con width 960 y FFN 2.560 ofrece un punto de comparación experimental frente a configuraciones más anchas y menos profundas.
- Auditoría de seguridad de artefactos de Hugging Face: el repositorio es un ejemplo de carga con `LlamaForCausalLM` estándar y safetensors, sin `trust_remote_code` ni pickle, útil como caso de demostración de despliegue seguro de modelos.
- Docencia y formación en transformers: el modelo permite mostrar de forma verificable el recuento de parámetros (345M, con 30,7M en embeddings atados), la disposición de cabezas 15/5 y el coste real de un paso de entrenamiento en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica de forma explícita que no se hace ninguna afirmación de calidad ni de rendimiento de modelo entrenado, porque los pesos son de inicialización aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo utilizable; el checkpoint se distribuye en float32. Un forward de 345M parámetros en fp32 requiere aproximadamente 1,4 GB de memoria para pesos, más activaciones y caché KV proporcionales a la longitud de secuencia (hasta 4.096 tokens). La caché KV con 5 cabezas KV de tamaño 64 en 32 capas ronda 20 KB por token en fp32, es decir, aproximadamente 80 MB a 4.096 tokens.
- GPU recomendadas: no hay perfil publicado. Por tamaño, cualquier GPU con 4 GB o más de VRAM puede cargar los pesos en fp32 para inspección o verificación; A100, H100, L40S y RTX 4090 son sobredimensionadas para un modelo de este tamaño.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4060 Ti, RTX 3080/4070/4080 y RTX 4090. Para un entrenamiento real el récord de memoria en fp32-master AdamW es el cuello de botella, y conviene batch pequeño y gradiente acumulado.
- Despliegue: se carga con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`; también es compatible con los runners de text-generation-inference (la etiqueta aparece en el Hub) y, al ser arquitectura Llama estándar, con vLLM y llama.cpp tras conversión de formatos. El README indica `inference: false`.
- Latencia y throughput: no disponible. El autor no publica mediciones; el comando de humo (20 pasos, batch 4, secuencia 128) sirve para comprobar que el entrenamiento arranca, no para caracterizar rendimiento.

## Comparativa con modelos similares

La comparación más pertinente es interna a la familia Qovaryx v2 y a las arquitecturas en las que se inspira.

| Modelo | Parametros | Capas x width | Contexto | Estado de pesos | Licencia |
|---|---|---|---|---|---|
| Qovaryx 350M Scratch Base v2 (este) | 345.355.200 | 32 x 960 | 4.096 | Aleatorios, sin entrenar | Apache-2.0 |
| Qovaryx 350M Scratch Base v1 | no disponible | 24 x 1.024 | 2.048 | Aleatorios, sin entrenar | no disponible en la información |
| Qovaryx 50M / 1B / 3B v2 | no disponible | no disponible | no disponible | Aleatorios, sin entrenar | Apache-2.0 (familia v2) |
| SmolLM2-360M | no disponible en la información | 32 x 960 (referencia de diseño) | no disponible | Entrenado | no disponible en la información |
| MobileLLM (referencia de diseño deep-thin) | no disponible en la información | no disponible | no disponible | Entrenado | no disponible en la información |

No se dispone de datos de rendimiento comparativos porque el modelo no ha sido entrenado y el autor no publica evaluaciones. Frente a SmolLM2-360M y MobileLLM, que son modelos entrenados con pesos aprovechables, este repositorio solo resulta comparable en dimensiones arquitectónicas y en coste de entrenamiento, no en calidad.

## Limitaciones y advertencias

- Los pesos son aleatorios y no entrenados: no producen generación de texto útil bajo ninguna configuración de muestreo. Cualquier evaluación de calidad carece de sentido hasta entrenar el modelo.
- No existen benchmarks publicados ni métricas de perfil; cualquier expectativa de rendimiento debe validarse con entrenamientos propios.
- El idioma etiquetado es solo inglés; el comportamiento en castellano u otros idiomas depende del corpus y del entrenamiento posterior, no de este repositorio.
- La licencia Apache-2.0 exige atribución; el autor remite a una sección de atribución del README para los detalles.
- El repositorio incluye scripts ejecutables (`train.py`, `verify_base.py`); aunque la carga del modelo no ejecuta código remoto, conviene revisar los scripts y dependencias antes de lanzarlos, tal como advierte el propio README.
- La receta de entrenamiento de partida usa AdamW en fp32-master y no ha sido validada contra alternativas; no hay garantías de que converja a resultados competitivos.
- La configuración de v2 elimina los campos de v1 (cabezas de predicción multi-token, cabeza de decisión de trading, codificador de gráficos, feed-forwards enrutados), por lo que migrar un código de v1 requiere adaptar la definición del modelo.
- El tokenizador tiene 8 identificadores reservados; usarlos o cambiar el vocabulario invalida la reproducibilidad respecto a la familia v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- v1 de 350M: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- v2 de 50M: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- v1 de 50M: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- v2 de 1B: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- v1 de 1B: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- v3 elastic de 1B: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- v2 de 3B: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- v1 de 3B: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- v3 elastic de 3B: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Referencias citadas en el repositorio: arXiv:2402.14905 (MobileLLM), arXiv:2502.02737, arXiv:2305.13245, arXiv:2405.14591, arXiv:2203.03466, arXiv:2405.18392
- Documentación incluida en el repositorio: `TRAINING.md`, `DESIGN.md`, `train_config.json`, `verify_base.py`, `train.py`, `sample_data/tiny.txt`
