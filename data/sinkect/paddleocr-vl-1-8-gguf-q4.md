# sinkect/PaddleOCR-VL-1.8-GGUF-Q4

## Resumen

PaddleOCR-VL-1.8-GGUF-Q4 es una cuantizacion en formato GGUF del modelo PaddleOCR-VL 1.8, un sistema de reconocimiento optico de caracteres (OCR) multimodal desarrollado originalmente por PaddlePaddle. Esta version concreta la publica el usuario sinkect y su objetivo es hacer viable la inferencia del modelo en entornos con recursos limitados, incluido el navegador mediante wllama, al reducir el peso total de 1,69 GB (BF16) a 856 MB.

El modelo combina un decodificador de aproximadamente 466 millones de parametros con un proyector de vision separado, lo que le permite procesar recortes de imagen que contienen una unica region de texto y devolver la transcripcion correspondiente. La cuantizacion emplea Q4_K_M para el decodificador y Q8_0 para el proyector de vision, manteniendo este ultimo en mayor precision porque el rendimiento en CPU con BF16 resulta aproximadamente 17 veces mas lento.

Su relevancia practica reside en la posibilidad de ejecutar OCR multilingue (japones, coreano, chino e ingles, segun las pruebas del autor) en hardware modesto o incluso dentro del navegador, con una licencia Apache-2.0 heredada del modelo original que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de vision-lenguaje para OCR (decodificador transformer mas proyector de vision), segun el modelo base PaddleOCR-VL 1.8 |
| Parametros totales | 466.654.208 (decodificador, dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (decodificador), Q8_0 y F16 (proyector de vision) |
| Idiomas soportados | Japones, coreano, chino e ingles (segun las pruebas del autor; no se declara una lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: decodificador y mmproj) |

## Arquitectura y entrenamiento

El modelo sigue el diseno multimodal de PaddleOCR-VL: un codificador de vision que procesa el recorte de imagen, un proyector que traduce las representaciones visuales al espacio del lenguaje y un decodificador de tipo transformer que genera el texto reconocido. En esta publicacion, el decodificador se ha cuantizado a Q4_K_M con `llama-quantize` (build 10621 de llama.cpp) y el proyector se ha recuantizado con `requant_mmproj.py` de gguf-py: los pesos 2-D con longitud de fila multiplo de 32 pasan a Q8_0, `ffn_down` (longitud de fila 4304) pasa a F16 y el resto de tensores, incluidos los F32 y los metadatos, se copian sin cambios.

Ambos ficheros derivan de la release oficial BF16 `PaddlePaddle/PaddleOCR-VL-1.8-GGUF` (revision `160d75a`). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El autor no compara el decodificador Q4_K_M con el BF16 en calidad, aunque si verifica que el proyector Q8_0 produce salidas identicas al BF16 en 15 recortes limpios de texto.

## Capacidades

- Reconocimiento optico de caracteres sobre recortes de imagen que contienen una unica region de texto.
- Transcripcion de texto japones en formato vertical, incluidos bocadillos de manga, tramas de semitono, artefactos JPEG y tipografias de distinto tamano.
- OCR en coreano, chino e ingles, segun las pruebas realizadas por el autor.
- Robustez ante degradaciones de imagen: recortes reducidos de escala, desenfocados y comprimidos con JPEG.
- Ejecucion en navegador mediante wllama y en local con `llama-mtmd-cli`.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni procesamiento de audio.

## Casos de uso

- Digitalizacion de manga y comics: el modelo esta especificamente probado con texto japones vertical en bocadillos y tramas de semitono, por lo que puede alimentar pipelines de traduccion o indexacion de paginas escaneadas recortando cada globo como region independiente.
- Extraccion de texto de documentos escaneados en ingles y chino: al aceptar recortes de una sola region, encaja en un flujo previo de deteccion de regiones que envie cada bloque al modelo para su transcripcion.
- OCR en el navegador: gracias al peso reducido (856 MB en dos ficheros) y a la integracion con wllama, permite transcribir imagenes localmente sin enviar datos a un servidor, util en aplicaciones de privacidad sensible.
- Procesamiento por lotes en CPU: la cuantizacion Q8_0 del proyector evita la penalizacion de velocidad del BF16 en CPU (hasta 17 veces mas lento), lo que hace viable el despliegue en servidores sin GPU.
- Digitalizacion de archivos historicos o prensa con texto coreano o japones: la tolerancia a desenfoque y compresion JPEG documentada en las pruebas permite abordar escaneos de calidad irregular.
- Integracion en herramientas de accesibilidad: transcripcion de texto contenido en imagenes para lectores de pantalla o sistemas de sintesis de voz, ejecutandose en local en equipos de usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible. El autor unicamente reporta una prueba cualitativa sobre 30 recortes sinteticos de texto: en los 15 recortes limpios, el proyector BF16 y el Q8_0 dieron salidas identicas (15 de 15 correctas); los 15 recortes degradados se ejecutaron solo con los ficheros cuantizados y no se comparo el decodificador Q4_K_M con el BF16.

| Prueba | Resultado |
|---|---|
| Recortes limpios (15) | 15/15 correctos con mmproj Q8_0 y con BF16 |
| Recortes degradados (15) | ejecutados solo con ficheros cuantizados; sin comparacion publicada |
| Comparacion decodificador Q4_K_M vs BF16 | no realizada |

## Requisitos de hardware

- VRAM estimada: los dos ficheros suman 856 MB en disco; la inferencia requiere cargar decodificador (286 MB) y proyector (570 MB), por lo que cabe holgadamente en GPUs con 2 GB o mas de memoria.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con 2 GB de VRAM o mas.
- Opciones de despliegue: `llama-mtmd-cli` de llama.cpp (comando documentado por el autor), wllama para navegador y, en general, cualquier runtime compatible con GGUF y mmproj.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor solo indica que el proyector BF16 es aproximadamente 17 veces mas lento que Q8_0 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sinkect/PaddleOCR-VL-1.8-GGUF-Q4 | 466 M (decodificador) | no disponible | GGUF (Q4_K_M + Q8_0) | Apache-2.0 | 856 MB, orientado a navegador y CPU |
| PaddlePaddle/PaddleOCR-VL-1.8-GGUF (oficial) | 466 M (decodificador) | no disponible | GGUF BF16 | Apache-2.0 | 1,69 GB, mayor precision, mas lento en CPU |
| PaddlePaddle/PaddleOCR-VL-1.8 (original) | 466 M (decodificador) | no disponible | safetensors | Apache-2.0 | Pesos sin cuantizar del modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las pruebas cualitativas del autor.

## Limitaciones y advertencias

- El modelo espera un recorte de una unica region de texto con el prompt `OCR:`; no esta pensado para procesar paginas completas sin un paso previo de deteccion de regiones.
- El decodificador Q4_K_M no se ha comparado con el BF16, por lo que no hay garantia documentada de que la calidad se mantenga en todos los casos.
- Las pruebas se limitan a 30 recortes sinteticos; no hay evaluacion sobre corpus reales ni metricas formales (CER, WER).
- No se declara una lista oficial de idiomas soportados; los idiomas probados (japones, coreano, chino, ingles) no deben extrapolarse a otros sin verificacion.
- Riesgo de alusionacion inherente a los modelos generativos: puede producir transcripciones plausibles pero incorrectas en imagenes de baja calidad o tipografias inusuales.
- No se documentan sesgos especificos del modelo base ni del proceso de cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo PaddleOCR-VL original; conviene revisar las condiciones de la release oficial por si existieran terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sinkect/PaddleOCR-VL-1.8-GGUF-Q4
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Release GGUF oficial BF16: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8-GGUF
- wllama (runtime en navegador): https://github.com/ngxson/wllama
