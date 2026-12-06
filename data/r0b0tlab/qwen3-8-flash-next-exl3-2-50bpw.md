# r0b0tlab/Qwen3.8-Flash-Next-EXL3-2.50bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-2.50bpw es una cuantización de tipo EXL3 (ExLlamaV3) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario r0b0tlab. El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) de 125B parámetros totales con 6B activos, al que se suman 51B parámetros de una tabla de embeddings n-gram. Esta versión comprime los pesos a 2,50 bits por peso (bpw) en los expertos enrutados y el decoder, manteniendo el tower de visión a 6 bpw, la cabeza MTP a 4 bpw y la tabla n-gram a 3 bpw.

El objetivo declarado es ejecutar el modelo a su contexto nativo completo de 262.144 tokens en una única RTX 3090 de 24 GB, usando offload de expertos MoE a CPU y streaming de la tabla n-gram desde NVMe. La conversión se realizó con ExLlamaV3 v1.5.0 en una sola pasada con el comando `convert.py -b 2.50 -mb 4 -vb 6 -hq -ngb 3`.

Es relevante porque demuestra que un modelo MoE multimodal de escala 125B puede servirse en hardware consumer de gama alta con cuantización agresiva, decodificación especulativa (MTP) y gestión híbrida de memoria, a costa de requerir 59 GB de RAM de sistema y 61 GiB de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capas de atención completa y capas de atención lineal (GDN), cabeza MTP y tower de visión |
| Parametros totales | 22.269.378.048 (según safetensors); la model card del autor indica 125B totales, 6B activos y 51B adicionales de tabla n-gram |
| Parametros activos | 6B (MoE, según model card) |
| Longitud de contexto | 262.144 tokens (contexto nativo) |
| Tipos de cuantizacion | EXL3: 2,50 bpw expertos y decoder; 6 bpw tower de visión; 4 bpw cabeza MTP; 3 bpw tabla n-gram; caché KV validada a 3 bits (cq3) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (6 shards, 41,5 GiB) + tabla n-gram (18,5 GiB); librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con arquitectura híbrida: 12 capas de atención completa y 36 capas de atención lineal (GDN, estado recurrente de 48 cabezas de valor de 128×128 en fp32). Incluye una cabeza MTP (multi-token prediction) para decodificación especulativa y un tower de visión, lo que habilita el pipeline image-text-to-text. La tabla n-gram de 51B parámetros actúa como componente adicional de modelado de lenguaje.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO, ya que la información proporcionada solo cubre el proceso de cuantización. La innovación técnica destacable de esta ficha es el pipeline de cuantización: una sola pasada con módulos de atención y compartidos a mayor precisión (`-hq`), offload de la cola de expertos MoE a CPU (tail de 320 o 384 expertos de 512 × 48 capas) y streaming de la tabla n-gram desde disco sin asignación de RAM.

## Capacidades

- Generación de texto y razonamiento multi-paso (evaluado en hard_reasoning con 20/20).
- Generación de código (evaluado en HumanEval con 40/40).
- Razonamiento matemático (evaluado en GSM8K con 79/80).
- Seguimiento de instrucciones (evaluado en IFEval con 34/39).
- Procesamiento de imagen y texto (pipeline image-text-to-text, tower de visión intacto a 6 bpw).
- Contexto largo: recuperación de agujas en 262.080 tokens (NIAH con 2 y 3 agujas, PASS).
- Decodificación especulativa mediante cabeza MTP (aceptación media de 4,06 en GSM8K greedy y 1,84 a 175k de profundidad).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: el contexto nativo de 262.144 tokens permite procesar contratos, informes o bases de código completas sin fragmentación, con recuperación verificada en NIAH a 262.080 tokens.
- Asistente de código en estación de trabajo local: con HumanEval al 100 % en el kit de evaluación, puede integrarse en flujos de revisión y generación de código sobre una RTX 3090, sin depender de API externa.
- Razonamiento matemático y verificación de cálculos: GSM8K al 98,75 % y hard_reasoning al 100 % lo hacen adecuado para tutoría técnica o validación de pipelines de datos numéricos.
- Procesamiento multimodal de capturas y diagramas: el tower de visión a 6 bpw permite extraer información de imágenes junto a texto, útil en digitalización de documentación técnica.
- Evaluación de seguimiento de instrucciones en producción: IFEval al 87,18 % permite usarlo en tareas de formateo y transformación estructurada, con la cautela del límite de 8.192 tokens observado en una fila.
- Despliegue en hardware consumer para prototipado: el contenedor `ghcr.io/r0b0tlab/qwen38-flash-next-exl3:2.50bpw` permite levantar el modelo con `docker run --gpus all` en una máquina con RTX 3090 y 59 GB de RAM.
- Investigación sobre cuantización extrema: sirve como referencia reproducible para estudiar el impacto de 2,50 bpw en un MoE de 125B con offload a CPU y streaming desde NVMe.

## Benchmarks y rendimiento

Resultados del kit Q200v2 (180 filas) en una RTX 3090:

| Benchmark | Resultado |
|---|---|
| GSM8K | 79/80 — 98,75 % |
| Hard reasoning | 20/20 — 100 % |
| HumanEval | 40/40 — 100 % |
| IFEval | 34/39 — 87,18 % (+1 divulgado por techo de contexto) |
| Calidad global | 173 correctas / 6 incorrectas / 1 sin calificar |

Rendimiento de servicio:

| Métrica | Valor |
|---|---|
| Decode con MTP activado (mcs 320) | 38,6 tok/s |
| Decode con MTP desactivado | 27,8 tok/s (+39 % con MTP) |
| TTFT con prompt de 256 tokens | 1,9 s |
| Aceptación MTP en GSM8K greedy | 4,06 |
| Aceptación MTP a 175k de profundidad | 1,84 |
| Prefill con prompt de 175.000 tokens | 664 tok/s |
| Decode a 175k de profundidad | 20,9 tok/s |
| Throughput end-to-end Q200v2 (n=180) | media 51,2 / p50 51,7 / agregado 52,0 tok/s |
| NIAH 262.080 tokens, 2 agujas | PASS |
| NIAH 262.080 tokens, 3 agujas | PASS |

## Requisitos de hardware

- VRAM: 20,0 GB cargados y 20,7 GB de pico con contexto completo de 262.144 tokens (caché cq3, `-mcs 384`); 21,3 GB cargados y 22,4 GB de pico en preset de contexto corto (`-mcs 320`). Ambos presets mantienen al menos 1,6 GiB libres sobre los 24 GB de la tarjeta.
- RAM de sistema: 59 GB. Cola de expertos en CPU de aproximadamente 22 GiB (`-mcs 320`) o 26,5 GiB (`-mcs 384`), más unos 2 GiB de anillos de workers. Mínimo de MemAvailable medido durante la evaluación: 23,6 GiB.
- Disco: 41,5 GiB de pesos cuantizados en 6 shards más 18,5 GiB de tabla n-gram (61 GiB totales). La imagen de contenedor ocupa 19,5 GB en disco (6,8 GB comprimidos). Para la conversión desde BF16 se necesitan unos 468 GiB libres en pico (fuente de 335,3 GiB en 131 shards).
- Caché KV a 262.144 tokens (12 capas de atención completa): 6,00 GiB en fp16, 3,00 GiB en 8 bits, 2,25 GiB en 6 bits, 1,50 GiB en 4 bits y 1,13 GiB en 3 bits (cq3, ajuste validado).
- Estado recurrente GDN (36 capas de atención lineal): aproximadamente 0,11 GiB por fila de historial en las 36 capas; unos 0,45 GiB con la ventana de verificación MTP de 4 filas.
- GPU recomendadas: RTX 3090 de 24 GB es el objetivo validado. Para otras GPU no hay datos en la información proporcionada.
- Cabe en GPU consumer: sí, en RTX 3090 con 59 GB de RAM de sistema y streaming de la tabla n-gram desde NVMe.
- Opciones de despliegue: ExLlamaV3 v1.5.0 con soporte de offload de expertos MoE a CPU, mediante `examples/chat.py`, y contenedor Docker `ghcr.io/r0b0tlab/qwen38-flash-next-exl3:2.50bpw`.
- Telemetría medida (fase Q200v2, 1.024 muestras en 2.078 s): potencia media 193 W y máxima 271 W; temperatura media 47,6 °C y máxima 56 °C; reloj medio 1.814 MHz y máximo 1.980 MHz; VRAM en uso media 20,4 GiB y máxima 20,5 GiB. Sin throttling térmico, solo entradas de límite de potencia por software.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, esta ficha se diferencia de una cuantización GGUF convencional por usar EXL3 con offload de expertos, cabeza MTP y streaming de tabla n-gram, orientada específicamente a una RTX 3090. Cualquier comparación con otros modelos de la familia Qwen o con cuantizaciones alternativas del mismo modelo base requeriría datos que no están disponibles.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo base no están documentados en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- El límite de contexto efectivo en tareas de seguimiento de instrucciones puede ser menor que el nativo: una fila de IFEval (`ifeval-023`) quedó divulgada en el techo de 8.192 tokens.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- La licencia qwen-community-1.0 (etiquetada como "other") impone condiciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- Requiere 59 GB de RAM de sistema además de la GPU, lo que excluye muchos equipos de escritorio convencionales.
- Depende de streaming de la tabla n-gram desde NVMe; un almacenamiento lento degradará el rendimiento.
- El rendimiento medido corresponde a una única RTX 3090 con una secuencia; el throughput con concurrencia no está documentado.
- La cuantización a 2,50 bpw puede degradar capacidades no cubiertas por el kit Q200v2; no hay evaluación de tool calling, agentes ni multimodalidad más allá de la preservación del tower de visión.
- El número de parámetros reportado por safetensors (22,27B) no coincide con los 125B indicados en la model card; conviene verificar la composición real de los pesos antes de planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/Qwen3.8-Flash-Next-EXL3-2.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio con métricas, harnesses y JSON en bruto: https://github.com/r0b0tlab/qwen38-flashnext-exl3
- Contenedor: ghcr.io/r0b0tlab/qwen38-flash-next-exl3:2.50bpw
- Paper, blog o demo adicionales: no disponible
