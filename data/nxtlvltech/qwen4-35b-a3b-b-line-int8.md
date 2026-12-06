# nxtlvltech/Qwen4-35B-A3B-B-Line-int8

## Resumen

Qwen4-35B-A3B-B-Line-int8 es una cuantizacion a 8 bits del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario nxtlvltech bajo licencia Apache-2.0. Se trata de un bake orientado especificamente al hardware Intel Arc Pro B70 y B65 (arquitectura Battlemage), y solo funciona con el motor B-Line (un port y conjunto de parches sobre el motor Xenithium de Niluthon). No carga en transformers, vLLM, SGLang ni llama.cpp, lo que lo convierte en una pieza de infraestructura muy especifica para despliegues sobre GPUs Intel.

El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales con 3B activos por token, segun se deduce de la nomenclatura A3B. La cuantizacion afecta principalmente a los expertos enrutados (40 capas x 256 expertos), que se almacenan en int8 con una escala fp32 simetrica por fila de salida (formato "w8r1") y activaciones en bf16 (W8A16), usando redondeo al mas cercano sin datos de calibracion. El resto del trunk (atencion, proyecciones Gated DeltaNet, experto compartido, mezcladores de hiper-conexion, lm_head, router, normas y torre de vision) se guarda en BF16 y se convierte a int8 en tiempo de carga.

Es relevante ahora porque ofrece una alternativa de mayor fidelidad que la version de 4 bits del mismo autor, con una perplexity de 3,81 frente a 3,80 del BF16 original y una tasa de coincidencia de token top del 94,5-94,8 % frente al 92,0 % del build de 4 bits. El coste es velocidad (0,86x respecto al 4-bit) y espacio de KV, pero mantiene el modelo en el rango de dos tarjetas Arc Pro de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion, proyecciones Gated DeltaNet, experto compartido, mezcladores de hiper-conexion y torre de vision; 40 capas x 256 expertos enrutados |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Piscina KV de 1.853.568 tokens en 2 tarjetas (aprox. 7 chats de 262K o uno de 1M) |
| Tipos de cuantizacion | int8 en expertos enrutados (W8A16, escala fp32 por fila, RTN); int8 por fila en matrices densas grandes y lm_head convertidas al cargar; BF16 en router, gates, conv y normas; tabla engram en int8 por fila con escala fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (expertos-L00..L39, trunk-00/01, ple-int8-00..07) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado por un experto compartido. Incorpora proyecciones Gated DeltaNet, mezcladores de hiper-conexion, una torre de vision (el pipeline es image-text-to-text) y una tabla de embeddings por capa denominada "engram" de 20,5B parametros. El bake de nxtlvltech no reentrena el modelo: aplica cuantizacion post-entrenamiento con redondeo al mas cercano (RTN) sin datos de calibracion ni semilla aleatoria, lo que en teoria permite reconstruir los ficheros de forma determinista (aunque el autor indica que no lo ha re-verificado).

La innovacion tecnica del bake reside en el formato "w8r1": una unica escala fp32 simetrica por fila de salida para los expertos, con activaciones en bf16. Los kernels GPU de B-Line para los expertos de 8 bits pasan 628 de 628 comprobaciones de exactitud bit a bit contra la GEMM densa int8, y la comprobacion KL da resultados identicos con 1 y con 4 filas por paso. El fichero config.json es el de Qwen mas un bloque quantization_config con "xenithium_bake": "rtn8" y "xenithium_expert_format": "w8r1", y "ple_embedding_dtype": "int8". No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de gran escala con modo de razonamiento (el autor cita "effort xhigh" y un presupuesto de 6.144 tokens en las pruebas de velocidad).
- Procesamiento de imagen y video: el pipeline es image-text-to-text, con torre de vision incluida en BF16 y ajustes de generacion de imagen/video en los ficheros de configuracion.
- Codigo: el autor reporta un conjunto de evaluacion de codigo ("B-Line coding set") con 86/108 aciertos en 8 bits.
- Razonamiento multi-paso y agentes: no se detalla explicitamente en la informacion disponible, aunque el modo de razonamiento con presupuesto de tokens lo habilita.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas de Hugging Face figura como no disponible.
- Decodificacion especulativa: el ecosistema B-Line soporta un drafter externo (DFlash2 de RadixArk), aunque no se incluye en este repositorio.
- Capa MTP: el modelo base dispone de una capa MTP, pero no se incluye en este bake (se referencia la del repositorio de 4 bits).

## Casos de uso

- Despliegue de inferencia sobre hardware Intel Arc: el caso principal del bake es servir Qwen4-35B-A3B en 2x Arc Pro B70 o B65 (32 GB cada una) mediante B-Line, con decodificacion a 364 tok/s para un usuario y hasta 801 tok/s agregados con 16 usuarios concurrentes.
- Atencion al cliente multi-turno con contexto largo: la piscina KV de 1.853.568 tokens permite aproximadamente 7 conversaciones simultaneas de 262K tokens o una de 1M, adecuado para agentes con historial extenso o documentos largos adjuntos.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, escaneos o fotogramas de video dentro de un pipeline de digitalizacion.
- Evaluacion de calidad frente a cuantizaciones agresivas: con KL a BF16 de 0,0272 y perplexity 3,81 (frente a 3,80 del BF16), es una opcion para entornos donde el 4-bit no alcanza el umbral de fidelidad exigido y se dispone de dos tarjetas.
- Generacion de codigo asistida: el conjunto de codigo del autor (86/108) y el soporte de razonamiento con presupuesto de tokens lo hacen utilizable en asistentes de programacion, siempre que el backend sea B-Line.
- Laboratorios de investigacion en cuantizacion: el formato w8r1, la reproducibilidad por RTN y las comprobaciones de exactitud bit a bit lo convierten en una referencia para estudiar el impacto de la cuantizacion en MoE.
- Servicio self-hosted con throughput moderado: con 595 tok/s agregados a 4 usuarios y 801 a 16, encaja en despliegues internos de equipo mas que en servicios de alta concurrencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | 4-bit | 8-bit | BF16 |
|---|---:|---:|---:|
| KL a BF16 en tarjetas (2.048 tokens) | 0,0445 | 0,0272 | - |
| Mismo token top que BF16 | 92,0 % | 94,5-94,8 % | - |
| Perplexity | 3,84 | 3,81 | 3,80 |
| B-Line question bank | 253/315 | 253/315 | - |
| B-Line coding set | 87/108 | 86/108 | - |
| KL en harness CPU (expertos) | 0,0615 | 0,0158 | - |
| Mismo token top en harness CPU | 91,56 % | 95,97 % | - |

Velocidad medida en 2x Arc Pro B70 (5 dic 2026, temperatura 0,6, effort xhigh, budget 6.144):

| Usuarios | 4-bit | 8-bit |
|---|---:|---:|
| 1 | 424 tok/s | 364 tok/s (0,86x) |
| 4 simultaneos, total | 675 tok/s | 595 tok/s |
| 16 simultaneos, total | 839 tok/s | 801 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: se necesitan 2 tarjetas Intel Arc Pro B70 o B65 de 32 GB cada una. Con una sola tarjeta solo caben 4.643 de los 10.240 expertos y el rendimiento cae a 142 tok/s para un usuario.
- RAM de host: aproximadamente 30 GB libres, ya que la tabla engram se mantiene en RAM.
- GPU recomendadas: exclusivamente Intel Arc Pro B70 o B65 (Battlemage). No hay soporte para A100, H100 ni RTX 4090 con este formato.
- Cabe en GPU de consumo: no; requiere hardware Intel Arc Pro de doble tarjeta.
- Opciones de despliegue: unicamente B-Line (github.com/nxtlvlyt/b-line) desde el 6 de diciembre de 2026 (commit 7cf0ed9 o posterior), con Intel compute-runtime 26.44. No funciona en vLLM, SGLang, llama.cpp, Ollama ni transformers.
- Latencia y throughput: 364 tok/s por usuario, 595 tok/s con 4 usuarios y 801 tok/s con 16 usuarios agregados en 2x B70.
- Almacenamiento: el repositorio ocupa 60,1 GB; los packs de expertos nativos (native/, unos 32 GB) no se incluyen y deben generarse con build/xenithium-bake pack-native.
- Instalacion: scripts/install.sh --bits 8 descarga, verifica y sirve el modelo; tambien es posible descargarlo con hf download y verificar con sha256sum -c SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int8 (este) | 35B totales / 3B activos | 1.853.568 tokens KV en 2 tarjetas | int8 W8A16, safetensors | Apache-2.0 | Solo B-Line sobre 2x Intel Arc Pro B70/B65 |
| Qwen4-35B-A3B-B-Line-int4 | 35B totales / 3B activos | 3.406.656 tokens KV en 2 tarjetas | int4, safetensors | Apache-2.0 | Solo B-Line sobre 2x Intel Arc Pro B70/B65 |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | BF16, safetensors | Apache-2.0 | transformers, vLLM, SGLang y otros backends estandar |

Frente al build de 4 bits, el de 8 bits ofrece mayor fidelidad (KL 0,0272 frente a 0,0445; perplexity 3,81 frente a 3,84) a costa de un 14 % menos de velocidad por usuario y aproximadamente la mitad de piscina KV. Frente al BF16 original, se acerca mucho en perplexity y mantiene la compatibilidad de tokenizer y plantilla de chat, pero pierde portabilidad de backend.

## Limitaciones y advertencias

- Dependencia total de B-Line: no carga en transformers, vLLM, SGLang ni llama.cpp, y requiere una version concreta del motor (commit 7cf0ed9 o posterior) y compute-runtime 26.44.
- Hardware restringido: solo funciona en 2x Intel Arc Pro B70 o B65; no hay soporte para GPUs NVIDIA ni AMD.
- Menor piscina KV que el build de 4 bits: 1.853.568 frente a 3.406.656 tokens, lo que reduce el numero de conversaciones largas simultaneas.
- Componentes ausentes: no incluye los packs de expertos nativos (hay que generarlos), ni la capa MTP (referenciada en el repo de 4 bits), ni el drafter DFlash2 (sin licencia publicada por RadixArk).
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; aplican los riesgos habituales del modelo base.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: el campo de idiomas figura como no disponible, por lo que no se puede confirmar cobertura multilingue.
- Reproducibilidad no confirmada: el autor indica que el rebuild determinista con RTN deberia dar los mismos ficheros, pero no lo ha re-verificado.
- Licencia: Apache-2.0 permite uso comercial, pero el bake incorpora parches sobre Xenithium (Apache-2.0) y no esta avalado por Niluthon ni por Qwen; el uso del drafter externo queda sujeto a la licencia de RadixArk, aun no publicada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el ecosistema B-Line es muy reciente (diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits del mismo autor: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Documentacion de B-Line para B70: docs/b70-cookbook.md dentro del repositorio de B-Line
