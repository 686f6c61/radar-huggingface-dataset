# XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3

## Resumen

XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 es un empaquetado de cuantizacion en formato propietario XeWay Native (variante `xeway-native-auto-round-v1`, arquitectura `qwen4exp`) del modelo Qwen4-35B-A3B de Qwen, en su version previamente cuantizada por Intel (intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound). Lo publica el usuario XeWay, autor del motor de inferencia homonimo orientado a GPU Intel Arc (Alchemist y Battlemage), con API compatible con OpenAI y Anthropic.

El modelo base es un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token, que ademas incorpora vision y video mediante una torre Qwen3-VL, un drafter MTP propio para decodificacion especulativa y una tabla de n-gramas por capa (PLE) de unos 20.500 millones de parametros. El pack reduce los expertos enrutados a AutoRound3 group-128 a 3,25 bits por peso, de modo que el conjunto completo ocupa 40,6 GB (37,9 GiB) repartidos en ficheros `.bin` propios, y permite ejecutar el modelo en una sola tarjeta Intel Arc de 32 GB con desbordamiento a RAM del sistema.

Su relevancia es acotada pero clara: es una de las pocas rutas practicas para servir un MoE multimodal de 35B en hardware Intel Arc de consumo o gama profesional, sacrificando portabilidad (no hay GGUF ni safetensors para llama.cpp o vLLM) a cambio de encajar los expertos en VRAM. El repositorio es muy reciente (creado el 28 de diciembre de 2026), con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con expertos enrutados, atencion con GDN/QSA, hyper-connections de 4 flujos, tabla PLE de n-gramas por capa y torre de vision Qwen3-VL; identificador XeWay `qwen4exp` |
| Parametros totales | 35B en el modelo base (3B activos por token en los expertos enrutados); la tabla PLE anade unos 20,5B parametros de lookup |
| Parametros activos | 3B (8 expertos activos + 1 compartido por token, sobre 256 expertos y 40 capas) |
| Longitud de contexto | Hasta 1.048.576 tokens con `--max-context`; configuracion generada por defecto de 131.072; el planificador de ajuste ofrece 256K en una tarjeta de 32 GB |
| Tipos de cuantizacion | Expertos enrutados AutoRound3 group-128 affine (3,25 bpw); proyecciones Q8_0 (8,5 bpw); router, hyper-connections, normas y tensores pequenos en BF16/F32/F16; head de salida Q8_0; embeddings BF16; tabla PLE Q8_0; drafter MTP en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | XeWay Native (`xeway-native-auto-round-v1`): `dense.bin` + `index.txt`, `experts.bin` + `native_experts.txt`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `tokenizer/`; sin GGUF ni shards safetensors estandar |

Datos adicionales del pack: media de bits por peso sobre el modelo de lenguaje (sin drafter ni vision) de aproximadamente 5,59 con la tabla PLE y 3,89 sin ella. Tamano total del repositorio: 40,6 GB (37,9 GiB). El fichero `ple.bin` ocupa 21.760.487.424 bytes (20,27 GiB) y contiene 160.003.584 filas x 128. El head de salida Q8_0 ocupa 540.344.320 bytes y los embeddings BF16 1.017.118.720 bytes. Las 251 filas de proyeccion Q8_0 suman 2.033.254.400 bytes. El drafter `mtp-rt/` tiene 26 tensores densos (67.713.024 bytes) mas 256 expertos Q8_0 (855.638.016 bytes). La torre de vision tiene 334 tensores, 27 bloques y dimension de proyeccion 2048 (902.834.224 bytes). SHA-256 de `xeway_model.json`: `4f17d8a4a14dae89faebe923ed6deab6a0fd4fbe0a259ebd2050609519ed5593`; de `experts.bin`: `6a739b678456e5f8ed6a1ace45f1dab8e0e6ba6df86bd07614fc144bfce84e52`.

## Arquitectura y entrenamiento

El pack deriva de Qwen/Qwen4-35B-A3B a traves de la revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` de intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound, una cuantizacion W4A16 realizada con AutoRound. Sobre esa base, XeWay reempaqueta los tensores: mantiene BF16/F32/F16 en router, parametros alfa/beta de GDN, hyper-connections y normas, pasa proyecciones de atencion, GDN, QSA, expertos compartidos y head de salida a Q8_0, y comprime unicamente los expertos enrutados a AutoRound3 group-128 (128 codigos afines de 3 bits mas escala y sesgo FP16 por cada 128 valores). Los expertos del drafter MTP permanecen en Q8_0.

La arquitectura del modelo base combina capas MoE (40 capas x 256 expertos, 8 activos mas 1 compartido por token) con mecanismos de atencion GDN y QSA, hyper-connections de 4 flujos y una tabla PLE (per-layer n-gram embedding) indexada por el hash de los tres ultimos tokens en 8 cabezas de unos 10 millones de filas, cuyas filas se suman a la entrada de cada capa. Esa tabla tiene 20,5B parametros pero se comporta como lookup: solo se leen unas pocas filas por token, por lo que puede residir en RAM del sistema en lugar de VRAM. Para decodificacion especulativa se incluye el bloque 40 del propio modelo como drafter MTP, con configuracion por defecto `--spec 4 --draft mtp`, y los tokens propuestos se verifican contra la salida del modelo, de modo que la salida greedy no cambia al activar o desactivar el drafting.

No se dispone de informacion sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO), ya que la model card se centra exclusivamente en el formato de empaquetado y la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con 3B activos por token.
- Entrada multimodal de imagen y video: torre de vision nativa en formato Qwen3-VL (27 bloques, proyeccion 2048); el servidor muestrea el video en fotogramas con marca de tiempo.
- Decodificacion especulativa con drafter MTP integrado, con salida greedy identica respecto a no usar drafting.
- Contexto muy largo, hasta 1.048.576 tokens, con KV cache cuantizable en int8 mediante `--kv int8`.
- Servido mediante API compatible con OpenAI y Anthropic a traves del motor XeWay, con soporte de multiples chats simultaneos.
- Capacidad de ejecucion con desbordamiento a RAM del sistema: los expertos que no caben en la tarjeta permanecen en memoria principal, y la tabla PLE puede leerse desde disco o mantenerse en RAM con `--ple-io ram`.
- Paralelismo multi-tarjeta: tensor parallel a dos tarjetas (`xeway set <id> layout tensor` o `xeway halves <id>`), layer split, replicas y tarjeta auxiliar.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni protocolo de agentes.

## Casos de uso

- Asistente multimodal local sobre Intel Arc: el modelo acepta imagenes y video en peticiones de chat con API compatible con OpenAI, de modo que puede sustituir a un endpoint en la nube en flujos de analisis de capturas, documentos escaneados o grabaciones muestreadas en fotogramas, manteniendo el dato en hardware propio.
- Atencion al cliente con contexto muy largo: con hasta 1.048.576 tokens de ventana y KV cache en int8, cabe el historial completo de una conversacion extensa o el manual de producto entero en el mismo prompt sin truncado agresivo.
- Procesamiento de documentos tecnicos extensos: combinando la ventana de contexto con la entrada de imagen, se pueden pasar paginas escaneadas o diagramas junto a su texto y pedir resumenes o extraccion estructurada en una sola pasada.
- Servicio multichat en una sola tarjeta de 32 GB: con el pack INT3 los 16,61 GB de expertos caben en VRAM junto al camino denso, y el servidor XeWay gestiona varias conversaciones concurrentes con un planificador de ajuste que propone 256K de contexto.
- Despliegue en estaciones Intel Arc de gama profesional: en tarjetas con menos de 32 GB el exceso de expertos queda en RAM del sistema, lo que permite servir el modelo en equipos con 24 GB de VRAM y memoria principal amplia sin cambiar de modelo ni de runtime.
- Escalado horizontal por replicas o tensor parallel: para reducir latencia por peticion se puede partir el modelo en dos tarjetas Arc y, para aumentar concurrencia, desplegar replicas con reparto por capas.
- Analisis de video muestreado: el servidor divide la entrada de video en fotogramas con marca de tiempo, adecuado para revision de grabaciones de vigilancia, inspeccion de lineas de produccion o material de formacion con transcripcion anotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en una sola tarjeta: el pack completo ocupa 40,6 GB (37,9 GiB) en disco; en una Intel Arc de 32 GB caben el camino denso y los 16,61 GB de expertos. En tarjetas menores, los expertos que no caben permanecen en RAM del sistema.
- La tabla PLE (`ple.bin`, 20,27 GiB) se lee por defecto desde disco y solo se consultan unas pocas filas por token; con `--ple-io ram` ResIDE en memoria principal.
- GPU soportadas: Intel Arc Alchemist y Battlemage con el motor XeWay. No se documenta soporte para NVIDIA (A100, H100, RTX 4090) ni AMD en la informacion disponible.
- Opciones de despliegue: exclusivamente XeWay (libreria `xeway`, formato `xeway-native-auto-round-v1`); no hay GGUF ni shards safetensors estandar, por lo que no es ejecutable con llama.cpp, vLLM, TGI u Ollama.
- Recomendaciones de contexto segun hardware: configuracion generada con 131.072 tokens por defecto; el planificador de ajuste ofrece 256K x 1 en una tarjeta de 32 GB; `--kv int8` reduce el coste del KV cache.
- Latencia y throughput: no disponibles. La decodificacion especulativa con `--spec 4 --draft mtp` esta activada por defecto y no altera la salida greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 (este) | 35B (3B activos); expertos 3,25 bpw | Up to 1.048.576 tokens | XeWay Native; solo XeWay | Apache 2.0 | Repo Hugging Face, 0 descargas, 1 like |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4 | 35B (3B activos); expertos 4,125 bpw | Up to 1.048.576 tokens | XeWay Native; 44,2 GB | Apache 2.0 | Repo Hugging Face |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 | 35B (3B activos); expertos 2,25 bpw | Up to 1.048.576 tokens | XeWay Native; 36,6 GB | Apache 2.0 | Repo Hugging Face |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B (3B activos); W4A16 | No disponible en esta ficha | Checkpoint AutoRound W4A16 | No disponible en esta ficha | Repo Hugging Face (revision `98de0d6...`) |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible en esta ficha | Pesos del modelo original | No disponible en esta ficha | Repo Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo entre estas variantes; las diferencias documentadas son de tamano (36,6 GB / 40,6 GB / 44,2 GB) y de bits por peso en los expertos (2,25 / 3,25 / 4,125 bpw).

## Limitaciones y advertencias

- Dependencia exclusiva del runtime: el pack usa el formato propietario XeWay Native (`xeway-native-auto-round-v1`, arquitectura `qwen4exp`), sin GGUF ni safetensors de pesos estandar; no se puede ejecutar en llama.cpp, vLLM, TGI, Ollama ni en GPU NVIDIA o AMD.
- Hardware fijado a Intel Arc: requiere tarjetas Alchemist o Battlemage y el motor XeWay; la configuracion por defecto del autor asume 32 GB de VRAM para retener todos los expertos.
- La cuantizacion INT3 group-128 en los expertos enrutados introduce error de cuantizacion adicional respecto al checkpoint AutoRound W4A16 de Intel y a los pesos originales; no se publican evaluaciones de degradacion en esta informacion.
- Cuantizar el KV cache en int8 (`--kv int8`) es una opcion adicional que puede afectar a la precision del contexto largo; no se documentan mediciones al respecto.
- El repositorio es muy reciente (creado y actualizado el 28 de diciembre de 2026) con 0 descargas y 1 like, y la model card no documenta evaluaciones de calidad, seguridad ni sesgos.
- No hay informacion sobre idiomas soportados, por lo que no se puede garantizar un buen comportamiento en castellano o en otros idiomas distintos del ingles sin verificar.
- No se documentan capacidades de tool calling, function calling ni agentes; no se pueden asumir en produccion.
- La integridad del pack depende de ficheros grandes (`ple.bin`, 20,27 GiB; `experts.bin`) con SHA-256 publicados en `xeway_model.json`; conviene verificarlos tras la descarga.
- La licencia Apache 2.0 declarada en el repo debe contrastarse con la del modelo base Qwen4-35B-A3B y con la del checkpoint de Intel, cuyas condiciones no aparecen en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Variante INT4: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4
- Variante INT2: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
- Checkpoint de partida (Intel): https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia XeWay: https://github.com/WelcomeToTheWeb/XeWay
