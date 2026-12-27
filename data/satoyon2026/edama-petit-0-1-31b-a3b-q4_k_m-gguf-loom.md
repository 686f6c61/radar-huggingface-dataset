# satoyon2026/edama-petit-0.1-31b-a3b-Q4_K_M.gguf-loom

## Resumen

Edama Petit 0.1 31B-A3B es un modelo de generacion de texto de tipo mezcla de expertos (MoE) desarrollado por third-intelligence, empaquetado para el runtime AMD Loom por el usuario satoyon2026. El modelo emplea la arquitectura `nemotron_h_moe`, un hibrido de un solo mixer que combina 23 capas de espacio de estados Mamba2, 6 capas de atencion sin RoPE y 23 capas MoE-FFN, con un total de 52 capas, tamano oculto de 2688 y una ventana de contexto nativa de 262.144 tokens.

La cifra "31B-A3B" indica aproximadamente 31.000 millones de parametros totales con unos 3.000 millones activos por token, gracias a una configuracion de 128 expertos con 6 activos. El paquete publicado no incluye pesos: contiene unicamente el paquete Loom IR, el tokenizer y los metadatos, y descarga los pesos cuantizados en Q4_K_M (22,5 GiB) desde el repositorio base `third-intelligence/edama-petit-0.1-31b-a3b-gguf` mediante `model.json`.

Su relevancia actual es doble: por un lado, ofrece una ventana de contexto muy grande con un coste de memoria de estado recurrente contenido (47,6 MiB por fila) gracias a la mezcla de SSM y atencion; por otro, el empaquetado para AMD Loom sobre hardware Strix Halo (gfx1151) publica mediciones que superan a llama.cpp ROCm en decodificacion (1,20x) y prefill (1,71-1,72x) sobre el mismo cuantizado. El autor advierte que no hay resultados de benchmarks academicos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe` (hibrido single-mixer: Mamba2 SSM + atencion + MoE-FFN) |
| Parametros totales | 31B (segun la denominacion del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (segun la denominacion del modelo; desglose exacto no disponible) |
| Capas | 52 totales: 23 Mamba2 SSM, 6 atencion sin RoPE, 23 MoE-FFN |
| Tamano oculto | 2688 |
| Atencion | 32 cabezas Q / 2 cabezas KV, head_dim 128, sin RoPE (`kv_layers = 6`) |
| Mamba2 SSM | 64 cabezas, head_dim 64, state_size 128, 8 grupos, conv_kernel 4, inner_size 4096 |
| MoE | 128 expertos, 6 activos, up-only ReLU², FFN compartido 3712, sigmoid + `exp_probs_b`, escala 2,5 |
| Longitud de contexto | 262.144 tokens nativos (pool KV por defecto de 327.680 posiciones, 1,9 GiB) |
| Tipos de cuantizacion | Q4_K_M (formato GGUF); no se documentan otros cuantizados en esta ficha |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`edama-petit-0.1-31b-a3b-Q4_K_M.gguf`, 22,5 GiB) descargado del repo base; el paquete de este repo contiene Loom IR, tokenizer y metadatos |
| SDK / runtime | `hrx-loom` 0.3.0 |
| Memoria recomendada | `--memory_bytes=34000000000` (34 GB) |
| Workspace | 6,2 GiB |
| Estado recurrente | 47,6 MiB por fila |
| Decodificacion especulativa | Desactivada |

## Arquitectura y entrenamiento

El modelo es un hibrido de un solo mixer con 52 capas: 23 capas de espacio de estados Mamba2, 6 capas de atencion sin RoPE (con 32 cabezas de consulta y 2 de clave/valor, head_dim 128) y 23 capas MoE-FFN intercaladas. La mezcla de expertos tiene 128 expertos con 6 activos por token, activacion up-only ReLU al cuadrado, un FFN compartido de dimension 3712 y una compuerta sigmoid con parametro `exp_probs_b` y escala 2,5. Las capas Mamba2 usan 64 cabezas, head_dim 64, tamano de estado 128, 8 grupos, kernel de convolucion 4 y `inner_size` 4096. Este diseno reduce el coste de memoria del estado recurrente a 47,6 MiB por fila y permite una ventana nativa de 262.144 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la aplicacion de RLHF o DPO ni sobre tecnicas de alineacion. Tampoco se documenta en esta ficha si hubo fases de ajuste fino. La innovacion destacada en el empaquetado Loom corresponde al plano de inferencia, no al entrenamiento: el autor sustituyo el escaneo secuencial `g_ssm_scan` por un escaneo de una pasada residente en registros, lo que mejoro el prefill a 2,5k tokens en un 105% en su script de perfilado (de 926,73 a 1900,61 tok/s) y hasta 1924,5 tok/s en `perf.py`. El autor documenta que mantener el orden secuencial exacto de operaciones en la actualizacion de estado (sin FMA) es necesario para evitar deriva por redondeo en spans largos, con un coste de aproximadamente el 2% en prefill. Un escaneo chunkwise de dos pasadas fue prototipado y superado en pruebas unitarias, pero midio 746 tok/s frente a 924 tok/s (-19%) al integrarlo en el servidor, por lo que se descarto.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional, exponiendo un endpoint compatible con la API `/v1/chat/completions`.
- Razonamiento con etiquetas think: el autor verifica coherencia en cadenas de razonamiento internas en las pruebas `golden` (prompts de 21, 1259 y 2459 tokens) y en el modo de agente con pensamiento activado.
- Resolucion de problemas aritmeticos simples y multi-turno: las pruebas `agent` finalizan con la respuesta correcta en 6/6 turnos (pensamiento activado) y 10/10 turnos (pensamiento desactivado), con resultados como `42.0`.
- Llamadas a herramientas (tool calling): la prueba `agent_think_off` incluye llamadas paralelas a herramientas y reutilizacion de cache de prefijo de hasta 961 tokens.
- Resumen y procesamiento de documentos largos: el autor menciona summarizacion de documentos largos en las pruebas `golden`, coherente con la ventana de 262.144 tokens.
- Reutilizacion de cache de prefijo (prefix cache) y servidor HTTP local.
- Capacidades multilingues: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Atencion al cliente automatizada con historial largo: el modelo puede gestionar conversaciones multi-turno extensas aprovechando su ventana nativa de 262.144 tokens y la reutilizacion de cache de prefijo, lo que reduce el coste de prefill en dialogos donde los turnos previos se repiten.
- Procesamiento y resumen de documentos largos en local: con 262k tokens de contexto y un estado recurrente de 47,6 MiB por fila, es adecuado para resumir informes o transcripciones extensas en hardware AMD Strix Halo sin depender de la nube.
- Agentes con llamadas a herramientas en entornos autoalojados: las pruebas `agent` y `agent_think_off` demuestran soporte de llamadas paralelas a herramientas y cadenas de varios pasos, util para asistentes internos que consultan APIs del propio entorno.
- Inferencia en hardware AMD gfx1151 con Loom: el repositorio esta pensado explicitamente para Strix Halo, con un comando `loom-serve` y una asignacion de memoria recomendada de 34 GB; es el caso de uso primordial del paquete.
- Servidor local compatible con la API OpenAI: el endpoint `/v1/chat/completions` permite integrar el modelo en cualquier cliente que hable ese protocolo sin adaptadores adicionales.
- Experimentacion con arquitecturas hibridas SSM+MoE: 23 capas Mamba2, 6 de atencion y 23 MoE-FFN ofrecen un banco de pruebas para investigar la convivencia de atencion sin RoPE y espacio de estados en una ventana de 262k tokens, con pruebas unitarias de SSM incluidas (16/16 PASS).
- Comparacion de backends de cuantizacion y runtime: el mismo GGUF Q4_K_M sirve para contrastar Loom frente a llama.cpp ROCm sobre el mismo hardware; los datos publicados muestran 73,79 frente a 61,68 tok/s en decodificacion corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La unica tabla de rendimiento corresponde a mediciones de velocidad en Strix Halo (gfx1151), comparando Loom frente a llama.cpp ROCm (`b1414`, 1 slot, 8192 de contexto) sobre el mismo GGUF Q4_K_M:

| Metrica | Loom (`pkg/model.json`, Session 9) | llama.cpp ROCm (`b1414`) | Ratio (Loom / llama.cpp) |
|---|---:|---:|---:|
| Decodificacion (corto, 300 tok) | 73,79 tok/s | 61,68 tok/s | 1,20x |
| Decodificacion a 2k de contexto | 73,04 tok/s (72,92-73,15, SE 0,05) | 60,66 tok/s (60,66 ± 0,03) | 1,20x |
| Prefill a ~1,3k tokens | 1716,2 tok/s (1504,4-1731,5) | 1001,0 tok/s (976,0-1014,0) | 1,71x |
| Prefill a ~2,5k tokens | 1924,5 tok/s (1662,3-1929,0) | 1118,4 tok/s (1076,0-1131,5) | 1,72x |
| Fallos `DATA_LOSS` | 0 | — | — |

Estado de verificacion publicado por el autor contra llama.cpp ROCm `b1414` (commit `7eac9b583`, build 13570): servido extremo a extremo con PASS y 0 fallos `DATA_LOSS`; consistencia concurrente PARALELO igual a secuencial pasa en longitudes [193, 227, 333, 387]; comparacion frente a llama.cpp en 14 prompts (12 cortos y documentos de 1k/2k) con `full_match` 9/14, `median_matched` 36 y `max_gap` 0,405; penalizaciones de muestreo coincidentes con `b1414`; agentes 6/6 y 10/10 correctas; pruebas unitarias de SSM 16/16.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos Q4_K_M ocupan 22,5 GiB, el workspace 6,2 GiB y el pool KV por defecto 1,9 GiB; el autor recomienda reservar 34 GB con `--memory_bytes=34000000000`.
- Hardware objetivo: AMD Strix Halo (gfx1151). Todo el paquete y las mediciones giran en torno a esta plataforma.
- Cabe en GPU de consumo: no hay confirmacion para tarjetas NVIDIA o AMD de consumo; con 22,5 GiB de pesos cuantizados, solo cabria en tarjetas con 24 GB o mas si el runtime lo soportase, y ese soporte no se documenta.
- Opciones de despliegue: `loom-fetch` para descargar el paquete y `loom-serve` para servir con `hrx-loom` 0.3.0. El mismo GGUF Q4_K_M puede ejecutarse en llama.cpp ROCm segun las mediciones de referencia del autor; no se documentan vLLM, Ollama ni TGI para este paquete.
- Latencia y throughput medidos: 73,79 tok/s en decodificacion corta, 73,04 tok/s a 2k de contexto, 1716,2 tok/s de prefill a ~1,3k tokens y 1924,5 tok/s de prefill a ~2,5k tokens en Strix Halo con Loom.
- Decodificacion especulativa: desactivada.
- Estado por fila: 47,6 MiB de estado recurrente; la with-parallelidad concurrente se verifico consistente en el rango de 193 a 387 tokens de prompt.

## Comparativa con modelos similares

No hay modelos directamente comparables documentados en la informacion disponible. El unico punto de comparacion con datos medidos es el mismo modelo y cuantizado ejecutado en llama.cpp ROCm `b1414` sobre Strix Halo, con las cifras de la tabla de rendimiento anterior (1,20x en decodificacion y 1,71-1,72x en prefill a favor de Loom). El modelo base del que se derivan los pesos es `third-intelligence/edama-petit-0.1-31b-a3b-gguf`. No se conocen alternativas de la misma categoria con specs publicadas en esta informacion.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: solo se distribuyen Loom IR, tokenizer y metadatos; la descarga real se realiza desde el repositorio base fijando la revision `94af62071b3388c436c80df9ebef0b1c6d6541c2`. Si ese repositorio cambia o desaparece, el paquete queda inutilizable.
- Licencia: no disponible en la ficha, lo que impide garantizar el uso comercial; es necesario consultarla en el repositorio base antes de desplegar.
- Idiomas soportados: no disponibles; las pruebas publicadas son en ingles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Sesgos conocidos: no informados.
- La actualizacion de estado de `g_ssm_scan` no utiliza FMA de forma deliberada; sustituirla por la variante con FMA provoco el fallo de un turno de la prueba de agente por deriva de redondeo en spans largos, segun el autor.
- El escaneo chunkwise de dos pasadas queda descartado por rendimiento (-19% en la integracion en servidor).
- En el modo agente con pensamiento activado, la plantilla reescribe el historial en el turno 5 (token 695/736), por lo que la cache de prefijo no se reutiliza en ese turno; es un comportamiento esperado del template, no un fallo.
- El paquete esta orientado a AMD gfx1151; fuera de ese hardware el soporte del runtime Loom no esta acreditado.
- El modelo tiene 43 descargas y 0 likes en el momento de redactar la ficha: la validacion externa es practicamente inexistente y toda la evidencia de calidad procede del propio autor.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/satoyon2026/edama-petit-0.1-31b-a3b-Q4_K_M.gguf-loom
- Repositorio base con los pesos: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
