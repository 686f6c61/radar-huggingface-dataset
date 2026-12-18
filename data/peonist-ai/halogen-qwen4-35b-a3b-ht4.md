# peonist-ai/halogen-qwen4-35b-a3b-ht4

## Resumen

Halogen Qwen4-35B-A3B HT4 es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura A3B). La publica el usuario peonist-ai dentro del proyecto halogen, un motor de inferencia dedicado a las APU AMD Strix Halo (arquitectura gfx1151, familia Ryzen AI Max+ 395), con soporte ROCm.

El repositorio no contiene pesos compatibles con transformers, vLLM o llama.cpp: usa el formato propietario `.hgn` de halogen, con pesos trellis-coded a 4 bits por parametro en el checkpoint principal (18,4 GB) mas una tabla de lookup de n-gramas (20,5 GB) que el modelo lee en la capa 1, una cabeza de borrador entrenada para decodificacion especulativa (510 MB) y una torre de vision opcional (893 MB). Es relevante porque permite ejecutar un MoE de 35B en una maquina de 128 GB de memoria unificada con contexto de 262.144 tokens y decodificacion concurrente de hasta 64 flujos, algo fuera del alcance de las GPU de consumo convencionales.

La licencia es Apache-2.0, heredada del modelo base Qwen/Qwen4-35B-A3B. El repo ocupa 40,7 GB en total y la libreria declarada es `halogen`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (valor por defecto del servidor) |
| Tipos de cuantizacion | 4 bits por peso en formato HT (trellis-coded); block drafter mixto 4/8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (formato propietario de halogen; no carga en transformers, vLLM ni llama.cpp) |

Ficheros del repositorio:

| Fichero | Tamano |
|---|---|
| `qwen4-35b-a3b-ht4.hgn` | 18,4 GB (checkpoint, 4 bits por peso) |
| `qwen4-35b-a3b-ht4-ngram.hgn` | 20,5 GB (tabla de lookup de n-gramas) |
| `qwen4-35b-a3b-drafter-v2.hgn` | 510 MB (cabeza de borrador, halogen >= 0.22.4) |
| `qwen4-35b-a3b-drafter-v1.hgn` | 56 MB (cabeza de borrador anterior, 0.22.0-0.22.3) |
| `qwen4-35b-a3b-vision.hgn` | 893 MB (torre de vision opcional, halogen >= 0.22.2) |
| `qwen4-35b-a3b-dflash2-mixed.hgn` | 305 MB (block drafter 4/8 bits, halogen >= 0.23.6) |
| `tokenizer/` | carpeta de compatibilidad del tokenizer upstream, byte a byte |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con enrutamiento de expertos; la ficha no detalla el numero de expertos, la dimension oculta ni los datos de entrenamiento del modelo original. Lo que si documenta el autor es el proceso de cuantizacion: el tronco y los expertos enrutados se almacenan como pesos trellis-coded a 4 bits por peso (formato HT de halogen), lo que reduce el checkpoint a 18,4 GB.

Sobre esa base se anaden varios componentes entrenados o derivados: una tabla de lookup de n-gramas que el modelo consulta en la capa 1 (se lee desde disco a traves de la cache de ficheros y nunca queda residente en memoria), una cabeza de borrador entrenada para decodificacion especulativa (drafter v2, con versiones v1 y un block drafter dflash2 mixto 4/8 bits), y una torre de vision opcional que habilita entrada de imagenes desde halogen 0.22.2. El autor indica que la decodificacion especulativa con el drafter funciona hasta 8 flujos concurrentes, y que el prompt lookup funciona bajo muestreo manteniendo exacta la distribucion de salida.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) y sin el, con niveles `reasoning_effort` definidos en la plantilla del modelo.
- Tool calling / function calling operativo segun la model card.
- Entrada de imagenes mediante la torre de vision opcional (`qwen4-35b-a3b-vision.hgn` y variable `HALOGEN_VISION_TOWER=1`).
- Decodificacion concurrente de 17 a 64 flujos en una sola pasada (modo de concurrencia activado por defecto).
- Decodificacion especulativa con cabeza de borrador entrenada hasta 8 flujos.
- Prompt lookup bajo muestreo con distribucion de salida exacta.
- API compatible con OpenAI en el puerto 8731, con id de modelo `halogen-qwen4-35b-a3b`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre un Ryzen AI Max+ 395: con 262.144 tokens de contexto y tool calling, el modelo puede mantener sesiones largas de edicion de codigo sin salir de la maquina, evitando el coste y la privacidad de la API externa.
- Atencion al cliente multi-turno: la ventana de 262.144 tokens y el modo de concurrencia (hasta 64 flujos) permiten atender muchas conversaciones simultaneas en un unico equipo, con el modelo fijando unos 17 GiB de pesos y unos 25 GiB de pool KV.
- Procesamiento de documentos largos con imagenes: activando la torre de vision, el modelo puede analizar capturas, diagramas o paginas escaneadas junto a texto extenso, util en revision de contratos o extraccion de informacion.
- Agentes multi-paso en local: el soporte de tool calling y el modo thinking con `reasoning_effort` encajan con flujos de agente que planifican, llaman a herramientas y verifican resultados sin depender de la nube.
- Servidor de inferencia para un equipo pequeno: la API OpenAI-compatible en el puerto 8731 permite sustituir un endpoint remoto por uno local en pipelines existentes que ya hablan ese protocolo.
- Prototipado de aplicaciones con modelos MoE de 35B: para desarrolladores que quieren evaluar el comportamiento de un MoE grande sin acceso a GPU de datacenter, el formato HT4 ofrece una via de despliegue en hardware de escritorio.
- Generacion de codigo en pipelines de CI/CD: la concurrencia de 64 flujos y el prompt lookup permiten servir peticiones de revision o generacion en paralelo desde un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de rendimiento del motor en un Ryzen AI Max+ 395 con 128 GB, imagen 0.22.0, draft head activado, 64 slots KV y pool de 393.216 posiciones:

| Escenario | tok/s |
|---|---|
| 1 flujo, decode | 161 greedy / 134 con muestreo |
| 8 flujos, decode (total) | 238 greedy / 219 con muestreo |
| 64 flujos, decode (total) | 436 greedy / 408 con muestreo |
| Prefill con prompt de 32k tokens | 3.300 |

Las mediciones de decode usan prompts de 3.840 tokens procedentes de conversaciones de codigo y agentes, cada flujo con un prompt distinto, media de dos ejecuciones; el muestreo es temperatura 0,6, top-k 20 y top-p 0,95. El prefill se midio con un unico prompt en frio de 32.768 tokens. Las cifras se tomaron sobre el socket del propio motor, sin front end HTTP.

## Requisitos de hardware

- VRAM / memoria: el checkpoint ocupa 18,4 GB; la tabla de n-gramas hasta 20,5 GB de cache de ficheros; el draft head 510 MB. Con los valores por defecto (4 slots, contexto de 262.144 tokens) el servidor fija unos 17 GiB de pesos y reserva unos 25 GiB para el pool KV y memoria de trabajo, mas la cache de la tabla.
- Hardware objetivo: APU AMD Strix Halo (gfx1151), en concreto Ryzen AI Max+ 395 con 128 GB de memoria unificada, con controlador ROCm configurado.
- No esta pensado para GPU de consumo con VRAM discreta ni para GPU de datacenter: el formato `.hgn` solo lo carga el motor halogen.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.23.6` via Podman o Docker, con `--device /dev/kfd`, `--device /dev/dri`, `--ipc=host` y `--ulimit memlock=-1:-1`. Alternativa: `HALOGEN_DOWNLOAD=peonist-ai/halogen-qwen4-35b-a3b-ht4` para que el servidor descargue el repo al arrancar.
- Aceleradores compatibles: vLLM, llama.cpp, Ollama y TGI no son opciones validas para estos pesos.
- Latencia y throughput: ver tabla de la seccion anterior (161 tok/s en un flujo greedy, 3.300 tok/s de prefill a 32k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecutable en |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht4 | 35B totales / ~3B activos | 262.144 tokens | `.hgn` (4 bits HT) | Apache-2.0 | Solo halogen (AMD Strix Halo) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors | Apache-2.0 | transformers, vLLM, llama.cpp |
| Alternativas cuantizadas GGUF de MoE de ~30-35B | ~30-35B totales | depende del modelo | GGUF | variable | llama.cpp, Ollama |

La comparativa con otros modelos de la misma categoria no puede completarse con datos de la informacion proporcionada: no se detallan benchmarks ni especificaciones de alternativas. La diferencia clave frente al modelo base es el formato y el motor: halogen HT4 solo es utilizable en el stack de peonist-ai, mientras que el modelo base y sus cuantizaciones GGUF son portables a otros entornos.

## Limitaciones y advertencias

- Los pesos en formato `.hgn` no cargan en transformers, vLLM ni llama.cpp; el modelo queda atado al motor halogen y a hardware Strix Halo.
- La model card no documenta sesgos, idiomas soportados ni datos de entrenamiento del modelo base; no se pueden evaluar riesgos de sesgo con la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modo thinking y el `reasoning_effort` pueden mitigarlo, pero no hay datos de calidad.
- La tabla de n-gramas anade hasta 20,5 GB de cache de ficheros que hay que tener en cuenta en el presupuesto de memoria y disco.
- El widget de inferencia esta desactivado deliberadamente porque el Hub no puede cargar los pesos; no hay demo online.
- La torre de vision es opcional y no se carga por defecto: sin `HALOGEN_VISION_TOWER=1` el servidor no procesa imagenes.
- Para servir mas de 4 sesiones hay que ajustar `HALOGEN_KV_SLOTS` y `HALOGEN_KV_POOL_POSITIONS`; los valores por defecto limitan la concurrencia.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar los terminos del modelo Qwen4-35B-A3B original y la licencia del block drafter (`LICENSE-DFlash2`).
- El repositorio tiene 0 descargas y 32 likes en el momento de la consulta; es un proyecto reciente (creado en diciembre de 2026) y con soporte dependiente de una unica imagen de contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Documentacion de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.23.6
