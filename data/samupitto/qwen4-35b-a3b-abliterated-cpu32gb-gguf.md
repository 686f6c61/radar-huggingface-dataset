# samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-CPU32GB-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B en su variante abliterated (pesos modificados para reducir rechazos), publicada por el usuario samupitto. El modelo original es un transformer MoE de ~35B parametros totales con ~3B activos por token, disenado para inferencia en CPU sobre equipos sin GPU dedicada con 32 GB de RAM.

La publicacion se centra en una receta de cuantizacion propia denominada MIX-Q4_K (Q4_K, IQ4_XS e IQ3_K repartidos por capas, con una media de ~4,06 bits por peso en los expertos) y requiere una build parcheada de ik_llama.cpp, ya que emplea el tipo de tensor IQ3_K, ausente en llama.cpp mainline. Incluye artefactos auxiliares (cabeza de salida low-rank protegida, base low-rank para el borrador MTP y filas de vocabulario del borrador disperso) que el runtime necesita para funcionar.

Su relevancia practica es que demuestra inferencia interactiva de un MoE de 35B en un mini-PC con un chip de portatil de 15 W (Ryzen 7 4800U, 32 GB DDR4-3200), alcanzando ~28,7 tok/s de decodificacion a 16 W y ~23,6 tok/s con contexto de 48k, con el trunk residente en RAM (~18 GiB) y la tabla PLE de 11,5 GB leida bajo demanda desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet (atencion lineal) + atencion completa cada 4 capas; 40 capas + 1 capa MTP; hidden size 2048 |
| Parametros totales | ~35B |
| Parametros activos | ~3B por token (256 expertos enrutados, 8 activos + 1 compartido por capa) |
| Longitud de contexto | 1.048.576 tokens en metadatos; esta release probada a 48k |
| Tipos de cuantizacion | MIX-Q4_K: Q4_K, IQ4_XS, IQ3_K (expertos, ~4,06 bpw de media), Q5_K, F32, BF16, IQ4_NL (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards, ~30,4 GB totales) + artefactos binarios auxiliares (scr512.bin, dbasis256.bin, py65536.txt) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `qwen4exp`: 40 capas mas una capa MTP (multi-token prediction), hidden size 2048, con 30 capas de atencion lineal Gated DeltaNet y atencion completa cada cuarta capa (16 cabezas de query, 2 de KV, con indexador de atencion). Cada capa incluye un bloque MoE con 256 expertos enrutados, 8 activos por token y 1 experto compartido. Ademas, una tabla PLE de trigramas hasheados (160M filas x 128) alimenta la capa 1, y existe un cabezal de salida low-rank protegido y un cabezal borrador MTP disperso/low-rank que habilita decodificacion especulativa.

La cuantizacion MIX-Q4_K se construyo con una matriz de importancia de 22 fragmentos x 512 tokens de texto de codigo. Los expertos enrutados `ffn_down` usan Q4_K (6,04 GB), los `gate/up` de las capas 0-9 y 30-39 usan IQ4_XS (5,70 GB) y los de las capas 10-29 usan IQ3_K (4,61 GB). La tabla PLE (`per_layer_token_embd`, shard 2) esta en IQ4_NL (11,52 GB) y coincide byte a byte con el shard 2 de `unsloth/Qwen4-35B-A3B-GGUF` UD-IQ4_XS. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de proposito general mediante un MoE de ~35B con ~3B activos.
- Generacion de codigo: la matriz de importancia de la cuantizacion se construyo con texto de codigo y el autor reporta uso como agente de programacion interactivo.
- Razonamiento multi-paso y trabajo de agente de larga duracion (el autor menciona una ejecucion parcial de SWE-bench Lite sobre 43 tareas de repositorio en ~1 dia).
- Contexto largo: 48k probados en esta release, con 1.048.576 tokens declarados en metadatos.
- Decodificacion especulativa mediante capa MTP con `--spec-type mtp:n_max=5` y borrador low-rank/disperso.
- Atencion lineal Gated DeltaNet con kernels de replay/fusion anadidos por el parche de ik_llama.cpp.
- Variante abliterated: pesos modificados para reducir rechazos; no es una capacidad adicional sino un cambio de comportamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Agente de programacion interactivo en portatil sin GPU: con ~28,7 tok/s de decodificacion a 16 W y 48k de contexto, un desarrollador puede mantener sesiones de edicion de codigo con el modelo en local, por encima de la velocidad de lectura.
- Trabajo de agente autonomo de larga duracion: el modelo puede ejecutar tareas de repositorio encadenadas (el autor reporta 43 tareas de SWE-bench Lite en ~1 dia compartiendo CPU) gracias al contexto de 48k y a la decodificacion especulativa MTP.
- Servidor OpenAI-compatible en hardware de bajo consumo: `scripts/run-server.sh` levanta un endpoint compatible con la API de OpenAI sobre un mini-PC de 32 GB, adecuado para equipos de desarrollo o entornos de laboratorio con restricciones de espacio y consumo.
- Prototipado y evaluacion de modelos abliterated: util para investigadores que quieren medir el efecto de la abliteration en un MoE de 35B sin acceso a GPU de datacenter.
- Analisis de documentos largos en local: los 48k de contexto probados permiten resumir o consultar repositorios, logs o documentacion extensa sin salir del equipo.
- Inferencia en entornos air-gapped o con requisitos de privacidad: al ejecutarse 100% en CPU con pesos locales, encaja en escenarios donde no se permite enviar datos a APIs externas.
- Experimentacion con cuantizacion mixta por capas: la receta MIX-Q4_K y los artefactos low-rank sirven como referencia para estudiar el compromiso entre bits por peso, RAM y velocidad en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de rendimiento de inferencia en un Ryzen 7 4800U (8 nucleos / 16 hilos, 32 GB DDR4-3200, sin GPU, 8 hilos, greedy):

| Medicion | Limite 16 W | Limite 25 W |
|---|---:|---:|
| Decodificacion, SPEED5 (5 prompts de codigo, in-sample) | 28,70 tok/s | 30,50 tok/s (una ejecucion) |
| Decodificacion, wide24 (24 prompts, in-sample) | 26,90 tok/s | 29,17 tok/s (una ejecucion) |
| Decodificacion a profundidad 16k / 24k / 32k / 48k | 25,35 / 24,59 / 24,57 / 23,58 tok/s | no disponible |
| Prefill, pp128/512/2048 agrupado | 52,2 tok/s | no disponible |
| Prefill en el servidor a 16k-48k | 41,8-42,9 tok/s | no disponible |

Memoria: pesos de 30,36 GB en disco (trunk 18,84 GB + tabla PLE 11,52 GB); trunk residente ~18 GiB; KV cache q8_0 a 48k de 564 MiB (modelo principal) + 51 MiB (capa MTP), ~12,8 KiB por token. Consumo de paquete SMU (no de pared); Tctl alcanzo ~102 C a 16 W y ~104,5 C a 25 W con throttling a 100 C.

## Requisitos de hardware

- RAM: minimo 32 GB de sistema; ~18 GiB residentes del trunk mas 11,5 GB de tabla PLE leida bajo demanda desde disco mediante page cache, mas ~0,6 GiB de KV a 48k. La cache de prompts del servidor (`--cache-ram`, 8 GiB por defecto) es un limite superior configurable.
- GPU: no requerida; todas las mediciones son CPU-only con 8 hilos. No se uso offload a GPU ni iGPU.
- CPU probada: AMD Ryzen 7 4800U (Zen 2, 8C/16T, APU de portatil), 32 GB DDR4-3200, en un chasis de clase fanless.
- GPU recomendadas: no disponible (el modelo esta pensado para CPU; no hay datos de ejecucion en A100, H100 ni RTX 4090).
- Despliegue: obligatorio ik_llama.cpp parcheado desde el repositorio GitHub del autor; llama.cpp mainline no soporta IQ3_K. El script `scripts/run-server.sh` configura las 22 variables de entorno `LLAMA_*` y sirve un endpoint OpenAI-compatible.
- Parametros de ejecucion recomendados: `-c 49152 -ctk q8_0 -ctv q8_0 --spec-type mtp:n_max=5 -mtprot q2_K -dple -rtr -t 8 --jinja`.
- Latencia y throughput: ver tabla de benchmarks (28,7 tok/s de decodificacion a 16 W; 23,58 tok/s a 48k de contexto; prefill 41,8-42,9 tok/s en servidor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF | ~35B totales, ~3B activos | 1.048.576 en metadatos; 48k probados | 28,7 tok/s decode en Ryzen 7 4800U a 16 W | apache-2.0 | GGUF en HF; requiere ik_llama.cpp parcheado |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (modelo base) | ~35B totales, ~3B activos | no disponible | no disponible | no disponible | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | ~35B totales, ~3B activos | no disponible | no disponible | no disponible | GGUF en HF; su shard 2 es identico al de esta release |

No se dispone de datos de calidad ni de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los pesos del modelo base fueron modificados para reducir rechazos; hay que revisar las salidas antes de confiar en ellas y valorar el riesgo de contenido inapropiado en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad; la cuantizacion agresiva (IQ3_K en capas 10-29) puede degradar la precision respecto al modelo original.
- Dependencia de un fork: requiere ik_llama.cpp parcheado; llama.cpp mainline falla porque no soporta IQ3_K. Solo la build parcheada del repositorio del autor ha sido probada.
- Los artefactos auxiliares (`scr512.bin`, `dbasis256.bin`, `py65536.txt`) son obligatorios para la configuracion de runtime recomendada; sin ellos no funciona el cabezal de salida protegido ni el borrador MTP.
- Las mediciones SPEED5 y wide24 son in-sample (usadas durante el desarrollo), por lo que sobreestiman el rendimiento en prompts nuevos.
- Las cifras de consumo son valores de paquete SMU (ryzenadj), no potencia de pared; el chasis alcanza ~102-104,5 C y el SMU limita a 100 C, con throttling termico.
- El contexto probado es 48k, muy inferior al 1.048.576 declarado en metadatos; no hay validacion a contextos mayores.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- Licencia apache-2.0 declarada en el repo, pero la informacion sobre la licencia del modelo base y de los pesos abliterated no esta disponible; conviene verificar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF
- Modelo base en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Referencia de cuantizacion relacionada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- ik_llama.cpp (fork requerido): https://github.com/ikawrakow/ik_llama.cpp
- Repositorio GitHub del autor (parche, scripts y mediciones): `samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF` en GitHub
