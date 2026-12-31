# UnimeType/Transliteration-3.5-zh-9B

## Resumen

UnimeType Transliteration 3.5 zh-9B es un modelo especializado en transliteracion de pinyin chino a caracteres hanzi con preservacion de terminos en ingles inline, pensado para funcionar como motor de metodo de entrada (IME) en local. Lo desarrolla UnimeType y se obtiene mediante fine-tuning supervisado de todos los parametros (full-param SFT) sobre Qwen/Qwen3.5-9B en BF16, seguido de entrenamiento con conciencia de cuantizacion de 6 bits (QAT, group size 64). El modelo resuelve el problema de escribir en chino sin cambiar de teclado: el usuario teclea ASCII limpio y el modelo convierte el borrador de pinyin en texto chino manteniendo intactos identificadores de codigo, URL, numeros y terminos tecnicos en ingles.

La variante publicada en este repositorio esta en formato MLX de 6 bits con cuantizacion afina y grupo de 64, con un tamano de repositorio de 7,3 GB. La model card declara resultados de 87,2 % (231/265, cero variantes danadas) en el conjunto product-v2/chinese, 89,2 % / 89,9 % en un holdout ciego de 268 frases, 93,2 % en reconversion de frase completa y 92,3 % con lexico personal. Segun el autor, supera al modelo en la nube DeepSeek V4.1 Flash (84,5 %) en esa misma prueba.

Su relevancia actual radica en que demuestra un caso de uso muy acotado donde un modelo de 9B dedicado a una tarea determinista de transliteracion puede ejecutarse en dispositivo con latencia interactiva (P50 de 401 ms en Apple M5 Pro segun el autor) y con licencia Apache 2.0, lo que permite integrarlo en aplicaciones de escritorio y moviles sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen/Qwen3.5-9B (familia qwen3_5) |
| Parametros totales | 9B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se declara si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit affine con group size 64 (este repo); BF16 safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX, cuantizacion 6-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en BF16 sin cuantizar y aplica full-param SFT especializado en la tarea de transliteracion zh-en bajo el protocolo `unimetype-convert-short-v3`, con 0 tokens de prompt de sistema. El protocolo acepta entradas segmentadas por silabas (bare/syllable-segmented) y admite pistas de red de palabras de bigramas chinos (`v4` word-lattice). Se entreno con un 31-34 % de dropout de lattice para que funcione tanto con clientes de escritorio que aportan segmentacion y lattice como con clientes sin pistas (movil o personalizados).

Tras el SFT se aplico QAT de 6 bits con group size 64 sobre las 248 capas lineales del modelo, usando destilacion KL, de forma que la inferencia en 6-bit MLX y en GGUF de 4 y 8 bits conserva la fidelidad del BF16 (delta de NLL menor o igual a 0,0007 segun el autor). El modelo incorpora ademas soporte de reconversion de frase completa con rechazo de salidas previas mediante `rejected_outputs` (devolviendo `UNIMETYPE_NO_ALTERNATIVE` si se agotan) y respeto de un lexico personal por usuario. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transliteracion determinista de pinyin simplificado a caracteres hanzi, con soporte de pinyin difuso (nasal n/ng, retroflejo z/zh, transposiciones por tecleo rapido).
- Preservacion de terminos en ingles inline: identificadores de codigo, URLs, `@handles`, rutas y numeros.
- Espaciado Pangu automatico entre CJK y ASCII, y proteccion de listas ordenadas Markdown (`1. 确认接口字段`) con marcas `[[UNIMETYPE_PROTECTED_*]]`.
- Reconversion de frase completa en varias palabras y gestion de alternativas rechazadas.
- Personalizacion mediante lexico por usuario.
- Funcionamiento con y sin pistas de lattice del cliente.
- Modelo unicamente bilingue: zh simplificado y en; no se declara soporte de caracteres tradicionales ni de otros sistemas de escritura.
- Generacion de texto conversacional (pipeline text-generation), aunque la especializacion real es la transliteracion; no se declara soporte de tool calling ni de agentes.

## Casos de uso

- Integracion como motor IME en escritorio: el cliente recoge el borrador de pinyin en ASCII y el modelo devuelve la frase en chino con terminos tecnicos en ingles intactos, usando el protocolo `unimetype-convert-short-v3` y un P50 de unos 401 ms en Apple M5 Pro segun el autor.
- Escribir en editores tecnicos (IDE, Overleaf, Terminal): el modelo mantiene comandos, identificadores y rutas sin alterar mientras convierte el resto de la frase a chino, gracias a la preservacion de URLs, `@handles` y rutas.
- Mensajeria multi-aplicacion en movil: clientes sin pistas de lattice pueden usar el modelo gracias al 31-34 % de dropout de lattice, con una ventana de interactividad pequena y sin dependencia de la nube.
- Autocompletado y reconversion de frases largas: el soporte de reconversion de frase completa y de `rejected_outputs` permite ofrecer alternativas al usuario cuando la primera salida no le convence.
- Correccion de pinyin con errores de tecleo: el entrenamiento en pinyin difuso (n/ng, z/zh, transposiciones) cubre al usuario que escribe rapido y pulsa mal.
- Diccionarios y jerga propia por usuario: las pistas de lexico personal permiten fijar nombres propios, terminos de producto o vocabulario interno de una organizacion.
- Formateo de texto chino con Markdown: el espaciado Pangu y la proteccion de listas ordenadas facilitan generar notas o documentacion en chino sin romper la sintaxis.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card del autor, evaluados de forma determinista (temperature = 0, 0 tokens de prompt de sistema, protocolo `unimetype-convert-short-v3` con pistas `seg` + `v4` word-lattice, sobre Apple M5 Pro con MLX 6-bit, y sin solapamiento entre entrenamiento y evaluacion).

| Prueba | Resultado |
|---|---|
| product-v2/zh (sobre 265) | 87,2 % (231/265, 0 danadas) |
| Holdout ciego de 268 frases | 89,2 % / 89,9 % |
| Reconversion de frase completa | 93,2 % |
| Lexico personal | 92,3 % |
| Comparativa declarada: DeepSeek V4.1 Flash en product-v2/chinese | 84,5 % (frente al 87,2 % del modelo) |
| Latencia P50 (M5 Pro, MLX 6-bit) | 401 ms |

La tabla de la model card incluia ademas columnas `pv2 real (/55)` y `keep (/10)` y una ablacion Android `--no-hints`, cuyos valores completos no aparecen en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio MLX 6-bit ocupa 7,3 GB; la model card indica aproximadamente 5,7-7,3 GB en ejecucion para la variante de 9B.
- Plataformas recomendadas: Apple Silicon con MLX (el autor mide en M5 Pro). Para GPU NVIDIA o despliegue en servidor existen repos hermanos en BF16 safetensors y GGUF Q4_K_M/Q8_0.
- GPU de consumo: no se especifican modelos concretos; con cuantizacion GGUF Q4_K_M deberia caber en GPU de consumo de 8-12 GB de VRAM, aunque no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: MLX para Apple Silicon, vLLM/PyTorch con BF16 safetensors, y llama.cpp, LM Studio u Ollama con GGUF. El repo incluye referencias a un kit de inferencia local y Modelfiles de Ollama en GitHub.
- Latencia: P50 de 401 ms en M5 Pro con MLX 6-bit para la variante de 9B; la variante de 4B declara P50 de 197 ms. No se dan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.5-zh-9B (este) | 9B | no disponible | 87,2 % product-v2/zh; 89,2-89,9 % blind_268 | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| Transliteration-3.5-zh-4B | 4B | no disponible | no disponible en detalle; P50 197 ms | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| Transliteration-3.4-4B | 4B | no disponible | 74,0 % (12 idiomas) | Apache 2.0 | MLX 6-bit, BF16, GGUF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Hugging Face |

La familia 3.0 (0,8B y 2B) cubre 12 idiomas con menor tamano, pero no es directamente comparable en precision para zh-en. El modelo base Qwen3.5-9B es de proposito general y no declara resultados en esta tarea.

## Limitaciones y advertencias

- Modelo muy especializado: solo zh simplificado y en; no cubre chino tradicional ni otros idiomas, y no debe usarse como asistente general.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de la etiqueta de 9B.
- La longitud de contexto no esta publicada; no se garantiza el comportamiento en entradas largas.
- Los benchmarks declarados son del autor, sobre conjuntos propios y con protocolo propio; no hay evaluacion independiente ni benchmarks estandar.
- Riesgo de alucinacion en terminos poco frecuentes o entradas fuera de distribucion; el modelo puede producir hanzi incorrectos aunque la salida sea sintacticamente valida.
- La evaluacion se realizo con temperature = 0; no hay datos sobre comportamiento con muestreo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.5-9B.
- La variante de este repositorio esta en MLX 6-bit, orientada a Apple Silicon; para otros entornos hay que usar los repos hermanos de BF16 o GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 3.5-zh-4B (MLX): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Variante 3.5-zh-4B (BF16): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Variante 3.5-zh-4B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Variante 3.5-zh-9B (BF16): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Variante 3.5-zh-9B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Familia 3.4-4B (12 idiomas, MLX): https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Familia 3.0 (0,8B y 2B): https://huggingface.co/UnimeType/Transliteration-3.0-2B y https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Toolkit de inferencia local y especificacion short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas de la aplicacion: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
