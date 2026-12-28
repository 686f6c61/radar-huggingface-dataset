# UnimeType/Transliteration-3.5-zh-9B

## Resumen

UnimeType Transliteration 3.5 zh-9B es un modelo especializado en transliteracion de Pinyin a chino simplificado con terminos en ingles incrustados, desarrollado por UnimeType como motor de metodo de entrada (IME) ejecutable en local. Se trata de un fine-tuning de Qwen/Qwen3.5-9B en precision BF16, cuantizado posteriormente a 6 bits con entrenamiento consciente de cuantizacion (QAT) para MLX, con un grupo de cuantizacion de 64.

El modelo resuelve un problema concreto: permitir escribir en ASCII limpio (Pinyin y terminos en ingles, codigo, URLs, rutas) y convertir el borrador en texto chino en el mismo sitio, sin cambiar de teclado ni de aplicacion. Segun la model card, alcanza un 87,2 % (231/265, 0 variantes danadas) en el conjunto product-v2/chinese, superando al modelo en la nube DeepSeek V4.1 Flash (84,5 %), y un 89,2 % / 89,9 % en el holdout ciego de 268 frases.

Es relevante ahora porque demuestra que un modelo de 9B dedicado por completo a una tarea de transliteracion puede superar a modelos en la nube en precision, con latencia P50 de 401 ms en un Apple M5 Pro y un peso de entre 5,7 y 7,3 GB, lo que lo hace viable en portatiles con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen/Qwen3.5-9B (tag qwen3_5) |
| Parametros totales | 9B (segun nombre del modelo y base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine MLX con group size 64; existen variantes BF16 Safetensors y GGUF Q4_K_M y Q8_0 en repos separados |
| Idiomas soportados | zh (chino simplificado), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo principal), BF16 safetensors y GGUF en repos derivados |
| Tamano del repo | 7,3 GB |
| Libreria | mlx |
| Protocolo | unimetype-convert-short-v3 (0 tokens de system prompt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en BF16 sin cuantizar y se somete a un ajuste fino supervisado (SFT) de parametros completos, dedicando el 100 % de la capacidad del modelo a la tarea de transliteracion de Pinyin chino con ingles incrustado. La cuantizacion a 6 bits se realiza mediante QAT con destilacion KL sobre las 248 capas lineales, de modo que las variantes de 6 bits en MLX y de 4 y 8 bits en GGUF conservan la fidelidad del BF16 con una diferencia de NLL de hasta 0,0007. El group size de cuantizacion es 64.

El entrenamiento incluye un dropout de ausencia de lattice de aproximadamente el 31-34 %, de forma que el modelo funciona tanto con clientes de escritorio que aportan pistas de segmentacion (seg) y lattice de palabras v4, como con clientes moviles o personalizados sin pistas. El protocolo de conversion no usa tokens de system prompt y soporta entrada desnuda o segmentada por silabas, reconversion de salidas anteriores mediante rejected_outputs (devolviendo UNIMETYPE_NO_ALTERNATIVE cuando se agotan las alternativas) y sugerencias de lexicon personal por usuario. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Transliteracion de Pinyin a chino simplificado con terminos en ingles, identificadores de codigo, numeros y URLs intactos.
- Manejo de Pinyin difuso: confusion nasal n/ng, retroflejas z/zh y transposiciones tipicas de escritura rapida.
- Espaciado Pangu limpio entre CJK y ASCII/numeros, y proteccion de estructura Markdown (por ejemplo, listas ordenadas).
- Proteccion de fragmentos marcados como [[UNIMETYPE_PROTECTED_*]], @handles y rutas.
- Reconversion de frases completas de varias palabras mediante rejected_outputs.
- Personalizacion por usuario mediante lexicon.
- Funcionamiento con o sin pistas de lattice del cliente.
- Generacion de texto conversacional (pipeline text-generation), aunque el modelo esta especializado en la tarea de IME.
- No se menciona soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Escritura bilingue en el escritorio: el usuario teclea Pinyin con terminos en ingles y el modelo convierte el borrador en chino en el mismo campo, manteniendo intactos identificadores de codigo y URLs, algo util en editores como VS Code o en Slack.
- Entornos creativos y tecnicos con atajos ASCII: en Figma, Blender, Photoshop u Overleaf el usuario mantiene atajos y comandos LaTeX en ASCII y convierte los borradores Pinyin sin cambiar de teclado.
- Comunicacion en mensajeria: en WeChat, WhatsApp o correo, el modelo permite alternar entre chino e ingles dentro de la misma frase sin cambiar de distribucion, gracias a la especializacion bilingue zh-en.
- Metodos de entrada en movil sin pistas: gracias al dropout de lattice del 31-34 %, funciona en clientes Android o personalizados que no envian segmentacion ni lattice de palabras.
- Correccion de borradores con reconversion: el cliente envia rejected_outputs para descartar una conversion previa y obtener una alternativa, util en interfaces de IME con seleccion de candidatos.
- Personalizacion con lexicon: el modelo respeta sugerencias por usuario para nombres propios, jerga o terminos de dominio, con un 92,3 % en el conjunto lexicon.
- Integracion en herramientas de escritura asistida: como generador de texto conversacional puede usarse en pipelines que necesiten normalizar o convertir texto Pinyin a chino con terminos tecnicos en ingles.

## Benchmarks y rendimiento

La model card publica una tabla comparativa parcial en la informacion disponible. Se evaluo de forma determinista (temperature = 0, 0 tokens de system prompt, protocolo unimetype-convert-short-v3 con pistas seg y lattice v4, mas una ablacion --no-hints para Android) en un Apple M5 Pro con MLX 6-bit y group size 64, sin solapamiento entre entrenamiento y evaluacion.

| Modelo | Motor / latencia P50 | product-v2/zh (/265) | pv2 real (/55) | keep (/10) | Danadas | blind_268 Exact / Loose | reconvert (/59) | lexicon (/13) | zh_real_stress_60 | jianpin_72 | trace_15 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UnimeType Transliteration 3.5 zh-9B | MLX 6-bit, 401 ms | 87,2 % (231/265) | no disponible | no disponible | 0 | 89,2 % / 89,9 % | 93,2 % | 92,3 % | no disponible | no disponible | no disponible |
| DeepSeek V4.1 Flash (nube) | Nube | 84,5 % | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Kimi K3.1 Pro (nube) | Nube, 555 ms (dato parcial) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos de la tabla provienen exclusivamente de la model card y no se han inventado cifras.

## Requisitos de hardware

- VRAM o memoria unificada estimada: entre 5,7 y 7,3 GB para la variante MLX 6-bit, segun la model card; el repo ocupa 7,3 GB.
- GPU recomendadas: Apple Silicon (MLX 6-bit), con latencia P50 de 401 ms en un Apple M5 Pro. Para las variantes BF16 safetensors y GGUF se recomienda GPU con suficiente memoria para 9B en BF16 o cuantizacion, aunque no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada para la variante 6-bit; las variantes GGUF Q4_K_M y Q8_0 estan pensadas para llama.cpp, LM Studio y Ollama.
- Opciones de despliegue: MLX (repo principal), PyTorch/vLLM con la variante BF16 Safetensors, y llama.cpp, LM Studio u Ollama con las variantes GGUF Q4_K_M y Q8_0.
- Latencia y throughput: P50 de 401 ms en Apple M5 Pro para la variante 9B 6-bit; la variante 4B tiene P50 de 197 ms en el mismo hardware. No se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.5 zh-9B | 9B | no disponible | 87,2 % en product-v2/zh, 89,2 %/89,9 % en blind_268, 93,2 % en reconvert, 92,3 % en lexicon | apache-2.0 | MLX 6-bit, BF16 Safetensors, GGUF Q4_K_M y Q8_0 |
| UnimeType Transliteration 3.5 zh-4B | 4B | no disponible | P50 197 ms en M5 Pro, 0 variantes danadas; precision exacta no disponible | apache-2.0 (segun familia) | MLX 6-bit, BF16 Safetensors, GGUF |
| UnimeType Transliteration 3.0 (4B y 9B) | 4B / 9B | no disponible | Cobertura de 12 idiomas (japones, hindi, arabe, ruso, griego, vietnamita, diacriticos europeos); metricas no disponibles | apache-2.0 (segun familia) | MLX 6-bit, BF16 Safetensors, GGUF |
| DeepSeek V4.1 Flash | no disponible | no disponible | 84,5 % en product-v2/zh | propietaria (modelo en la nube) | Solo nube |

La comparativa se limita a los datos de la model card. No se dispone de informacion sobre otros modelos de transliteracion comparables.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en chino simplificado con ingles incrustado; no cubre chino tradicional ni otros idiomas (la familia 3.0 cubre 12 idiomas).
- Los datos de sesgo, riesgo de alucinacion y comportamiento fuera de dominio no estan documentados en la informacion disponible.
- La longitud de contexto no se especifica, lo que limita saber si puede procesar borradores largos.
- Aunque la licencia es apache-2.0, conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B antes de uso comercial en produccion.
- El repo principal usa la libreria MLX, orientada a Apple Silicon; para otros entornos hay que usar las variantes BF16 Safetensors o GGUF.
- El modelo se ha entrenado con un protocolo especifico (unimetype-convert-short-v3) y etiquetas de proteccion propias; su uso fuera de ese protocolo puede degradar la precision.
- Las cifras de benchmarks provienen de la model card del autor y no se han verificado de forma independiente.
- El recuento de parametros no esta verificado segun la propia informacion de Hugging Face; el tamano de 9B se deduce del nombre y del modelo base.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Variante 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Familia 3.0 (12 idiomas), 4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Familia 3.0 (12 idiomas), 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local y especificacion short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas de la aplicacion UnimeType: https://unimetype.com/download
- Sitio del autor: https://unimetype.com/
