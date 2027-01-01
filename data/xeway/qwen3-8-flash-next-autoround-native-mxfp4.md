# XeWay/Qwen3.8-Flash-Next-AutoRound-Native-MXFP4

## Resumen

XeWay/Qwen3.8-Flash-Next-AutoRound-Native-MXFP4 es un empaquetado de pesos en formato propietario (`xeway-native`, versión de esquema `xeway-native-auto-round-v1`) del modelo multimodal Qwen3.8-Flash-Next de Qwen, cuantizado previamente con AutoRound en MXFP4/MXFP8 por intel-ai y reempaquetado por el autor XeWay para su motor de inferencia local para GPUs Intel Arc (Alchemist y Battlemage). El paquete ocupa 129,0 GB (120,2 GiB), con 70,9 GB (66,1 GiB) residentes en memoria (proyecciones densas más expertos enrutados) y una tabla PLE de 54,4 GB que se puede transmitir bajo demanda desde SSD.

El modelo base es un transformer con mezcla de expertos (MoE) de 48 capas troncales más 1 bloque MTP (Multi-Token Prediction), dimensión oculta de 2560, 512 expertos enrutados con 10 activos por token y una ventana de contexto de 262.144 tokens. Incluye torre de visión nativa Qwen3-VL (27 bloques, dimensión de proyección 2560) y un borrador MTP propio en cuantización Q8_0 para decodificación especulativa.

Su relevancia radica en que es el nivel principal (primary) de MXFP4 del autor para XeWay 2.0.0, sustituyendo al nivel INT4 retirado, y en que conserva sin recuantizar los 48 roles de expertos enrutados: `Mxfp4` (BlockX8, 256 valores / 136 B) para `gate_proj`/`up_proj` y `Mxfp4X4` (BlockX4, 128 valores / 68 B) para `down_proj`, ambos a 4,25 bpw efectivos. El modelo está publicado bajo licencia Qwen Community 1.0 (no comercial en determinados supuestos, según los términos del enlace de licencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3.8-Flash-Next): 48 capas troncales + 1 bloque MTP; 512 expertos enrutados con 10 activos por token; torre de vision Qwen3-VL (27 bloques, proyeccion 2560); dimension oculta 2560 |
| Parametros totales | No disponible de forma explicita; el empaquetado ocupa 129,0 GB (120,2 GiB) con expertos a 4,25 bpw y proyecciones densas en Q8_0 |
| Parametros activos | 10 de 512 expertos enrutados por token (valor absoluto no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MXFP4/MXFP4X4 (`Mxfp4` BlockX8 y `Mxfp4X4` BlockX4, 4,25 bpw en expertos enrutados); Q8_0 en proyecciones densas, LM head, expertos MTP y tabla PLE (decodificada desde MXFP8); BF16 en embedding y en normas, routers, indexers y GDN (normas tambien en F32/F16) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (`license: other`, enlace a LICENSE del repositorio Qwen3.8-Flash-Next) |
| Formato de pesos | Formato propietario XeWay Native (`xeway-native-auto-round-v1`), sin GGUF: `experts.bin`, `dense.bin`, `ple.bin`, `mtp-rt/` y `vision.safetensors`; metadatos y checksums en `xeway_model.json` |

Desglose del empaquetado, segun la model card:

| Componente | Formato | Tamano |
|---|---|---|
| Expertos enrutados `gate_proj` y `up_proj` (48 capas x 512 expertos, 96 roles) | `Mxfp4` sin perdida (BlockX8, 136 B / 256 valores, 4,25 bpw) | 42.781.900.800 B |
| Expertos enrutados `down_proj` (48 capas x 512 expertos, 48 roles) | `Mxfp4X4` sin perdida (BlockX4, 68 B / 128 valores, 4,25 bpw) | 21.390.950.400 B |
| Proyecciones densas, LM head y embedding (`dense.bin`, 1108 tensores) | Q8_0 preempaquetado (301 proyecciones) y LM head Q8_0; embedding BF16; normas, routers, indexers y GDN en BF16/F32/F16 | 6.757.750.272 B |
| Tabla n-gram por capa (`ple.bin`, 320.001.536 x 160) | Q8_0 decodificada desde la fuente MXFP8 | 54.400.261.120 B (50,67 GiB) |
| Borrador MTP (bloque 48, `mtp-rt/`) | Q8_0 denso (26 tensores) y Q8_0 en expertos (512) | 114.357.248 B + 2.673.868.800 B |
| Torre de vision (`vision.safetensors`, 334 tensores) | Torre Qwen3-VL nativa (`qwen3vl_merger`) | 907.554.872 B |
| Tokenizador (`tokenizer/`) | BPE de Qwen con literales de protocolo promovidos a tokens CONTROL | No disponible |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.8-Flash-Next: un transformer de mezcla de expertos con 48 capas troncales y un bloque MTP adicional (bloque 48) que actua como borrador para decodificacion especulativa. El tronco tiene dimension oculta 2560 y 512 expertos enrutados por capa, de los cuales se activan 10 por token. La rama multimodal es una torre de vision Qwen3-VL con 27 bloques y proyeccion a 2560, lo que habilita entrada de imagen y video junto con texto. Se mencionan ademas componentes denominados "PLE" (tabla n-gram por capa, 320.001.536 entradas de 160 valores), GDN (gateway/decoder gates de atencion, segun la nomenclatura del autor) y routers/indexers que permanecen en BF16 para preservar el enrutamiento exacto.

Sobre el entrenamiento del modelo original no se proporcionan datos en la informacion disponible: no hay cifras de tokens de preentrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Del proceso de cuantizacion si se especifica que se aplico AutoRound (repositorio `intel-ai/Qwen3.8-Flash-Next-MXFP4-BF16Attn-PLEMXFP8-CT-AutoRound`, revision `702d11040133d16544b1621400b62d164e594b94`), que produce pesos MXFP4 en expertos enrutados y MXFP8 en la tabla PLE, con BF16 en las atenciones; XeWay reempaqueta esos pesos sin recuantizacion en el caso de los expertos y decodifica la PLE de MXFP8 a Q8_0. La innovacion tecnica destacable del empaquetado es la doble representacion de bloque (`Mxfp4` BlockX8 y `Mxfp4X4` BlockX4) para adaptarse a los anchos de matriz de `gate_proj`/`up_proj` (2560) y `down_proj` (640), y la capacidad de mantener expertos en VRAM y el resto en RAM del sistema. No se detalla si el modelo base emplea atencion lineal, atencion completo o hibridacion con SSM; la informacion disponible no lo especifica.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Entrada multimodal imagen-texto y video-texto mediante la torre Qwen3-VL (pipeline `image-text-to-text`).
- Soporte de tool calling: el tokenizador promueve a tokens CONTROL los literales de protocolo de think, tool_call y tool_response, lo que indica protocolo nativo de llamada a herramientas.
- Capacidades de agente y razonamiento multi-paso habilitadas por el modo de razonamiento (etiquetas think) y el protocolo de tool calling.
- Decodificacion especulativa nativa con el bloque MTP 48 en Q8_0.
- Ejecucion por lotes ("batch slots") para multiples conversaciones concurrentes.
- Despliegue en una o varias GPU Intel Arc (Alchemist y Battlemage), con descarga de expertos a RAM del sistema.
- Carga diferida de la tabla PLE desde SSD o, alternativamente, en RAM (`--ple-io ram`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno de largo recorrido gracias a la ventana de 262.144 tokens, que permite incluir historial extenso, politicas y documentacion de producto sin recuperacion externa agresiva.
- Analisis de imagenes y video en local: la torre Qwen3-VL procesa imagenes y video en el mismo modelo, util para revision de capturas, clasificacion de contenido visual o transcripcion asistida en equipos con GPU Intel Arc.
- Agente de codigo con uso de herramientas: el protocolo `tool_call`/`tool_response` y las etiquetas think permiten ciclos de razonamiento, invocacion de funciones y ejecucion de comandos en pipelines de desarrollo.
- Asistente documental con contexto largo: 262.144 tokens permiten cargar manuales, expedientes o repositorios completos en una sola peticion, especialmente util en entornos con datos que no deben salir de la red local.
- Despliegue multi-conversacion en servidor con varias tarjetas Arc: el reparto de expertos entre VRAM y RAM del sistema y los batch slots permiten atender peticiones concurrentes sin escalar a GPUs de centro de datos.
- Prototipado y evaluacion de modelos MoE grandes en hardware Intel: la API compatible con OpenAI y Anthropic de XeWay permite reutilizar clientes existentes para comparar calidad y latencia frente a otros despliegues.
- Investigacion de cuantizacion: el paquete documenta metricas de paridad a nivel de kernel (`Mxfp4`/`Mxfp4X4`), checkpoints de SHA-256 y el plan de tiers, lo que sirve de referencia reproducible para estudiar el efecto de MXFP4 en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que la paridad de kernel `Mxfp4`/`Mxfp4X4` se supera en decodificacion GPU, MMQ de prompt en GPU y referencia en CPU, pero que la calificacion completa de calidad (24 preguntas) y el rendimiento multi-tarjeta de este paquete MXFP4 estan pendientes. Los unicos datos de rendimiento citados son las mediciones de la version INT4 retirada en 1x Arc Pro B70, alojadas en el repositorio `XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4`, y no se trasladan aqui.

## Requisitos de hardware

- VRAM: el paquete requiere 70,9 GB (66,1 GiB) residentes para proyecciones densas y expertos, mas la tabla PLE de 54,4 GB (50,67 GiB) que, por defecto, se lee bajo demanda desde SSD. Con `--ple-io ram` se anade a la RAM del sistema.
- GPU soportadas: Intel Arc Alchemist y Battlemage, en una o varias tarjetas; el motor reparte expertos entre VRAM de las tarjetas y RAM del sistema.
- GPU consumer: no se especifica compatibilidad; el requisito de memoria residente de 70,9 GB y la dependencia de XeWay 2.0.0 (soporte de bloques `Mxfp4X4`) excluyen, segun la informacion disponible, tarjetas de consumo con menos de 80 GB de VRAM.
- Despliegue: exclusivamente XeWay 2.0.0 o posterior (`xeway get qwen38-flash-next-autoround-native MXFP4` y `xeway start xeway-qwen38-flash-next-autoround-native`). No hay soporte GGUF, por lo que no aplica llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; las mediciones multi-tarjeta de este paquete estan pendientes.

## Comparativa con modelos similares

Comparativa interna con los otros niveles publicados por el mismo autor:

| Aspecto | MXFP4 (este repositorio, primary) | INT3 | INT2 |
|---|---|---|---|
| Tamano del paquete | 129,0 GB (120,2 GiB) | 116,3 GB (108,4 GiB) | 101,2 GB (94,3 GiB) |
| Residente (dense + expertos) | 70,9 GB (66,1 GiB) | 58,2 GB (54,2 GiB) | 43,1 GB (40,2 GiB) |
| Expertos | MXFP4 sin perdida: 96 `Mxfp4` + 48 `Mxfp4X4`, 4,25 bpw | Mixto 3,41 bpw: 23 roles protegidos MXFP4/MXFP4X4 + 121 roles MSE-AutoRound3 | Mixto 2,41 bpw: 23 roles MSE-AutoRound3 + 121 roles MSE-AutoRound2 |
| Denso, PLE, MTP y vision | Q8_0 denso/head; MXFP8 a Q8_0 PLE (54,4 GB); MTP Q8_0; Qwen3-VL | Igual | Igual |
| Licencia | qwen-community-1.0 | qwen-community-1.0 | qwen-community-1.0 |

Frente al empaquetado fuente `intel-ai/Qwen3.8-Flash-Next-MXFP4-BF16Attn-PLEMXFP8-CT-AutoRound`: misma base de cuantizacion, pero en formato AutoRound estandar del ecosistema Intel, mientras que este repositorio lo convierte al formato propietario de XeWay para cargarse en su motor. No se dispone de comparativas con modelos de otros autores para este tamanio y tarea en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es qwen-community-1.0 (campo `other`), con enlace a los terminos del modelo base; es necesario revisarlos antes de usar el modelo en entornos comerciales, porque este tipo de licencias comunitarias suele incluir restricciones de uso y redistribucion.
- El formato es propietario de XeWay: no es GGUF ni safetensors, y solo se carga con XeWay 2.0.0 o posterior. No hay interoperabilidad con llama.cpp, vLLM, Ollama, TGI ni harnesses estandar.
- La calificacion de calidad end-to-end (24 preguntas) y el throughput multi-tarjeta de este paquete MXFP4 estan pendientes segun la propia model card; los checksums y el plan de tiers estan documentados, pero la cualificacion funcional completa no.
- Los tokens de protocolo think, tool_call y tool_response se promueven a tokens CONTROL: cualquier cliente que haga prompt engineering manual debe usar la plantilla del tokenizador incluido en el paquete, o los delimitadores se interpretaran de forma distinta.
- Riesgo de alucinacion y sesgos del modelo base: no hay datos publicados en la informacion disponible; al ser una cuantizacion de un modelo MoE grande, se recomienda evaluar la calidad en el dominio concreto de despliegue antes de produccion.
- La tabla PLE (54,4 GB) se lee bajo demanda desde SSD por defecto: la latencia dependera del almacenamiento; usar `--ple-io ram` requiere memoria de sistema adicional.
- Idiomas soportados: no disponibles en la ficha del repositorio.
- El empaquetado no incluye sistema de vision mas alla de la torre Qwen3-VL documentada; no se declaran capacidades de audio.
- El empaquetado requiere soporte de bloques `Mxfp4X4`, disponible solo a partir de XeWay 2.0.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fuente cuantizada AutoRound (intel-ai): https://huggingface.co/intel-ai/Qwen3.8-Flash-Next-MXFP4-BF16Attn-PLEMXFP8-CT-AutoRound
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Playbook de cuantizacion para Intel Arc: https://github.com/WelcomeToTheWeb/XeWay/blob/main/docs/INTEL_QUANTIZATION_PLAYBOOK.md
- Tiers alternativos: https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT3, https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT2, https://huggingface.co/XeWay/Qwen3.8-Flash-Next-AutoRound-Native-INT4
