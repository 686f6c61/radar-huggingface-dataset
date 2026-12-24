# Rootport/Nz-Gemma3-12B

## Resumen

Rootport/Nz-Gemma3-12B es un repositorio de redistribucion (re-host) de los ficheros de Gemma 3 12B instruction-tuned en formato GGUF cuantizado Q4_K_M, junto con el tokenizer completo, destinado a alimentar el backend de generacion de video Nz-Videomni (antes Nz-LTX23-backend), que da soporte al plugin Nz-LTX23 para el editor de video AviUtl2. No es un modelo entrenado ni afinado por el autor: los pesos y el tokenizer son copias literales de los artefactos de Google y de ggml-org, reorganizadas en una estructura de directorios concreta para que el script `setup.bat` del plugin pueda descargarlas sin necesidad de cuenta en Hugging Face.

El interes practico del repositorio esta en desbloquear la descarga anonima del tokenizer de Gemma 3 12B, que en origen esta gated, y en ofrecer el GGUF Q4_K_M (~7,3 GB) con una ruta de instalacion fija. Para evaluar el modelo en si, hay que remitirse a Gemma 3 12B IT de Google: un transformer denso de 11.765.788.416 parametros, con ventana de contexto de 128.000 tokens, soporte multilingue (mas de 140 idiomas) y capacidades multimodales (texto e imagen). El repositorio declara solo `ja` y `en` en sus metadatos, coherente con el caso de uso principal (prompts para generacion de video en japones e ingles).

La relevancia ahora es de tipo operativo: facilita el despliegue reproducible en Windows de AviUtl2 con un encoder de texto de 12B cuantizado a 4 bits, sin friccion de autenticacion. Quien busque evaluar Gemma 3 12B IT para otros fines debe usar los repositorios oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 12B IT, Google) |
| Parametros totales | 11.765.788.416 (~11,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (Gemma 3 12B IT de Google; no se detalla en el repo) |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~7,3 GB) |
| Idiomas soportados | declarados en el repo: ja, en (Gemma 3 IT soporta mas de 140 idiomas) |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (un unico fichero `gemma-3-12b-it-Q4_K_M.gguf`) + tokenizer en 10 ficheros JSON/modelo (~39 MB) |
| Tamano del repositorio | 7,3 GB |
| Modelo base | google/gemma-3-12b-it, google/gemma-3-12b-it-qat-q4_0-unquantized, ggml-org/gemma-3-12b-it-GGUF |
| Etiquetas relevantes | gguf, gemma3, tokenizer, aviutl2, endpoints_compatible, conversational |
| Descargas / likes | 238 / 0 (a fecha de la ultima actualizacion, 2026-12-23) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 3 12B IT, producida por Google LLC: un transformer denso con atencion por ventanas deslizantes y atencion global intercalada, pensado para mantener un contexto de hasta 128.000 tokens. El proceso de entrenamiento de datos (numero de tokens, composicion del corpus, fases de RLHF o DPO) no esta documentado en este repositorio; la model card indica explicitamente que aqui solo hay un re-host de los artefactos de ggml-org y de Google, sin entrenamiento ni modificacion adicional.

La innovacion tangible del repositorio es la conversion a GGUF Q4_K_M realizada por ggml-org (cuantizacion en workloads de 4 bits con bloques `K` de escalas), que reduce el peso de ~24 GB en `bfloat16` a unos 7,3 GB, y la reorganizacion del tokenizer en 10 ficheros (`added_tokens.json`, `chat_template.json`, `config.json`, `generation_config.json`, `preprocessor_config.json`, `processor_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer.model`, `tokenizer_config.json`) para uso con la ruta `models/LTX23/TextEncoder/tokenizer/`.

## Capacidades

- Generacion de texto instructiva en japones e ingles, como minimo, y en decenas de idiomas adicionales segun las capacidades de Gemma 3 IT.
- Procesamiento de prompts y reescritura de instrucciones, uso previsto en Nz-Videomni para preparar las descripciones que alimentan el modelo de generacion de video.
- Razonamiento multi-paso y conversacion multi-turno con contexto largo (hasta 128.000 tokens en Gemma 3 12B IT).
- Capacidades multimodales de imagen en el modelo Gemma 3 12B IT original; en este GGUF, el uso previsto es el encoder de texto del pipeline, sin ficheros de vision adicionales descritos.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo mediante stacks que consumen GGUF.
- No se documentan en este repositorio capacidades de tool calling, agentes ni modo de razonamiento explicito; deben consultarse en la model card oficial de Gemma 3 12B IT.

## Casos de uso

- Backend de generacion de video en AviUtl2: el GGUF Q4_K_M actua como encoder de texto para Nz-Videomni dentro del plugin Nz-LTX23; el plugin lanza `setup.bat`, que descarga los ~7,3 GB y los coloca en `models/LTX23/TextEncoder/`.
- Instalacion automatizada sin cuenta de Hugging Face: el tokenizer de Gemma 3 esta gated en origen; este repo lo expone publicamente, lo que permite distribuir un instalador reproducible para usuarios de escritorio en Windows.
- Prototipado local de prompts de video en japones: al cargar el GGUF en llama.cpp o un runtime compatible, se pueden iterar descripciones y limpiar prompts antes de generar clips, sin depender del modelo de difusion.
- Reproduccion de un entorno de encoder fijo: al fijar version y cuantizacion (Q4_K_M) se reduce la variabilidad entre maquinas, algo util en pipelines de generacion que dependen de encoders de texto deterministas.
- Reescritura y localizacion de prompts en entorno de escritorio con VRAM limitada: con 7,3 GB en disco y menos de 10 GB de VRAM en inferencia, cabe en tarjetas consumer y permite procesar instrucciones largas en japones e ingles.
- Servidor interno de encoder de texto detras de una API compatible con `endpoints_compatible`, para clientes que necesiten una ventana de contexto amplia (128.000 tokens en Gemma 3 12B IT) en tareas de resumen o etiquetado de guiones de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia con Q4_K_M: del orden de 8 a 10 GB en funcion de la ventana de contexto activada y del runtime (el fichero pesa 7,3 GB; la cache KV crece con el contexto). No hay cifras oficiales en el repositorio.
- GPUs de datacenter recomendadas: A100, H100 o L40S si se quiere explotar una ventana grande con mucho batch.
- GPUs consumer: cabe en tarjetas de 8 a 12 GB con contexto moderado; con contextos muy largos de 128.000 tokens conviene 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- CPU: inferencia posible con llama.cpp u Ollama en memoria de sistema, aunque lenta; no se documenta tamano minimo de RAM (estimar mas de 8 GB solo para los pesos).
- Despliegues compatibles: llama.cpp, Ollama y derivados que consuman GGUF. vLLM y TGI no cargan GGUF Q4_K_M; para esos stacks habria que recurrir a los pesos safetensors originales de Gemma 3 12B IT.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano en disco: repositorio completo de 7,3 GB, mas el tokenizer de ~39 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootport/Nz-Gemma3-12B | 11,8B | 128.000 tokens (Gemma 3 12B IT) | GGUF Q4_K_M (~7,3 GB) + tokenizer | Gemma Terms of Use | Publico, sin gating |
| ggml-org/gemma-3-12b-it-GGUF | 11,8B | 128.000 tokens | GGUF, multiples cuantizaciones (Q4_K_M y otras) | Gemma Terms of Use | Publico; tokenizer no incluido |
| google/gemma-3-12b-it | 11,8B | 128.000 tokens | safetensors (bf16, ~24 GB) | Gemma Terms of Use | Gated (requiere aprobacion) |
| google/gemma-3-12b-it-qat-q4_0-unquantized | 11,8B | 128.000 tokens | safetensors QAT | Gemma Terms of Use | Gated |

La diferencia frente a ggml-org es el empaquetado: Nz-Gemma3-12B aporta el layout de directorios para AviUtl2/Nz-LTX23 y el tokenizer sin gating; el contenido de pesos es identico al Q4_K_M de ggml-org.

## Limitaciones y advertencias

- No es un modelo propio: los pesos y el tokenizer son una copia literal de artefactos de Google y ggml-org; no hay afinado ni mejora sobre Gemma 3 12B IT.
- El directorio del tokenizer no contiene `model*.safetensors`; usarlo solo no permite inferencia.
- Licencia: Gemma Terms of Use con restricciones de la Gemma Prohibited Use Policy (seccion 3.2). El uso implicito al descargar. La redistribucion esta amparada por la seccion 3.1 siempre que se cumplan sus condiciones.
- El repositorio no esta respaldado ni aprobado por Google LLC.
- Metadatos de idioma limitados a `ja` y `en`; aunque Gemma 3 IT cubre mas idiomas, el uso previsto aqui es japones/ingles y el rendimiento fuera de esos idiomas no esta validado por el autor.
- Cuantizacion Q4_K_M: perdida de precision frente a bf16 en tareas de razonamiento fino y generacion numerica; no hay evaluacion publicada del autor.
- Riesgo de alucinacion propio de un encoder de texto instructivo: si se usa para describir videos, puede inventar detalles del prompt; no hay salvaguardas documentadas en el repo.
- No se detallan modos de razonamiento, tool calling ni manejo de imagenes en este empaquetado; asumir solo texto salvo verificacion.
- Tamano del repo (7,3 GB) y ausencia de mirror verificable fuera de Hugging Face; revisar `NOTICE.md` para hashes y commits de origen.
- Populares: 238 descargas y 0 likes; es un paquete utilitario, no un modelo evaluado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rootport/Nz-Gemma3-12B
- Proyecto Nz-Videomni (antes Nz-LTX23-backend): https://github.com/Rootport-AI/Nz-Videomni
- Gemma 3 12B IT oficial: https://huggingface.co/google/gemma-3-12b-it
- ggml-org/gemma-3-12b-it-GGUF: https://huggingface.co/ggml-org/gemma-3-12b-it-GGUF
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Documentacion de Gemma: https://ai.google.dev/gemma
