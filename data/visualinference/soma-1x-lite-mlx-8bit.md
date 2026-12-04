# VisualInference/Soma-1X-lite-MLX-8bit

## Resumen

Soma-1X-lite-MLX-8bit es una cuantizacion de 8 bits del modelo vision-lenguaje Soma-1X-lite de Amini (2B parametros), empaquetada en formato MLX para Apple Silicon por el usuario VisualInference. El modelo base es un fine-tune de Qwen3.5-2B bajo licencia Apache 2.0, especializado en una unica tarea: convertir la imagen de una pagina en bloques de layout en orden de lectura, con etiquetas, cajas delimitadoras, tablas en HTML y ecuaciones en LaTeX. No es un modelo de proposito general: ante peticiones de codigo o conversacion general, declina y solicita una pagina.

La relevancia de esta build concreta esta en el compromiso entre fidelidad y coste. Con 2,48 GiB de pesos, el modelo cabe en cualquier Mac con 8 GB de memoria o mas, y segun las mediciones del autor devuelve exactamente el mismo texto que la version bf16 en las nueve paginas de prueba, con una perdida adicional de solo +0,0002 nats por token (dentro del ruido). El tower de vision se mantiene en bf16 porque la lectura de letra pequena depende de el.

El contexto de uso es el procesamiento de documentos en local sobre hardware Apple: OCR estructurado, analisis de layout, reconocimiento de tablas y escritura manuscrita, con soporte declarado para catorce idiomas, incluidos varios africanos (suajili, yoruba, hausa, wolof, xhosa, afrikaans, kinyarwanda, chichewa, sango). La build esta pensada para mlx-vlm y no para Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-2B (transformer) con tower de vision en bf16 |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit affine con grupos de 64 en el modelo de lenguaje; tower de vision en bf16 |
| Idiomas soportados | en, fr, es, sw, yo, ha, wo, ln, xh, af, rw, ny, sg |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-vlm) |
| Tamano de pesos | 2,48 GiB (8,5 bits por peso incluyendo escalas de grupo) |
| Tamano del repo | 2,7 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Soma-1X-lite es un fine-tune de Qwen3.5-2B que combina un tower de vision con un modelo de lenguaje transformer. Esta build concreta no reentrena nada: cuantiza unicamente el modelo de lenguaje a 8 bits afines con grupos de 64, y conserva el tower de vision en bf16 tal como venia en el original, decision justificada por el autor porque la lectura de letra pequena depende de la precision del tower. El chat template, el tokenizer y los ficheros de prompt son los del modelo original, byte a byte.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo no incluye pesos de prediccion multi-token, por lo que no dispone de drafter para decodificacion especulativa. La salida sigue un formato estricto de un bloque por elemento de pagina: `<block label="..." box="x0 y0 x1 y1">texto</block>`, con coordenadas en una rejilla de 0 a 1000 sobre la imagen.

## Capacidades

- Conversion de imagen de pagina a bloques de layout en orden de lectura, con etiquetas semanticas y cajas delimitadoras.
- OCR de texto impreso, incluida la transcripcion de letra pequena gracias al tower de vision en bf16.
- Reconocimiento de tablas y serializacion a HTML.
- Reconocimiento de ecuaciones y conversion a LaTeX.
- Lectura de escritura manuscrita.
- Descripcion de imagenes: en las pruebas leyo y describio correctamente una imagen con el texto "MLX 42", un circulo rojo y un cuadrado azul.
- Soporte multilingue en catorce idiomas, con atencion especial a lenguas africanas (yoruba con marcas de tono y puntos inferiores, hausa, suajili).
- No soporta tool calling ni function calling segun la informacion disponible.
- No esta disenado para razonamiento multi-paso ni para agentes: rechaza peticiones de codigo o chat general y solicita una pagina.
- El template de chat solo anade bloque de razonamiento con etiquetas think si se activa `enable_thinking`; se recomienda dejarlo desactivado, como hace el original.

## Casos de uso

- Digitalizacion de archivos administrativos en local: el modelo convierte cada pagina escaneada en bloques estructurados con etiquetas y coordenadas, lo que permite reconstruir el orden de lectura y alimentar un pipeline de indexacion sin enviar documentos a la nube. Es adecuado porque toda la inferencia ocurre en el Mac con 3,82 GiB de pico de memoria por pagina A4.
- Extraccion de tablas de facturas y resultados de laboratorio: la salida HTML de tablas permite parsear importes y valores clinicos directamente. El autor verifico en sus pruebas una tabla de 3 x 4 y los valores de una factura y unos resultados de laboratorio.
- OCR de documentos multilingues africanos: con soporte declarado de yoruba, hausa, suajili, wolof, xhosa y otros, cubre un nicho que la mayoria de modelos de OCR no atiende. Util para ONGs, administraciones y proyectos de digitalizacion en esos idiomas.
- Conversion de articulos cientificos a Markdown estructurado: la combinacion de bloques de layout, tablas HTML y ecuaciones LaTeX permite reconstruir papers completos para alimentar un RAG o un repositorio documental.
- Procesamiento por lotes en un portatil: con 161 tok/s de decodificacion y 5.124 tok/s de prompt en un M5 Max, un MacBook puede procesar lotes de paginas durante la noche sin GPU dedicada.
- Preprocesado para pipelines de datos de entrenamiento: generar layout y transcripcion anotada de corpus de imagenes de documentos para luego entrenar otros modelos.
- Lectura de formularios manuscritos: la capacidad de handwriting permite extraer respuestas manuscritas de cuestionarios y formularios escaneados.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente a bf16 y de velocidad, no benchmarks de calidad tipo olmOCR-Bench (que quedan pendientes). Estas son las cifras declaradas:

| Build | Pesos | Bits/peso (LM) | Decode | Prompt | Memoria pico, una pagina A4 | Perdida vs bf16 (nats/token) | Texto vs bf16 |
|---|---|---|---|---|---|---|---|
| original bf16 en MLX | 4,12 GiB | 16 | 99 tok/s | 3.366 tok/s | 5,24 GiB | referencia (0,0364) | referencia |
| 4bit | 1,60 GiB | 4,5 | 249 tok/s | 4.822 tok/s | 3,04 GiB | +0,021 ± 0,008 | 0,34% de caracteres distintos |
| 8bit (esta build) | 2,48 GiB | 8,5 | 161 tok/s | 5.124 tok/s | 3,82 GiB | +0,0002 ± 0,0008 | identico |
| 6bit | en construccion | 6,5 | no disponible | no disponible | no disponible | no disponible | no disponible |

Medido en un MacBook Pro M5 Max de 36 GB, mlx 0.32.5, commit `bb224121` de mlx-vlm, decodificacion greedy. Velocidad y memoria sobre una pagina A4 sintetica renderizada a 1240 x 1754 (3.297 tokens de prompt, unos 320 de salida). Perdida y texto sobre nueve paginas sinteticas A4 (prosa en ingles, frances, suajili, afrikaans y yoruba, una factura, resultados de laboratorio, tablas y cinco tipografias; 2.759 tokens en total).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, olmOCR-Bench, OmniParse-Bench) en la informacion disponible para esta build. El autor indica explicitamente que la comparacion con la referencia de Transformers, olmOCR-Bench, OmniParse-Bench y el conjunto CER de lenguas africanas esta pendiente.

## Requisitos de hardware

- Memoria pico medida: 3,82 GiB para una pagina A4 en esta build de 8 bits.
- Cabe en cualquier Mac con 8 GB de memoria o mas, segun la guia del autor, aunque la medicion se hizo en un M5 Max de 36 GB y no se ejecuto en un Mac de 8 GB.
- Pesos en disco: 2,48 GiB (repo de 2,7 GB).
- Despliegue exclusivamente via mlx-vlm (`pip install -U mlx-vlm`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Rendimiento medido en M5 Max: 161 tok/s de decodificacion, 5.124 tok/s de prefill.
- La longitud de prompt y la memoria crecen con el numero de pixeles de la pagina; el original evalua con 1.792 pixeles de lado largo (olmOCR-Bench: 400 DPI, tope de 5 MP).
- No hay drafter de decodificacion especulativa disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soma-1X-lite-MLX-8bit (esta build) | 2,21B | no disponible | Document parsing, MLX 8-bit | Apache 2.0 | Hugging Face |
| Soma-1X-lite (original bf16) | 2,21B | no disponible | Document parsing | Apache 2.0 | Hugging Face |
| Soma-1X-lite-MLX-4bit | 2,21B | no disponible | Document parsing, MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (modelo base) | 2B aprox. | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de document parsing de la misma categoria (por ejemplo, olmOCR o Nougat) no esta disponible en la informacion proporcionada, y el autor no ha publicado aun resultados en olmOCR-Bench que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Solo procesa documentos: ante peticiones de codigo o chat general declina y pide una pagina. No es un asistente conversacional.
- El formato de bloques solo esta garantizado si se usan el system prompt y el user prompt incluidos en el repositorio (`system_prompt.txt` y `user_prompt.txt`). Sin ellos transcribe, pero no se asegura el formato.
- En las pruebas del autor, el modelo (incluida la version bf16) pierde las letras hausa con gancho ɓ y ƙ en una de las tipografias probadas; es un fallo del modelo base, no de la cuantizacion.
- La guia de 8 GB de memoria no se valido en un Mac de 8 GB; solo se midio en un M5 Max de 36 GB.
- La longitud de contexto no se especifica en la informacion disponible; paginas de resolucion alta incrementan prompt y memoria de forma proporcional al numero de pixeles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad de transcripcion (CER/WER) publicados para esta build.
- Sesgos conocidos no documentados en la informacion disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento antes de un despliegue en produccion.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon: no hay pesos GGUF ni safetensors estandar para otras plataformas en este repositorio.
- Las cifras de benchmark del modelo original se midieron con Transformers en bf16 y no son extrapolables a esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-8bit
- Modelo base: https://huggingface.co/AminiTech/Soma-1X-lite
- Build de 4 bits: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-4bit
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
