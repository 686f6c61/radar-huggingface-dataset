# Quat3rnion/DeepSeek-V4.1-Flash-1214-SelfSynth-Halogen-Loom

## Resumen

DeepSeek-V4.1-Flash-1214-SelfSynth-Halogen-Loom es un repositorio de pesos cuantizados, no un modelo nuevo, publicado por el usuario Quat3rnion. Deriva del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un MoE de 551.000 millones de parámetros totales con unos 15.000 millones activos, y reformatea sus 40 capas de MoE enrutado (384 expertos por capa, 15.360 expertos en total) para que el modelo quepa íntegramente en memoria en una APU AMD Strix Halo (gfx1151, 128 GiB de RAM unificada).

El problema que resuelve es de despliegue: el modelo original ocupa cientos de GB y, con las cuantizaciones estándar del servidor halogen-flash-server 0.25.0, obliga a streaming desde NVMe. Este repositorio reduce la huella residente a 106,72 GB mediante el formato propietario SelfSynth-V4 y deja 3,28 GB de margen elástico para KV dentro del pool de 110 GB, eliminando por completo el streaming de pesos MoE desde disco.

Es relevante ahora porque demuestra inferencia local de un modelo de 551B en hardware de consumo profesional (APU con memoria unificada) con una penalización de perplejidad declarada del +17,10 % y una ganancia de throughput del 3,7–5,7 % frente a la configuración de referencia VQ13+VQ12. Su utilidad práctica queda limitada a un ecosistema muy concreto (halogen-flash-server y gfx1151) y el repositorio no incluye programas, configuración ni tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas enrutadas, 384 expertos por capa) con cabezal MTP especulativo DSpark de 3 torres |
| Parametros totales | 551B (del modelo base) |
| Parametros activos | ~15B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SelfSynth-V4 1.50b-V4 (R=6) y 1.25b-V4 (R=5) con trellis procedural φ4 y sin codebook LDS; RAW Block-128 GPTQ (damp=1.0) + HV-Viterbi en los expertos enrutados; Q4_K en dense, io y mtp; VQ12 + BF16 en el drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (parameter/routed_selfsynth_*.safetensors, dense.safetensors, io.safetensors, mtp.safetensors, engram_1.safetensors, engram_14.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 551B parámetros totales y ~15B activos distribuido en 40 capas enrutadas con 384 expertos cada una. Este repositorio no entrena el modelo: solo re-cuantiza los pesos MXFP4 originales de deepseek-ai/DeepSeek-V4.1-Flash-1214. Las capas 0–39 se almacenan en bloques SelfSynth-V4 con radios R=6 (1.50b-V4) o R=5 (1.25b-V4, aplicado a las capas 20–27). El trellis φ4 de baja discrepancia funciona sin tabla de codebook en LDS (0 bytes frente a 64 KiB de VQ12/VQ13), lo que permite dos work-groups por CU en RDNA 3.5. Las proyecciones densas (atención, expertos compartidos y router) usan Q4_K.

Los cálculos de cuantización combinan GPTQ por bloques de 128 sin transformada de Walsh-Hadamard (denominado RAW) con un Viterbi ponderado por el Hessiano diagonal, calibrado sobre 2.048 activaciones reales de 40 capas capturadas durante inferencia del modelo de 551B. Según la model card, esto conserva la dispersión de canales outlier de SwiGLU y elimina las 80 lanzamientos WHT por token en el MoE. El repositorio incluye además un cabezal MTP especulativo DSpark de tres torres más una cabeza de Markov, y dos tablas Engram respaldadas por disco (capas 1 y 14) que no se cargan residencialmente.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Generación de código (la model card reporta 30,92 tok/s en un escenario de coding, sin especificar el benchmark).
- Decodificación especulativa mediante el drafter MTP DSpark incluido en mtp.safetensors.
- Caché de prefijo en RAM (hit verificado con 3449 tokens cacheados) y restauración de caché desde disco tras reinicio del contenedor (5,31 ms, paridad SHA-256 verificada).
- Soporte de concurrencia multiusuario (replay concurrente de 4 carriles verificado) y configuración HALOGEN_KV_SLOTS=2.
- Tool calling, capacidades de agente, multimodalidad y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo de 551B en hardware de memoria unificada: en una APU Strix Halo con 128 GiB y halogen-flash-server 0.25.0, los pesos residen íntegros en RAM (106,72 GB) sin streaming NVMe, adecuado para laboratorios que quieren evaluar un MoE de gran escala sin GPU de datacenter.
- Evaluación comparativa de cuantizaciones: permite medir frente a VQ13+VQ12 con las métricas ya reportadas (ΔPPL +17,10 %, Top-5 96,25 %, 28,24–28,37 tok/s) y analizar el compromiso calidad/velocidad en formatos trellis con φ4.
- Servicio de chat con caché de prefijo: los hits de caché en RAM (3449 tokens en la prueba) y la restauración desde disco en 5,31 ms reducen la latencia en turnos repetidos con system prompts largos, útil en asistentes conversacionales desplegados en un único nodo.
- Generación asistida de código en un entorno local: con 30,92 tok/s en el escenario de prompt de coding, sirve como asistente para desarrolladores en una máquina sin GPU dedicada de gran VRAM.
- Inferencia concurrente multiusuario ligera: el replay de 4 carriles simultáneos con HALOGEN_KV_SLOTS=2 permite atender a un equipo pequeño con un único nodo y memoria unificada.
- Despliegue tras reinicio con caché persistente: la restauración verificada de caché en disco con paridad SHA-256 resulta relevante en entornos de contenedores que se reciclan, preservando calentamiento de prompts largos.
- Investigación sobre decodificación especulativa: el drafter MTP DSpark incluido permite estudiar la contribución del speculative decoding sobre un MoE de 551B en un dispositivo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas ligadas al despliegue en gfx1151:

| Metrica | Valor |
|---|---|
| Throughput (paired) | 28,24–28,37 tok/s (referencia VQ13+VQ12: 26,71–27,37 tok/s; +3,7 % a +5,7 %) |
| Throughput en escenario de coding | 30,92 tok/s |
| Prefill a 1K | 688,7 tok/s |
| Calidad (escala 6) | 5/6 |
| Top-5 | 96,25 % |
| ΔPPL (80 pasos, Top-20 logprobs en vivo) | +17,10 % |
| Huella residente | 106,72 GB (32 bloques 1.50b-V4 en L0–19, L28–39; 8 bloques 1.25b-V4 en L20–27) |

## Requisitos de hardware

- Memoria residente verificada: 106,72 GB dentro de un pool de 110 GB (margen elástico para KV de 3,28 GB).
- Hardware objetivo: AMD Strix Halo con 128 GiB de RAM unificada (gfx1151 / RDNA 3.5).
- El repositorio da por hecho la configuración 100 % en RAM para este caso; no se indican recetas para GPU discretas.
- Servidor de inferencia: halogen-flash-server 0.25.0 en stock (halogen-flash-server:0.25.0).
- Encaje en GPU de consumo con memoria dedicada: no disponible (el formato y las rutas de kernels están orientados a gfx1151).
- No se mencionan opciones como vLLM, llama.cpp, Ollama o TGI; los pesos en safetensors no son intercambiables con esas cargas sin conversión adicional no documentada.
- Latencia y throughput: 28,24–28,37 tok/s, prefill 688,7 tok/s a 1K y restauración de caché en disco de 5,31 ms, todos medidos en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento/despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 551B totales / ~15B activos | no disponible | Pesos MXFP4 originales; sin receta RAM-resident en 128 GiB | no disponible | Hugging Face, deepseek-ai |
| DeepSeek-V4.1-Flash-1214 SelfSynth-V4 (este repo) | 551B totales / ~15B activos | no disponible | 106,72 GB residentes; 28,24–28,37 tok/s en gfx1151 | MIT | Hugging Face, Quat3rnion |
| Configuración VQ13+VQ12 (referencia de la model card) | 551B totales / ~15B activos | no disponible | 26,71–27,37 tok/s, calidad 5/6, ΔPPL base | no disponible | halogen-flash-server |

## Limitaciones y advertencias

- Repositorio solo de pesos: faltan program/*.loom, model.json, provenance.json, weights.loom, llm_config.json y tokenizer*.json. No es autocontenido y requiere el programa y configuración del servidor halogen-flash-server 0.25.0.
- Dependencia total de un stack propietario (SelfSynth-V4, φ4 trellis, HV-Viterbi) y de un dispositivo concreto (gfx1151). No hay garantía de portabilidad a otras GPU o servidores.
- Penalización de calidad declarada: ΔPPL +17,10 % y calidad 5/6 frente a la referencia; adecuado para pruebas, discutible como sustituto del modelo original en producción sensible.
- Licencia MIT sobre el repositorio, pero la del modelo base no se declara en la información proporcionada; conviene resolverla antes de uso comercial de los derivados.
- Idiomas, contexto, sesgos y riesgo de alucinación no documentados en la model card; el comportamiento de un MoE de 551B requiere evaluación propia.
- Datos Engram respaldados en disco (capas 1 y 14) no residentes en RAM: pueden introducir latencia en consultas que los activen.
- Descargas 0 y sin likes en el momento de la consulta: la verificación de la comunidad es mínima.
- Cifras de rendimiento publicadas por el autor sin benchmarks independientes ni metodología de evaluación estándar (MMLU, HumanEval, GSM8K no figuran).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Quat3rnion/DeepSeek-V4.1-Flash-1214-SelfSynth-Halogen-Loom
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión referenciada: 1589ebaad349c28fa53ee02584ff0b48c1728522)
- Programas, especificaciones de formato e informes de benchmark: https://github.com/peonist-ai/textiles/tree/main/formats
