# netprojects/Clef-2-LayerFit-MLX-6bit

## Resumen

Clef-2-LayerFit-MLX-6bit es una cuantizacion en 6 bits del modelo de decision Cloudflare/clef-2, adaptada a Apple Silicon mediante el framework MLX y publicada por NetProjects el 12 de diciembre de 2026. No es un modelo generativo: recibe un estado (texto o JSON arbitrario) y un conjunto de preguntas tipadas (`noul` si/no, `choice` de opciones y `score` con criterios ordenados), y devuelve en una sola pasada forward una probabilidad para cada opcion permitida de cada pregunta, sin generar texto.

El modelo base es un backbone Qwen4-35B-A3B (arquitectura MoE) afinado por Cloudflare al que se anade una cabeza de esquema conjunta (`joint_head.safetensors`) que se distribuye sin cambios en BF16. Esta variante aplica la receta LayerFit de NetProjects: los pesos que usa cada token (atencion, expertos compartidos, hyper-connections y embeddings) permanecen en 8 bits y solo se comprimen los expertos enrutados, redondeados con una matriz de importancia medida sobre los pesos BF16 originales de Clef-2. El resultado ocupa 48,2 GB en el repositorio y esta pensado para ejecutarse en Macs con Apple Silicon.

Su relevancia radica en que permite desplegar localmente un modelo de decision de gran tamano con cuantizacion de 6 bits manteniendo, segun el autor, un 97,3 % de coincidencia en la opcion top respecto al BF16 de MLX y una brecha media de probabilidad de 0,012. Ademas, la runtime `clef2_mlx` v0.2.0 acepta una imagen PNG o JPEG junto al texto, con pesos de vision incluidos y sin necesidad de descargar un `mmproj`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta para decision |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; el tag indica Qwen4-35B-A3B, pero no se confirma el tamano exacto de esta variante) |
| Parametros activos | no disponible (el nombre del backbone sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (layerfit: atencion, expertos compartidos, hyper-connections y embeddings en 8 bits; expertos enrutados en 6 bits; cabeza conjunta en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 48,2 GB |
| Modelo base | Cloudflare/clef-2 |
| Pipeline | text-classification |
| Entrada multimodal | texto + una imagen PNG o JPEG por peticion (sin video) |
| Runtime incluida | clef2_mlx (servidor HTTP `/v1/systemone`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) afinado por Cloudflare para convertirse en un modelo de decision. Sobre ese backbone se anade una cabeza de esquema conjunta que lee filas de tokens de opcion de la capa de salida y produce, en un unico forward pass, probabilidades para todas las opciones de todas las preguntas formuladas. La cabeza se envia intacta en BF16 (`joint_head.safetensors`) y la capa de salida permanece en 8 bits. La cabeza MTP (multi-token prediction) se omite porque Clef-2 no genera texto.

La cuantizacion aplica la receta LayerFit de NetProjects, la misma usada en sus builds de Qwen4-35B-A3B: los pesos que intervienen en cada token (atencion, expertos compartidos, hyper-connections y embeddings) se mantienen en 8 bits y solo los expertos enrutados se comprimen a 6 bits, con redondeo guiado por una matriz de importancia medida sobre los pesos BF16 propios de Clef-2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el afinado del modelo base.

## Capacidades

- Clasificacion y decision estructurada: responde preguntas tipadas `noul` (si/no), `choice` (eleccion entre opciones con criterios) y `score` (puntuacion sobre una escala de criterios ordenados), devolviendo probabilidades por opcion.
- Evaluacion conjunta: todas las preguntas de una peticion se resuelven en una sola pasada forward, sin generacion autoregresiva de texto.
- Entrada de estado flexible: acepta como estado cualquier texto o JSON arbitrario.
- Entrada de imagen: la runtime `clef2_mlx` v0.2.0 admite una imagen PNG o JPEG por peticion junto al texto, con pesos de vision incluidos; no soporta video.
- Servidor HTTP local: expone el endpoint `/v1/systemone` para integracion via JSON.
- Uso desde Python: API `ClefMLX('Clef-2-6bit').systemone(request)`.
- Compatibilidad: funciona con `mlx-vlm` 0.8.4 estandar; si oMLX esta instalado, `clef2_mlx` utiliza su runtime de Qwen4.
- No soporta generacion de texto, tool calling, agentes multi-paso ni razonamiento conversacional multi-turno, por su naturaleza de modelo de decision.

## Casos de uso

- Triaje de tickets de soporte: enviar el mensaje del cliente como estado y preguntas `choice` (intencion: reembolso, envio, otro), `noul` (cliente enfadado) y `score` (urgencia en cuatro niveles) en una sola peticion, tal como muestra el ejemplo del autor con el pedido #4411.
- Enrutamiento de correo o formularios: clasificar el contenido entrante en categorias predefinidas mediante preguntas `choice` con criterios, obteniendo probabilidades que permiten aplicar umbrales de confianza antes de asignar a un equipo.
- Moderacion y revision de contenido: combinar varias preguntas `noul` y `score` sobre el mismo texto para obtener una evaluacion estructurada por dimensiones en un unico paso.
- Verificacion de imagenes simples: comprobar propiedades visuales (por ejemplo, color dominante) con una pregunta `choice` y la imagen en data URI; el autor verifico seleccion correcta de color rojo y azul con probabilidad 0,998 en el build de 4 bits.
- Extraccion de senales para pipelines de datos: generar etiquetas y puntuaciones estructuradas sobre registros JSON para alimentar sistemas de priorizacion o analitica, aprovechando que el estado puede ser cualquier JSON.
- Clasificacion local en Apple Silicon con requisitos de privacidad: ejecutar el modelo en un MacBook Pro M5 Max sin enviar datos a la nube, mediante el servidor local `/v1/systemone`.

## Benchmarks y rendimiento

El autor publica una comparativa interna entre builds respecto a su referencia MLX BF16 (no son benchmarks academicos como MMLU o HumanEval):

| Build | Tamano | Misma opcion top que MLX BF16 | Brecha media de probabilidad |
|---|---|---|---|
| Clef-2-LayerFit-MLX-3bit | 30,6 GB | 97,3 % | 0,034 |
| Clef-2-LayerFit-MLX-4bit | 34,9 GB | 97,3 % | 0,022 |
| Clef-2-LayerFit-MLX-6bit (este repo) | 48,2 GB | 97,3 % | 0,012 |
| Clef-2-LayerFit-MLX-8bit | 61,4 GB | 100,0 % | 0,008 |

Datos adicionales de la verificacion del autor:

- Prueba de humo de la runtime (build de 4 bits, M5 Max): 36 de 37 elecciones coincidieron con la referencia MLX BF16, con una brecha maxima media de probabilidad de 0,0218.
- Prueba de imagen (build de 4 bits, M5 Max): color rojo, azul y rojo repetido seleccionados correctamente con 0,998 cada uno; el control de facturacion se mantuvo en 0,9964 antes y despues de las imagenes. El autor advierte que esta prueba no mide precision general en imagenes.
- Verificacion de la cabeza de decision: se comparo contra la cabeza PyTorch de Cloudflare usando los mismos estados ocultos; el encoder de prompt produjo los mismos token IDs que el procesador de Cloudflare y ambas cabezas devolvieron puntuaciones de opcion coincidentes. No se ejecuto el modelo completo en PyTorch.

No se han publicado resultados de benchmarks estandar en la informacion disponible. Para los resultados de benchmarks del modelo base, el autor remite a la model card de Cloudflare/clef-2.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa 48,2 GB; en Apple Silicon los pesos se cargan en memoria unificada, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon (probado en MacBook Pro M5 Max con MLX 0.32.5). No hay soporte MLX para GPU NVIDIA; para esas plataformas el autor ofrece el build GGUF nativo Q4_K_M con proyector BF16 opcional en netprojects/Clef-2-GGUF, pensado para llama.cpp.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de gama alta con memoria unificada suficiente; no esta pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: runtime `clef2_mlx` con servidor HTTP (`clef2 serve --model Clef-2-6bit --port 8091`), API Python `ClefMLX`, `mlx-vlm>=0.8.4` y, si esta instalado, el runtime Qwen4 de oMLX. Para llama.cpp, usar el repositorio GGUF.
- Latencia y throughput: no disponible (no se publican cifras de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-6bit (este) | no disponible (backbone Qwen4-35B-A3B) | no disponible | 6 bits MLX | apache-2.0 | Hugging Face, 48,2 GB |
| Clef-2-LayerFit-MLX-4bit | no disponible | no disponible | 4 bits MLX | apache-2.0 | Hugging Face, 34,9 GB |
| Clef-2-LayerFit-MLX-8bit | no disponible | no disponible | 8 bits MLX | apache-2.0 | Hugging Face, 61,4 GB |
| Cloudflare/clef-2 (base) | no disponible | no disponible | BF16 | no disponible en la informacion | Hugging Face |
| Clef-2-GGUF (Q4_K_M) | no disponible | no disponible | Q4_K_M GGUF | no disponible en la informacion | Hugging Face |

La comparativa mas directa es entre los propios builds de NetProjects: el de 6 bits ocupa 48,2 GB y logra una brecha media de probabilidad de 0,012 frente al BF16 de MLX, mientras que el de 4 bits ocupa 34,9 GB con brecha 0,022 y el de 8 bits ocupa 61,4 GB con coincidencia del 100 % y brecha 0,008. Los builds de 3, 4 y 6 bits comparten un 97,3 % de coincidencia en la opcion top. No se dispone de datos para comparar con modelos de decision alternativos de otros fabricantes.

## Limitaciones y advertencias

- Modelo de decision, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; la cabeza MTP se omitio deliberadamente.
- La prueba de imagen del autor es una prueba de humo (colores solidos) y no mide precision general en imagenes; solo se probo la entrada de imagen en el build de 4 bits.
- Una sola imagen PNG o JPEG por peticion; no se soporta video.
- La brecha media de probabilidad de 0,012 frente al BF16 implica pequenas desviaciones en las probabilidades; para umbrales de decision muy ajustados conviene validar contra la referencia.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; al ser un modelo de decision, el riesgo de alucinacion se traslada a calibracion de probabilidades y a la formulacion de las preguntas.
- Licencia apache-2.0 en este repositorio; no se dispone de informacion sobre la licencia del modelo base Cloudflare/clef-2 en la informacion proporcionada.
- Requiere Apple Silicon para el formato MLX; en otras plataformas hay que recurrir al build GGUF.
- El autor no ejecuto el modelo completo en PyTorch; la verificacion se hizo por capas en MLX y comparando cabezas con los mismos estados ocultos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build 3 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build 8 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Receta LayerFit de referencia (Qwen4-35B-A3B): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
