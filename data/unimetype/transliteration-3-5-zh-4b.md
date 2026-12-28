# UnimeType/Transliteration-3.5-zh-4B

## Resumen

UnimeType Transliteration 3.5 zh 4B es un modelo especializado en transliteracion de Pinyin a chino con terminos en ingles integrados, disenado como motor de metodo de entrada (IME) en dispositivo. Lo desarrolla UnimeType y parte del modelo base Qwen/Qwen3.5-4B sin cuantizar en BF16, sobre el que aplica un ajuste fino supervisado con todos los parametros junto con entrenamiento consciente de cuantizacion (QAT) de 6 bits. El problema que resuelve es el cambio constante de teclado: el usuario escribe en ASCII limpio (Pinyin, identificadores de codigo, comandos LaTeX, atajos) y el modelo convierte el borrador en chino en el sitio, preservando terminos en ingles, numeros, URL y rutas sin alterarlos.

La relevancia actual radica en su enfoque de baja latencia para escritura en tiempo real: la model card reporta una mediana de 197 ms en Apple M5 Pro y 0 variantes danadas en la suite de pruebas, con un 85,0% (51/60) en la suite ciega de escritura real. El repositorio ocupa 3,4 GB y se distribuye en formato MLX de 6 bits con grupo de 64, orientado a Apple Silicon. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El modelo no es un asistente generalista: el 100% de su capacidad de 4B se dedica a la tarea bilingue chino simplificado mas ingles en linea, con soporte de fonetica difusa (n/ng, z/zh, transposiciones por escritura rapida) y sin deriva hacia caracteres tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (detalles internos de capas no disponibles) |
| Parametros totales | ~4B (segun nombre del modelo y base Qwen3.5-4B; recuento no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit affine con group size 64 (este repo); QAT de 6 bits; versiones GGUF Q4_K_M y Q8_0 y BF16 Safetensors en repos hermanos |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 6-bit) |

## Arquitectura y entrenamiento

El modelo se construye mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B en BF16 sin cuantizar, seguido de entrenamiento consciente de cuantizacion (QAT) con destilacion KL sobre las 248 capas lineales del modelo. Esta tecnica busca que la cuantizacion a 6 bits en MLX y a 4/8 bits en GGUF conserve la fidelidad del BF16, con una delta de NLL declarada de hasta 0,0007.

El entrenamiento emplea el protocolo propietario `unimetype-convert-short-v3`, con 0 tokens de prompt de sistema, y contempla conversiones a partir de texto independiente o segmentado por silabas, ademas de una malla de palabras de bigramas en chino (`v4`). Se aplico un dropout de entre el 31% y el 34% en la condicion de ausencia de pistas de malla (no-lattice) para que el modelo funcione tanto con clientes de escritorio que envian sugerencias de segmentacion como con clientes moviles o personalizados sin pistas. El conjunto de datos de entrenamiento y su numero de tokens no se detallan en la informacion disponible. El material adicional incluye soporte para `reconvert` (rechazo de salidas previas mediante `rejected_outputs`), un `lexicon` personal por usuario y la preservacion de tramos protegidos (`[[UNIMETYPE_PROTECTED_*]]`), URL, menciones `@` y rutas.

## Capacidades

- Transliteracion de Pinyin a chino simplificado con terminos en ingles preservados en linea.
- Manejo de Pinyin difuso: confusiones nasal n/ng, retrofleja z/zh y transposiciones tipicas de escritura rapida.
- Espaciado Pangu correcto entre CJK y ASCII o numeros.
- Proteccion de estructuras: Markdown (listas ordenadas), URL, rutas de ficheros, `@handles`, identificadores de codigo y numeros.
- Soporte de `reconvert` para rechazar una salida previa y obtener una alternativa, con retorno `UNIMETYPE_NO_ALTERNATIVE` cuando no quedan candidatos.
- Personalizacion mediante `lexicon` por usuario.
- Funcionamiento con y sin pistas de segmentacion de cliente (malla de palabras y segmentacion).
- Generacion de texto conversacional y de tipo text-generation segun la etiqueta del pipeline.
- No se documentan capacidades de vision, audio, razonamiento largo ni tool calling.

## Casos de uso

- Escritura de mensajes en chino en aplicaciones de mensajeria (WeChat, Slack, correo): el usuario teclea Pinyin en ASCII y el modelo lo convierte en chino, manteniendo nombres, cifras y siglas en ingles sin cambios.
- Redaccion de documentacion tecnica mixta chino-ingles: al escribir comentarios en Pinyin sobre codigo, el modelo respeta los identificadores de variables y rutas de ficheros y solo convierte el texto en idioma natural.
- Edicion de LaTeX en Overleaf: los comandos LaTeX se mantienen intactos en ASCII mientras el cuerpo de texto en Pinyin se convierte a chino, evitando el cambio de teclado en mitad de una formula.
- Atajos de teclado en herramientas creativas (Figma, Blender, Photoshop): el flujo permanece en ASCII para los atajos y solo el texto de etiquetas o comentarios se translitera.
- Control de juegos con WASD y chat en tiempo real: el modelo distingue las teclas de movimiento de los mensajes de chat y suprime la conversion en los tramos que no corresponden.
- Entrada en terminal e IDE con terminos tecnicos: comandos, rutas y nombres de paquetes quedan protegidos, de modo que la conversion no rompe la sintaxis de las ordenes.
- Autocompletado en aplicaciones moviles sin pistas de segmentacion: gracias al dropout de no-lattice del 31-34%, cliente sin malla de bigramas obtiene conversiones correctas.
- Diccionario o lexico personalizado: el usuario define un `lexicon` con nombres propios o jerga que se respetan al transcribir.

## Benchmarks y rendimiento

Resultados verificados en Apple M5 Pro (MLX 6-bit, group size 64), decodificacion determinista con `temperature = 0`, 0 tokens de prompt de sistema y el protocolo `unimetype-convert-short-v3`. La evaluacion se realizo sin solapamiento con el conjunto de entrenamiento.

| Metrica | Resultado del modelo |
|---|---|
| Latencia P50 (M5 Pro) | 197 ms |
| Variantes danadas | 0 |
| Suite ciega de estres real `zh_real_stress_60` | 85,0% (51/60) |
| WeChat coloquial (subconjunto) | 10/10 |
| Desarrollo y trabajo mixto (subconjunto) | 10/10 |
| Erratas por escritura rapida (subconjunto) | 9/10 |
| Trazas crudas (`trace_15`) | 7/15 |
| Latencia comparada con el modelo de 9B | 2x mas rapido |

La model card menciona tambien tablas de comparacion frente a modelos como Kimi K3.1 Pro y estilos de evaluacion `product-v2/zh`, `pv2 real`, `keep`, `blind_268`, `reconvert`, `lexicon` y `jianpin_72`, pero los valores completos de esas tablas no estan disponibles en la informacion suministrada. No se publican resultados en benchmarks de proposito general (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 3,4 GB; la model card indica un rango de aproximadamente 2,7-3,4 GB para el modelo de 4B en MLX 6-bit.
- Hardware principal: Apple Silicon (el repo esta en formato MLX), con latencia mediana de 197 ms en un Apple M5 Pro.
- Alternativas de despliegue: repos hermanos con BF16 Safetensors para PyTorch/vLLM y GGUF con cuantizaciones Q4_K_M y Q8_0 para llama.cpp, LM Studio y Ollama.
- GPU consumer: con las versiones GGUF Q4_K_M (rango de 2,7-3,4 GB) el modelo es desplegable en GPU consumer con impacto de memoria moderado; no se proporcionan cifras especificas de VRAM por GPU.
- Opciones de despliegue: MLX (nativo en Apple Silicon), vLLM con BF16, llama.cpp, LM Studio y Ollama.
- Rendimiento: P50 de 197 ms en M5 Pro; el modelo de 9B de la familia reporta 401 ms en el mismo hardware; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Peculiaridades |
|---|---|---|---|---|
| Transliteration-3.5-zh-4B | ~4B | no disponible | apache-2.0 | Especialista chino+ingles, MLX 6-bit, 197 ms P50, 85% en suite ciega |
| Transliteration-3.5-zh-9B | ~9B | no disponible | no disponible en la informacion | Misma tarea, 401 ms P50, se indica que supera a DeepSeek V4.1 Flash |
| Transliteration-3.0-4B | ~4B | no disponible | no disponible en la informacion | Cobertura de 12 idiomas (japones, hindi, arabe, ruso, griego, vietnamita, diacriticos europeos) |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible en la informacion | Modelo base generalista sin especializacion en IME |

## Limitaciones y advertencias

- El modelo esta especializado al 100% en la tarea de transliteracion chino-ingles; no es un modelo generalista y su utilidad en otras tareas de generacion de texto no se documenta.
- No se reportan capacidades de razonamiento complejo, tool calling, vision ni agentes; usado fuera de su dominio puede dar resultados inconsistentes.
- El alcance linguistico se limita a chino simplificado e ingles; no se ha entrenado para caracteres tradicionales ni para otros idiomas, que pueden provocar deriva.
- La latencia de 197 ms corresponde a Apple M5 Pro; en hardware inferior u otro runtime las cifras pueden variar y no se publican mediciones.
- La cuantizacion disponible en este repo es especifica de MLX (6-bit affine, grupo de 64); para otros entornos hay que acudir a los repos Safetensors o GGUF de la misma familia.
- No se detalla el conjunto de datos de entrenamiento ni su licencia, lo que dificulta auditar sesgos o composicion.
- La model card no documenta el comportamiento ante entradas con codigo mal formado o con caracteres no ASCII no esperados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el historial de produccion es limitado.
- El recuento de parametros no esta verificado en la model card; el tamano de 4B procede del nombre y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Version GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Toolkit de inferencia local y especificacion del protocolo short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas de la aplicacion: https://unimetype.com/download
- Sitio web: https://unimetype.com/?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_3_5_zh
