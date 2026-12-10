# yujiepan/paddleocr-vl-1.8-tiny-random

## Resumen

`yujiepan/paddleocr-vl-1.8-tiny-random` es un checkpoint de test de inicializacion aleatoria construido a partir de la arquitectura de PaddlePaddle/PaddleOCR-VL-1.8, un modelo vision-lenguaje orientado a OCR y comprension de documentos. Lo publica el usuario yujiepan con el unico proposito de servir como banco de pruebas para pipelines de inferencia (SGLang y vLLM) y para depuracion de integraciones, no como modelo funcional.

El modelo conserva la topologia completa del original (torre de vision SigLIP, proyector patch-merge y decodificador de texto con mRoPE 3D) pero con dimensiones drasticamente reducidas: 2,83 millones de parametros frente a los 958,59 millones del checkpoint de referencia. Esto permite validar el cableado de pesos, la carga con `--trust-remote-code`, el procesado de imagenes y el servido multimodal en pocos segundos y con una huella de memoria minima.

Su relevancia es puramente de ingenieria: al mantener los mismos nombres de tensor, ids de token especiales, tabla de empaquetado de vision y esquema de configuracion plana que el modelo original, sirve para verificar que un stack de despliegue entiende la arquitectura PaddleOCR-VL antes de invertir en el modelo real. No produce salidas de OCR utiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: torre SigLIP + proyector patch-merge + decodificador transformer con mRoPE 3D |
| Parametros totales | 2.833.616 (2,83 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servido usa `--context-length 2048` |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, `model.safetensors`, 5,68 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la arquitectura de PaddleOCR-VL-1.8 con capas y anchuras reducidas. El decodificador de texto pasa de 18 capas, hidden 1.024 y MLP 3.072 a 4 capas, hidden 8 y MLP 32; las cabezas Q/KV/dim bajan de 16/2/128 a 8/4/32. La torre de vision se recorta de profundidad 27, anchura 1.152, 16 cabezas y MLP 4.304 a profundidad 4, anchura 32, 4 cabezas y MLP 64. Se mantienen invariantes el tamano de parche (14), el merge (2), la resolucion de imagen (384), la tabla de empaquetado de vision (32.768 x 32), la cabeza de pooling, el vocabulario (103.424, sin embeddings atados) y los ids de token de imagen, video e inicio de vision.

Las secciones de mRoPE 3D se reducen de [16, 24, 24] a [4, 6, 6]. Los pesos se serializan en BF16 con el layout de SGLang/vLLM (`model.layers.*`, `visual.vision_model.*`, `mlp_AR.*`, `lm_head.weight`), y el repositorio incluye la configuracion remota, el procesador y el codigo del tokenizador junto a los pesos para que `--trust-remote-code` resuelva el esquema de configuracion plana y el procesador de imagen personalizado.

No hay entrenamiento: los pesos son de inicializacion aleatoria. La model card indica que el repositorio se genero con GPT-6.1-Sol y que el checkpoint sirve para testing y depuracion.

## Capacidades

- Carga y ejecucion de la arquitectura PaddleOCR-VL completa en SGLang (verificado por el autor) y en vLLM (segun la model card, el checkpoint sigue el layout de ambos).
- Servido multimodal image-text-to-text mediante API compatible con OpenAI (`/v1/chat/completions` con `image_url` en base64).
- Verificacion del pipeline de vision: parcheo a 14 px, merge 2, resolucion 384 y tabla de empaquetado de 32.768 entradas.
- Prueba del decodificador con mRoPE 3D y de los ids de token especiales de imagen, video e inicio de vision.
- Ejecucion con tensor parallelism (`--tp 4` en el ejemplo del autor) y backend de atencion Triton.
- No realiza OCR, razonamiento ni generacion de texto coherente: al ser aleatorio, sus salidas carecen de valor semantico.

## Casos de uso

- Validacion de despliegue en SGLang: levantar el servidor con `sglang serve` y comprobar que la arquitectura PaddleOCR-VL, la torre SigLIP y el proyector patch-merge se cargan sin errores antes de pasar al modelo real de 958,59 M de parametros.
- Pruebas de integracion en CI: ejecutar un smoke test del endpoint multimodal en cada cambio de version de SGLang o vLLM sin consumir GPU de gama alta ni descargar 1,92 GB de pesos.
- Depuracion del procesador de imagen: verificar que el procesado de imagenes a 384 px, el parcheo 14/2 y la tabla de empaquetado de vision producen las secuencias esperadas.
- Verificacion de tensor parallelism: comprobar el reparto de pesos entre 4 GPUs (`--tp 4`) y el comportamiento de la atencion con backend Triton.
- Pruebas de esquema de configuracion: validar que `--trust-remote-code` resuelve la configuracion plana y el codigo de tokenizador incluidos en el repositorio.
- Desarrollo de harnesses de evaluacion de OCR: construir el andamiaje de carga de imagenes, prompts y parseo de respuestas sin depender de la disponibilidad del checkpoint grande.
- Benchmarking de infraestructura: medir latencia de arranque, tiempo de carga y overhead del servidor con un modelo de 5,68 MB como linea base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicializacion aleatoria, cualquier metrica de calidad (MMLU, OCRBench, etc.) seria carente de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos en BF16 (2,83 M de parametros, 5,68 MB en disco); el consumo real lo domina el runtime de SGLang y las reservas de cache KV.
- GPU recomendadas: cualquier GPU con soporte BF16 y Triton; el autor valida el servido con `--tp 4`, lo que implica 4 GPUs, aunque el modelo cabe holgadamente en una sola.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) con BF16.
- Opciones de despliegue: SGLang (verificado por el autor, comando de ejemplo en la model card); vLLM segun el layout de pesos declarado; llama.cpp y Ollama no estan documentados para esta arquitectura en la informacion disponible.
- Parametros de servido del ejemplo: `--dtype bfloat16 --attention-backend triton --enable-multimodal --context-length 2048 --mem-fraction-static 0.2`.
- Latencia y throughput: no disponibles; con este tamano el cuello de botella es el overhead del servidor y el procesado de imagen, no el computo del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yujiepan/paddleocr-vl-1.8-tiny-random | 2,83 M | no disponible (ejemplo con 2048) | Test y depuracion de la arquitectura PaddleOCR-VL | no disponible | Hugging Face |
| PaddlePaddle/PaddleOCR-VL-1.8 | 958,59 M (BF16, 1,92 GB) | no disponible | OCR y comprension de documentos en produccion | no disponible | Hugging Face |
| Otros modelos tiny-random de la comunidad | variable | variable | Smoke tests de arquitecturas concretas | variable | Hugging Face |

La comparacion relevante es con su modelo base: misma topologia, mismos ids de token y mismo layout de pesos, pero con un factor de reduccion de aproximadamente 338x en numero de parametros y de 338x en tamano de checkpoint.

## Limitaciones y advertencias

- Pesos de inicializacion aleatoria: no aprende nada, no realiza OCR y sus salidas son ruido. No debe usarse en produccion ni para evaluar calidad.
- Licencia no declarada: la model card no especifica licencia, por lo que el uso comercial queda sin marco juridico claro hasta consultar la licencia del modelo base PaddlePaddle/PaddleOCR-VL-1.8.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica.
- Longitud de contexto no declarada: el valor 2048 aparece solo como parametro del ejemplo de servido, no como especificacion del modelo.
- Dependencia de `--trust-remote-code`: el repositorio incluye codigo de configuracion, procesador y tokenizador; ejecutarlo implica confiar en codigo de terceros.
- Requiere el stack adecuado: la arquitectura necesita SGLang o vLLM con soporte de PaddleOCR-VL; herramientas genericas como llama.cpp no estan documentadas para este modelo.
- No sustituye al modelo base para validar calidad: sirve para probar el cableado de inferencia, no el comportamiento del modelo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/paddleocr-vl-1.8-tiny-random
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Script de creacion: `.meta/create_model.py` (dentro del repositorio)
- Estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generacion: `.meta/env.json` (dentro del repositorio)
- SGLang: no se proporciona enlace en la informacion disponible
- vLLM: no se proporciona enlace en la informacion disponible
