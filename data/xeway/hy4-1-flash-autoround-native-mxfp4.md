# XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4

## Resumen

Hy4.1-Flash AutoRound Native MXFP4 es un pack de pesos cuantizados en formato nativo de XeWay, un motor de inferencia local para tarjetas Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic. El paquete lo publica XeWay a partir de la cuantización AutoRound MXFP4/MXFP8 de Intel (`intel-ai/Hy4.1-flash-MXFP4-AutoRound`), derivada a su vez del modelo base `tencent/Hy4.1-flash`, un gran modelo de mezcla de expertos de 42 bloques con 41 capas MoE y 512 expertos enrutados (16 activos por token), más cuatro capas Engram.

El problema que resuelve es la ejecución local de un MoE de gran tamaño en hardware Intel Arc con VRAM limitada: los pesos que caben se mantienen en VRAM y el resto se sirve desde RAM del sistema o desde el propio fichero mediante mmap. El repositorio ocupa 215,8 GB (201,0 GiB) y declara una longitud de contexto de hasta 1.048.576 tokens con decodificación especulativa mediante un drafter DFly2.1 incluido en el propio pack.

Es relevante para desarrolladores que despliegan modelos de código abierto en GPUs Intel Arc sin soporte estándar en llama.cpp o vLLM, ya que este formato solo se ejecuta con XeWay y adopta MXFP4 en los expertos enrutados, un esquema de cuantización de bloques de 8 con escalas E8M0 que conserva mejor la precisión que las cuantizaciones INT4 de grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (hy_v4_flash): 42 bloques, 41 capas MoE con 512 expertos enrutados y 16 activos por token, 4 capas Engram y 4 flujos de hiperconexión |
| Parametros totales | No disponible (el pack ocupa 215,8 GB / 201,0 GiB; el número de parámetros no se especifica) |
| Parametros activos | 16 de 512 expertos enrutados por token; cifra total no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (--max-context); el benchmark medido del drafter se ejecutó a 32.768 tokens |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (BlockX8, 4,25 bits por peso); proyecciones densas, MLA, sparse, shared y head de salida en Q8_0 (8,5 bits por peso); embeddings en BF16; tabla Engram en BF16; drafter DFly2.1 con vectores F32, proyecciones BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (licencia "other") |
| Formato de pesos | XeWay Native pack (xeway-native-plain-v1), con xeway_model.json, tensors.bin, experts.bin y sidecar dfly/; no viable en GGUF ni en safetensors estándar |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 42 bloques, de los cuales 41 son capas MoE con 512 expertos enrutados y 16 activos por token. Además incorpora cuatro capas Engram (índices 1, 11, 21 y 31) que comparten una tabla BF16 de 660.006.416 filas por 96 valores (126,72 GB / 118,0 GiB); las filas se leen del fichero únicamente cuando se produce un acierto en el bucket de hash, por lo que la tabla no necesita residir en VRAM. El modelo también emplea tensores de hiperconexión de cuatro flujos y una atención con MLA y capas sparse/indexer.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La cuantización AutoRound la realiza Intel; el repack XeWay reorganiza los expertos en MXFP4 BlockX8 de forma sin pérdida ("lossless regroup") y conserva el resto de tensores del checkpoint original. El pack incluye un drafter especulativo DFly2.1 (5 capas, 7 borradores por bloque, tamaño de bloque 8, capas objetivo 25, 29, 33, 37 y 41, token de máscara 120009, fusión 012, corrección de logits de rango 128 y una cabeza de confianza) con 97 tensores y 2.064.383.232 bytes. El tokenizador es un BPE hy_v4 de 120.832 tokens y 119.744 fusiones, con BOS 120000, EOS 120025 y PAD 120002.

## Capacidades

- Generación de texto, razonamiento y código en un modelo MoE de gran tamaño cuantizado a MXFP4.
- Modo de razonamiento extendido y decodificación especulativa: el pack activa el drafter con `--spec 8 --max-t 8 --draft mtp`, y se puede desactivar con `--spec 0`.
- Contexto largo de hasta 1.048.576 tokens, lo que permite procesar documentos extensos y conversaciones de muchos turnos.
- Ejecución distribuida en 1..N tarjetas Intel Arc con partición de capas (`--layer-split 12,25 --split-device 1,2` para tres tarjetas) y gestión de expertos en VRAM, RAM o fichero (`--mmap-experts`, `--expert-cache`).
- API compatible con OpenAI y Anthropic expuesta por el motor de inferencia XeWay.
- Capacidad multimodal de visión: ausente en este pack (`vision.status = absent`), es un pack solo de texto.
- Soporte de tool calling y function calling: no se documenta en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no se documenta en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente con conversaciones multi-turno: el modelo admite hasta 1.048.576 tokens de contexto, suficiente para mantener historiales largos y documentos de cliente en una sola ventana, aunque XeWay sirve un chat a la vez (`max_par: 1`).
- Procesamiento de documentos extensos y resumen de contratos o licitaciones: el contexto de un millón de tokens permite analizar un expediente completo sin trocear, y la decodificación especulativa reduce la latencia de generación.
- Despliegue local en estaciones de trabajo con GPUs Intel Arc B70: el pack está pensado para ejecutarse en una o varias tarjetas Battlemage o Alchemist, repartiendo expertos entre VRAM, RAM del sistema y fichero.
- Asistencia a la programación y generación de código en entornos sin conexión: al ejecutarse con XeWay mediante API compatible con OpenAI, puede integrarse en editores y pipelines internos que requieren privacidad de datos.
- Investigación en cuantización y hardware: el pack sirve como referencia reproducible de MXFP4 BlockX8 con AutoRound frente a las variantes INT4, INT3 e INT2 del mismo modelo (213,5 GB, 197,2 GB y 178,7 GB respectivamente).
- Evaluación de decodificación especulativa con DFly2.1: el drafter incluido permite medir tasas de aceptación de borradores y el impacto en latencia sobre distintas configuraciones de tarjetas, con un benchmark ya ejecutado en 3× B70 a 32.768 tokens.
- Prototipado de servidores privados de inferencia expuestos como endpoints OpenAI/Anthropic para aplicaciones internas en organizaciones con hardware Intel Arc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato medido que aparece es la configuración del benchmark del drafter (3× B70, 32.768 tokens) y una prueba de humo en una B70, sin cifras de rendimiento asociadas.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 215,8 GB (201,0 GiB), pero el diseño permite que solo una parte resida en VRAM; el resto de expertos se sirve desde RAM del sistema o se lee del fichero con `--mmap-experts` y `--expert-cache`. No se proporcionan cifras mínimas de VRAM.
- GPUs compatibles: tarjetas Intel Arc Alchemist y Battlemage. Las formas medidas son una B70 (prueba de humo) y 3× B70 (benchmark del drafter en INT2). Configuraciones con menos VRAM, más tarjetas o Alchemist no están medidas.
- Cabe en GPU consumer: sí, en Intel Arc B70 en configuraciones de una o varias tarjetas, con reubicación de expertos a RAM o fichero; no se documenta compatibilidad con NVIDIA ni AMD.
- Opciones de despliegue: exclusivamente XeWay, el motor de inferencia nativo para Intel Arc. No es ejecutable con llama.cpp ni con vLLM, ya que no hay shards GGUF estándar.
- Reparto entre tarjetas: requiere mantener las capas objetivo del drafter (25, 29, 33, 37 y 41) en la última etapa; para tres tarjetas se usa `--layer-split 12,25 --split-device 1,2`.
- Latencia y throughput: no disponibles. Se conoce la concurrencia máxima (`max_par: 1`) y la decodificación especulativa opcional con 7 borradores por bloque, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano del repositorio | Contexto | Hardware | Licencia | Disponible |
|---|---|---|---|---|---|---|
| XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4 | XeWay Native, MXFP4 experts (4,25 bpw) + Q8_0 denso | 215,8 GB (201,0 GiB) | 1.048.576 tokens | Intel Arc (Alchemist/Battlemage) | tencent-hy-license | Sí |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT4 | XeWay Native, AutoRound4 group-128 (4,125 bpw) | 213,5 GB (198,8 GiB) | 1.048.576 tokens | Intel Arc | tencent-hy-license | Sí |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT3 | XeWay Native, AutoRound3 group-128 afín (3,25 bpw) | 197,2 GB (183,7 GiB) | 1.048.576 tokens | Intel Arc | tencent-hy-license | Sí |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT2 | XeWay Native, AutoRound2 group-128 afín (2,25 bpw) | 178,7 GB (166,4 GiB) | 1.048.576 tokens | Intel Arc | tencent-hy-license | Sí |
| intel-ai/Hy4.1-flash-MXFP4-AutoRound | Checkpoint original de Intel (revisión ef8237b5) | No disponible | No disponible | No disponible | No disponible | Sí |
| tencent/Hy4.1-flash | Modelo base sin cuantizar | No disponible | No disponible | No disponible | tencent-hy-license | Sí |

La comparación más directa es con las variantes INT4, INT3 e INT2 del mismo eigente XeWay: MXFP4 ocupa 2,3 GB más que INT4 pero utiliza bloques de 8 con escalas E8M0 y un reagrupado sin pérdida, mientras que INT2 reduce el paquete a 178,7 GB a costa de una cuantización afín de 2,25 bits por peso. No se dispone de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia es tencent-hy-license, una licencia "other" personalizada: es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- El formato es propietario de XeWay (`xeway-native-plain-v1`) y solo funciona con ese motor en Intel Arc; no hay compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- El pack es solo de texto: no incluye torre de visión, por lo que no se puede usar para tareas multimodales.
- Servidor con concurrencia limitada: `max_par: 1`, un solo chat a la vez, lo que lo hace poco adecuado para atención de alto volumen sin instancias adicionales.
- Al no publicarse benchmarks, el rendimiento real en calidad, latencia y throughput es desconocido; las únicas configuraciones medidas son una B70 (prueba de humo) y 3× B70 para el benchmark del drafter en la variante INT2.
- Las configuraciones con menos VRAM, con más tarjetas o con Intel Arc Alchemist no están medidas, por lo que su comportamiento es incierto.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al tratarse de un modelo cuantizado a 4,25 bits en los expertos, puede haber degradación de calidad frente al modelo base que no se ha cuantificado en los datos publicados.
- La tabla Engram ocupa 118,0 GiB en BF16 dentro del fichero; su uso mediante lecturas bajo demanda desde disco puede introducir latencia variable en función del almacenamiento.
- El paquete no publica el número de parámetros totales ni los idiomas soportados, lo que dificulta evaluar el coste estructural y la cobertura lingüística.
- Se requiere mantener las capas objetivo del drafter en la última etapa durante el reparto en varias tarjetas; un reparto incorrecto puede impedir el uso de la decodificación especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Checkpoint cuantizado de Intel: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Variante INT4: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT4
- Variante INT3: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT3
- Variante INT2: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT2
