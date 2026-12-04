# netprojects/WeVisOne-VL-4B-MLX-6bit

## Resumen

WeVisOne-VL-4B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo Tencent WeVisOne-VL-4B, un modelo de vision-lenguaje de aproximadamente 4.830 millones de parametros orientado a percepcion visual estructurada. Lo publica el usuario netprojects como conversion del checkpoint original de Tencent, empaquetada especificamente para el framework MLX de Apple, lo que permite ejecutarlo de forma nativa en hardware Apple Silicon (chips M-series).

El modelo resuelve tareas de image-to-text con salida estructurada: reconocimiento optico de caracteres (OCR), deteccion de objetos mediante bounding boxes y localizacion de puntos (visual grounding). A diferencia de los VLM puramente conversacionales, esta pensado para devolver informacion espacial precisa en formato texto estructurado, lo que lo hace util en pipelines de extraccion documental y analisis de imagenes.

Su relevancia actual radica en dos factores: la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y el formato MLX en 6 bits, que reduce el peso a 4,42 GB (incluyendo el vision tower en BF16) y posibilita la inferencia local en equipos Apple sin GPU dedicada. La arquitectura declarada en los tags es qwen3_vl, con una ventana de contexto que no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (vision-lenguaje, transformer con vision tower) |
| Parametros totales | 4.830.581.248 (~4,83 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el modelo base admite otras precisiones, no detalladas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con atribucion a Tencent y terceros en LICENSE) |
| Formato de pesos | safetensors (MLX, 6 bits); vision tower en BF16 |

Otros datos: tamano del repo 4,4 GB, pesos 4,42 GB, libreria mlx, pipeline image-text-to-text, 28 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es Tencent WeVisOne-VL-4B, construido sobre una arquitectura de tipo qwen3_vl: un transformer de lenguaje acoplado a un vision encoder (vision tower) que procesa las imagenes y las proyecta al espacio del modelo de texto. La conversion aqui publicada mantiene el vision tower en BF16 mientras cuantiza el resto de pesos a 6 bits para MLX, conservando la plantilla de chat original del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion no los detalla. La innovacion tecnica destacable de esta version es la propia cuantizacion MLX en 6 bits: el autor indica que mantiene la paridad con la referencia MLX BF16 en las 13 pruebas de OCR, cuenta correctamente las 16 piezas de un tablero de ajedrez y rechaza correctamente los dos objetivos ausentes en un conjunto de seis imagenes reales. Ademas, el autor advierte explicitamente de que estas builds no implementan mascaras de segmentacion ni alpha matting, y que el decodificador de pixeles independiente de Tencent no esta incluido.

## Capacidades

- Reconocimiento optico de caracteres (OCR) con salida de texto estructurado, incluyendo deteccion de palabras en formato de caja.
- Visual grounding: devolucion de bounding boxes para objetos o regiones de la imagen.
- Localizacion por puntos (points) sobre elementos de la imagen.
- Percepcion imagen-a-texto conversacional (pipeline image-text-to-text).
- Salida estructurada en texto, adecuada para post-procesado automatico.
- Inferencia local en Apple Silicon mediante MLX.
- No soporta segmentacion (mascaras) ni alpha matting.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de documentos: el modelo extrae texto de imagenes de facturas, formularios o tickets mediante OCR con salida estructurada, lo que permite mapear los campos detectados a un esquema de datos sin post-procesado manual complejo.
- Automatizacion de inventario visual: dado que devuelve bounding boxes, puede localizar y contar objetos en fotografias de estanterias o almacenes, integrándose en un pipeline que registre posiciones y cantidades.
- Verificacion de contenido grafico en CI/CD: en un flujo de QA de aplicaciones, el modelo puede analizar capturas de pantalla y localizar elementos de interfaz por coordenadas, util para pruebas de regresion visual.
- Analisis de tableros y juegos: el autor valida la cuenta de 16 piezas de ajedrez, de modo que el modelo sirve para tareas de conteo y localizacion en imagenes de tableros o escenas estructuradas.
- Asistencia a personas con discapacidad visual: la localizacion por puntos y cajas permite describir la posicion de objetos en una escena capturada por la camara del dispositivo, ejecutandose localmente en un Mac o iPad con MLX.
- Procesamiento de imagenes medicas o tecnicas (con supervision): la deteccion de regiones y puntos puede apoyar el etiquetado asistido de imagenes donde se requiera localizar areas de interes, siempre con revision humana.
- Prototipado rapido en equipos Apple: al pesar 4,42 GB y ejecutarse con `mlx_vlm.generate`, permite iterar sobre flujos de vision-lenguaje en un portatil Apple sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta validaciones cualitativas del autor: paridad con la referencia MLX BF16 en 13 items de OCR, conteo correcto de 16 piezas de ajedrez y rechazo de dos objetivos ausentes en seis casos de imagenes reales.

## Requisitos de hardware

- VRAM/espacio estimado: los pesos ocupan 4,42 GB; en Apple Silicon la memoria unificada debe acomodar los pesos mas el estado de inferencia, por lo que se recomienda al menos 8 GB de memoria unificada y, para margen comodo, 16 GB.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA ni AMD, ya que MLX es un framework de Apple.
- Cabe en consumer hardware: si, en cualquier Mac con chip Apple Silicon y memoria suficiente; no requiere GPU dedicada.
- Opciones de despliegue: MLX (`mlx_vlm.generate`), con el paquete mlx-vlm. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al ser un formato especifico de MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WeVisOne-VL-4B-MLX-6bit (este) | ~4,83 B | no disponible | MLX 6 bits | Apache 2.0 | Conversion MLX de Tencent WeVisOne-VL-4B, orientada a OCR y grounding |
| tencent/WeVisOne-VL-4B (base) | ~4,83 B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo original, incluye decodificador de pixeles para segmentacion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No implementa mascaras de segmentacion ni alpha matting; el decodificador de pixeles de Tencent no esta incluido, por lo que no sirve para tareas de segmentacion.
- La cuantizacion a 6 bits puede degradar la precision en tareas finas de localizacion o en imagenes con texto pequeno, aunque el autor reporta paridad con BF16 en sus pruebas.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje: puede generar texto o coordenadas plausibles pero incorrectas, especialmente en escenas ambiguas.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos o conversaciones largas.
- Dependencia exclusiva del ecosistema MLX y hardware Apple Silicon; no desplegable en infraestructura NVIDIA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero el archivo LICENSE incluye atribuciones a Tencent y terceros que conviene revisar antes de redistribuir.
- Modelo con muy poca adopcion (28 descargas, 0 likes) y validaciones limitadas a conjuntos pequenos del autor; requiere evaluacion propia antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeVisOne-VL-4B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- Revision concreta del modelo base referenciada: https://huggingface.co/tencent/WeVisOne-VL-4B/tree/6b44a45873b4bbc7dca383922504430dc60eca23
- Libreria MLX: https://github.com/ml-explore/mlx
- Paquete mlx-vlm: https://github.com/Blaizzy/mlx-vlm
