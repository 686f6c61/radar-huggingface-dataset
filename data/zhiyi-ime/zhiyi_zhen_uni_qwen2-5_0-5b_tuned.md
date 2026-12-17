# zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned

## Resumen

`zhiyi_zhen_uni_qwen2.5_0.5B_tuned` es un ajuste fino de Qwen2.5-0.5B desarrollado por Zhiyi IME para escritura "sin modos" de chino y ingles en un unico teclado: el usuario teclea pinyin, Zhuyin o Jyutping y palabras en ingles en el mismo flujo de teclas y el modelo produce el texto final. A partir de una etiqueta que indica el sistema de entrada y el guion de salida, el contexto previo al cursor y las teclas segmentadas, el modelo escribe chino simplificado o tradicional conservando las palabras en ingles en su sitio, restaurando mayusculas y generando puntuacion de ancho completo.

El modelo parte de Qwen2.5-0.5B (arquitectura Qwen2, transformer decoder-only) y se distribuye con 630 millones de parametros en bf16, tokenizer Qwen2.5 sin cambios y una cabeza de borrador estilo EAGLE-3 de 63 millones de parametros para decodificacion especulativa. Es relevante porque aborda un problema practico de los metodos de entrada chinos (cambio de modo chino/ingles, correccion de errores tipograficos, pinyin difuso) con un modelo pequeno que cabe en GPU de consumo y con licencia Apache 2.0.

Se trata de un modelo experimental: la propia aplicacion Zhiyi IME todavia no lo utiliza en produccion. El entrenamiento se realizo sobre un vocabulario de salida restringido de 49.152 token ids que cubren el 99,67 % de los tokens de salida vistos en entrenamiento, con la matriz de salida restaurada al tamano completo de Qwen2 (151.936 filas) para mantener compatibilidad con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), ajuste fino de Qwen/Qwen2.5-0.5B |
| Parametros totales | 630 M (bf16); cabeza de borrador adicional de 63 M (fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el modelo se entreno con los ultimos 1-64 caracteres de contexto y hasta 128 teclas de entrada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; la cabeza de borrador en fp32) |
| Idiomas soportados | zh, en (chino simplificado y tradicional, cantonés escrito, ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `draft_head/draft_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parametros, con los pesos del ajuste fusionados en `model.safetensors`. El tokenizer es el de Qwen2.5 sin modificaciones. La capa de salida no esta atada a los embeddings de entrada (`tie_word_embeddings: false`), lo que anade unos 260 MiB al archivo: la matriz de salida se entreno con 49.152 filas (los token ids que cubren el 99,67 % de los tokens de salida de entrenamiento, mas `<|endoftext|>`) y el resto de filas se relleno con las del modelo base. Los 102.784 ids no entrenados aparecen en `generation_config.json` como `suppress_tokens` y `model.generate()` los aplica automaticamente.

El formato de entrada es `<|file_sep|><tag><|fim_suffix|><context><|fim_prefix|><keys><|fim_middle|>`, donde `tag` indica el esquema de entrada y el guion de salida (`简体拼音`, `繁體拼音`, `繁體注音`, `繁體粵拼`), `context` es el texto previo al cursor (1-64 caracteres en entrenamiento) y `keys` son las teclas segmentadas por espacios. El modelo genera hasta `<|endoftext|>` y debe usarse decodificacion voraz (greedy). Se incluye una cabeza de borrador estilo EAGLE-3 (`draft_head/`, 63 M parametros, fp32, 49.152 filas de salida) y un script `draft_head.py` que implementa decodificacion especulativa voraz para obtener el mismo texto que la decodificacion voraz normal con menos pasadas del modelo de 0,5B. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto para metodos de entrada: convierte teclas de pinyin, Zhuyin (teclado Dachen en ASCII, con o sin teclas de tono) y Jyutping (sin numeros de tono) en texto chino simplificado o tradicional.
- Escritura mixta chino-ingles en un solo flujo de teclas, conservando las palabras en ingles en su posicion y restaurando mayusculas.
- Pinyin completo, ultimas silabas sin terminar, pinyin con apostrofo (`'`), solo iniciales, pinyin mezclado con iniciales, errores tipograficos y pinyin difuso (z/zh, n/l).
- Palabras o frases completas en ingles dentro de cualquier flujo chino, incluidas palabras en ingles mal escritas o a medio teclear.
- Cantonés escrito en Jyutping y chino tradicional con Zhuyin.
- Puntuacion de ancho completo generada por el modelo.
- Contexto previo al cursor para desambiguar (por ejemplo, continuar una frase ya escrita).
- Decodificacion especulativa mediante cabeza de borrador EAGLE-3.
- No se mencionan soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Metodos de entrada de escritorio y moviles: integrar el modelo como motor de conversion en un IME para escribir chino simplificado con pinyin y palabras en ingles sin cambiar de modo; su tamano de 630 M parametros permite ejecucion local en equipos de consumo.
- Escritura de chino tradicional en Taiwan: el tag `繁體注音` convierte pulsaciones del teclado Dachen (con teclas de tono 6/3/4/7) en texto tradicional, adecuado para IME orientados a usuarios de Zhuyin.
- Entrada en cantonés: el tag `繁體粵拼` permite escribir cantonés escrito a partir de silabas Jyutping sin tonos, util para aplicaciones de mensajeria o edicion dirigidas a hablantes de cantonés.
- Comunicacion tecnica bilingue: frases como `wo zheng zai check PR de status , shao hou deploy dao staging` se convierten en texto mixto chino-ingles, lo que encaja en chats de desarrollo y documentacion interna donde los terminos tecnicos se dejan en ingles.
- Correccion de tecleo imperfecto: al tolerar pinyin difuso (z/zh, n/l), iniciales sueltas y errores tipograficos, el modelo sirve para IME con autocorreccion sin que el usuario reescriba la silaba.
- Continuacion con contexto: dado el texto previo al cursor (hasta 64 caracteres en entrenamiento), el modelo desambigua la conversion, util en editores donde se reescribe una frase ya empezada.
- Prototipos de decodificacion especulativa: la cabeza de borrador y `draft_head.py` sirven como ejemplo reproducible de EAGLE-3 sobre un modelo de 0,5B para reducir el numero de pasadas de inferencia.
- Investigacion en code-switching: el modelo es un caso de estudio de ajuste fino para mezcla chino-ingles con vocabulario de salida restringido y mascara de tokens suprimidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de calculo, 630 M parametros en bf16 ocupan aproximadamente 1,26 GB de pesos (mas la cabeza de borrador de 63 M en fp32, unos 0,25 GB, y el overhead de activaciones y cache KV).
- GPU recomendadas: no se especifican. Por tamano, el modelo es apto para GPU de consumo con al menos 4 GB de VRAM en bf16/fp16, y para cualquier GPU de datacenter (A100, H100) sin requisitos especiales.
- Cabe en GPU de consumo: si, por el numero de parametros (0,5B base, 630 M en el ajuste), aunque la informacion no da cifras de VRAM medidas.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y `draft_head.py` para decodificacion especulativa en PyTorch. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. La model card solo indica que la cabeza de borrador produce el mismo texto que la decodificacion voraz en menos pasadas del modelo de 0,5B, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi_zhen_uni_qwen2.5_0.5B_tuned | 630 M (+63 M borrador) | no disponible (contexto de entrenamiento 1-64 caracteres) | Conversion IME chino/ingles (pinyin, Zhuyin, Jyutping) | Apache 2.0 | Hugging Face, 46 descargas |
| Qwen/Qwen2.5-0.5B (modelo base) | 0,5 B | no disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |
| Otros modelos de IME chino | no disponible | no disponible | Conversion de metodos de entrada | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de IME chino en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Modelo experimental: la model card indica que el Zhiyi IME todavia no lo usa; no hay validacion en produccion.
- La matriz de salida solo tiene 49.152 filas entrenadas; el resto de ids (102.784) tienen logits sin entrenar y deben enmascararse con `generation_config.suppress_tokens`. Si se calculan logits o se muestrea manualmente, hay que aplicar la mascara antes de elegir token.
- Se recomienda decodificacion voraz; no se documenta comportamiento con muestreo.
- Las teclas deben ir segmentadas por espacios; para Zhuyin y Jyutping el motor del IME no segmenta todavia esos esquemas, por lo que el usuario debe incluir los espacios.
- El contexto de entrenamiento se limita a los ultimos 1-64 caracteres y hasta 128 teclas; no se documenta la longitud de contexto maxima del modelo.
- Idiomas limitados a zh y en; no se menciona soporte de otros idiomas.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad; al ser un modelo de conversion de teclas, el riesgo principal es la conversion erronea de silabas o la perdida de palabras en ingles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El archivo pesa 2,7 GB en el repositorio, en parte por la matriz de salida no atada (unos 260 MiB extra) y la cabeza de borrador en fp32.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_qwen2.5_0.5B_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado en tags: arxiv:2503.01840 (https://arxiv.org/abs/2503.01840)
