# SkyIsNotGreen/openfg-spatial-2x-v6-residual-synthetic

## Resumen

OpenFG Spatial 2x v6 residual synthetic es un modelo de superresolucion de imagen 2x desarrollado por SkyIsNotGreen como parte del proyecto OpenFG, un escalador de video para videojuegos con runtime en Vulkan. A diferencia de los modelos de upscaling que predicen el fotograma completo en alta resolucion, esta red es un refinador residual anclado a EASU: recibe la imagen de baja resolucion junto con una linea base EASU+RCAS4 reducida 2x por box-downsampling y predice un residuo con signo que se suma a la imagen EASU, con un clamp inferior en -0.01 y un clamp final en [0, 1].

El modelo se ha entrenado exclusivamente con escenas sinteticas procedurales, sin capturas de juegos ni pesos derivados de juegos, lo que permite distribuirlo bajo licencia MIT. Se publica como candidato de integracion publica, no como una afirmacion de calidad sobre juegos reales. Su relevancia radica en que demuestra una arquitectura hibrida portable (EASU como linea base con refinamiento neuronal selectivo por tiles) que puede ejecutarse en GPU mediante Vulkan y ONNX.

El repositorio incluye los pesos en ONNX y en formato propietario OFG para Vulkan, una puerta logistica portable de 31 caracteristicas para seleccionar tiles, metadatos de contrato y un vector de prueba fijo. El tamano del repositorio figura como 0.0 GB en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional residual anclada a EASU (entrada de 6 canales: `low` + `easu_low`; salida: residuo con signo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, `model.onnx` + `model.onnx.data`), OFG (`model.ofg`, formato `OFGNEUR1` v2 para Vulkan) |

## Arquitectura y entrenamiento

La red es un refinador residual: en lugar de predecir un fotograma de alta resolucion completo, toma la imagen de baja resolucion y una linea base EASU+RCAS4 reducida 2x mediante box-downsampling (6 canales de entrada en total) y predice un residuo pequeno con signo. El residuo se anade a la imagen EASU con un clamp inferior de -0.01 en despliegue y un clamp final en [0, 1]. La cola no inicializada es cero, de modo que el entrenamiento parte de un EASU exacto. El script de entrenamiento referenciado en la model card usa `--arch easu_residual`, parches de 128, `--channels 20`, `--blocks 3`, 60 epocas, learning rate 2e-4, `--hud-weight 16`, `--lpips-weight 0.1` y `--grad-weight 0.5`, con 4 muestras por imagen.

El entrenamiento se realizo unicamente con escenas sinteticas procedurales generadas por `tools/scaler-lab/gen_synthetic.py` (16 fotogramas a 1280x720 con opcion estilizada). No se emplearon capturas de juegos, pesos entrenados con juegos, vectores derivados de juegos, imagenes externas ni fuentes externas. El paquete es `0.6.0-synthetic-residual`, con formato de runtime `OFGNEUR1` v2 residual sobre EASU, solo 2x y solo SDR. El runtime de rejilla fina actual usa su propio detector de detalle DCT y planificador de movimiento; `gate-synthetic-q0.json` se mantiene para la ruta hibrida heredada de 31 caracteristicas y debe pasarse a `--filter hybrid` en la CLI actual.

## Capacidades

- Superresolucion 2x de imagenes y fotogramas de video, restringida a factores exactos de 2x (720p a 1440p, 1080p a 4K).
- Refinamiento residual sobre una linea base EASU+RCAS4, con clamp inferior de -0.01 y clamp final en [0, 1].
- Puerta logistica portable de 31 caracteristicas (`gate-synthetic-q0.json`, `min_score: 0.0`) para seleccionar que tiles reciben refinamiento neuronal.
- Ejecucion en GPU mediante runtime Vulkan (`model.ofg`) y validacion mediante ONNX opset 17 (`model.onnx`).
- Modo hibrido con fallback a EASU/RCAS para rutas no cubiertas (HDR/10-bit, factores distintos de 2x, `--filter neural` simple).
- Sin capacidades de texto, codigo, vision semantica, tool calling ni agentes: es un modelo de image-to-image puro.

## Casos de uso

- Escalado de juegos en tiempo real a 2x: el runtime Vulkan consume `model.ofg` en la ruta hibrida (`--filter hybrid --preset balanced`), usando EASU+RCAS como linea base a pantalla completa y anadiendo el residuo neuronal solo en los tiles seleccionados por la puerta. Es adecuado porque el coste computacional se limita a los tiles activados.
- Integracion en pipelines de video con ONNX Runtime: `model.onnx` permite validar el modelo en Python o en cualquier runtime ONNX antes de desplegarlo en Vulkan, comparando la salida con `test-vector/residual.npy` (tolerancia de 2e-3, maximo absoluto medido ~3.0e-7).
- Verificacion de contrato en CI: el script `tools/model-contract.py --require-expected` comprueba hashes, metadatos y el vector de prueba fijo, lo que permite integrar el modelo en un pipeline de integracion continua sin GPU.
- Investigacion sobre refinadores residuales anclados a filtros clasicos: el codigo de entrenamiento (`train_residual.py`) y el generador sintetico (`gen_synthetic.py`) permiten reproducir el entrenamiento con semilla fija (1234) y estudiar el compromiso DISTS/SSIM en el conjunto sintetico `blocks`.
- Prototipado de escaladores hibridos con puerta por tiles: `gate-config.json` define tile, halo, feather, presets y fallbacks, util para experimentar con politicas de seleccion de tiles antes de portarlas a un motor propio.
- Validacion de portabilidad de runtime: el vector fijo `test-vector/` (entrada NCHW float32 de 640x360, `easu.npy`, `easu_low.npy`, `residual.npy`, `output.npy` y `expected.png`) sirve para comprobar que una implementacion nueva reproduce el composito dentro de 1 LSB en el patron de prueba determinista del runtime Vulkan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas sinteticas en `metrics.json` y un compromiso DISTS/SSIM en el conjunto sintetico `blocks`, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el numero de parametros no figura en la informacion; el repo ocupa 0.0 GB).
- GPU recomendadas: no disponible. El runtime de referencia es Vulkan (`model.ofg`), por lo que se orienta a GPU con soporte Vulkan; la validacion alternativa es ONNX.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: runtime Vulkan propio (`openfg-scaler --filter hybrid`), ONNX Runtime (opset 17), y una ruta opcional de validacion con ncnn que no cubre los modelos residuales v2.
- Latencia y throughput: no disponibles. La puerta por tiles limita el refinamiento neuronal a los tiles seleccionados, con EASU+RCAS como linea base a pantalla completa.

## Comparativa con modelos similares

| Modelo | Tipo | Factor | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenFG Spatial 2x v6 residual synthetic | Refinador residual sobre EASU, runtime Vulkan | 2x | MIT | Pesos ONNX y OFG en Hugging Face | Solo sintetico, solo SDR |
| EASU+RCAS (linea base clasica) | Filtro espacial clasico | 2x | no disponible | Integrado en el runtime OpenFG | Es la linea base sobre la que actua este modelo |
| NVIDIA DLSS | Superresolucion neuronal propietaria | Variable | Propietaria | Solo con hardware NVIDIA | La model card indica que no se usan assets de DLSS |
| AMD FSR 4 | Superresolucion neuronal propietaria | Variable | Propietaria | Solo con hardware AMD | La model card indica que no se usan binarios, pesos ni shaders derivados de FSR 4 |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo y puerta entrenados solo con datos sinteticos; la model card lo declara explicitamente como candidato de integracion publica y no como una afirmacion de calidad sobre juegos reales.
- No es un reemplazo de EASU: la ruta desplegada es la hibrida con fallback a EASU.
- Solo 2x: 720p a 1440p o 1080p a 4K. El caso 1080p a 1440p (1.33x) permanece en EASU/RCAS.
- Solo SDR: las rutas HDR/10-bit y las rutas no 2x quedan en fallback EASU/RCAS.
- `--filter neural` simple rechaza este archivo de pesos residual v2 con un error explicito; debe usarse `--filter hybrid` junto con `gate-synthetic-q0.json`.
- La ruta opcional de validacion con ncnn no cubre los modelos residuales v2.
- La reproduccion depende de manifiestos y referencias EASU que viven fuera del repositorio.
- Licencia MIT para codigo y pesos sinteticos; no se usan assets de NVIDIA DLSS ni Lossless Scaling, ni binarios, pesos o shaders derivados de AMD FSR 4.
- No se han publicado resultados de benchmarks ni datos de sesgo o alucinacion en la informacion disponible (el modelo no genera texto).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SkyIsNotGreen/openfg-spatial-2x-v6-residual-synthetic
- Codigo, runtime Vulkan, herramientas de entrenamiento y documentacion: https://github.com/sky-is-green/openfg
- Documentacion de la puerta hibrida: https://github.com/sky-is-green/openfg/blob/neural-hybrid/docs/GATE.md
- Documentacion del escalador: https://github.com/sky-is-green/openfg/blob/neural-hybrid/docs/SCALER.md
- Whitepaper (seccion 10.4, escalador espacial neuronal): https://github.com/sky-is-green/openfg/blob/neural-hybrid/docs/OPENFG-WHITEPAPER.md
