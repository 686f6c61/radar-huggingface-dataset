# WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD

## Resumen

Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD es una cuantizacion de 2,60 bits por peso (bpw) en formato EXL3 (`mul1`) del modelo denso `meta-models/Muse-Glimmer-1.5-30B`, realizada por el usuario WynnD combinando cuantizacion post-entrenamiento (PTQ) con cuantizacion consciente de la cuantizacion (QAD) en dos GPUs y una re-cuantizacion posterior de las proyecciones de atencion. El objetivo declarado es ejecutar el modelo completo, con su ventana nativa de 1.048.576 tokens, en una unica NVIDIA RTX 3090 de 24 GiB (arquitectura Ampere `sm_86`, tensor parallel 1) utilizando cache KV en FP8 E4M3FN y los embeddings `embed_tokens` sin cuantizar en memoria host mapeada.

El modelo base es un transformer denso de 52 capas con arquitectura hibrida: 39 capas de atencion de ventana deslizante (SWA-2048) con RoPE y 13 capas globales sin posicionamiento (NoPE), con atencion GQA en proporcion 16:1 y un vocabulario de 202.048 tokens. El checkpoint cuantizado depende de la libreria `exllamav3` y se publica bajo licencia Apache 2.0, con soporte declarado unicamente para ingles.

La relevancia de esta ficha es practica: demuestra que un modelo de ~26,5 mil millones de parametros en las capas lineales de texto puede servirse a 38-39 tokens por segundo en una GPU de consumo de hace dos generaciones, manteniendo un contexto efectivo de un millon de tokens y una retencion de probabilidad declarada del 98,34 % en la distribucion del asistente frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido de 52 capas: 39 capas SWA-2048 con RoPE y 13 capas globales NoPE; atencion GQA 16:1 |
| Parametros totales | 6.382.709.120 segun metadatos del Hub; el modelo card desglosa 26.509B en capas lineales de texto, 1.345B en `embed_tokens`, 1.345B en `lm_head` y torre de vision preservada |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; 2.351.104 tokens de cache KV residente en el perfil verificado |
| Tipos de cuantizacion | EXL3 (`mul1` codebook) a 2,5980 bpw de media en lineales de texto; `embed_tokens` en BF16; torre de vision a 6,0 bpw; cache KV en FP8 E4M3FN |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para `exllamav3` (tamano del repositorio: 12,8 GB; checkpoint en disco: 11,9 GiB) |

Desglose de la receta de cuantizacion declarada por el autor:

| Componente | Tasa (`mul1`) | Capas / cantidad | Parametros |
|---|---:|---:|---:|
| `embed_tokens` | BF16 (16 bpw) | 1 | 1.345B |
| `lm_head` | 5,0 bpw | 1 | 1.345B |
| Atencion `k_proj`, `v_proj` | 5,0 bpw | 52 x 2 | 0.177B |
| Atencion `q_proj`, `gate_proj`, `o_proj` (frontera L0/1/50/51 y NoPE globales) | 4,0 bpw | 16 x 3 | 1.309B |
| Atencion `q_proj`, `gate_proj`, `o_proj` (SWA interiores) | 3,5 bpw | 36 x 3 | 2.944B |
| MLP `gate_proj`, `up_proj` (frontera) | 2,5 bpw | 4 x 2 | 1.063B |
| MLP `down_proj` (frontera) | 3,0 bpw | 4 x 1 | 0.532B |
| MLP `gate_proj`, `up_proj` (interiores L2..L49) | 2,0 bpw | 48 x 2 | 12.759B |
| MLP `down_proj` (interiores L2..L49) | 2,5 bpw | 48 x 1 | 6.380B |
| Torre de vision / adaptador / proyeccion | 6,0 bpw | preservada | no disponible |
| Total lineal de texto (417 tensores) | 2,5980 bpw | 52 capas + `lm_head` | 26.509B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que intercala capas de atencion de ventana deslizante de 2.048 tokens con capas globales sin RoPE (NoPE), distribuidas de forma periodica (`L%4==3`), con atencion de cabezas agrupadas en proporcion 16:1 y un vocabulario de 202.048 entradas. Esta combinacion permite atender ventanas largas sin coste cuadratico en todas las capas, lo que explica que el autor documente ventanas SWA de 2.048 tokens dentro de documentos de 4.096 tokens en su protocolo de evaluacion de divergencia KL.

El proceso de cuantizacion parte de una calibracion PTQ con 256 documentos nativos intactos de 4.096 tokens (1.048.576 tokens activos, sin filas aleatorias de vocabulario y sin solapamiento con los paneles de evaluacion). Se compararon dos variantes: la v1, con `down_proj` a 2,5/3,0 bpw y `--out_scales auto`, supero a la v2 en todas las metricas (SQNR medio 26,49 dB frente a 26,00 dB; KLD de todos los tokens 0,13234 frente a 0,13764, un 3,9 % mejor; KLD del asistente 0,02067 frente a 0,02307, un 10,4 % mejor). Sobre esa base se aplico QAD con dos NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GiB en DDP de 2 GPUs, con cache de los 128 logits del profesor, y finalmente una re-cuantizacion de las 260 proyecciones de atencion usando hessianos obtenidos tras el QAD con 64 secuencias. Ademas se auditaron las 1.038.336 columnas MLP de las 52 capas del modelo BF16, sin encontrar columnas exactamente nulas ni casi nulas (menor que 1e-4).

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento configurable (`reasoning_effort=low` en el perfil de servicio verificado).
- Razonamiento de multiples pasos: el autor reporta el uso de etiquetas think en el formato del modelo base, aunque no se detalla el esquema exacto de prompts.
- Procesamiento de contexto muy largo: ventana nativa de 1.048.576 tokens, con pruebas de recuperacion exacta de tipo needle a 61.390 tokens de prompt (30 veces la ventana SWA de 2.048).
- Capacidades de vision declaradas en el modelo card: la torre de vision, el adaptador y la proyeccion se preservan a 6,0 bpw, aunque no se describen tareas de vision concretas evaluadas.
- Resolucion de problemas cientificos de nivel avanzado (GPQA Diamond) y tareas de contexto masivo (prueba Estonia de 133K tokens y LAVD).
- Ejecucion en un solo dispositivo (TP=1) con un formato especifico para ExLlamaV3 y perfil de servicio Flare para `ga102`.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Analisis de documentacion tecnica extensa: lectura de manuales, normativas o repositorios completos que superen los 100.000 tokens en una sola pasada, aprovechando la ventana de 1M y la prueba de recuperacion exacta registrada a 61.390 tokens de prompt.
- Razonamiento cientifico asistido: el resultado declarado de 88,38 % en GPQA Diamond (175/198 exactos) lo hace adecuado como asistente para preguntas de fisica, quimica y biologia de posgrado en entornos de investigacion privados, siempre que se ejecute en local por su bajo coste de hardware.
- Revision de codigo y bases de codigo: con el modelo cargado en una RTX 3090, se pueden pasar arboles de proyecto y diffs largos a 38 tok/s de decodificacion y 692 tok/s de prefill; la ventaja es el coste por token nulo tras la inversión en GPU.
- Analisis de contratos y expedientes legales: la combinacion de 1M de contexto y 2,35 millones de tokens de cache KV residente permite mantener varias sesiones documentales simultaneas (373 slots de instantanea segun el autor), util para despachos que procesan expedientes comparables.
- Evaluacion de recuperacion de informacion sobre corpus largos: las pruebas Estonia (30/30 pasa, sin distractores) y LAVD (10/10 exactas, promedio 12.408 tokens) indican que el modelo es util como evaluador de sistemas RAG con contexto muy extenso.
- Servicio de generacion en GPU de consumo: despliegue en un equipo con RTX 3090 de 24 GiB, con 12,8 s de arranque en frio y 39 tok/s en decodificacion corta, adecuado para prototipos, demos internas o entornos de desarrollo sin acceso a A100/H100.
- Extraccion estructurada y resumen de informes tecnicos de gran longitud que no caben en un modelo de 32K o 128K tokens, gracias a que la ventana completa reside en la cache KV del dispositivo.
- Búsqueda de patrones y verificacion de coherencia en corpus de 130K a 1M tokens, con el apoyo de la telemetria QAD publicada por el autor para medir degradacion por cuantizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el modelo card:

| Prueba | Resultado | Detalles |
|---|---|---|
| GPQA Diamond | 88,38 % (175/198 exactos, 19 fallos, 4 truncados) | `max_tokens=65.536`, `temp=1.0`, `top_p=0.95`, `seed=42+i`, media 8.996 tokens por respuesta |
| Estonia (contexto de 133K) | 30/30 (100 % de aprobados, 0 distractores, 0 truncados) | Media 2.328 tokens por respuesta |
| LAVD | 10/10 (100 % exactos, 0 fallos, 0 truncados) | Media 12.408 tokens por respuesta |

Metricas de fidelidad de la cuantizacion frente al BF16 (protocolo IEEE-754 FP64, 64 documentos, 262.080 tokens, `allow_tf32=False`, `lm_head` en FP32):

| Metrica | Este modelo (QAD) | PTQ 2,60 bpw | Diferencia |
|---|---:|---:|---:|
| KLD de todos los tokens | 0,10773 nats | 0,13234 nats | -18,6 % |
| KLD del asistente (dominio igual) | 0,01675 nats | 0,02067 nats | -19,0 % |
| KLD del asistente (ponderado por token) | 0,01564 nats | 0,01984 nats | -21,2 % |
| KLD de respuesta final | 0,01066 nats | no disponible | -19,7 % |
| KLD de razonamiento (think) | 0,01797 nats | no disponible | -17,8 % |
| KLD en tokens duros (`H >= 1,0 nats`) | 0,03704 nats | 0,04748 nats | -22,0 % |
| Cuantil p99 de la cola | 2,099 | 2,745 | -23,5 % |
| Cuantil p99.9 de la cola | 4,691 | 7,152 | -34,4 % |

Retencion declarada: 98,34 % de probabilidad y 95,89 % de acuerdo Asst Top-1. La re-cuantizacion posterior de las 260 proyecciones de atencion anade solo 0,00065 nats de KLD del asistente (0,01908 a 0,01972) y 0,00149 nats en todos los tokens (0,11296 a 0,11445). El autor tambien audito el SQNR del `lm_head` en 46,30 dB y verifico la ausencia de columnas MLP muertas en las 52 capas.

Mediciones de servicio en RTX 3090 (perfil `ga102-tp1`):

| Metrica | Valor |
|---|---|
| Pesos en GPU | 8,53 GiB |
| `embed_tokens` en RAM host mapeada | 2,50 GiB |
| Cache KV FP8 E4M3FN | 14,7 GiB |
| Tokens KV residentes | 2.351.104 |
| Slots de instantanea compartidos | 373 |
| Arranque en frio | 12,8 s |
| Decodificacion corta | 39,0 tok/s |
| Decodificacion a 8K (prefill 739 tok/s) | 38,3 tok/s |
| Decodificacion a 61.390 tokens (prefill 692 tok/s) | 38,2 tok/s |
| Throughput agregado a concurrencia 2 | 46,9-58,6 tok/s |

No se han publicado resultados de benchmarks comparativos con terceros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,53 GiB para pesos cuantizados y 14,7 GiB para la cache KV FP8 en el perfil de servicio verificado, lo que suma unos 23,2 GiB residentes en GPU; ademas, 2,50 GiB de `embed_tokens` en BF16 en RAM host mapeada.
- Espacio en disco: 12,8 GB de repositorio y 11,9 GiB de checkpoint segun el autor.
- GPU recomendada para el perfil verificado: NVIDIA RTX 3090 de 24 GiB (`sm_86`) con tensor parallel 1. El perfil depende de kernels Ampere para la cache KV FP8 E4M3FN y del nucleo Flare `WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102`.
- Caben en GPU de consumo: si, en la RTX 3090; el modelo card no detalla experiencias en otras tarjetas como RTX 4090 o RTX 5090, y el perfil esta especificamente calibrado para `ga102`.
- Herramientas de cuantizacion: el autor utilizo 2X NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GiB en DDP para el QAD.
- Opciones de despliegue: ExLlamaV3 (libreria `exllamav3`); vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: 39,0 tok/s en decodificacion corta, 38,3 tok/s a 8K de contexto, 38,2 tok/s a 61.390 tokens de prompt, 692-739 tok/s de prefill y 12,8 s de arranque en frio; a concurrencia 2, entre 46,9 y 58,6 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|---|
| WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD (este) | 26.509B en lineales de texto; 6.382.709.120 en metadatos | 1.048.576 | EXL3 `mul1` 2,5980 bpw + KV FP8 | Apache 2.0 | Hugging Face, 153 descargas, 1 like | GPQA Diamond 88,38 %; KLD Asst 0,01675 nats |
| WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102 | Mismo modelo base | 1.048.576 | EXL3 `mul1` con perfil de servicio Flare | Apache 2.0 | Hugging Face | Perfil verificado en RTX 3090 a 38-39 tok/s |
| PTQ 2,60 bpw de Muse-Glimmer-1.5-30B | Mismo modelo base | 1.048.576 | EXL3 `mul1`, sin QAD | Apache 2.0 | Referencia interna del modelo card | KLD Asst 0,02067 nats; 98,34 % de retencion frente a 0,01675 nats del QAD |
| Alternativas de otros laboratorios | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros no puede completarse con la informacion proporcionada: solo se dispone de datos comparativos frente a la variante PTQ del mismo modelo base y frente al checkpoint FLARE para `ga102`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se describe una evaluacion de alucinacion; el modelo puntua alto en GPQA Diamond, pero la cuantizacion a 2,6 bpw puede degradar tareas no medidas en el panel de calibracion.
- Limitacion de idioma: soporta unicamente ingles (`en`); no hay datos de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero el modelo card no aclara si la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` anade condiciones adicionales; conviene revisar la licencia del modelo base antes de produccion.
- Dependencia de hardware: el perfil verificado depende de la arquitectura Ampere (`sm_86`) y de la cache KV FP8 E4M3FN; en otras GPU el comportamiento de VRAM y velocidad puede variar.
- Dependencia de software: el formato requiere `exllamav3`, libreria menos extendida que llama.cpp o vLLM; no se ofrece soporte GGUF.
- Metadatos inconsistentes: el Hub declara 6.382.709.120 parametros, mientras el modelo card detalla decenas de miles de millones en las capas lineales de texto y embeddings; hay que tratar las cifras de parametros con cautela.
- Riesgo de la cuantizacion de 2 bits en MLP: las capas interiores `gate_proj` y `up_proj` se cuantizan a 2,0 bpw y `down_proj` a 2,5 bpw; aunque el autor presenta metricas de fidelidad, este rango es especialmente sensible en tareas fuera de la distribucion de calibracion.
- Carga de trabajo de la vision: la torre de vision se preserva a 6,0 bpw, pero no se publican resultados de tareas multimodales que acrediten su calidad.
- Mediciones del autor: todos los resultados de velocidad, tarea y KLD proceden de la model card del cuantizador y no de una evaluacion independiente.
- Modo de razonamiento: el servicio verificado usa `reasoning_effort=low`; no se detalla el comportamiento ni el coste de otros niveles.

## Enlaces

- Modelo cuantizado: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil de servicio Flare para `ga102`: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102
- Archivo de telemetria QAD: https://qad.wynndrahorad.com/muse-glimmer/
- Pagina de descargas del repositorio: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD/tree/main
