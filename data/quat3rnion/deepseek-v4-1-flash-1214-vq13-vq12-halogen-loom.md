# Quat3rnion/DeepSeek-V4.1-Flash-1214-VQ13-VQ12-Halogen-Loom

## Resumen

DeepSeek-V4.1-Flash-1214-VQ13-VQ12-Halogen-Loom es un repositorio de pesos cuantizados en precisión mixta derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT) y calibrado a partir de `Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF` (MIT), publicado por el usuario Quat3rnion. No es un checkpoint de Transformers ni un GGUF estándar: es un paquete de pesos preparado específicamente para el runtime Halogen Loom 0.3.0 del proyecto `peonist-ai/textiles`, orientado a AMD Strix Halo (`gfx1151`, Radeon 8060S, 128 GiB de RAM unificada).

El modelo subyacente es un transformer MoE con 384 expertos enrutados por capa, atención con MLA (Multi-head Latent Attention), tablas Engram respaldadas en disco y un borrador especulativo nativo DSpark de 3 torres y 5 tokens. El repositorio aplica una mezcla de cuantizaciones: Q4_K para embeddings y LM head, FP8_32X32/BF16/F32 en capas densas, y cuantización vectorial VQ13-INT8 (capas 0–13) y VQ12 (capas 14–39) en los expertos enrutados.

Su relevancia es acotada pero concreta: demuestra un esquema de compresión agresivo que reduce un modelo MoE de gran tamaño a unos 105,3 GiB residentes en RAM (frente a 295 GiB en disco), permitiendo inferencia local con decodificación especulativa en una APU de consumo con memoria unificada. El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), routers, expertos compartidos, HC4, DSpark (borrador especulativo) y tablas Engram |
| Parametros totales | No disponible (384 expertos por capa en capas enrutadas, sin cifra agregada publicada) |
| Parametros activos | No disponible |
| Longitud de contexto | Al menos 16.075 tokens verificados con NIAH PASS; máximo no disponible |
| Tipos de cuantizacion | VQ13-INT8 (capas 0–13), VQ12 (capas 14–39), Q4_K, FP8_32X32, BF16, F32, F16 para ganancias de fila |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `parameter/*.safetensors` (formato propio de Halogen Loom, no Transformers ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture-of-Experts con atención MLA y 384 expertos enrutados por capa en las capas 0–39. El empaquetado de Loom divide los pesos en ficheros safetensors especializados: `io.safetensors` (712 MiB) con embeddings Q4_K, LM head y metadatos de hash de Engram; `dense.safetensors` (3,9 GiB) con atención, expertos compartidos, HC4 y routers en Q4_K/FP8_32X32/BF16/F32; dos ficheros `routed_1mad13_*` (2 × 19 GiB) para las capas 0–13 con VQ13-INT8 sobre un codebook compartido de 8192×8 e índices de 13 bits en flujo dividido; y dos ficheros `routed_vq12_*` (2 × 31 GiB) para las capas 14–39 con codebook VQ12 de 4096×8 F16 e índices de 12 bits. Las ganancias de fila se almacenan en F16.

El paquete incluye además `mtp.safetensors` (2,9 GiB), que implementa el borrador especulativo nativo DSpark de 3 torres y 5 tokens con 128 expertos top-3 en VQ12, capa densa FP8_32X32 y una cabeza Markov de rango 256. Las tablas Engram (`engram_1.safetensors` y `engram_14.safetensors`, 2 × 94,4 GiB) son de acceso indirecto a fichero y se leen bajo demanda mediante `experimental.hal.file.read_indirect`, sin residir en RAM. No se proporcionan datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO; el repositorio es exclusivamente de pesos cuantizados, no de entrenamiento.

## Capacidades

- Generación de texto en tareas de prosa, código y matemáticas (la model card reporta valores medidos de decodificación en esos tres dominios).
- Razonamiento de contexto largo: evaluado con NIAH con PASS hasta 16.075 tokens.
- Soporte de herramientas DSML y llamadas a funciones: el informe de rendimiento con DSpark `d=3` indica "Prefix/disk cache & DSML tools PASS".
- Decodificación especulativa nativa mediante DSpark (`d=3`), con 5 tokens de borrador por paso.
- Memoria de contexto larga respaldada por tablas Engram accesibles en disco.
- Ejecución en memoria unificada de AMD Strix Halo mediante Halogen Loom 0.3.0.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con APU AMD Strix Halo: el modelo cabe en 128 GiB de RAM unificada con unos 105,3 GiB residentes, lo que permite ejecutar un MoE de gran tamaño sin GPU discreta. Aprovecha el program package de `peonist-ai/textiles` para servir el modelo vía Loom.
- Asistentes de código en local para entornos sin conexión: el repositorio declara métricas de decodificación en cargas de código y prosa (27,11–27,17 tok/s con `d=0, p2048`), suficiente para autocompletado y generación de funciones en escenarios de desarrollo offline.
- Análisis de documentos largos de hasta 16K tokens: los tests NIAH con PASS a 8.066 y 16.075 tokens y la decodificación de ~29 tok/s hacen viable resumir y responder preguntas sobre contratos, informes o logs extensos.
- Pipelines agénticos con llamadas a herramientas: la compatibilidad con DSML tools y el soporte de decodificación especulativa DSpark (`d=3`, hasta 42,49 tok/s) encajan con flujos multi-paso que alternan razonamiento y tool calling.
- Investigación en cuantización vectorial para MoE: el repo es un caso de estudio de VQ13-INT8 + VQ12 frente a Q4_K y FP8_32X32 en el mismo modelo, útil para medir el impacto de cada esquema de compresión en atención, expertos y embeddings.
- Evaluación de decodificación especulativa: los ficheros `mtp.safetensors` y los datos de `d=3` permiten reproducir experimentos de borradores Markov de rango 256 con distintos contextos y presets de prefill.
- Servicio de chat de baja concurrencia en un nodo único: con 1.219 tok/s de prefill a 8K y 27–29 tok/s de decode, el modelo es adecuado para un único usuario o pocos usuarios concurrentes en un entorno doméstico o de laboratorio.

## Benchmarks y rendimiento

Los únicos datos disponibles son rendimiento medido en AMD Strix Halo (`gfx1151`, 128 GiB, Halogen Loom 0.3.0), no benchmarks académicos:

| Contexto / carga | Preset | Prefill | Decode | Notas |
|---|---|---:|---:|---|
| Corto (prosa / código / matemáticas) | `d=0, p2048` | — | 27,11–27,17 tok/s | Objetivo base de decode |
| 8K (8.066 tok) | `d=0, p2048` | 1.219,62 tok/s (6,61 s) | 29,13 tok/s | NIAH PASS |
| 16K (16.075 tok) | `d=0, p2048` | 1.226,07 tok/s (13,11 s) | 29,12 tok/s | NIAH PASS |
| 16K (16.075 tok) | `d=0, p4096` | 1.238,93 tok/s (12,97 s) | 26,84 tok/s | NIAH PASS |
| DSpark `d=3` (5 cargas, `0.24.2`) | `d=3, p2048` | — | 24,90–42,49 tok/s (media 35,48 tok/s) | Prefix/disk cache y DSML tools PASS |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Almacenamiento: 315,8 GB de tamaño de repositorio, con 295 GiB de pesos en disco.
- RAM residente estimada: ~105,3 GiB (sin contar las tablas Engram, de 2 × 94,4 GiB accedidas bajo demanda desde disco).
- Hardware de referencia: AMD Strix Halo con `gfx1151`, Radeon 8060S y 128 GiB de RAM unificada. El modelo está optimizado para esta plataforma.
- GPU discretas (A100, H100, RTX 4090): no disponibles; el formato de pesos Loom no es compatible con Transformers ni GGUF, por lo que no se puede asumir ejecución en vLLM, llama.cpp, Ollama ni TGI sin reempaquetado.
- Despliegue: exclusivamente a través de Halogen Loom 0.3.0 y del program package `programs/Quat3rnion/deepseek-v41-flash` del repositorio `peonist-ai/textiles`.
- Latencia y throughput medidos: prefill de hasta 1.238,93 tok/s a 16K y decode de 24,90–42,49 tok/s con DSpark `d=3` (media 35,48 tok/s).
- Cache: el plan incluye prefix cache y disk cache para las tablas Engram y el borrador especulativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-VQ13-VQ12-Halogen-Loom (este repo) | MoE 384 expertos/capa, total no disponible | ≥16K (NIAH PASS) | 27–42 tok/s en Strix Halo | MIT | HF, 0 descargas |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | No disponible | No disponible | No disponible | MIT | Checkpoint upstream en HF |
| `Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF` | No disponible | No disponible | No disponible | MIT | GGUF calibrado en HF |
| Otros runtimes GGUF (llama.cpp, Ollama) | Depende del modelo | Depende del modelo | No comparable sin el mismo peso | Variable | Amplia compatibilidad |

No se dispone de datos de benchmarks comparativos entre este paquete Loom y las alternativas GGUF del mismo modelo base, por lo que no es posible establecer una comparativa de calidad numérica.

## Limitaciones y advertencias

- Formato no estándar: los pesos son safetensors propietarios de Halogen Loom y no funcionan en Transformers, vLLM, llama.cpp, Ollama ni TGI sin conversión. La model card lo advierte explícitamente.
- Compatibilidad de hardware restringida: el empaquetado está orientado a AMD Strix Halo (`gfx1151`). No hay datos de ejecución en NVIDIA, Apple Silicon ni otras GPUs.
- Sin datos de idiomas: no se especifican idiomas soportados, aunque las etiquetas del repo indican `en`; no hay información sobre calidad multilingüe.
- Sin benchmarks de calidad publicados: no hay MMLU, HumanEval, GSM8K ni datos similares, lo que impide evaluar la degradación introducida por la cuantización VQ13/VQ12 frente al checkpoint original.
- Riesgo de alucinación no cuantificado: al ser un MoE cuantizado con decodificación especulativa, no hay evaluación pública de fidelidad ni de tasa de errores en llamadas a herramientas.
- Las tablas Engram suman 2 × 94,4 GiB y dependen de acceso indirecto a fichero; un disco más lento que el de referencia penalizará la inferencia en contexto largo.
- Dependencia de un único proyecto mantenido por terceros: `peonist-ai/textiles` y Loom 0.3.0; no hay garantías de compatibilidad futura.
- Popularidad mínima: 0 descargas y 1 like; no hay evidencia de producción en la comunidad.
- Licencia MIT heredada de los pesos base, con la caveat de que el checkpoint original y el calibrado VQ son ambos MIT; conviene verificar términos de terceros sobre el uso del modelo base.
- Reproducibilidad parcial: el rendimiento reportado depende del preset `d=0/p2048` o `d=3/p2048` y del build 0.24.2; otros presets pueden cambiar las cifras.

## Enlaces

- Repositorio HF: https://huggingface.co/Quat3rnion/DeepSeek-V4.1-Flash-1214-VQ13-VQ12-Halogen-Loom
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`)
- Calibración VQ GGUF: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF (commit `bf762e520282a34c64be67432441b00fc9a6ed16`)
- Program package: https://github.com/peonist-ai/textiles/tree/main/programs/Quat3rnion/deepseek-v41-flash
- Scorecards de evaluación: https://bench.quaternion.sh/deepseek-v41-flash
