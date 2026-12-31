# UnimeType/Transliteration-3.5-zh-4B-GGUF

## Resumen

UnimeType Transliteration 3.5 zh-en 4B es un modelo especializado en transliteracion de Pinyin a chino con ingles inline, disenado para funcionar como motor de metodo de entrada (IME) en dispositivo. Lo desarrolla UnimeType y esta afinado a partir de Qwen/Qwen3.5-4B en BF16, con SFT sobre todos los parametros y entrenamiento con QAT de 6 bits. Su funcion es convertir borradores escritos en ASCII (Pinyin, abreviaturas, terminos tecnicos en ingles) a texto chino bien formado sin dañar codigo, URLs, rutas ni identificadores.

El modelo tiene 4.205.751.296 parametros y se distribuye en formato GGUF con cuantizaciones Q4_K_M (2,55 GB) y Q8_0 (4,17 GB), licencia Apache 2.0 y soporte de los idiomas zh y en. El autor reporta una latencia P50 de 197 ms en un Apple M5 Pro, cero variantes dañadas en la suite de pruebas y un 85,0 % (51/60) en una suite ciega de escritura realista, ademas de 7/15 en trazas de uso interno. Su relevancia actual radica en que cubre un nicho poco servido por los LLM generalistas: la conversacion determinista entre teclado ASCII y texto chino con terminos en ingles preservados, con un protocolo especifico (unimetype-convert-short-v3) que no consume tokens de prompt de sistema y funciona con o sin pistas de lattice desde el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-4B; tipo de transformer no detallado en la documentacion disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits k-quant) y Q8_0 (8 bits casi sin perdida); QAT de 6 bits (g=64) aplicado durante el entrenamiento; ademas MLX 6-bit y BF16 Safetensors en repos separados |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); MLX 6-bit y BF16 Safetensors en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B sin cuantizar en BF16 y se somete a SFT sobre todos los parametros (full-param SFT) para especializarlo en transliteracion bilingue chino-ingles. No se detalla en la informacion disponible el tipo exacto de arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; lo que si se documenta es que se aplico Quantization-Aware Training (QAT) de 6 bits con granularidad g=64 sobre las 248 capas lineales, con destilacion KL, de modo que las variantes de 6 bits en MLX y de 4 y 8 bits en GGUF conservan la fidelidad del BF16 con un delta de NLL menor o igual a 0,0007.

Entre las innovaciones tecnicas documentadas destacan: el protocolo unimetype-convert-short-v3, que opera con 0 tokens de prompt de sistema y admite tanto entradas sueltas o segmentadas por silabas como el soporte de word-lattice de bigramas chinos (v4); el entrenamiento con aproximadamente un 31-34 % de dropout de lattice para que el modelo funcione igual con o sin pistas del cliente; el espaciado Pangu entre CJK y ASCII y la proteccion de estructuras (listas ordenadas Markdown, URLs, @handles, rutas y span marcados con prefijos UNIMETYPE_PROTECTED_); y la capacidad de reconvertir frases completas de varias palabras mediante rejected_outputs (devolviendo UNIMETYPE_NO_ALTERNATIVE cuando se agotan las alternativas) y de respetar un lexicon personal por usuario.

## Capacidades

- Transliteracion Pinyin a chino simplificado con ingles inline, preservando terminos de codigo, identificadores, numeros y URLs.
- Tratamiento de Pinyin difuso: confusiones de nasal (n/ng), retroflejas (z/zh) y transposiciones tipicas de escritura rapida.
- Espaciado Pangu y coherencia tipografica entre CJK y ASCII, con proteccion de listas ordenadas Markdown.
- Reconversion de frases multi-palabra mediante rejected_outputs y respeto de lexicon personal por usuario.
- Funcionamiento con y sin pistas de lattice o segmentacion de silabas enviadas por el cliente.
- Conversacion y generacion de texto de un solo turno orientada a la tarea (etiqueta conversational), sin prompt de sistema en el protocolo corto.
- Soporte nativo de zh y en; ausencia documentada de deriva hacia caracteres tradicionales u otros alfabetos no objetivo.
- No se documenta soporte de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Teclado de escritorio macOS y Windows: el modelo actua como motor IME que convierte borradores ASCII/Pinyin en chino en el sitio, con una latencia P50 de 197 ms en un M5 Pro y sin cambios de teclado entre aplicaciones.
- Teclado movil en iOS y Android: gracias a las variantes GGUF de 2,55 GB (Q4_K_M) y al entrenamiento con dropout de lattice, el modelo funciona en clientes moviles sin pistas de segmentacion (ablation --no-hints reportada).
- Escritura de documentacion tecnica bilingue: al mantener intactos terminos de codigo, rutas, @handles y URLs mientras aplica espaciado Pangu, resulta adecuado para redactar notas tecnicas, Markdown y mensajes en Slack o correo con chino e ingles mezclados en la misma frase.
- Entornos creativos y desarrollo con atajos ASCII: el modelo permite quedarse en ASCII limpio para atajos en Figma, Blender o Photoshop, comandos LaTeX en Overleaf o controles WASD en juegos, y convertir despues el borrador Pinyin sin salir del teclado.
- Mensajeria informal (WeChat y similares): el autor reporta 10/10 en la categoria de mensajes coloquiales de su suite ciega, lo que lo hace adecuado para conversacion cotidiana con tolerancia a errores tipograficos de escritura rapida.
- Asistentes de correccion de escritura multibilingüe: la reconversion de frases completas con rejected_outputs permite ofrecer alternativas sucesivas al usuario y terminar con UNIMETYPE_NO_ALTERNATIVE cuando no hay mas opciones.
- Personalizacion por dominio con lexicon: los clientes pueden inyectar un lexicon por usuario para fijar nombres propios, jerga de empresa o terminologia tecnica concreta, reduciendo errores de transliteracion en entornos profesionales.

## Benchmarks y rendimiento

Los datos disponibles son los aportados por el autor de la model card (sin resultados independientes):

| Prueba | Resultado |
|---|---|
| Suite ciega de escritura real (60 casos) | 85,0 % (51/60) |
| Mensajes coloquiales tipo WeChat | 10/10 |
| Flujos mixtos de desarrollo y trabajo | 10/10 |
| Errores tipograficos de escritura rapida | 9/10 |
| Trazas de dogfooding sin procesar | 7/15 |
| Latencia P50 en Apple M5 Pro | 197 ms |
| Delta de NLL por QAT 6 bits frente a BF16 | <= 0,0007 |
| Variantes dañadas en la suite | 0 |

La model card menciona que el modelo hermano 3.5-zh-9B supera a DeepSeek V4.1 Flash en la misma tarea, pero no se proporcionan cifras comparativas detalladas del modelo de 4B frente a terceros. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia con Q4_K_M (2,55 GB de pesos): cabe en GPU consumer con 4 GB de VRAM o menos, y tambien en portatiles con 8 GB de RAM compartida.
- Inferencia con Q8_0 (4,17 GB de pesos): requiere aproximadamente 5 GB de VRAM o de memoria unificada; cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y Apple Silicon con 8 GB o mas.
- Alternativa MLX 6-bit: rango reportado de 2,7-3,4 GB, orientado a Apple Silicon (M1 en adelante); la latencia P50 medida en M5 Pro es de 197 ms.
- BF16 Safetensors (repo hermano): necesita alrededor de 8,4 GB de VRAM en FP16/BF16; recomendable en A100, H100, L40S o RTX 4090 para despliegue en vLLM.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para los GGUF; MLX para Apple Silicon; PyTorch/vLLM con los Safetensors BF16. El autor publica ademas un toolkit de inferencia local con Modelfiles de Ollama en GitHub.
- Throughput: no disponible; solo se informa la latencia P50 de 197 ms por conversicion en M5 Pro y una velocidad aproximadamente 2x mayor que la del modelo hermano de 9B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.5 zh-4B (este) | 4,21 mil millones | no disponible | Chino simplificado + ingles (Pinyin, IME) | Apache 2.0 | GGUF, MLX 6-bit, BF16 Safetensors |
| UnimeType Transliteration 3.5 zh-9B | no concretado en la informacion | no disponible | Chino simplificado + ingles, mayor precision | no indicada | GGUF, MLX 6-bit, BF16 Safetensors |
| UnimeType Transliteration 3.4-4B | no concretado | no disponible | 12 idiomas universal (74,0 % en la suite del autor) | no indicada | GGUF, MLX 6-bit, BF16 Safetensors |
| UnimeType Transliteration 3.0-2B / 0.8B | 2 mil millones / 0,8 mil millones (por nombre) | no disponible | 12 idiomas, ultraligeros | no indicada | GGUF, MLX 6-bit, BF16 Safetensors |
| Qwen/Qwen3.5-4B (modelo base) | no disponible | no disponible | Proposito general, texto | no indicada en la informacion | Hugging Face |

Frente al 3.5-zh-9B, este 4B es aproximadamente 2x mas rapido y esta optimizado para agilidad con escritura rapida y lenguaje coloquial, mientras que el 9B es la opcion de maxima precision. Frente al 3.4-4B, que cubre 12 idiomas, este 3.5-zh-4B dedica el 100 % de la capacidad a chino simplificado con ingles inline, lo que elimina la deriva hacia caracteres tradicionales u otros alfabetos. No se dispone de comparativas con IMEs basados en modelos de terceros.

## Limitaciones y advertencias

- Especializacion estrecha: solo cubre zh (simplificado) y en; para japones, hindi, arabe, ruso, griego, vietnamita o diacriticos europeos hay que usar la familia 3.0 o 3.4.
- No apto para generacion de texto general, razonamiento ni programacion: esta entrenado para transliteracion determinista, no para chat abierto.
- Longitud de contexto no disponible publicamente; no se debe asumir una ventana amplia para documentos largos.
- Dependencia del protocolo: las garantias de formato (espaciado Pangu, proteccion de URLs y rutas) se describen para el protocolo unimetype-convert-short-v3; usarlo como modelo conversacional generico degrada su comportamiento.
- Riesgo de alucinacion o reconversion incorrecta en Pinyin ambiguo y trazas atipicas: el propio autor reporta 7/15 en trazas de dogfooding sin procesar, frente al 85 % en la suite curada.
- Sesgos linguisticos: prioriza el chino simplificado estandar y el coloquial de mensajeria; el rendimiento con variantes regionales o jerga muy especifica no esta documentado y depende del lexicon del usuario.
- Los numeros de rendimiento proceden del propio autor, sin evaluacion independiente; las pruebas con terceros podrian diferir.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B, no detallada en la informacion proporcionada.
- En produccion, conviene fijar el timestamp de la revision del repo (actualizado el 29 de diciembre de 2026) y validar el comportamiento de Q4_K_M frente a Q8_0 en las entradas reales de cada cliente, dado que la cuantizacion de 4 bits es mas agresiva aunque haya QAT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Repositorio hermano MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Repositorio hermano BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Modelo hermano 3.5-zh-9B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Familia 12 idiomas 3.4-4B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Familia ultraligera 3.0-2B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Familia ultraligera 3.0-0.8B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit de inferencia local, Modelfiles de Ollama y spec short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo en Hugging Face Spaces: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas de la aplicacion (macOS, Windows, iOS, Android): https://unimetype.com/download
- Web oficial: https://unimetype.com/
