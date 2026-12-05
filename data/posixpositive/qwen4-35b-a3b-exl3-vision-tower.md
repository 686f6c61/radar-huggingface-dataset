# posixpositive/Qwen4-35B-A3B-EXL3-vision-tower

## Resumen

Qwen4-35B-A3B-EXL3-vision-tower es un repositorio auxiliar publicado por el usuario posixpositive que restaura la torre de vision del modelo Qwen/Qwen4-35B-A3B en formato bf16, empaquetada en un unico archivo safetensors. No se trata de un modelo entrenado de forma independiente, sino de un extracto de los pesos visuales originales del modelo base de Qwen, que las conversiones EXL3 descartan al cuantizar unicamente la parte de texto. El paquete permite que un pack EXL3 de Qwen4-35B-A3B, hasta ahora solo texto, recupere capacidades multimodales sin necesidad de parchear el motor de inferencia ni reconfigurar nada.

El problema que resuelve es concreto: el index de pesos del pack EXL3 publicado no contiene ninguna clave `model.visual.*`, aunque el `config.json` sigue declarando la `vision_config` completa (27 capas, hidden 1152, 16 cabezas, patch 16, merge espacial 2, `out_hidden_size` 2048). Este repositorio aporta los 333 tensores bf16 que faltan, tomados literalmente de los shards 11, 31, 32 y 33 de los 33 que componen el modelo upstream, y los reempaqueta en `vision_tower_bf16.safetensors` (893 MB) con el formato exacto que espera el cargador `VisualTower::load` de veloGB10.

Es relevante para quienes despliegan el pack EXL3 de 5,13 bpw en un DGX Spark / GB10 y necesitan vision sin renunciar a la cuantizacion del texto. El repositorio no anade entrenamiento, fine-tuning ni recuantizacion: los tensores son valores upstream sin modificar, y la licencia Apache 2.0 del modelo base se conserva. El autor incluye ademas un script reproducible (`build_vision_tower.py`) para regenerar el archivo desde los shards originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B (MoE multimodal); este repo aporta solo la torre de vision (ViT de 27 capas) |
| Parametros totales | No disponible para el modelo base en la informacion proporcionada; la torre de vision pesa 893 MB en bf16 (333 tensores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | La torre se distribuye en bf16 sin cuantizar; pensada para acompanar packs EXL3 (probado con 5,13 bpw, `h6_ng8`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico `vision_tower_bf16.safetensors`, 333 tensores bf16) |

## Arquitectura y entrenamiento

La torre de vision sigue la geometria declarada en la `vision_config` del modelo base: 27 bloques transformer, ancho oculto de 1152, 16 cabezas de atencion, patch de 16 px, merge espacial 2x2 y proyeccion de salida a `out_hidden_size` 2048. El preprocesador redimensiona las imagenes a un lado mayor de 1024 px (`--image-max-edge`) y los tokens de imagen se insertan en el `image_token_id` 248056. La ruta multimodal usa `mrope` con `mrope_section: [11, 11, 10]` y `mrope_interleaved: true`, parametros ya presentes en el `config.json` del pack EXL3 y que el cargador de veloGB10 aprovecha sin cambios.

No hay entrenamiento ni ajuste alguno en este repositorio: los 333 tensores se extraen verbatim de los shards upstream `model-00011`, `-00031`, `-00032` y `-00033` (de 33) y se re-guardan con sus nombres originales. El autor indica que la torre se carga en bf16 junto a los pesos de texto EXL3, que es la forma soportada por veloGB10, y que el archivo es independiente del bpw del pack, por lo que deberia servir para cualquier conversion del mismo modelo base (aunque esto es razonamiento, no medicion). El script `build_vision_tower.py` permite regenerar el archivo de forma reproducible.

## Capacidades

- Comprension de imagenes: descripcion de contenido visual (color y forma), verificada con una imagen sintetica de un disco azul sobre blanco que el modelo describe como "The image contains a blue circle".
- OCR literal: lectura verbatim de texto en imagen, verificada con una imagen que contiene `HELLO 42` y que el modelo reproduce exactamente, ejercitando preprocesador, merge 2x2 y seccion mrope de forma conjunta.
- Generacion de texto multimodal: al cargar la torre, el pack EXL3 pasa de solo texto a image-text-to-text sin regresion en generaciones puramente textuales.
- Contabilidad de tokens de imagen: una imagen de 448x448 consume 233 tokens de prompt (parches 28x28, merge 2x2, 196 tokens de imagen mas texto), coherente con la geometria de la config.
- Compatibilidad con el pipeline `image-text-to-text` declarado en Hugging Face.
- Capacidades de texto del modelo base (razonamiento, codigo, tool calling, agentes, multilingue): no verificadas en la informacion proporcionada para este pack.

## Casos de uso

- Despliegue multimodal sobre pack EXL3 en DGX Spark / GB10: descargar `vision_tower_bf16.safetensors` en el directorio del pack y arrancar el servidor; la linea de boot de `exl3-serve` confirma "vision ON" con la torre cargada, sin parchear el motor ni editar la config.
- Digitalizacion y extraccion de texto de imagenes (OCR): el modelo reproduce literalmente cadenas como `HELLO 42`, lo que permite usarlo en pipelines de captura de tickets, etiquetas o formularios escaneados donde la fidelidad verbatim es critica.
- Descripcion y clasificacion de imagenes: la verificacion con formas y colores indica utilidad para tareas de etiquetado visual, moderacion de contenido o generacion de metadatos en catalogos.
- Evaluacion de conversiones cuantizadas: sirve como referencia para comprobar que un pack EXL3 conserva la ruta visual y que la geometria de tokens (233 tokens para 448x448) coincide con lo esperado por la config.
- Reproduccion de entornos de investigacion: el script `build_vision_tower.py` permite regenerar la torre desde los shards upstream, util para auditar la procedencia de los pesos en entornos con requisitos de trazabilidad.
- Prototipado de asistentes visuales en hardware unico: al caber en un solo GB10 junto al pack EXL3 de 5,13 bpw, permite montar un endpoint image-text-to-text local para demos y pruebas de concepto sin infraestructura multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas comprobaciones reportadas son cualitativas y semanticas sobre GB10 con el pack de 5,13 bpw y decodificacion greedy: descripcion de color y forma, OCR verbatim de `HELLO 42`, contabilidad de 233 tokens para una imagen de 448x448 y ausencia de regresion en texto. El propio autor senala que no se ha verificado paridad numerica con una implementacion de referencia (seria necesario cargar el modelo upstream de ~70 GB en transformers) ni la ruta de video.

## Requisitos de hardware

- VRAM estimada: la torre ocupa 893 MB en bf16; debe sumarse al pack EXL3 de texto (5,13 bpw) para obtener el total del despliegue.
- GPU recomendadas: DGX Spark / GB10 es el entorno verificado por el autor; no se documentan otras GPU en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; el unico hardware probado es GB10.
- Opciones de despliegue: veloGB10 (`exl3-serve`) con el pack EXL3; el archivo sigue el layout de `vision_tower.rs`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: la carga de la torre tarda aproximadamente 1,1 s segun la linea de boot reportada; no se proporcionan cifras de latencia por token ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-vision-tower (este repo) | Torre de vision de 893 MB bf16 sobre base 35B-A3B | No disponible | Si, torre ViT 27 capas | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales (A3B, MoE) | No disponible | Si, torre incluida en el modelo completo | Apache 2.0 | Hugging Face |
| Pack EXL3 de Qwen4-35B-A3B (solo texto) | 35B-A3B cuantizado a 5,13 bpw | No disponible | No (sin claves `model.visual.*`) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: es un complemento de pesos para el pack EXL3 de Qwen4-35B-A3B; por si solo no genera nada.
- Paridad numerica no verificada: las comprobaciones son semanticas, no numericas; no se ha comparado contra `Qwen4MoeForConditionalGeneration` upstream en las mismas imagenes.
- Ruta de video sin probar: existen `temporal_patch_size: 2` y `video_preprocessor_config.json`, pero nada en el repo testea esa ruta.
- Solo probado con el pack de 5,13 bpw (`h6_ng8`) en GB10; la compatibilidad con otras variantes de bpw es inferencia del autor, no medicion.
- Dependencia de veloGB10: el layout sigue `vision_tower.rs` de ese motor; otros motores de inferencia no estan soportados segun la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al heredar los pesos del modelo base, arrastra los sesgos de este, no evaluados aqui.
- Idiomas soportados: no disponibles; el unico ejemplo verificado es en ingles.
- Uso comercial: permitido bajo Apache 2.0, licencia del modelo base que se incluye; el repositorio no anade restricciones adicionales.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad mas alla de las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/posixpositive/Qwen4-35B-A3B-EXL3-vision-tower
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
