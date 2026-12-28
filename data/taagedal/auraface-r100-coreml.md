# taagedal/auraface-r100-coreml

## Resumen

AuraFace R100 (Core ML) es una conversion determinista al formato Core ML (`mlpackage`) del modelo de reconocimiento facial `fal/AuraFace-v1` de fal.ai, publicada por el usuario taagedal. El artefacto deriva de `glintr100.onnx` (revision `af6d057c9b0ec4071d4c49c80e3539258798b609`) y esta pensado para ejecutar reconocimiento facial en local sobre Apple Silicon dentro del proyecto Aagedal Photo Agent.

El modelo no es de generacion de texto ni un modelo de lenguaje: es un extractor de embeddings faciales de 512 dimensiones con arquitectura ArcFace. Recibe una imagen RGB de 112x112 en formato NCHW normalizada con `(x - 127.5) / 127.5` y devuelve un vector que el consumidor debe normalizar L2 antes de comparar. Su relevancia es operativa: permite inferencia on-device sin dependencias de ONNX Runtime en macOS/iOS, con pesos empaquetados en un unico `weight.bin` de unos 130 MB.

El repositorio ocupa 0,1 GB y se publica bajo licencia Apache 2.0, heredada del modelo original de fal.ai. No incluye informacion sobre idiomas, pipeline de Hugging Face ni metricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con cabecera/objetivo de entrenamiento ArcFace (detalles de backbone no disponibles) |
| Parametros totales | no disponible (pesos de 130.342.208 bytes en `weight.bin`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x112x112) |
| Tipos de cuantizacion | no disponible (conversion Core ML; no se especifica precision de pesos) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML `mlpackage` (`model.mlmodel` + `weights/weight.bin`) |
| Entrada | `input`, float32, `[1, 3, 112, 112]`, NCHW, RGB, normalizacion `(x - 127.5) / 127.5` |
| Salida | `embedding`, vector de 512 dimensiones (normalizacion L2 a cargo del llamante) |
| Version del espacio de embeddings | 3 |
| Modelo base | fal/AuraFace-v1 (`glintr100.onnx`, revision `af6d057c9b0ec4071d4c49c80e3539258798b609`) |
| Libreria | coreml |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un extractor de identidad facial basado en ArcFace, segun las etiquetas de la model card y el origen declarado (`glintr100.onnx`, correspondiente a una red de reconocimiento facial de tipo ResNet-100 en la nomenclatura habitual de esos checkpoints). La conversion a Core ML es determinista y conserva la interfaz del modelo original: entrada de 112x112 píxeles RGB normalizada en el rango [-1, 1] y salida de embedding de 512 dimensiones.

No se dispone de datos sobre el conjunto de entrenamiento, numero de identidades, volumen de imagenes, funciones de perdida concretas ni proceso de ajuste del modelo base `fal/AuraFace-v1`. La model card del artefacto Core ML unicamente documenta la interfaz, las huellas SHA-256 de los ficheros del paquete y la procedencia del modelo original.

Integridad del paquete publicada por el autor:

| Fichero | Bytes | SHA-256 |
|---|---:|---|
| `AuraFaceR100.mlpackage/Manifest.json` | 617 | `d2d7d38c9b21464299e620f0b87bf8037fde9d776174b9fc871508c4eb92be0a` |
| `AuraFaceR100.mlpackage/Data/com.apple.CoreML/model.mlmodel` | 254.596 | `b60588562fd76717d0d6ddcfcb8a4bf2d2bda3d61b356721b379318adf366f85` |
| `AuraFaceR100.mlpackage/Data/com.apple.CoreML/weights/weight.bin` | 130.342.208 | `c189aaf7d6758dafb1603b4ea7f7c2161b69639434ddbce800e0cc632b26d7e0` |

## Capacidades

- Extraccion de embeddings faciales de 512 dimensiones a partir de recortes alineados de 112x112.
- Comparacion de identidades mediante similitud coseno o distancia euclidea sobre los embeddings L2-normalizados.
- Verificacion 1:1 (misma persona / distinta persona) y agrupacion 1:N (clustering de caras en un conjunto de fotos).
- Ejecucion on-device en Apple Silicon mediante Core ML, sin runtime ONNX.
- Interfaz fija y determinista: un tensor de entrada y un tensor de salida, lo que simplifica la integracion en pipelines nativos.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No incluye deteccion de caras ni alineacion: el llamante debe proporcionar el recorte ya alineado a 112x112.

## Casos de uso

- Organizacion de bibliotecas fotograficas personales en macOS/iOS: el modelo genera un embedding por cara detectada y un algoritmo de clustering agrupa las fotos por persona, aprovechando la ejecucion local para no enviar imagenes a la nube.
- Control de acceso en dispositivos Apple: verificacion 1:1 entre la captura de la camara y el embedding almacenado en el llavero del dispositivo, con latencia baja al ejecutarse en Neural Engine.
- Deduplicacion y curacion de catalogos de imagenes en aplicaciones de gestion documental o editorial: detecta apariciones repetidas de la misma persona para consolidar metadatos.
- Etiquetado asistido en herramientas de fotografia profesional: propone nombres de personas a partir de embeddings ya etiquetados manualmente en el proyecto.
- Filtrado previo en pipelines de vision por computador: reduce el coste de modelos mayores descartando imagenes sin coincidencia de identidad mediante una pasada barata.
- Aplicaciones de privacidad por diseno: al ejecutarse en local, permite funciones de reconocimiento facial sin transferir datos biometricos a servidores externos, lo que facilita el cumplimiento de normativa de proteccion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (por ejemplo, tasas de verificacion en LFW, CFP-FP o AgeDB) ni mediciones de latencia o throughput.

## Requisitos de hardware

- Inferencia exclusivamente en plataformas Apple compatibles con Core ML (macOS e iOS con Apple Silicon o Neural Engine); no hay versiones para GPU NVIDIA ni CPU x86 documentadas.
- Huella en disco: unos 130 MB de pesos mas los 254 KB del grafo `mlmodel`, dentro de un repositorio de 0,1 GB.
- VRAM: no aplica en el sentido convencional; en Apple Silicon se comparte memoria unificada y los pesos caben holgadamente en cualquier configuracion (8 GB o superior).
- Cabe en dispositivos de consumo Apple (Mac con M1 o posterior, iPhone/iPad recientes) y en equipos con Neural Engine.
- Opciones de despliegue: Core ML directamente, integracion en apps Swift/Objective-C mediante `MLModel`, y conversion posterior a `.mlmodelc` para carga rapida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AuraFace R100 (Core ML) | Reconocimiento facial ArcFace | 512 dim | Core ML `mlpackage` | Apache 2.0 | Conversion del modelo de fal.ai para Apple Silicon; 130 MB de pesos |
| fal/AuraFace-v1 | Reconocimiento facial ArcFace | 512 dim | ONNX (`glintr100.onnx`) | Apache 2.0 | Modelo original; requiere ONNX Runtime |
| InsightFace `buffalo_l` / `w600k_r50` | Reconocimiento facial ArcFace | 512 dim | ONNX | Uso no comercial en algunas variantes | Backbone ResNet-50; ampliamente usado en la comunidad |
| ArcFace R100 (referencia original) | Reconocimiento facial ArcFace | 512 dim | Multiples | Codigo de investigacion con restricciones | Backbone ResNet-100; pesos distribuidos por separado |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no detecta ni alinea caras: cualquier desviacion en el recorte 112x112 degrada la calidad del embedding.
- El espacio de embeddings esta versionado (version 3); mezclar embeddings de versiones distintas invalida las comparaciones.
- Los umbrales de similitud dependen del caso de uso y no vienen documentados en la ficha; deben calibrarse empiricamente.
- Riesgo de sesgo demografico inherente a los sistemas de reconocimiento facial; no se han publicado evaluaciones de equidad.
- El rendimiento en condiciones de baja iluminacion, oclusiones, perfiles extremos o imagenes de baja resolucion no esta documentado.
- Riesgo de falsos positivos y negativos en verificacion 1:1 y en agrupacion 1:N; no se han publicado tasas de error.
- Uso de datos biometricos: sujeto a normativas como el RGPD; se recomienda consentimiento explicito aunque la inferencia sea local.
- La licencia Apache 2.0 del artefacto hereda del modelo base; no se documentan restricciones adicionales del autor de la conversion.
- El autor declara la conversion como determinista, pero no se documenta la version de herramientas de Core ML usada ni la compatibilidad minima del sistema operativo.

## Enlaces

- [Hugging Face: taagedal/auraface-r100-coreml](https://huggingface.co/taagedal/auraface-r100-coreml)
- [Modelo base: fal/AuraFace-v1](https://huggingface.co/fal/AuraFace-v1)
- [Aagedal Photo Agent (repositorio)](https://github.com/aagedal/Aagedal-Photo-Agent)
- [Documentacion de Core ML](https://developer.apple.com/documentation/coreml)
