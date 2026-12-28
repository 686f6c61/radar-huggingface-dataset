# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la pila tt-metal, ttnn y tt-forge. Los pesos originales en BF16 se convierten a bloques de coma flotante propietarios (`bfloat4_b` y `bfloat8_b`) almacenados como tiles de Tensix, con cada formato en su propia carpeta.

El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas y atencion GQA (32 cabezas de consulta, 8 de clave/valor), con una ventana de contexto nativa de 262.144 tokens y un modo de razonamiento extendido («thinking») que no puede desactivarse. Esta cuantizacion permite desplegar inferencia de un modelo de razonamiento de 4B en hardware no-GPU con consumo medido entre 71 y 218 W segun el numero de chips.

La relevancia de esta ficha radica en que documenta una ruta alternativa a CUDA para modelos de razonamiento: el repo publica metricas verificables de perplexidad/divergencia (KL media de 0,00087 para BFP8 y 0,04599 para BFP4 frente a BF16), throughput en Blackhole p300c y requisitos concretos de despliegue. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion GQA (32 cabezas Q, 8 KV) y modo thinking obligatorio |
| Parametros totales | 4,0 mil millones (3,6 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | No disponible (la card menciona evaluacion KL sobre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

Datos adicionales del repo:

| Parametro | Valor |
|---|---|
| Carpeta `bfp4-packed/` | 3,612 GB empaquetados; KL media 0,04599 frente a BF16 |
| Carpeta `bfp8-packed/` | 5,428 GB empaquetados; KL media 0,00087 frente a BF16 |
| Tamano total del repo | 7,5 GB |
| Capas | 36 |
| Evaluacion KL | 16.256 posiciones en ingles y coreano, con y sin plantilla de chat |
| Soportes hardware | Tenstorrent Blackhole (TT-QuietBox 2), pila tt-metal/ttnn/tt-forge |
| Descargas / likes | 18 / 0 |
| Creado / actualizado | 2026-11-13 / 2026-12-28 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen3-4B-Thinking-2507: un transformer denso de 36 capas con 32 cabezas de consulta y 8 de clave/valor (GQA), 4.000 millones de parametros totales y contexto nativo de 262.144 tokens. El modelo original se entreno en dos fases (pretraining y post-training) con el proceso de Qwen3, aunque la model card no detalla el numero de tokens, la composicion del dataset ni la existencia de RLHF o DPO. No se trata de un modelo MoE, por lo que no hay parametros activos.

En la parte de cuantizacion, este repo no entrena el modelo: aplica una conversion a bloques de coma flotante Tensix con la herramienta `tensix-bfp-gptq` de Xylolabs. Las matrices de atencion y de MLP se almacenan en `bfloat4_b` o `bfloat8_b`; los tensores restantes permanecen en BF16. Los tiles empaquetados pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack`. En Blackhole, las capas 0, 18 y 35 alcanzan un PCC de al menos 0,999941 y la decodificacion greedy de 32 tokens coincide con Transformers (32/32 en BFP4 con 2 y 4 chips, 31+1/32 en BFP8 con 1 y 4 chips).

Particularidades del modelo base segun la card original: solo admite modo thinking; no hace falta `enable_thinking=True`, la plantilla de chat incluye la etiqueta think inicial, por lo que la salida puede mostrar solo la etiqueta de cierre sin la de apertura. La longitud de razonamiento puede ser generosa, y el autor del modelo base recomienda este modelo para tareas de razonamiento complejas.

## Capacidades

- Razonamiento extendido obligatorio (modo thinking), con mejoras declaradas por Qwen en razonamiento logico, matematicas, ciencia, programacion y benchmarks academicos.
- Generacion de texto y comprension de contexto largo de hasta 262.144 tokens.
- Mejora de instrucciones y alineacion con preferencias humanas respecto a versiones previas de Qwen3-4B-Thinking segun la card del modelo base.
- Uso de herramientas y function calling (la card del modelo base lista tool usage entre sus mejoras).
- Capacidades multilingues: la evaluacion de esta cuantizacion cubre posiciones en ingles y coreano, pero no se publica la lista de idiomas soportados.
- Ejecucion en aceleradores Tenstorrent via `tensix-runner` v0.2.0 o superior, con decodificacion trazada (traced decode) y MTP desactivado.
- Dos puntos de operacion: BFP4 (menor huella, mayor divergencia respecto a BF16) y BFP8 (mayor fidelidad, mayor tamano).
- No se declaran capacidades de vision, audio ni generacion multimodal.

## Casos de uso

- Despliegue en hardware no-GPU: el repo permite ejecutar un modelo de razonamiento de 4B en Tenstorrent Blackhole (1, 2 o 4 chips) como alternativa a una GPU CUDA, con el consumo medido en la card (71 W con 1 chip en BFP8, 218,2 W con 4 chips en BFP8).
- Inferencia de bajo consumo en borde o servidor: en BFP8 con un solo chip se obtienen 4.269,58 tok/s en prefill (pp512) y 83,33 tok/s sostenidos en decodificacion con 71 W, util para cargas moderadas o entornos con presupuesto energetico ajustado.
- Eficiencia energetica por token: la card reporta 0,766 J/token en BFP4 con 2 chips (154,25 tok/s de decodificacion en tg128 d=0, 128,55 tok/s con contexto 4096), un dato directamente util para dimensionar costes en despliegues continuos.
- Razonamiento sobre documentos largos: con 262.144 tokens de contexto, el modelo puede procesar informes, bases de codigo o manuales extensos en una sola pasada, siempre que se disponga de memoria suficiente en el dispositivo.
- Asistentes tecnicos con razonamiento explicito: al tener el modo thinking activado de forma obligatoria, encaja en escenarios donde interesa exponer el proceso de razonamiento (depuracion de codigo, analisis matematico, planificacion de tareas).
- Prototipado e investigacion de cuantizacion: el repo permite comparar BFP4 frente a BFP8 usando la KL media publicada (0,04599 frente a 0,00087) y la coincidencia greedy con Transformers como criterios de calidad, algo util para equipos que evaluan bloques de coma flotante en hardware Tensix.
- Evaluacion de portabilidad de modelos Qwen3: quienes ya usan Qwen3-4B-Thinking-2507 y necesitan validar si la version cuantizada para Tensix es equivalente (PCC >= 0,999941 en las capas 0, 18 y 35) disponen de un banco de pruebas reproducible con `tensix-runner`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de serie, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

Metricas de calidad reportadas:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| KL media a BF16 | 0,04599 | 0,00087 |
| Posiciones evaluadas | 16.256 (ingles y coreano) | 16.256 (ingles y coreano) |
| PCC minimo (capas 0, 18, 35) | >= 0,999941 | >= 0,999941 |
| Greedy-32 frente a Transformers | 32/32 (2 y 4 chips) | 31+1/32 (1 y 4 chips) |

Benchmarks del modelo base (Qwen3-4B-Thinking-2507) solo parcialmente disponibles en la card: MMLU-Pro 74,0 frente a 70,4 de Qwen3-4B-Thinking y 78,5 de Qwen3-30B-A3B Thinking. El resto de filas de la tabla original no aparece en la informacion disponible. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no disponible (el modelo no esta pensado para GPU; los pesos se almacenan como tiles Tensix en 3,612 GB en BFP4 y 5,428 GB en BFP8 empaquetados).
- Hardware objetivo: Tenstorrent Blackhole p300c, probado en configuraciones TT-QuietBox 2 de 1, 2 y 4 chips; los tags mencionan tambien Wormhole.
- Cabe en hardware consumer: no disponible para GPU de consumo; el despliegue se valida sobre aceleradores Tenstorrent.
- Requisitos de software: `tensix-runner` v0.2.0 o superior, ttnn 0.83.0, tt-metal/tt-forge; el desempaquetado a BF16 usa `tensix-bfp-gptq`.
- Opciones de despliegue: `tensix-runner run`, descarga con `hf download ... --include "bfp8-packed/*"`, y desempaquetado con `python -m tensix_bfp.packed unpack`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion sostenida entre 83,33 tok/s (BFP8, 1 chip) y 167,22 tok/s (BFP4, 2 chips); prefill pp512 desde 4.269,58 tok/s en BFP8 con 1 chip hasta 7.898,62 tok/s en BFP4 con 2 chips; con contexto de 4096 la decodificacion cae a 69,69-128,55 tok/s segun configuracion.
- Consumo: 71,0 W (BFP8, 1 chip) hasta 218,2 W (BFP8, 4 chips); mejor eficiencia energetica en BFP4 con 2 chips (0,766 J/tok).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (este) | 4,0B | 262.144 | Tiles Tensix BFP4/BFP8, Tenstorrent | Apache 2.0 | MMLU-Pro 74,0 (base); 167,22 tok/s sostenidos (BFP4, 2 chips) | HF, 18 descargas |
| Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | BF16, GPU/CPU via Transformers | Apache 2.0 | MMLU-Pro 74,0 | HF oficial |
| Qwen3-4B-Thinking | 4,0B | No disponible en la informacion | BF16 | Apache 2.0 | MMLU-Pro 70,4 | HF oficial |
| Qwen3-30B-A3B Thinking | 30B (MoE) | No disponible en la informacion | BF16 | Apache 2.0 | MMLU-Pro 78,5 | HF oficial |

No se dispone de comparativas con otros modelos cuantizados para Tensix ni con alternativas de razonamiento de 4B en hardware no-GPU, por lo que esa informacion no esta disponible.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia: la KL media de BFP4 (0,04599) es aproximadamente 53 veces mayor que la de BFP8 (0,00087), por lo que BFP4 puede degradar salidas en tareas de razonamiento largo.
- El modo thinking es obligatorio y la etiqueta think inicial se inyecta via plantilla; la salida puede contener solo la etiqueta de cierre, algo que rompe parsers que esperan la etiqueta de apertura.
- La card advierte de una mayor longitud de razonamiento: el consumo de tokens puede ser elevado en produccion.
- Evaluacion de calidad limitada a 16.256 posiciones en ingles y coreano; no hay cobertura publicada de otros idiomas ni de tareas de codigo o matematicas para la version cuantizada.
- La coincidencia greedy con Transformers es 31+1/32 en BFP8 con 1 y 4 chips, es decir, existe una discrepancia ocasional respecto al BF16 de referencia.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad especificas.
- Restriccion de hardware: solo funciona en aceleradores Tenstorrent con la pila tt-metal/ttnn; no se indica soporte para CUDA, ROCm ni CPU.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El repo tiene un tamano total de 7,5 GB porque incluye ambas carpetas; en despliegue conviene descargar solo una de ellas (`--include "bfp8-packed/*"`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Benchmarks detallados del repo: BENCHMARKS.md (dentro del repositorio de Hugging Face del modelo)
