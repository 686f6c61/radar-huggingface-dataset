# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una distribucion cuantizada de Qwen/Qwen3-8B-Base, un modelo de lenguaje causal denso de 8.200 millones de parametros desarrollado originalmente por el equipo Qwen (Alibaba). La publica el proyecto comunitario Xylolabs y su proposito es ejecutar el modelo sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante los formatos de bloque en coma flotante `bfloat4_b` y `bfloat8_b` que soporta el stack `tt-metal`/`ttnn`/`tt-forge`.

El modelo base cuenta con 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens. La relevancia de este empaquetado es practica: ofrece pesos ya convertidos y verificados para hardware Tenstorrent, junto con mediciones de rendimiento y de degradacion (KL) frente al modelo original, lo que permite desplegar un LLM de 8B en aceleradores no-GPU con coste energetico por token cuantificado.

El repositorio ocupa 13,8 GB e incluye dos variantes empaquetadas: `bfp4-packed/` (6,404 GB, atencion y MLP en `bfloat4_b`, resto en BF16) y `bfp8-packed/` (9,877 GB, atencion y MLP en `bfloat8_b`, resto en BF16). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA 32 Q / 8 KV, 36 capas, qk layernorm |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block floating point `bfloat4_b` y `bfloat8_b` (atencion y MLP cuantizadas; resto en BF16) |
| Idiomas soportados | No disponibles en esta ficha; el modelo base Qwen3 se entrena sobre 119 idiomas, y las mediciones de KL se hacen sobre texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`), descomprimibles a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repositorio | 13,8 GB |
| Modelo base | Qwen/Qwen3-8B-Base |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) |
| Software requerido | `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`, `tt-metal`, `tt-forge` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal denso de Qwen3, con 36 capas y atencion de consultas agrupadas (GQA) de 32 cabezas de consulta y 8 de clave/valor, mas normalizacion qk layernorm en todas las capas. Qwen3-8B-Base fue preentrenado en tres fases sobre 36 billones de tokens en 119 idiomas: la primera centrada en modelado de lenguaje general, la segunda en razonamiento (STEM, codigo, logica) y la tercera en comprension de contexto largo, extendiendo las secuencias hasta 32.000 tokens. El ajuste de hiperparametros se guio por estudios de leyes de escala aplicados por separado a modelos densos y MoE. No consta en la informacion disponible si el modelo base incorpora RLHF o DPO; es una version de preentrenamiento (sufijo Base).

La contribucion especifica de este repositorio es la cuantizacion con block floating point en formato Tensix. El proceso se apoya en la herramienta `tensix-bfp-gptq` (cuantizacion posterior al entrenamiento tipo GPTQ hacia BFP). La atencion y el MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanece en BF16. Las metricas publicadas de divergencia son una KL media de 0,04163 para la variante 4 bits y 0,00161 para la de 8 bits, medidas sobre 8.184 posiciones de texto plano en ingles y coreano. La decodificacion greedy coincide con Transformers en 32 de 32 casos, con una PCC minima por capa de 0,999956.

## Capacidades

- Generacion de texto autoregresiva en modo preentrenamiento: al ser una version Base, no incluye ajuste por instrucciones ni modo de razonamiento explicito.
- Modelado de lenguaje de proposito general, conocimiento factual, generacion creativa y resumen a partir de contexto.
- Capacidad de contexto largo: hasta 32.768 tokens, con la tercera fase de preentrenamiento orientada a secuencias de hasta 32.000 tokens.
- Codigo y matematicas: la segunda fase de preentrenamiento refuerza STEM, programacion y razonamiento logico, aunque el repositorio no publica evaluaciones especificas de estas tareas.
- Multilingue: el modelo base esta preentrenado en 119 idiomas; las verificaciones de cuantizacion del empaquetado solo cubren ingles y coreano.
- Capacidad de modelo base reutilizable: admite ajuste fino, SFT, DPO o RLHF posteriores para construir modelos conversacionales o de agentes.
- No dispone de vision, audio, tool calling ni soporte de agentes integrado en esta variante.

## Casos de uso

- Fine-tuning especifico de dominio en hardware Tenstorrent: usar `bfp8-packed/` como punto de partida con divergencia baja (KL 0,00161) para adaptar el modelo a un vocabulario tecnico o regulatorio y ejecutar la inferencia en un TT-QuietBox 2 sin GPU.
- Generacion de texto de alto rendimiento energetico en entornos locales: en Blackhole p300c con un solo chip, la variante de 4 bits alcanza 81,09 tokens/s en regimen estable con 1,034 J/token, lo que permite servir generacion de texto en un nodo de ~84 W en lugar de una GPU.
- Completado y autocompletado de codigo en entornos de desarrollo aislados: el modelo conoce codigo por su fase de preentrenamiento y puede servir como motor de completado en un IDE interno donde no se admiten dependencias de CUDA.
- Investigacion en cuantizacion de bajo bit: el repositorio proporciona tanto la KL media como la coincidencia exacta greedy frente a Transformers, lo que convierte al modelo en un banco de pruebas reproducible para estudiar formatos BFP en aceleradores especializados.
- Extraccion de representaciones y evaluacion de perplejidad: al ser un modelo base con pesos verificados contra el original, resulta adecuado para medir el impacto de la cuantizacion en tareas de lenguaje antes de invertir en ajuste fino.
- Despliegue en sistemas embebidos o industriales con aceleradores Tenstorrent: el perfil de 1 a 4 chips con throughput escalando de 75 a 117 tokens/s en steady state permite integrar un LLM de 8B en un rack de baja potencia para generacion de informes o extraccion de datos.
- Reproduccion de baseline para estudios de eficiencia: las tablas de pp512, tg128, d4096, potencia y J/token por numero de chips constituyen una referencia directa para comparar estrategias de paralelismo tensor (TP2 y TP4) entre formatos de 4 y 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio si publica metricas de fidelidad de la cuantizacion y de rendimiento en hardware Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0).

| Variante | Chips | pp512 | tg128 d0 | tg128 d4096 | Steady state | Potencia (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

Fidelidad de la cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 6,404 | 0,04163 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 9,877 | 0,00161 |

## Requisitos de hardware

- Hardware especifico: el repositorio esta empaquetado para Tenstorrent Tensix y no funciona en GPU convencionales sin conversion previa a BF16 con `tensix_bfp.packed unpack`.
- Despliegue minimo: un chip Blackhole p300c con 83,9 W de consumo en la variante 4 bits; se recomienda TP2 con `bfp4-packed/` para el mejor equilibrio de rendimiento por vatio (117,57 tokens/s estables con 141,9 W y 1,207 J/token).
- Escalado: TP4 aumenta pp512 hasta 5.598 (4 bits) y 5.619 (8 bits), pero empeora el coste por token (1,937 y 2,377 J/token respectivamente).
- Memoria: el paquete 4 bits ocupa 6,404 GB y el de 8 bits 9,877 GB en disco; el repositorio completo suma 13,8 GB.
- VRAM estimada en GPU: no disponible en la informacion proporcionada. Un modelo de 8.200 millones de parametros en BF16 requeriria del orden de 16,4 GB de pesos mas cache KV, pero no hay mediciones publicadas para esta distribucion en GPU.
- Software de despliegue: `tensix-runner` v0.2.0 o superior, con `ttnn 0.83.0`, `tt-metal` y `tt-forge`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no se publican latencias absolutas por peticion, solo throughput de prefill (pp512) y de generacion (tg128) en varias profundidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Qwen3-8B-Base-Tenstorrent-Tensix (este) | 8,2B | 32.768 | Tenstorrent Tensix | BFP 4 y 8 bits | Apache 2.0 |
| Qwen/Qwen3-8B-Base | 8,2B | 32.768 | GPU y CPU (BF16) | No cuantizado | Apache 2.0 |
| Qwen/Qwen3-8B | 8,2B (post-entrenado) | 32.768 | GPU y CPU | No cuantizado en el repo original | Apache 2.0 |

No se dispone de datos de rendimiento comparativo frente a otras cuantizaciones de 8 bits o 4 bits ejecutadas en GPU, ni de modelos comparables publicados para el mismo hardware Tensix, por lo que la comparacion se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo Base preentrenado: no sigue instrucciones de forma fiable y no debe usarse directamente como asistente conversacional sin ajuste posterior.
- Riesgo de alucinacion y de contenido factualmente incorrecto inherente a un modelo de lenguaje sin ajuste de seguridad.
- La cuantizacion a `bfloat4_b` introduce una divergencia no trivial (KL media de 0,04163 frente a 0,00161 en 8 bits); para tareas sensibles se recomienda la variante de 8 bits, con peor rendimiento energetico (1,628 J/token frente a 1,034 en un chip).
- Las verificaciones de cuantizacion solo cubren 8.184 posiciones de texto plano en ingles y coreano; el comportamiento en otros idiomas no esta medido.
- La coincidencia greedy con Transformers (32/32) se evaluo con una configuracion concreta (batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`) y fechas de commit especificas de `tensix-runner`; cambios de version pueden alterar el resultado.
- Requiere hardware Tenstorrent; no es un repositorio portable a GPU o CPU sin desempaquetar a BF16 y lo abandonado de `ttnn`/`tt-metal` assume complejidad operativa alta en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El modelo base Qwen3 requiere `transformers >= 4.51.0`; con versiones anteriores aparece un `KeyError: 'qwen3'`.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio por los cambios introducidos respecto al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarkes del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
