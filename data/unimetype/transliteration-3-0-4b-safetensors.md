# UnimeType/Transliteration-3.0-4B-Safetensors

## Resumen

UnimeType Transliteration 3.0 4B es un modelo de generacion de texto de 4.205.751.296 parametros afinado a partir de Qwen/Qwen3.5-4B (en BF16 sin cuantizar) por UnimeType, orientado a transliteracion como motor de metodo de entrada (IME) en dispositivo. Su tarea concreta es convertir texto escrito en ASCII o romanizado a la escritura nativa de 12 idiomas (13 modos de salida), preservando terminos en ingles intercalados, menciones, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.

El modelo cubre pinyin chino, romaji japones (modos natural y kana), hinglish hindi, arabizi arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano. Se distribuye con licencia Apache 2.0, en safetensors y con la libreria transformers, y la model card indica que funciona de forma autonoma (sin diccionario externo) o acompanado de una lattice local de bigramas de 0,3 ms en los clientes de escritorio de UnimeType.

Es relevante ahora porque plantea un enfoque alternativo a los teclados por idioma: un unico layout ASCII para atajos de una tecla en Figma, Blender, Overleaf, juegos o terminal, con conversion a escritura nativa solo cuando se desea. La model card lo marca como version reemplazada (superseded) por las familias 3.4 y 3.5, que se mantienen publicadas por compatibilidad hacia atras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, tipo qwen3_5_text (segun tag de la libreria transformers) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repositorio en safetensors); MLX 6-bit y GGUF Q4_K_M y Q8_0 en repositorios hermanos de la familia 3.0 |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 8,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) supervisado de Qwen/Qwen3.5-4B, etiquetado en los metadatos del Hub como tipo qwen3_5_text y entrenado sobre el modelo base sin cuantizar en BF16. La model card describe el entrenamiento como un SFT hibrido "capability-first anti-crutch" de cuatro vias: un 47,5 % de ejemplos sin caracteres Han (texto romanizado puro o segmentacion silabica determinista tipo "seg"), un 24,2 % de lattice ruidosa o contradictoria que el modelo aprende a sobreescribir, y un 28,3 % de lattice de bigramas limpia.

El protocolo de prompt se denomina `unimetype-convert-short-v3` y se presenta como un formato sin tokens de system prompt, con soporte de texto sin segmentar o segmentado por silabas y, opcionalmente, de una lattice de palabras de bigramas. La model card afirma que el ajuste aporta tolerancia nativa a pinyin difuso (confusiones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, u/ü) y recuperacion de intercambios de teclas adyacentes (por ejemplo, "zhegn" a 正 o "kaung" a 框) sin diccionario externo, y que los clientes de escritorio de UnimeType combinan el modelo con una lattice local de bigramas para ganar recuperacion de homofonos y corregir candidatos enganosos segun el contexto.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron RLHF o DPO.

## Capacidades

- Transliteracion a escritura nativa en 12 idiomas y 13 modos de salida: pinyin chino (incluido pinyin continuo sin espacios), romaji japones en modo natural y modo kana, hinglish, arabizi, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Recuperacion de pinyin difuso y de intercambios de teclas adyacentes en modo autonomo, sin diccionario externo.
- Soporte opcional de lattice de bigramas de palabras para mejorar la recuperacion de homofonos, con capacidad de ignorar candidatos de la lattice que contradicen el contexto.
- Preservacion de ingles en linea, menciones con arroba, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Generacion de texto conversacional (tag "conversational" y pipeline text-generation).
- Compatible con endpoints del Hub (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento o "thinking": no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es de texto.

## Casos de uso

- Teclado unificado de escritorio: el modelo convierte en el momento, y a peticion del usuario, texto romanizado a caracteres nativos, de modo que el usuario mantiene un layout ASCII para atajos de una tecla en Figma, Blender, Overleaf o juegos. Es adecuado porque el protocolo corto declarado (sin tokens de system prompt) y una latencia mediana de 173 ms en M5 Pro encajan con una conversion en linea.
- Mensajeria multiidioma: escribir en WhatsApp, WeChat, LINE o Slack en romanizado y convertir a la escritura nativa antes de enviar, gracias al soporte de 12 idiomas en un solo modelo.
- Entornos de desarrollo y terminal: el modelo preserva fragmentos de codigo, rutas de fichero, URL y numeros, por lo que se puede usar para redactar documentacion o comentarios en escritura nativa sin romper comandos ni identificadores.
- Correccion de erratas de pinyin: la recuperacion de intercambios de teclas adyacentes y de pinyin difuso permite transformar entradas como "zhegn" en 正 sin diccionario externo, util en IME de baja latencia.
- Extraccion de entidades en texto romanizado: normalizar apodos, menciones y nombres escritos en arabizi o hinglish para almacenamiento o busqueda en escritura nativa.
- Despliegue en portatil sin GPU dedicada: con la variante GGUF Q4_K_M del mismo tier 4B (repositorio hermano) y un consumo declarado de entre 2,7 y 3,5 GB, el modelo puede ejecutarse como IME local en equipos de escritorio.
- Aplicaciones de escritura en movilidad: junto con la lattice de bigramas del cliente, captura los homofonos que el modo autonomo pierde, con un coste adicional declarado de 0,3 ms.

## Benchmarks y rendimiento

| Evaluacion | Transliteration-3.0-4B | Referencia |
|---|---|---|
| Suite ciega de 648 casos sin solapamiento | 81,0 % (BF16); 80,7 % en MLX 6-bit con P50 de 173 ms en M5 Pro | Transliteration-2.0-4B: 65,0 % (+16 pp) |
| Pinyin chino continuo sin espacios (Holdout-Unspaced, 41 casos) | 41,5 % | Transliteration-3.0-9B: 43,9 %; DeepSeek V4.1 Flash (nube): 29,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son evaluaciones propias del autor recogidas en la model card; no se describe la metodologia completa ni el conjunto de referencia mas alla del numero de casos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB de pesos (tamano del repositorio), por lo que se requieren del orden de 9 a 10 GB de VRAM para inferencia con margen de memoria para el contexto.
- GPU recomendadas: H100, A100, L40S o cualquier GPU de centro de datos con 16 GB o mas; en consumer, RTX 4080 y RTX 4090 (16-24 GB) son suficientes en BF16.
- Cabe en GPU consumer: si, en RTX 4080/4090 en BF16; en GPUs de 8 GB o menos se necesita la variante GGUF Q4_K_M del tier 4B (consumo declarado de 2,7 a 3,5 GB para el tier 4B, segun la model card).
- Apple Silicon: variante MLX 6-bit del tier 4B; latencia mediana declarada de 173 ms en M5 Pro.
- Opciones de despliegue: transformers (este repositorio), vLLM segun la model card, llama.cpp, LM Studio y Ollama mediante los Modelfiles del repositorio de GitHub; tambien MLX en Apple Silicon.
- Latencia y throughput: P50 de 173 ms en M5 Pro para el tier 4B en MLX 6-bit (model card). El throughput en GPU no esta disponible.
- Otros tiers de la misma familia para presupuestos de memoria menores: 0.8B (0,6-0,8 GB, P50 67 ms), 2B (1,4-2,1 GB, P50 106 ms) y 9B (5,7-7,5 GB, P50 471 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.0-4B (BF16) | 4,2 B | no disponible | 81,0 % en suite ciega de 648 casos | Apache 2.0 | safetensors, MLX y GGUF |
| Transliteration-3.0-9B | no disponible | no disponible | 43,9 % en Pinyin sin espacios | Apache 2.0 | safetensors, MLX y GGUF |
| Transliteration-2.0-4B | 4 B (según nombre) | no disponible | 65,0 % en la misma suite | no disponible | publicacion anterior de la familia |
| Transliteration-3.4-4B | 4 B (según nombre) | no disponible | 74,0 % en 12 idiomas, 0 danados, segun la model card | no disponible | sucesor recomendado por el autor |
| DeepSeek V4.1 Flash (nube) | no disponible | no disponible | 29,3 % en Pinyin sin espacios | no disponible | servicio en la nube |

La comparativa con proveedores generalistas no es directa: el modelo esta especializado en transliteracion e IME, no en razonamiento o programacion general, y los datos de benchmarks cruzados con otras familias de modelos no estan disponibles.

## Limitaciones y advertencias

- Version reemplazada: la propia model card indica que esta publicacion esta superseded y recomienda la familia 3.4 para los 12 idiomas y las variantes 3.5 especificas de chino e ingles para un mejor rendimiento.
- Las cifras de rendimiento (81,0 % en la suite de 648 casos) proceden de evaluaciones del propio autor sin descripcion completa de la metodologia; deben tratarse como orientativas.
- La precision en pinyin chino continuo sin espacios es alta pero incompleta: 41,5 % en 41 casos de holdout, lo que limita el uso sin la lattice de bigramas del cliente.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar la conversion de entradas largas o de varios parrafos.
- El entrenamiento esta dominado por tareas de conversion de guiones y escrituras; es posible que degrade capacidades generales de razonamiento respecto al modelo base Qwen/Qwen3.5-4B. No hay datos publicados al respecto.
- Riesgo de transliteracion erronea en nombres propios, jerga, transliteraciones no estandar y pinyin de dialectos no cubiertos; la model card no documenta sesgos por idioma o variedad linguistica.
- La licencia Apache 2.0 permite uso comercial con atribucion y conservacion del aviso; no se imponen restricciones adicionales declaradas, pero conviene revisar los terminos de los repositorios hermanos y de la aplicacion de escritorio.
- Ambiguedad de la etiqueta "base_model:finetune" en los metadatos del Hub junto a la identificacion del modelo base Qwen/Qwen3.5-4B; no se documenta el detalle del procedimiento de ajuste.
- Para entornos de produccion con requisitos de latencia estricta, debe medirse de forma propia: solo se publica una cifra de latencia en Apple Silicon M5 Pro.

## Enlaces

- Repositorio Hugging Face de este modelo: https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit de inferencia local, Modelfiles de Ollama y especificacion short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo (Hugging Face Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download
- Web de UnimeType: https://unimetype.com/
- Repositorios hermanos del tier 4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B (MLX) y https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Otros tiers de la familia 3.0: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors, https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors y https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Sucesor recomendado para 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Versiones para chino e ingles: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors y https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
