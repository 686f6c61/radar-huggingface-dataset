# WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD

## Resumen

Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD es una cuantizacion post-entrenamiento (PTQ) cuantizada por WynnD del modelo denso `meta-models/Muse-Glimmer-1.5-30B` de Meta, distribuida en formato EXL3 (`exllamav3`) a 2,60 bits por peso. El objetivo declarado es ejecutar un modelo de 30.000 millones de parametros con ventana de contexto nativa de 1.048.576 tokens en una unica GPU de consumo de 24 GiB (RTX 3090, `sm_86`, TP=1), algo que el checkpoint en BF16 no permite.

La cuantizacion combina PTQ con destilacion cuantizada (QAD, *quantization-aware distillation*) sobre 12,0 millones de tokens y una re-cuantizacion posterior de las proyecciones de atencion. El resultado se empaqueta en 8,02 GiB de pesos lineales cuantizados, con `embed_tokens` en BF16 mapeado en RAM del host y cache KV en FP8 E4M3FN de Ampere, lo que deja espacio para 2.351.104 tokens de KV residentes segun el autor.

Es relevante para desarrolladores porque demuestra, con mediciones de divergencia KL en precision FP64 y perfil de servicio real sobre una RTX 3090, que una ventana de 1M tokens puede servirse en hardware consumer a ~38 tok/s con conmutacion de contexto compartida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido de 52 capas: 39 capas SWA-2048 con RoPE + 13 capas Global NoPE; GQA 16:1; `vocab_size=202.048` |
| Parametros totales | 30B (el checkpoint cuantizado contiene 26,509B en pesos lineales de texto + `embed_tokens` BF16 de 1,345B + torre de vision; los metadatos del Hub reportan 6.382.709.120 pesos almacenados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (1M); SWA-2048 en 39 capas, atencion global en 13 |
| Tipos de cuantizacion | EXL3 2,5980 bpw de media en pesos lineales (tabla por componente: 2,0 / 2,5 / 3,0 / 3,5 / 4,0 / 5,0 / 6,0 bpw y BF16 16 bpw en `embed_tokens`), codebook `mul1`; cache KV FP8 E4M3FN |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 quantizado sobre `safetensors` (libreria `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas que alterna dos tipos de atencion: 39 capas con sliding window attention de 2.048 tokens y RoPE, y 13 capas de atencion global sin codificacion posicional (NoPE), situadas en las posiciones cuyo indice cumple `L%4==3`. Usa group query attention con proporcion 16:1 y un vocabulario de 202.048 entradas. El checkpoint incluye ademas una torre de vision con adaptador y proyeccion, conservada a 6,0 bpw en esta cuantizacion.

La cuantizacion se realizo en tres fases. Primero, un PTQ calibrado con 256 documentos nativos intactos de 4.096 tokens (1.048.576 tokens activos, sin filas aleatorias del vocabulario ni solapamiento con los paneles de evaluacion). Segundo, QAD con 2 GPU RTX PRO 6000 Blackwell Max-Q en DDP: se cachearon las 128 logits mas altas del profesor mas la masa de cola exacta en FP32 (KL dispersa de 129 buckets) sobre 12,0 millones de tokens (5.699 documentos). Tercero, re-cuantizacion de las 260 proyecciones de atencion con hessianos calculados sobre 64 secuencias posteriores al QAD.

Se preservan en BF16 la tabla `embed_tokens` (1,345B de parametros, mapeada en RAM del host en GPU de 24 GiB) y la torre de vision a 6,0 bpw. Las matrices MLP interiores (`gate_proj`/`up_proj` de las capas 2 a 49) son las mas agresivas, a 2,0 bpw, mientras que las capas frontera (0, 1, 50, 51) y las globales NoPE se protegen a 2,5-4,0 bpw. El `lm_head` se empaqueta a 5,0 bpw rellenando 202.048 a 202.112 filas para ajustar a las tiles EXL3 de 128 columnas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con pipeline `text-generation`.
- Razonamiento con modo de pensamiento y esfuerzo configurable (`reasoning_effort`, p. ej. `low`), visible en las etiquetas think del model card.
- Contexto largo real de hasta 1.048.576 tokens: el autor verifico recuperacion exacta tipo *needle-in-haystack* con 61.390 tokens de prompt, 30 veces por encima de la ventana SWA-2048.
- Capacidad multimodal: el checkpoint conserva torre de vision, adaptador y proyeccion a 6,0 bpw (no se documentan evaluaciones especificas de vision en esta cuantizacion).
- Copia de contexto eficiente en servidor: 373 slots de snapshot compartidos sobre 2.351.104 tokens de KV residentes.
- Codigo y matematicas: el modelo base esta orientado a tareas de ese ambito, aunque esta cuantizacion no tiene benchmarks de tarea ejecutados (solo KLD y *serving*).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica; el modo de razonamiento y el contexto largo habilitan flujos multi-paso, sin evidencia medida.

## Casos de uso

- Analisis de repositorios y documentos extensos en una sola pasada: con 1.048.576 tokens de contexto nativo y recuperacion exacta verificada a 61.390 tokens, se pueden cargar corpus completos (actas, libros de codigo, expedientes) sin troceado ni RAG en un servidor de una unica RTX 3090.
- Servidor de chat de baja concurrencia en hardware consumer: el perfil verificado en RTX 3090 (TP=1) da 38,2-39,0 tok/s en decodificacion y 46,9-58,6 tok/s agregados con concurrencia 2, adecuado para asistentes personales o equipos pequenos.
- Referencia para investigacion en cuantizacion: la ficha incluye recetas completas por componente, comparativa PTQ v1 vs v2 y KLD en FP64, por lo que sirve como linea base reproducible para estudiar QAD frente a PTQ en modelos de ~30B.
- Evaluacion de arquitecturas hibridas SWA/NoPE: al conservar intactas la ventana SWA-2048 y las capas Global NoPE, permite medir el impacto de la cuantizacion en modelos con atencion mixta sin reentrenar.
- Procesado offline de documentos regulatorios o legales en ingles: un solo arranque en frio de 12,8 s y 373 slots de snapshot permiten atender lotes de consultas sobre documentos largos reutilizando estado KV compartido.
- Prototipado de razonamiento de bajo coste: con `reasoning_effort=low` y ~38 tok/s, el modelo es util para pipelines de generacion de cadenas de pensamiento acotadas o clasificacion con justificacion en entornos con una sola GPU de 24 GiB.
- Evaluacion comparativa de cuantizadores: los datos de KLD por dominio (Asistente, Respuesta, Think) y por cuantil de cola (p90, p99, p99.9) permiten contrastar herramientas como EXL3 frente a GGUF o AWQ en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (GPQA-Diamond, LiveCodeBench, MMLU, HumanEval, GSM8K) en la informacion disponible; el autor indica explicitamente que aun no se han ejecutado en este checkpoint. Los datos medidos disponibles son de divergencia KL (FP64, IEEE-754, `allow_tf32=False`, 64 documentos / 262.080 tokens fuera de dominio):

| Metrica (KLD en nats) | PTQ 2,60 bpw | QAD + re-cuant. atencion | Variacion |
|---|---:|---:|---:|
| Asistente (dominio igual) | 0,02067 | 0,01675 | -19,0 % |
| Asistente (ponderado por token) | 0,01984 | 0,01564 | -21,2 % |
| Respuesta final | no disponible | 0,01066 | -19,7 % frente a PTQ |
| Think | no disponible | 0,01797 | -17,8 % frente a PTQ |
| Asistente tokens dificiles (`H >= 1,0`) | 0,04748 | 0,03704 | -22,0 % |
| Todos los tokens | 0,13234 | 0,10773 | -18,6 % |
| Cuantil p90 | 0,182 | 0,158 | -13,2 % |
| Cuantil p99 | 2,745 | 2,099 | -23,5 % |
| Cuantil p99.9 | 7,152 | 4,691 | -34,4 % |

Datos de retencion: 98,34 % de retencion de probabilidad y 95,89 % de acuerdo Top-1 en tokens de asistente; 98,94 % de retencion en respuesta final; 87,46 % de Top-1 en tokens dificiles (+1,55 pp sobre PTQ). Coste de la re-cuantizacion posterior de todas las proyecciones de atencion: +0,00065 nats en asistente y +0,00149 nats en todos los tokens.

| Rendimiento en RTX 3090 (sm_86, TP=1) | Valor |
|---|---:|
| Memoria de pesos en GPU | 8,53 GiB |
| `embed_tokens` BF16 en RAM del host | 2,50 GiB |
| Cache KV FP8 E4M3FN | 14,7 GiB |
| Tokens KV residentes | 2.351.104 (373 slots compartidos) |
| Arranque en frio | 12,8 s |
| Velocidad de decodificacion (short / 8K / 61.390 tokens) | 39,0 / 38,3 / 38,2 tok/s |
| Prefill a 8K / a 61.390 tokens | 739 / 692 tok/s |
| Agregado con concurrencia 2 | 46,9-58,6 tok/s |

SQNR medio de la cuantizacion: 26,49 dB (PTQ v1) frente a 26,00 dB (PTQ v2); RFN medio 0,05355 frente a 0,05628. Verificacion de neuronas muertas en las 52 capas del modelo BF16: 0 columnas MLP exactamente nulas y 0 por debajo de 1e-4 de las 1.038.336 auditadas.

## Requisitos de hardware

- VRAM estimada: 8,53 GiB para pesos en GPU mas 14,7 GiB de cache KV FP8 a contexto maximo (2.351.104 tokens residentes). Con contexto corto el consumo de KV baja drasticamente, por lo que cabe holgadamente en cualquier GPU de 16 GiB o superior.
- RAM del host: se recomienda al menos 3-4 GiB adicionales para `embed_tokens` BF16 mapeado (2,50 GiB) y el runtime.
- GPU recomendadas: NVIDIA RTX 3090 (24 GiB, `sm_86`, perfil verificado TP=1); cualquier Ampere o posterior con soporte de FP8 E4M3FN para la cache KV. El autor empaqueta un core especifico `ga102-tp1` (`FLARE-ga102`).
- GPU de consumo: si, cabe en una RTX 3090 de 24 GiB. El requisito de FP8 KV lo hace dependiente de arquitectura Ampere o superior.
- Opciones de despliegue: `exllamav3` es la libreria nativa del checkpoint. Otros motores (vLLM, llama.cpp, Ollama, TGI) no soportan el formato EXL3 y no estan disponibles para estos pesos.
- Latencia y throughput: 39,0 tok/s en decodificacion corta y 38,2 tok/s con 61.390 tokens de prompt; 739 y 692 tok/s de prefill; 46,9-58,6 tok/s agregados con concurrencia 2; arranque en frio de 12,8 s.
- Entrenamiento/cuantizacion del checkpoint: se realizo con 2 GPU RTX PRO 6000 Blackwell Max-Q de 96 GiB en DDP, no reproducible en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Motores | Datos de rendimiento |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD (este) | 30B densos (26,509B lineales cuantizados) | 1.048.576 | EXL3 2,598 bpw | Apache 2.0 | exllamav3 | KLD 0,01675 nats; 38,2 tok/s en RTX 3090 a 61K tokens |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B densos | 1.048.576 | BF16 safetensors | Apache 2.0 | no disponible | Referencia de precision para los KLD |
| Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102 | 30B densos | 1.048.576 | EXL3, core optimizado ga102-tp1 | Apache 2.0 | exllamav3 | Perfil de servicio en RTX 3090 del autor |
| Cuantizaciones GGUF/AWQ/GPTQ de modelos 30B de la misma categoria | no disponible | no disponible | GGUF / AWQ / GPTQ | no disponible | llama.cpp, vLLM | no disponible |

No hay en la informacion proporcionada comparativa frente a otros modelos de terceros de ~30B con ventana de 1M tokens (por ejemplo, familias tipo Qwen o Llama con contexto extendido); no disponible.

## Limitaciones y advertencias

- Solo ingles: el campo `language` del repositorio declara `en`, y no se documenta soporte multilingue. No usar en produccion en castellano sin evaluacion previa.
- Ausencia de benchmarks de tarea: GPQA-Diamond y LiveCodeBench no se han ejecutado; el autor solo ha medido KLD en FP64 y serving/needle-in-haystack. No hay evidencia publicada de calidad en codigo, matematicas o razonamiento.
- Riesgo de alucinacion: la cuantizacion agresiva de las MLP interiores a 2,0 bpw degrada la distribucion de tokens (KLD global 0,10773 nats); el modo de razonamiento con etiquetas think debe validarse en el dominio de negocio antes de desplegar.
- Perdida de precision acotada pero real: 95,89 % de acuerdo Top-1 en asistente implica que ~4 de cada 100 tokens de asistente difieren del modelo BF16; los p99.9 residuales (4,691 nats) indican colas de tokens raras mas divergentes.
- Restriccion de motor: los pesos EXL3 solo corren con `exllamav3`; no son portables a llama.cpp, Ollama, TGI ni vLLM. Esto condiciona el stack de inferencia.
- Requisito de hardware especifico: la cache KV en FP8 E4M3FN requiere GPU Ampere o posterior; en GPU sin FP8 la ventana de 1M tokens no es viable con 24 GiB. Ademas necesita RAM del host para `embed_tokens`.
- Rendimiento verificado en un solo hardware (RTX 3090 `sm_86`, TP=1); las cifras de tok/s no se trasladan automaticamente a otras GPU.
- Licencia Apache 2.0 permite uso comercial, pero ninguna evaluacion de calidad de tarea avala el uso en produccion critic.
- Contiene torre de vision a 6,0 bpw sin evaluacion documentada de percepcion visual.
- Populares limitados del repositorio (7 descargas, 1 like en el momento de la consulta): madurez y soporte comunitario muy reducidos frente al modelo base de Meta, con una unica revision publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Core FLARE ga102 para RTX 3090: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102
- Archivo de telemetria QAD en vivo: https://qad.wynndrahorad.com/muse-glimmer/
