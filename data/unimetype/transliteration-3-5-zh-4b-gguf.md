# UnimeType/Transliteration-3.5-zh-4B-GGUF

## Resumen

UnimeType Transliteration 3.5 zh-4B (GGUF) es un modelo especializado en transliteracion determinista de Pinyin a chino simplificado con ingles en linea, pensado para funcionar como motor de metodo de entrada (IME) en local. Lo desarrolla UnimeType y deriva de Qwen/Qwen3.5-4B tras un ajuste fino supervisado con todos los parametros y entrenamiento consciente de cuantizacion (QAT) a 6 bits. El objetivo es sustituir el cambio de teclado entre aplicaciones: el usuario escribe en ASCII limpio y el modelo convierte los borradores de Pinyin en caracteres chinos, preservando identificadores de codigo, cifras, URL y terminos en ingles.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones), se distribuye en formato GGUF con cuantizaciones Q4_K_M (2,55 GB) y Q8_0 (4,17 GB), y se protocoliza mediante la especificacion `unimetype-convert-short-v3`, con cero tokens de system prompt y soporte de pistas de lattice de palabras (`seg` y `v4`). Su relevancia actual radica en que ofrece una alternativa local y de baja latencia (P50 de 197 ms en un Apple M5 Pro con MLX 6 bits) frente a servicios en la nube, con licencia Apache 2.0 y un enfoque muy acotado que evita la deriva hacia caracteres tradicionales u otros sistemas de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, derivado de Qwen/Qwen3.5-4B (detalle interno de capas no disponible) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits k-quant, 2,55 GB) y Q8_0 (8 bits, 4,17 GB); la familia ofrece tambien MLX 6 bits y BF16 safetensors |
| Idiomas soportados | zh (chino simplificado) y en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); BF16 safetensors y MLX 6 bits en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en precision BF16 sin cuantizar y se somete a un ajuste fino supervisado (SFT) con todos los parametros, dedicando el 100 % de la capacidad del modelo a la transliteracion de Pinyin chino con ingles intercalado. Ademas, se aplica entrenamiento consciente de cuantizacion (QAT) a 6 bits con grupo `g=64` sobre las 248 capas lineales, destilado por divergencia KL, de forma que las versiones MLX 6 bits y GGUF de 4 y 8 bits conservan la fidelidad del BF16 con una variacion de NLL menor o igual a 0,0007.

El protocolo de inferencia `unimetype-convert-short-v3` opera sin tokens de system prompt y acepta entradas de segmentacion (`seg`) y de lattice de palabras chinas (`v4`). Para que funcione tambien en clientes moviles o personalizados sin pistas, el entrenamiento incluye una tasa de dropout de lattice nula del 31-34 %. Entre las capacidades tecnicas anadidas destacan el espaciado Pangu entre CJK y ASCII o numeros, la proteccion de estructuras Markdown, URL, `@handles`, rutas y fragmentos `[[UNIMETYPE_PROTECTED_*]]`, el soporte de `reconvert` con `rejected_outputs` (devolviendo `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas) y el uso de un `lexicon` personal por usuario.

## Capacidades

- Transliteracion determinista de Pinyin a chino simplificado con preservacion de terminos en ingles, identificadores de codigo, numeros y URL.
- Manejo de Pinyin difuso: confusiones nasal `n/ng`, retroflexion `z/zh` y transposiciones tipicas de escritura rapida.
- Soporte de segmentacion de silabas (`seg`) y lattice de palabras chinas (`v4`), con funcionamiento degradado aceptable cuando no se aportan pistas.
- Reconversion de salidas rechazadas mediante `rejected_outputs`, con respuestas de agotamiento explicitas.
- Personalizacion por lexico (`lexicon`) por usuario.
- Proteccion de estructuras: listas ordenadas Markdown, espacios Pangu, URL, `@handles`, rutas y regiones protegidas.
- Operacion en un solo turno con cero tokens de system prompt, orientada a baja latencia.
- Generacion de texto conversacional basica (pipeline `text-generation`, etiqueta `conversational`).

## Casos de uso

- Escritura diaria en chino con ingles intercalado en escritorio: el usuario teclea Pinyin en ASCII y el modelo genera el texto final sin cambiar de teclado ni abandonar atajos de aplicaciones como Figma, Blender o Photoshop.
- Entornos de desarrollo y terminal: al escribir comandos Pinyin en editores o IDEs, el modelo convierte el borrador chino manteniendo intactos identificadores de codigo, rutas y URL, gracias a la proteccion de estructuras.
- Mensajeria multiaplicacion (Slack, Mail, WhatsApp, WeChat): el modelo respeta el registro coloquial del chino en conversaciones rapidas, con conversion en el sitio y sin cambiar de teclado entre aplicaciones.
- Edicion de documentacion tecnica en Markdown: las garantias de proteccion de listas ordenadas y espaciado Pangu permiten convertir notas Pinyin en documentacion limpia sin romper enlaces ni bloques de codigo.
- Correccion de escritura rapida con erratas: el soporte de Pinyin difuso (nasal, retroflejo, transposiciones) permite convertir borradores con fallos tipicos de tecleo sin reescritura manual.
- IME personalizado con lexico de dominio: un equipo puede inyectar un `lexicon` con terminos de su organizacion y usar `reconvert` para ofrecer alternativas cuando la primera propuesta no convence.
- Integracion en apps moviles sin pistas de cliente: el entrenamiento con dropout de lattice nula del 31-34 % permite desplegar la variante Q4_K_M en Android o iOS con un presupuesto de memoria de 2,55 GB.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Suite de estres de escritura real a ciegas | 85,0 % (51/60) | 10/10 chino coloquial en WeChat, 10/10 desarrollo y trabajo mixto, 9/10 erratas de escritura rapida |
| Trazas de uso interno (dogfood) sin procesar | 7/15 | Medicion directa sobre trazas reales de uso |
| Latencia P50 (3.5-zh-4B) | 197 ms | Apple M5 Pro con MLX 6 bits, `g=64`, `temperature = 0` |
| Latencia P50 (3.5-zh-9B, referencia) | 401 ms | Mismo banco; el 4B es aproximadamente 2x mas rapido |
| Fidelidad de cuantizacion | Delta de NLL menor o igual a 0,0007 | QAT 6 bits con KL, sobre las 248 capas lineales |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores corresponden a la evaluacion propia del autor con el protocolo `unimetype-convert-short-v3` y cero solapamiento entre entrenamiento y evaluacion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,7-3,4 GB con cuantizacion de 6 bits (MLX); 2,55 GB de pesos para Q4_K_M; 4,17 GB de pesos para Q8_0.
- GPU recomendadas: no se publican GPU dedicadas especificas; el banco de pruebas oficial usa Apple Silicon (Apple M5 Pro con MLX 6 bits). Las GPU consumer con 6-8 GB de VRAM o unificada deberian poder cargar la variante Q4_K_M.
- Cabe en GPU consumer: si, la variante Q4_K_M (2,55 GB) es adecuada para portatiles y equipos de escritorio con memoria unificada o GPU de gama media; Q8_0 requiere algo mas de margen.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (el autor publica Modelfiles en GitHub), MLX en Apple Silicon y PyTorch/vLLM con la variante BF16 safetensors.
- Latencia y throughput: P50 de 197 ms en M5 Pro con MLX 6 bits; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Contexto/rendimiento declarado |
|---|---|---|---|---|---|
| Transliteration-3.5-zh-4B (este) | 4,2 B | No disponible | Apache 2.0 | Chino simplificado + ingles, IME | 85,0 % en suite propia, P50 197 ms en M5 Pro |
| Transliteration-3.5-zh-9B | 9 B | No disponible | No disponible en esta ficha | Chino + ingles, precision maxima | P50 401 ms; segun el autor supera a DeepSeek V4.1 Flash en la nube |
| Transliteration-3.0-4B | 4 B | No disponible | No disponible en esta ficha | 12 idiomas (IME global) | Cobertura multilingue amplia; metricas no disponibles |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | No disponible en esta ficha | LLM generalista | Modelo base sin especializar en transliteracion |

## Limitaciones y advertencias

- Especializacion muy restringida: el modelo esta entrenado para chino simplificado e ingles; no se recomienda su uso como LLM generalista ni para otros idiomas.
- Alcance de la evaluacion: los resultados de 85,0 % y 7/15 provienen de pruebas propias del autor con el protocolo `unimetype-convert-short-v3` y no de benchmarks estandarizados de terceros.
- Sesgos conocidos: basado en Qwen/Qwen3.5-4B, por lo que puede heredar sesgos del modelo base; el autor indica deriva nula hacia caracteres tradicionales, pero no se detallan mecanismos de mitigacion.
- Riesgo de alucinacion: limitado en su tarea especifica por ser determinista (`temperature = 0`) y con proteccion de estructuras, pero no se aportan garantias formales.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Longitud de contexto no documentada; el protocolo esta disenado para borradores cortos, no para conversaciones largas.
- La cuantizacion Q4_K_M puede perder fidelidad frente a BF16 en casos limite; el autor reporta un delta de NLL menor o igual a 0,0007 con QAT, pero no es una garantia absoluta.
- Depende del protocolo de inferencia: el rendimiento optimo requiere enviar pistas `seg` y `v4`; sin ellas funciona, pero con el entrenamiento de dropout de lattice mencionado.
- Riesgo de contaminacion de plantilla: si se usa en un chatbot convencional, conviene aislar el protocolo para no mezclar la tarea de transliteracion con generacion libre.

## Enlaces

- Repositorio Hugging Face GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 6 bits: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Variante BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Toolkit de inferencia local, Modelfiles de Ollama y especificacion short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas de la aplicacion: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
