# XeWay/Hy4.1-Flash-AutoRound-Native-INT3

## Resumen

Hy4.1-Flash-AutoRound-Native-INT3 es un paquete de pesos cuantizado en formato nativo XeWay del modelo Hy4.1-Flash de Tencent, un transformer de mezcla de expertos (MoE) de gran tamano. Lo publica el usuario XeWay y deriva de `intel-ai/Hy4.1-flash-MXFP4-AutoRound`, una cuantizacion AutoRound en MXFP4/MXFP8 del checkpoint original `tencent/Hy4.1-flash`. El paquete esta pensado para ejecutarse con XeWay, un motor de inferencia local para GPU Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic.

La arquitectura consta de 42 bloques, de los cuales 41 son capas MoE con 512 expertos enrutados y 16 activos por token, mas cuatro capas Engram que comparten una tabla BF16 de 660.006.416 filas por 96 valores (126,72 GB). En esta variante los expertos enrutados se almacenan con AutoRound3 (codigos afines de 3 bits con escala y sesgo FP16 por cada 128 valores, 3,25 bits por peso), mientras que las proyecciones densas y la cabeza de salida usan Q8_0 (8,5 bits por peso). El repositorio ocupa 197,2 GB (183,7 GiB).

Es relevante porque permite ejecutar un modelo MoE de muy gran escala en hardware Intel Arc mediante un reparto hibrido entre VRAM, RAM del sistema y lectura directa desde fichero con mmap, algo que no cubren GGUF ni vLLM. Incluye ademas un drafter DFly2.1 propio del checkpoint para decodificacion especulativa con hasta 1.048.576 tokens de contexto, aunque solo atiende un chat a la vez (`max_par: 1`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 bloques (41 capas MoE, 512 expertos enrutados, 16 activos por token) + 4 capas Engram; identificador `hy_v4_flash` |
| Parametros totales | No disponible (el repositorio ocupa 197,2 GB / 183,7 GiB en disco) |
| Parametros activos | No disponible (16 de 512 expertos enrutados activos por token) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); benchmark medido con drafter a 32.768 tokens |
| Tipos de cuantizacion | Expertos enrutados: AutoRound3 group-128 afin (3,25 bpw); proyecciones densas y cabeza de salida: Q8_0 (8,5 bpw); embedding: BF16; tabla Engram: BF16; drafter DFly2.1: mixta (F32, BF16, Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | `tencent-hy-license` (licencia `other`) |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`): `tensors.bin`, `experts.bin`, directorio `dfly/` y `tokenizer/`; no compatible con GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 bloques: 41 capas MoE con 512 expertos enrutados cada una y 16 activos por token, mas cuatro capas Engram en las posiciones 1, 11, 21 y 31. Las capas Engram comparten una unica tabla BF16 de 660.006.416 filas por 96 valores (126.721.231.872 bytes, 118,0 GiB), integrada dentro de `tensors.bin`; las filas se leen del fichero solo cuando coinciden en un cubo de hash, de modo que la tabla no necesita residir en VRAM. El modelo usa atencion multi-cabeza latente (MLA) con componentes dispersos e indexador, FFN densas, conexiones hiper-conexion con 4 flujos, y tensorizacion BF16/F32 para router, normas, gates y sumideros segun requiera el cargador.

La cuantizacion se aplica en cascada: el checkpoint original `tencent/Hy4.1-flash` fue cuantizado por Intel con AutoRound a MXFP4/MXFP8 (revision `ef8237b5816e966177ce025a6420dca28d3944fc`), y XeWay reconstruye a partir de ese checkpoint los expertos enrutados en AutoRound3 (128 codigos afines de 3 bits mas escala y sesgo FP16 por cada 128 valores, blobs `gate`, `up` y `down` por experto), manteniendo el resto de tensores del checkpoint. El paquete incluye el tokenizador `hy_v4` BPE del checkpoint (120.832 tokens, 119.744 fusiones, BOS 120000, EOS 120025 y PAD 120002) y el drafter DFly2.1 propio: 5 capas, 7 borradores por bloque, tamano de bloque 8, capas objetivo 25, 29, 33, 37 y 41, correccion de logits de rango 128, cabeza de confianza y token de mascara 120009. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en un unico hilo (`max_par: 1`, un chat a la vez).
- Razonamiento y matemáticas: no se han publicado capacidades ni resultados verificables en la informacion disponible.
- Generacion de codigo: no se han publicado datos especificos; el modelo base es de proposito general.
- Decodificacion especulativa con el drafter DFly2.1 incluido (`--spec 8 --max-t 8 --draft mtp`); se puede desactivar con `--spec 0`.
- Contexto muy largo: hasta 1.048.576 tokens con `--max-context`.
- Capas Engram con busqueda por hash sobre una tabla de 660 millones de filas, orientadas a memoria factual de gran escala.
- Ejecucion repartida entre varias tarjetas Intel Arc con reparto de capas (`--layer-split`).
- Gestion de expertos fuera de VRAM: en RAM del sistema o leidos desde fichero (`--mmap-experts`, `--expert-cache`).
- API compatible con OpenAI y Anthropic a traves del motor XeWay.
- Sin capacidades multimodales: el manifiesto registra `vision.status = absent`.

## Casos de uso

- Asistente de codigo local en estaciones Intel Arc: con 1.048.576 tokens de contexto y la API compatible con OpenAI, puede integrarse en editores y herramientas de chat sin salida a internet, siempre que se acepte atender una conversacion cada vez.
- Analisis de documentos extensos: libros tecnicos, expedientes o bases de codigo que superan la ventana de modelos de contexto corto, aprovechando el soporte de hasta un millon de tokens.
- Laboratorio de investigacion en inferencia cuantizada: el paquete sirve para medir la perdida de calidad de AutoRound3 frente a las variantes MXFP4, INT4 e INT2 del mismo autor con el motor XeWay.
- Despliegue en entornos con varias Intel Arc: el reparto de capas entre tarjetas y la cache de expertos en RAM o fichero permiten ejecutar un modelo de 197 GB con VRAM limitada.
- Evaluacion de decodificacion especulativa: el drafter DFly2.1 permite comparar el rendimiento con y sin borradores (`--spec 8` frente a `--spec 0`) en flujos de generacion de codigo o texto repetitivo.
- Prototipos de agentes offline con API compatible con OpenAI: aunque no hay datos publicados de tool calling, la interfaz permite conectar clientes existentes para experimentar con automatizacion local en tarjetas Battlemage.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion mencionada es estructural: un smoke test en una B70 y un benchmark del drafter en 3x B70 con 32.768 tokens de contexto para la variante INT2; no se dan cifras de latencia ni de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible cifra oficial; el paquete ocupa 197,2 GB (183,7 GiB) en disco y los expertos no alojados en VRAM se leeran de RAM o fichero.
- GPU recomendadas: Intel Arc B70 (Battlemage), con configuraciones medidas de 1 tarjeta (smoke test) y 3 tarjetas B70 (benchmark del drafter INT2).
- GPUs Intel Arc Alchemist: soportadas por el motor XeWay, pero sin mediciones publicadas.
- Cabe en GPU de consumo: no hay datos para GPU de consumo de otros fabricantes; para Intel Arc, la configuracion de varias tarjetas es la unica documentada.
- Opciones de despliegue: exclusivamente XeWay (`xeway-native-plain-v1`, arquitectura `hy_v4_flash`); no es compatible con llama.cpp, vLLM ni TGI.
- Compilacion con decodificacion especulativa: `--spec 8 --max-t 8 --draft mtp`; en reparto de capas, las capas objetivo deben quedar en la ultima etapa (tres tarjetas: `--layer-split 12,25 --split-device 1,2`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Expertos | Contexto | Licencia | Motor | Notas |
|---|---:|---|---|---|---|---|
| XeWay/Hy4.1-Flash-AutoRound-Native-INT3 | 197,2 GB (183,7 GiB) | AutoRound3, 3,25 bpw | 1.048.576 tokens | tencent-hy-license | XeWay | Drafter DFly2.1 incluido |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT4 | 213,5 GB (198,8 GiB) | AutoRound4 group-128, 4,125 bpw | 1.048.576 tokens | tencent-hy-license | XeWay | Mayor precision por peso |
| XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4 | 215,8 GB (201,0 GiB) | MXFP4, 4,25 bpw | 1.048.576 tokens | tencent-hy-license | XeWay | Reagrupacion sin perdida |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT2 | 178,7 GB (166,4 GiB) | AutoRound2 group-128, 2,25 bpw | 1.048.576 tokens | tencent-hy-license | XeWay | Menor huella, benchmark medido del drafter en 3x B70 |
| intel-ai/Hy4.1-flash-MXFP4-AutoRound | No disponible | MXFP4/MXFP8 AutoRound | No disponible | No disponible | No disponible | Checkpoint de origen de esta cuantizacion |

El modelo base `tencent/Hy4.1-flash` y sus alternativas de otros ecosistemas no cuentan con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Un chat a la vez (`max_par: 1`): no es apto para servir concurrencia sin una capa de organizacion externa.
- Exclusivo de XeWay: el formato nativo no tiene pesos ni metadatos GGUF; no puede ejecutarse con llama.cpp ni vLLM.
- Sin torre de vision: es un modelo solo de texto.
- La cuantizacion a 3,25 bpw en los expertos enrutados puede degradar la calidad frente a las variantes MXFP4 o INT4; no hay evaluaciones publicadas que lo cuantifiquen.
- El drafter DFly2.1 ocupa 2.064.383.232 bytes adicionales y su uso con reparto de capas exige mantener las capas objetivo en la ultima etapa.
- La tabla Engram BF16 suma 118,0 GiB dentro de `tensors.bin`; con lectura por mmap, su acceso depende del almacenamiento.
- Carencias de medicion: las configuraciones con Alchemist, menor VRAM o mas tarjetas no estan medidas.
- Licencia `tencent-hy-license`: hay que revisar el fichero `LICENSE` del modelo base antes de cualquier uso comercial; la model card no detalla restricciones concretas.
- No hay datos sobre sesgos, riesgo de alucinacion ni cobertura de idiomas.
- Estados de verificacion: el repositorio tenia 0 descargas y 0 likes en el momento de redactar la ficha, y registra hashes SHA-256 de `xeway_model.json` (`e194c74ec724969afa4688e836e337d361d9e11d6a789fbf203f84e0db547b0d`) y `experts.bin` (`088d57a18388a073ffcac619170de2b952ea4ed90ffada970e78980d9004558c`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT3
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Checkpoint de origen: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Variante MXFP4: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4
- Variante INT4: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT4
- Variante INT2: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT2
