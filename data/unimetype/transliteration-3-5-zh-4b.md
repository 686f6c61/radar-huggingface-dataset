# UnimeType/Transliteration-3.5-zh-4B

## Resumen

UnimeType Transliteration 3.5 zh 4B es un modelo especializado en transliteracion para metodos de entrada (IME) que convierte borradores en pinyin a caracteres chinos simplificados manteniendo intactos los terminos en ingles, identificadores de codigo, numeros y URL. Lo desarrolla UnimeType y esta afinado a partir de Qwen/Qwen3.5-4B en BF16 sin cuantizar, redistribuido en formato MLX con cuantizacion 6-bit afina (grupo de 64) para inferencia local en Apple Silicon.

El modelo dedica el 100 % de su capacidad a un unico par linguistico (chino simplificado + ingles en linea) mediante SFT de parametros completos y QAT (entrenamiento consciente de cuantizacion), con el objetivo de sustituir el cambio de teclado entre aplicaciones: se escribe en ASCII limpio y se convierte el borrador pinyin in situ. Es relevante para desarrolladores que quieran un motor de IME determinista, sin dependencia de la nube y con latencia de ~197 ms de mediana en un M5 Pro.

El repo ocupa 3,4 GB y declara la licencia Apache 2.0. Se publica con el protocolo `unimetype-convert-short-v3` (0 tokens de prompt de sistema), soporte de reconversion de palabras completas y lexico personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; arquitectura interna exacta no disponible) |
| Parametros totales | 4B (segun nombre y model card; recuento no verificado por el autor) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit affine, group size 64 (este repo); BF16 safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | zh (chino simplificado) y en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo MLX, libreria mlx) |
| Modelo base | Qwen/Qwen3.5-4B (BF16 sin cuantizar) |
| Tag de licencia y version | v3.5-zh, QAT 6-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en BF16 y aplica un fine-tuning supervisado (SFT) de parametros completos centrado exclusivamente en la tarea de transliteracion pinyin a chino simplificado con ingles inline. Segun la model card, en el proceso se entrenaron las 248 capas lineales con QAT de 6 bits (g=64) mediante destilacion por divergencia KL, de forma que la version MLX de 6 bits y los GGUF de 4 y 8 bits conservan la fidelidad del BF16 con un delta de NLL de como maximo 0,0007.

Se entrenó con aproximadamente un 31-34 % de dropout de hints de lattice para que el modelo funcione tanto con clientes de escritorio que envian `seg` y un word-lattice `v4` como con clientes moviles o personalizados sin pistas. El protocolo de inferencia es `unimetype-convert-short-v3`, con 0 tokens de prompt de sistema. La model card menciona ademas mejoras en espaciado CJK-ASCII ("Pangu spacing"), proteccion de estructuras (listas ordenadas Markdown, URL, `@handles`, rutas, `[[UNIMETYPE_PROTECTED_*]]`), reconversion con `rejected_outputs` (devuelve `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan alternativas) y soporte de `lexicon` por usuario. No se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto especializada en transliteracion pinyin a chino simplificado.
- Preservacion de terminos en ingles, identificadores de codigo, numeros, URL y rutas dentro de la misma frase.
- Manejo de pinyin difuso: confusion nasal `n/ng`, retroflejas `z/zh`, transposiciones por escritura rapida.
- Soporte de hints opcionales de segmentacion (`seg`) y word-lattice `v4`, con funcionamiento valido sin ellos (ablacion `--no-hints` en Android).
- Reconversion multi-palabra de frase completa: rechazo de salidas previas via `rejected_outputs` y lexico personal por usuario.
- Espaciado CJK-ASCII tipo Pangu y proteccion de listas ordenadas Markdown, URL y `@handles`.
- Comportamiento determinista con `temperature = 0`.
- Capacidades multilingues limitadas a zh-en; sin deriva a caracteres tradicionales ni a otros alfabetos (segun el autor).
- No se documentan tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- IME de escritorio en macOS: motor local que convierte pinyin escrito en cualquier aplicacion sin cambiar de teclado, con ~197 ms de mediana (P50) en un M5 Pro segun el autor.
- Chat multi-aplicacion (Slack, Mail, WhatsApp, WeChat): mezcla de frases en chino y terminos en ingles en el mismo mensaje, manteniendo intactos nombres de servicio y URL.
- Edicion tecnica en editores de codigo o terminal: al escribir comandos, rutas o identificadores en ASCII, la conversion solo se aplica cuando el usuario lo solicita, evitando alteraciones de sintaxis.
- Redaccion en LaTeX/Overleaf y herramientas de diseno (Figma, Blender, Photoshop): los atajos en ASCII permanecen sin cambios mientras se convierten los borradores pinyin.
- Dictado o escritura rapida con errores tipograficos: la especializacion en pinyin difuso y transposiciones cubre el 90 % (9/10) de la suite de tipado rapido con errores.
- IME movil sin hints: la ablacion `--no-hints` en Android permite integrar el modelo en clientes que no envian segmentacion ni word-lattice.
- Personalizacion por usuario en entornos empresariales: el parametro `lexicon` permite fijar terminologia propia (nombres de producto, jerga interna) sin reentrenar.
- Reconversion interactiva: el usuario puede rechazar una salida y obtener una alternativa, con senal `UNIMETYPE_NO_ALTERNATIVE` cuando no quedan opciones.

## Benchmarks y rendimiento

La model card incluye resultados parciales en una suite de estres de escritura real con separacion estricta entre entrenamiento y evaluacion (`eval_blacklist_hashes_v6.json` y conjunto `zh_real_stress_60` congelado), medidos con `temperature = 0` en Apple M5 Pro con MLX 6-bit. La tabla aparece truncada en la informacion disponible, por lo que solo se reproducen los datos explicitos del texto:

| Metrica | Valor |
|---|---|
| Suite de estres de escritura real (ciega) | 85,0 % (51/60) |
| WeChat coloquial | 10/10 |
| Desarrollo y trabajo mixto | 10/10 |
| Tipado rapido con errores | 9/10 |
| Trazas crudas ("dogfood") | 7/15 |
| Variantes danadas | 0 |
| Latencia P50 (M5 Pro, MLX 6-bit) | 197 ms |
| Delta de NLL frente a BF16 (QAT 6-bit) | <= 0,0007 |
| Comparacion de latencia | ~2x mas rapido que la variante 9B |

No se han publicado valores de MMLU, HumanEval, GSM8K ni de la columna completa de benchmarks (`product-v2/zh`, `pv2 real`, `keep`, `Damage`) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el repo MLX 6-bit: la model card indica ~2,7-3,4 GB de peso en disco/memoria; el repo completo ocupa 3,4 GB.
- GPU recomendadas: Apple Silicon (serie M) con aceleracion MLX; el benchmark publicado usa un Apple M5 Pro.
- Cabe en GPU de consumo: no hay datos para GPU discreta NVIDIA en este repo; para esos entornos el autor ofrece repos hermanos en BF16 safetensors (PyTorch/vLLM) y GGUF Q4_K_M / Q8_0 para llama.cpp, LM Studio y Ollama.
- Opciones de despliegue: MLX (este repo), vLLM/PyTorch con la variante BF16 Safetensors, llama.cpp/Ollama/LM Studio con la variante GGUF. Toolkit de inferencia local e infiles de Ollama en el repositorio de GitHub.
- Latencia: P50 de 197 ms en M5 Pro con MLX 6-bit; la variante 9B registra 401 ms. No hay datos de throughput (tokens/s) ni de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tamano | Formato principal | Latencia P50 (M5 Pro) | Prestacion clave | Licencia |
|---|---|---|---|---|---|
| Transliteration-3.5-zh-4B (este) | 4B | MLX 6-bit, BF16, GGUF | 197 ms | 85,0 % (51/60) suite ciega; 2x mas rapido que 9B | apache-2.0 |
| Transliteration-3.5-zh-9B | 9B | MLX 6-bit, BF16, GGUF | 401 ms | Mayor precision; segun autor supera a DeepSeek V4.1 Flash en la nube | no disponible |
| Transliteration-3.4-4B | 4B | MLX 6-bit, BF16, GGUF | No disponible | 74,0 %; cobertura de 12 idiomas | no disponible |
| Transliteration-3.0-2B / 0.8B | 2B / 0.8B | MLX 6-bit, BF16, GGUF | No disponible | 12 idiomas; < 2 GB / WASM | no disponible |

Comparacion con modelos generalistas de 4B (Qwen3.5-4B): el modelo base no incluye el protocolo de IME, las garantias de preservacion de URL/codigo ni el QAT de 6 bits; no hay datos de comparacion directa publicados en la informacion disponible.

## Limitaciones y advertencias

- Alcance linguistico restringido a chino simplificado + ingles: no cubre japones, hindi, arabe, ruso, griego, vietnamita ni diacriticos europeos (para eso el autor remite a la familia Transliteration-3.0).
- El recuento de parametros no esta verificado por el autor; el tamano derivado de pesos no debe inferirse del nombre del modelo.
- No se publican datos de sesgos ni auditoria de alucinacion; el uso es tarea-especifico (transliteracion), no chat libre, por lo que el modelo puede degradarse fuera de ese dominio.
- La suite de evaluacion es propia del autor y de tamano reducido (60 casos en la suite ciega, 15 trazas crudas con 7 aciertos), sin resultados de benchmarks academicos estandar.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de la licencia del modelo base (Qwen/Qwen3.5-4B, condicionado a la verificar sus propias condiciones).
- El rendimiento medido corresponde a Apple Silicon con MLX 6-bit; la latencia y la fidelidad de salida en GPU discreta, CUDA o GGUF no estan documentadas en la informacion disponible.
- Se desconoce la longitud de contexto soportada y el comportamiento con entradas largas o encadenadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Variante 9B (MLX): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Familia 3.4-4B (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Repositorio GitHub (toolkit, Ollama, especificacion short-v3): https://github.com/UnimeType/transliteration
- Demo interactiva (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Sitio del producto: https://unimetype.com/download
