# travibh/siglip2-b16-224-litert-search

## Resumen

SigLIP 2 ViT-B/16 224 para busqueda de fotos en dispositivo (vocabulario recortado, int8) es una conversion a LiteRT (`.tflite`) del modelo `google/siglip2-base-patch16-224` de Google, publicada por el usuario `travibh`. Se compone de dos grafos cuantizados a int8 —un codificador de imagen y un codificador de texto— que proyectan fotos y consultas cortas al mismo espacio vectorial de 768 dimensiones, permitiendo busqueda imagen-texto y clasificacion zero-shot completamente en el telefono, sin enviar datos a la nube.

El cambio principal respecto al modelo original es el recorte del vocabulario del codificador de texto de 256.000 a 57.728 tokens, lo que reduce su tamano a 132 MB (el codificador de imagen ocupa 101 MB), junto con cuantizacion int8 de rango dinamico en las capas densas. No se realizo reentrenamiento ni fine-tuning: la validacion contra el modelo PyTorch original reporta cosenos minimos de 0,9967 en imagen y 0,9948 en texto con los mismos ids. Es relevante para desarrolladores Android que necesitan busqueda semantica de fotos offline con soporte de ingles, hindi, guyarati y hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (SigLIP 2, dos torres: imagen y texto) |
| Parametros totales | no disponible (modelo base SigLIP 2 ViT-B/16; el repo ocupa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (padding fijo a 64, sin attention mask) |
| Tipos de cuantizacion | int8 de rango dinamico en capas densas; tabla de tokens int8 por fila; primera capa del encoder de imagen en fp16 |
| Idiomas soportados | en, hi, gu (guyarati mapeado a devanagari); hinglish en la practica |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`), tokenizer en formato Hugging Face `tokenizers` (JSON) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 ViT-B/16 con resolucion de entrada 224x224: un codificador de imagen ViT-B/16 y un codificador de texto tipo transformer, ambos con salida de 768 dimensiones y normalizacion L2 interna. La conversion se reconstruyo en TensorFlow a partir de los pesos de Hugging Face y se convirtio con el convertidor TFLite de TF 2.22, capa a capa, uniendo despues el grafo. El codificador de texto calcula la LayerNorm final y la cabeza solo en la posicion pooled (ultima), y no se usa attention mask porque el modelo original se entreno con padding a 64.

No hubo reentrenamiento ni fine-tuning. Las innovaciones de la conversion son tres: (1) recorte del vocabulario a 57.728 tokens, conservando tokens especiales, tokens en devanagari y guyarati, tokens latinos en minuscula entre los primeros 96.000 ids, emojis de un caracter y todos los tokens necesarios para unas 700 palabras comunes de busqueda fotografica en ingles e hindi romanizado y unos 200 toponimos indios; (2) cuantizacion int8 con la primera capa del encoder de imagen en fp16 para evitar caida de fidelidad (coseno 0,965 si tambien era int8); (3) tokenizacion BPE sobre la cadena completa con reemplazo de espacios por `▁` y mapeo de letras guyarati a devanagari (desplazamiento de code point −0x180). Los caracteres fuera del conjunto recortado caen a tokens de bytes UTF-8.

## Capacidades

- Busqueda imagen-texto en dispositivo: genera embeddings de imagen y texto en el mismo espacio de 768 dimensiones, puntuables por producto escalar (coseno).
- Clasificacion zero-shot de imagenes mediante comparacion de embeddings contra descripciones textuales.
- Recuperacion de fotos por consulta corta ("red car", "birthday cake", "लाल गाड़ी") sin salida de datos del dispositivo.
- Multilingue: ingles, hindi (devanagari), guyarati (mapeado a devanagari) y consultas en hinglish romanizado.
- Inferencia offline en Android via LiteRT, con tokenizer incluido (`tokenizer_trimmed.json`) y datos de prueba (`golden_tokens.json`, `golden_embeddings.json`, `golden_images/`).
- No soporta generacion de texto, tool calling, agentes, vision generativa ni audio: es exclusivamente un modelo de representacion imagen-texto.

## Casos de uso

- Galeria de fotos en Android con busqueda semantica offline: el codificador de imagen procesa cada foto al importarla y el de texto codifica la consulta del usuario; el ranking por coseno devuelve las fotos relevantes sin conexion ni subida a servidores.
- Clasificacion zero-shot en aplicaciones de campo: etiquetar fotos de inventario, documentos o plantas comparando el embedding de la imagen con una lista de descripciones candidatas generada por la app.
- Moderacion o filtrado local de contenido: detectar categorias de imagen mediante prompts textuales antes de compartir, manteniendo la privacidad al no salir del dispositivo.
- Organizacion automatica de albumes: agrupar fotos por similitud de embedding (clustering) y asignar etiquetas derivadas de consultas de busqueda predefinidas.
- Accesibilidad: busqueda por voz o texto en hindi o guyarati para usuarios que no manejan interfaces en ingles, aprovechando el vocabulario recortado con soporte de esas escrituras.
- Aplicaciones de comercio o turismo en India: busqueda de productos o lugares por descripcion en hinglish o hindi romanizado, con los toponimos indios incluidos en el vocabulario recortado.
- Prototipado de recuperacion multimodal: usar los embeddings de 768 dimensiones como entrada de un indice vectorial local (por ejemplo, un indice en memoria en el telefono) para busqueda sobre miles de imagenes.

## Benchmarks y rendimiento

Datos de verificacion publicados en la model card (PC, `ai-edge-litert` 2.1.6, CPU con XNNPACK, frente a PyTorch con `transformers` 5.27 en fp32):

| Prueba | Metrica | Resultado |
|---|---|---|
| Imagen vs PyTorch (17 imagenes sinteticas) | Coseno minimo / medio | 0,9967 / 0,9980 |
| Texto vs PyTorch, mismos token ids (60 consultas: en, hi, gu, hinglish) | Coseno minimo / medio | 0,9948 / 0,9989 |
| Texto vs PyTorch, vocabulario completo, ingles | Coseno minimo | 0,9987 |
| Texto vs PyTorch, vocabulario completo, hindi | Coseno minimo | 0,9984 |
| Texto vs PyTorch, vocabulario completo, hinglish | Casos afectados | 1 de 15 ("shatranj", coseno 0,92) |
| Texto vs PyTorch, vocabulario completo, guyarati | Comparativa | no comparable (el paso 3 modifica la entrada a proposito) |
| Palabras raras en ingles ("rhubarb", "scarecrow", "hedgehog", "chandelier") | Coseno con vector de vocabulario completo | 0,94–0,997 |

La tabla de recuperacion (15 consultas por idioma contra 17 imagenes, con Top-1 y Top-3) aparece truncada en la informacion proporcionada, por lo que los valores concretos de Top-1 y Top-3 no estan disponibles. No se han publicado resultados de benchmarks estandar (MMLU, ImageNet zero-shot, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los dos grafos suman unos 233 MB en disco (101 MB imagen + 132 MB texto); en ejecucion en movil se necesita espacio adicional para activaciones, no cuantificado en la model card.
- GPU recomendadas: no aplica GPU de servidor; el objetivo es aceleracion en dispositivo Android via LiteRT (CPU con XNNPACK verificado; delegados GPU/NPU no documentados).
- Cabe en cualquier telefono Android moderno por tamano, aunque el consumo real de memoria no esta medido en la informacion disponible.
- Opciones de despliegue: LiteRT / TFLite en Android (`ai-edge-litert` 2.1.6 verificado en Python sobre Windows x86-64 con XNNPACK); no hay versiones GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| travibh/siglip2-b16-224-litert-search | ViT-B/16 (tamano exacto no disponible) | 64 tokens | TFLite int8, on-device Android | Apache-2.0 | Vocabulario recortado a 57.728 tokens; en, hi, gu, hinglish |
| google/siglip2-base-patch16-224 | ViT-B/16 (tamano exacto no disponible) | 64 tokens | PyTorch / safetensors, servidor o PC | Apache-2.0 | Modelo original sin cuantizar; vocabulario completo de 256.000 tokens |
| SigLIP original (google/siglip-base-patch16-224) | ViT-B/16 | 64 tokens | PyTorch / safetensors | Apache-2.0 | Generacion anterior; sin las mejoras de SigLIP 2 ni conversion on-device |

La ventaja diferencial de esta ficha es el despliegue en telefono con 233 MB totales y soporte de escrituras indias; el modelo original ofrece mayor fidelidad en palabras raras de ingles al conservar el vocabulario completo, a costa de un codificador de texto mucho mayor.

## Limitaciones y advertencias

- El recorte de vocabulario degrada palabras raras en ingles (aproximadamente el 6% de las ocurrencias en texto tecnico se dividen en piezas mas pequenas; coseno 0,94–0,997 frente al vocabulario completo).
- Los caracteres fuera del conjunto conservado (por ejemplo, chino o cirilico) caen a tokens de bytes UTF-8, con la perdida de calidad que ello implica.
- El mapeo de guyarati a devanagari modifica la entrada intencionadamente, por lo que las comparaciones directas con el modelo original en guyarati no son validas.
- La puntuacion de probabilidad original (`sigmoid(cos × 112.6689 − 16.7717)`) es muy baja para coincidencias individuales; se recomienda ordenar por coseno en lugar de usar el umbral de probabilidad.
- La verificacion se hizo solo en PC con datos sinteticos (17 imagenes, 60 consultas); no hay evaluacion en dispositivo real ni con fotos naturales a gran escala.
- La cuantizacion int8 de la primera capa del encoder de imagen se mantuvo en fp16 porque en int8 el coseno caia a 0,965; no se documentan otras configuraciones.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y la longitud de texto esta limitada a 64 tokens.
- Licencia Apache-2.0: permite uso comercial con atribucion (incluida en `NOTICE`), pero el modelo base es de Google y conviene revisar sus terminos adicionales si los hubiera.
- Riesgo de alucinacion en el sentido de falsos positivos en recuperacion: el ranking por coseno puede devolver imagenes vagamente relacionadas; no hay calibracion publicada de umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/travibh/siglip2-b16-224-litert-search
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Paper SigLIP 2 (referencia arXiv en los tags): https://arxiv.org/abs/2502.14786
