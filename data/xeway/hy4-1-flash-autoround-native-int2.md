# XeWay/Hy4.1-Flash-AutoRound-Native-INT2

## Resumen

Hy4.1-Flash-AutoRound-Native-INT2 es un empaquetado cuantizado en formato propietario XeWay Native (variante `xeway-native-plain-v1`, arquitectura `hy_v4_flash`) del modelo Hy4.1-Flash de Tencent, derivado a su vez del checkpoint AutoRound MXFP4/MXFP8 publicado por Intel (`intel-ai/Hy4.1-flash-MXFP4-AutoRound`, revisión `ef8237b5816e966177ce025a6420dca28d3944fc`). Lo publica el usuario XeWay en Hugging Face y su proposito es ejecutar un modelo MoE de gran escala en GPU Intel Arc (Alchemist y Battlemage) mediante el motor de inferencia XeWay, que expone una API compatible con OpenAI y Anthropic.

El modelo es un MoE de 42 bloques (41 capas MoE con 512 expertos enrutados y 16 activos por token) mas cuatro capas Engram, con una ventana de contexto configurable de hasta 1.048.576 tokens. La particularidad de este pack es la cuantizacion agresiva de los expertos enrutados a 2 bits por peso (AutoRound2, group-128 afino, 2,25 bpw), lo que reduce el repositorio a 178,7 GB (166,4 GiB) frente a los 215,8 GB del pack MXFP4 y permite que un modelo de este tamano quepa en configuraciones multi-GPU Intel Arc con desbordamiento a RAM del sistema.

Es relevante ahora porque muestra una via practica de servir MoE masivos en hardware Intel Arc domestico y de gama profesional, combinando decodificacion especulativa nativa (DFly2.1), una tabla Engram de 118 GiB mapeada bajo demanda y un formato de pesos disenado para lectura parcial desde disco. La contrapartida es que no es portable: no existe GGUF ni metadatos estandar, y solo puede ejecutarse con XeWay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 bloques (41 capas MoE, 512 expertos enrutados, 16 activos por token), cuatro capas Engram y atencion MLA con indexador disperso |
| Parametros totales | no disponible (el repo ocupa 178,7 GB / 166,4 GiB) |
| Parametros activos | no disponible (16 de 512 expertos enrutados por token y por capa MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); benchmark medido del drafter con 3 GPU a 32.768 tokens |
| Tipos de cuantizacion | Expertos enrutados AutoRound2 (128 codigos afinos de 2 bits + escala/sesgo FP16 por cada 128 valores, 2,25 bpw); proyecciones densas, atencion, MLA, disperso y compartido en Q8_0 (8,5 bpw); embeddings en BF16; cabeza de salida en Q8_0; tabla Engram en BF16; drafter mixto (F32, BF16, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | `tencent-hy-license` (campo `license: other`) |
| Formato de pesos | XeWay Native pack (`xeway-native-plain-v1`): `tensors.bin` + `tensors.txt`, `experts.bin` + `native_experts.txt`, `dfly/`, `tokenizer/`, `model.meta`, `xeway_model.json`; no hay GGUF |

## Arquitectura y entrenamiento

La arquitectura `hy_v4_flash` combina 41 capas de mezcla de expertos con enrutado disperso (512 expertos por capa, 16 activos por token) y cuatro capas Engram en los indices 1, 11, 21 y 31, que comparten una unica tabla BF16 de 660.006.416 filas por 96 valores (126,72 GB / 118,0 GiB) dentro de `tensors.bin`. Las filas de la tabla se leen del fichero solo cuando colisiona un bucket de hash, de modo que la tabla no necesita residir en VRAM. El resto del modelo incluye matrices de atencion/MLA, un indexador disperso, expertos compartidos y matrices FFN densas en Q8_0, mas tensores de router, normas, gates, sinks y conexiones hiper (cuatro streams), embeddings de tokens en BF16 y cabeza de salida en Q8_0. El tokenizador es `hy_v4` BPE con 120.832 tokens y 119.744 merges (BOS 120000, EOS 120025, PAD 120002).

Sobre el entrenamiento original de Hy4.1-Flash no se proporciona informacion en la model card: no hay datos sobre numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable del pack es la combinacion de cuantizacion AutoRound2 solo en expertos (los tensores masicos) con Q8_0 en las proyecciones densas, y la inclusion del drafter DFly2.1 del propio checkpoint (`dfly/`, 97 tensores, 2.064.383.232 bytes): 5 capas, 7 drafts por bloque, tamano de bloque 8, capas objetivo 25, 29, 33, 37 y 41, token de mascara 120009, `fuse012`, correccion de logits de rango 128 y cabeza de confianza. Se activa con `--spec 8 --max-t 8 --draft mtp` y se desactiva con `--spec 0`; en reparto multi-tarjeta las capas objetivo deben quedar en la ultima etapa (por ejemplo, `--layer-split 12,25 --split-device 1,2` para tres GPU).

## Capacidades

- Generacion de texto y respuesta conversacional de un solo chat a la vez (`max_par: 1`).
- Razonamiento y generacion de codigo, sujetos a la calidad del cuantizado a 2 bits de los expertos.
- Contexto muy largo: hasta 1.048.576 tokens, adecuado para documentos extensos y repositorios completos.
- Decodificacion especulativa integrada mediante el drafter DFly2.1, con 7 drafts por bloque y 5 capas objetivo.
- Ejecucion parcial desde disco para expertos y tabla Engram (`--mmap-experts`, `--expert-cache`), lo que permite servir modelos mayores que la VRAM disponible.
- Compatibilidad de API con OpenAI y Anthropic a traves del motor XeWay.
- Soporte multi-tarjeta con reparto de capas (`--layer-split`, `--split-device`).
- Capacidades de vision: ausentes en este pack (el manifiesto registra `vision.status = absent`).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en estacion de trabajo con GPU Intel Arc: un unico usuario atendido a la vez con las APIs compatibles de OpenAI o Anthropic, sufficient para entornos de desarrollo y pruebas internas.
- Analisis de documentos largos: el contexto de 1.048.576 tokens permite cargar manuales tecnicos, expedientes o conjuntos de informes completos en una sola peticion sin troceado previo.
- Revisio de codigo sobre repositorios extensos: al caber el arbol de un proyecto mediano en la ventana de contexto, el modelo puede razonar sobre dependencias entre ficheros en una unica pasada.
- Laboratorio de investigacion sobre cuantizacion a 2 bits: el pack sirve para medir degradacion de calidad de AutoRound2 en MoE frente a los packs INT3, INT4 y MXFP4 del mismo autor con el mismo motor.
- Despliegue en granja de GPU Intel Arc con reparto de capas: combinando tres B70 y lectura de expertos desde RAM o disco (`--mmap-experts`) se puede servir un modelo de 166 GiB penalizando latencia a cambio de capacidad.
- Benchmarking de decodificacion especulativa: el drafter DFly2.1 incluido permite compara `--spec 0` frente a `--spec 8 --max-t 8 --draft mtp` en condiciones controladas sobre el mismo conjunto de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona un benchmark de smoke con una B70 y un benchmark de drafter con 3x B70 ejecutado a 32.768 tokens, sin cifras de rendimiento ni de calidad asociadas.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 178,7 GB (166,4 GiB); con lectura de expertos desde RAM o disco (`--mmap-experts`, `--expert-cache`) la VRAM necesaria baja del tamano total, pero no se publican cifras de consumo minimo.
- GPU admitidas: unicamente Intel Arc Alchemist y Battlemage. Medidas publicadas: 1x B70 (smoke) y 3x B70 (benchmark de drafter INT2).
- Configuraciones no medidas segun el autor: menor VRAM, mas tarjetas y Alchemist.
- GPU consumer de otros fabricantes (A100, H100, RTX 4090): no soportadas, porque el pack solo se ejecuta con XeWay.
- Despliegue: motor XeWay (repositorio en GitHub `WelcomeToTheWeb/XeWay`). No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que no existe GGUF ni metadatos estandar.
- Latencia y throughput: no disponible.
- Almacenamiento: 178,7 GB de disco para el pack; el fichero `tensors.bin` contiene la tabla Engram de 118 GiB, por lo que el acceso aleatorio al almacenamiento afecta directamente a la latencia.
- Paralelismo: un solo chat concurrente (`max_par: 1`).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Expertos | Contexto | Licencia | Ejecutable en |
|---|---|---|---|---|---|---|
| XeWay/Hy4.1-Flash-AutoRound-Native-INT2 | XeWay Native | 178,7 GB (166,4 GiB) | AutoRound2, 2,25 bpw | 1.048.576 | tencent-hy-license | XeWay sobre Intel Arc |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT3 | XeWay Native | 197,2 GB (183,7 GiB) | AutoRound3 group-128, 3,25 bpw | 1.048.576 | tencent-hy-license | XeWay sobre Intel Arc |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT4 | XeWay Native | 213,5 GB (198,8 GiB) | AutoRound4 group-128, 4,125 bpw | 1.048.576 | tencent-hy-license | XeWay sobre Intel Arc |
| XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4 | XeWay Native | 215,8 GB (201,0 GiB) | MXFP4, 4,25 bpw | 1.048.576 | tencent-hy-license | XeWay sobre Intel Arc |
| intel-ai/Hy4.1-flash-MXFP4-AutoRound | AutoRound MXFP4/MXFP8 | no disponible | MXFP4/MXFP8 | no disponible | no disponible | no disponible |

La comparativa se limita a los otros packs del mismo autor porque la informacion disponible no incluye modelos comparables de otros proyectos en terminos de parametros, contexto o resultados. El pack INT2 es el mas pequeno de la familia, con 19,2 GB menos que INT3 y 37,1 GB menos que MXFP4, a costa de cuantizar los expertos enrutados a 2 bits.

## Limitaciones y advertencias

- La cuantizacion a 2 bits de los expertos enrutados introduce perdida de calidad apreciable frente a los packs INT3, INT4 y MXFP4; no hay benchmarks publicados que cuantifiquen esa degradacion.
- Riesgo de alucinacion: no medido; los modelos MoE cuantizados agresivamente suelen degradar la fidelidad factual, y el autor no publica evaluaciones.
- Sin capacidades multimodales: el pack carece de torre de vision (`vision.status = absent`).
- Idiomas soportados: no disponible. No hay garantias de rendimiento multilingue mas alla de la composicion original de Hy4.1-Flash.
- Concurrencia nula: `max_par: 1`, un solo chat a la vez. No sirve para servir peticiones concurrentes sin replicar instancias.
- Bloqueo de proveedor: solo funciona con XeWay y solo sobre GPU Intel Arc en Linux; no hay GGUF, no hay soporte en llama.cpp, vLLM ni TGI, y no se puede migrar el checkpoint a otras plataformas sin reconvertirlo.
- Reparto multi-tarjeta restringido: en reparto por capas, las capas objetivo del drafter (25, 29, 33, 37 y 41) deben permanecer en la ultima etapa; una configuracion incorrecta invalida la decodificacion especulativa.
- Tabla Engram de 118 GiB: aunque se lee bajo demanda, el almacenamiento que la contenga debe ofrecer acceso aleatorio con suficiente throughput, y `tensors.bin` no puede distribuirse de forma independiente.
- Licencia `tencent-hy-license` (`license: other`): es necesario revisar las condiciones del fichero LICENSE del repositorio `tencent/Hy4.1-flash` antes de cualquier uso comercial, y no se detallan restricciones concretas en la informacion disponible.
- Configuraciones de hardware sin verificar: el propio autor indica que VRAM menor, mas tarjetas y Alchemist no han sido medidas, por lo que el comportamiento en esas configuraciones es desconocido.
- Repositorio recien creado (28 de diciembre de 2026) con cero descargas y cero likes: sin validacion comunitaria ni reportes independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT2
- Modelo base (Tencent): https://huggingface.co/tencent/Hy4.1-flash
- Checkpoint base de Intel: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Pack hermano MXFP4: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4
- Pack hermano INT4: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT4
- Pack hermano INT3: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT3
