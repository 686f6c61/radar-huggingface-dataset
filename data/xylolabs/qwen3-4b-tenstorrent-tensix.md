# Xylolabs/Qwen3-4B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-4B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen/Qwen3-4B adaptada especificamente para la arquitectura Tensix de Tenstorrent (aceleradores Blackhole y Wormhole). El modelo mantiene la arquitectura transformer causal densa del Qwen3-4B original, con 4.000 millones de parametros totales (3.600 millones sin embeddings), 36 capas y atencion con GQA de 32 cabezas de consulta y 8 de clave/valor. La particularidad de esta version es que los pesos se empaquetan en tiles de formato block-floating-point propietario de Tensix: `bfloat4_b` y `bfloat8_b`, segun la variante.

El problema que resuelve es la ejecucion eficiente de un LLM de 4B en hardware Tenstorrent, donde los formatos BFP nativos permiten reducir el peso de los pesos de 8 GB (BF16) a entre 3,6 y 5,4 GB empaquetados, con perdida de calidad controlada y medida (KL medio frente a BF16 entre 0,0012 y 0,0711). Es relevante ahora porque ofrece una alternativa de inferencia local sobre silicio no-GPU (Blackhole p300c, 180 W TDP) con metricas publicadas de throughput, consumo y energia por token, algo poco frecuente en el ecosistema open source.

Se distribuye bajo licencia Apache 2.0 heredada del modelo base, con tres carpetas de cuantizacion distintas (`bfp4-packed`, `bfp4-mlp-packed` y `bfp8-packed`) para elegir el compromiso entre huella de memoria y fidelidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32 Q / 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point Tensix), con tensores restantes en BF16 |
| Idiomas soportados | 100+ idiomas y dialectos segun el modelo base; la evaluacion de la cuantizacion cubre posiciones en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles BFP; tamano de repo 10,0 GB |

Carpetas disponibles y su huella empaquetada:

| Carpeta | Formatos | Tamano (GB) | KL medio vs BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atencion y MLP en `bfloat4_b`; resto BF16 | 3,612 | 0,0711 | 89,30 |
| `bfp4-mlp-packed/` | MLP en `bfloat4_b`; atencion en `bfloat8_b`; resto BF16 | 4,083 | 0,0513 | 90,78 |
| `bfp8-packed/` | Atencion y MLP en `bfloat8_b`; resto BF16 | 5,428 | 0,00120 | 98,63 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer causal denso de 36 capas con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parametros totales y 3.600 millones sin contar los embeddings. El modelo base fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) y soporta conmutacion entre modo de razonamiento y modo directo mediante etiquetas think. El contexto nativo es de 32.768 tokens, ampliable a 131.072 con YaRN.

Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento especifica para Tensix: los tensores de atencion y MLP se convierten a tiles block-floating-point `bfloat4_b` o `bfloat8_b`, mientras el resto de tensores permanece en BF16. No se documenta en la informacion disponible el numero de tokens de calibracion ni el metodo exacto de cuantizacion (aunque el repositorio asociado se denomina `tensix-bfp-gptq`, lo que sugiere GPTQ). La evaluacion de fidelidad se realizo sobre 16.240 posiciones en ingles y coreano, con y sin plantilla de chat, midiendo divergencia KL y coincidencia top-1 frente a BF16. En Blackhole p300c, las capas 0, 18 y 35 alcanzan PCC >= 0,999968 y la decodificacion greedy coincide con Transformers en 31+1/32 posiciones para `bfp4-packed` (1, 2 y 4 chips) y 32/32 para `bfp8-packed`.

## Capacidades

- Generacion de texto y conversacion multi-turno en mas de 100 idiomas y dialectos.
- Razonamiento complejo con modo de pensamiento conmutable (etiquetas think) y modo directo para dialogo general.
- Generacion de codigo, matematicas y razonamiento logico de sentido comun, con mejoras declaradas frente a QwQ (en modo pensamiento) y Qwen2.5 instruct (en modo directo).
- Soporte de tool calling y function calling en ambos modos, orientado a integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso.
- Alineacion con preferencias humanas orientada a escritura creativa, role-playing e instrucciones.
- Contexto largo de hasta 131.072 tokens mediante YaRN.
- No dispone de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto nativo (131.072 con YaRN) puede mantener conversaciones multi-turno largas con historial completo y seguir instrucciones de marca, ejecutandose en un TT-QuietBox 2 con 4 chips a unos 160 tok/s sostenidos.
- Generacion de codigo asistida en IDE: el soporte de tool calling y el modo de razonamiento permiten integrarlo en asistentes que consultan documentacion o ejecutan herramientas; la variante `bfp8-packed` (KL 0,0012) es la mas adecuada cuando la fidelidad del codigo generado es critica.
- Agentes autonomos de varios pasos: el modelo base destaca en tareas de agente con integracion de herramientas; en despliegue local sobre Blackhole se evita la dependencia de GPU y se controla el consumo (74,8 W en 1 chip con `bfp4-packed`).
- Traduccion y atencion multilingue: con mas de 100 idiomas soportados, sirve para traduccion y atencion en varios idiomas en entornos con requisitos de soberania de datos, ejecutandose en hardware local.
- Clasificacion y extraccion de informacion sobre documentos largos: el contexto de 131.072 tokens con YaRN permite procesar contratos o informes completos en una sola pasada.
- Prototipado e investigacion en hardware Tenstorrent: el repositorio incluye metricas de pp512, tg128 y energia por token, lo que lo convierte en una referencia para evaluar el rendimiento de Blackhole en cargas LLM.
- Despliegue en entornos de bajo consumo: con 74,8 W y 0,601 J/token en configuracion de 1 chip `bfp4-packed`, es apto para edge o servidores con restricciones termicas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.849,46 | 113,82 | 88,57 | 124,41 | 74,8 | 0,601 |
| `bfp4-packed/` | 2 | 4.805,81 | 134,35 | 118,56 | 163,65 | 120,2 | 0,735 |
| `bfp4-packed/` | 4 | 7.816,14 | 146,50 | 124,83 | 160,19 | 199,4 | 1,245 |
| `bfp8-packed/` | 1 | 3.849,98 | 78,58 | 71,77 | 82,94 | 69,6 | 0,841 |

Fidelidad numerica de la cuantizacion (16.240 posiciones en ingles y coreano, plantilla plana y de chat):

| Carpeta | KL medio vs BF16 | Top-1 (%) | Coincidencia greedy (posiciones) |
|---|---:|---:|---|
| `bfp4-packed/` | 0,0711 | 89,30 | 31+1/32 (1, 2 y 4 chips) |
| `bfp4-mlp-packed/` | 0,0513 | 90,78 | no disponible |
| `bfp8-packed/` | 0,00120 | 98,63 | 32/32 |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta; el modelo base Qwen3-4B remite a su blog y documentacion para esas cifras.

## Requisitos de hardware

- VRAM equivalente: no aplica en sentido estricto; el modelo se ejecuta sobre aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole). La huella empaquetada es de 3,612 GB (`bfp4-packed`), 4,083 GB (`bfp4-mlp-packed`) y 5,428 GB (`bfp8-packed`).
- Hardware objetivo: Tenstorrent Blackhole p300c (180 W TDP). En la informacion disponible no se documentan resultados sobre Wormhole ni sobre GPU convencionales.
- Configuraciones medidas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- No cabe en GPU consumer: los pesos estan en formato de tiles BFP de Tensix, no en safetensors estandar cargables por llama.cpp, vLLM u Ollama. Para usarlos en GPU habria que desempaquetarlos a BF16 con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`, recuperando el modelo original de 8 GB en BF16.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa y ejecucion; `tensix-bfp-gptq` para desempaquetado a BF16; descarga selectiva con `hf download ... --include "bfp4-packed/*"`.
- Latencia y throughput: segun la tabla anterior, entre 78,58 y 146,50 tok/s en tg128 segun carpeta y numero de chips; pp512 entre 3.849,98 y 7.816,14 tok/s; energia entre 0,601 y 1,245 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Tenstorrent-Tensix | 4,0B (3,6B sin embeddings) | 32.768 nativo / 131.072 YaRN | Tiles BFP Tensix; Blackhole/Wormhole | Apache 2.0 | Hugging Face, repo de 10 GB |
| Qwen/Qwen3-4B (base) | 4,0B (3,6B sin embeddings) | 32.768 nativo / 131.072 YaRN | safetensors BF16, ~8 GB; GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3-4B en GGUF (p. ej. Q4_K_M) | 4,0B | 32.768 / 131.072 YaRN | GGUF cuantizado; llama.cpp, Ollama | Apache 2.0 | Hugging Face (terceros) |
| Qwen3-4B en AWQ/GPTQ para GPU | 4,0B | 32.768 / 131.072 YaRN | safetensors cuantizado 4 bits; vLLM/TGI | Apache 2.0 | Hugging Face (terceros) |

La diferencia clave frente a las alternativas es el destino de ejecucion: las versiones GGUF, AWQ y GPTQ estan pensadas para GPU o CPU, mientras que esta cuantizacion solo es directamente cargable en aceleradores Tenstorrent. En fidelidad, `bfp8-packed` (top-1 98,63 %) se acerca al BF16 original, mientras que `bfp4-packed` (top-1 89,30 %) sacrifica precision a cambio de reducir la huella a 3,6 GB.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce una perdida apreciable de fidelidad: KL medio de 0,0711 y top-1 del 89,30 % frente a BF16, lo que puede degradar tareas sensibles a la precision (matematicas, codigo, hechos raros).
- La evaluacion de fidelidad cubre solo 16.240 posiciones en ingles y coreano; no hay datos publicados para otros idiomas, por lo que el comportamiento en castellano u otros idiomas no esta verificado.
- El modelo base Qwen3 puede entrar en repeticiones infinitas si no se ajustan los parametros de muestreo; la model card recomienda `presence_penalty` de 1,5.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones de factualidad para esta cuantizacion.
- Restriccion de hardware: los pesos solo son cargables en Tenstorrent Tensix mediante `tensix-runner`; no funcionan en vLLM, llama.cpp, Ollama ni TGI sin desempaquetado previo a BF16.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su comportamiento en produccion.
- Las metricas de rendimiento se han medido en configuraciones concretas (batch 1, MTP desactivado, ttnn 0.83.0, commits especificos); cambios de version o de relojes pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- README del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3-4B/blob/1cfa9a7208912126459214e8b04321603b3df60c/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Papers referenciados en los tags: arxiv:2309.00071 y arxiv:2505.09388
