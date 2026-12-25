# puggykk/Qwen4-35B-A3B-FP8-RNGD-2chip-mtp-k1-experimental

## Resumen

Qwen4-35B-A3B-FP8-RNGD-2chip-mtp-k1-experimental es un paquete de reproducción experimental publicado por puggykk sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un MoE de unos 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos. No es un modelo nuevo: es una demostración reproducible de decodificación especulativa con la capa MTP (multi-token prediction) del propio Qwen4 como modelo borrador con K=1, ejecutada sobre dos chips NPU FuriosaAI RNGD.

El paquete incluye código de motor, arnés de medición, cachés de compilación y pesos, y está pensado para validar una medición concreta: decodificación greedy de una única petición a la vez con y sin especulación MTP. El resultado pre-registrado es una mejora de TPOT (tiempo por token de salida) de 1,417x en el caso primario (límite inferior unilateral del 95 %: 1,374) y un ahorro energético de 1,379x por token en las dos tarjetas RNGD.

Es relevante ahora porque documenta de forma rigurosa (pre-registro, bloques pareados a nivel de proceso, intervalos de confianza) una técnica de aceleración aplicada a hardware NPU propietario, un área donde escasean mediciones reproducibles. El autor advierte explícitamente de que el paquete es experimental y no certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP (multi-token prediction) y atención con estado gated delta-net (GDN), según la model card del paquete |
| Parametros totales | ~35.000 millones (según denominación Qwen4-35B-A3B); cifra exacta no disponible |
| Parametros activos | ~3.000 millones (según denominación A3B); cifra exacta no disponible |
| Longitud de contexto | 32.768 tokens por petición en el motor sellado incluido; el paquete no aplica a los certificados de 32K ni 98K |
| Tipos de cuantizacion | FP8 (modelo base Qwen4-35B-A3B-FP8); tipos adicionales no disponibles |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache-2.0 solo para el código de motor y arnés; las cachés compiladas y los ficheros de kernel derivados del SDK de FuriosaAI no están bajo Apache-2.0 |
| Formato de pesos | Safetensors (tags del repo: safetensors, furiosa, rngd, npu); repo de 67,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de Qwen con una capa MTP dedicada. El paquete experimental no reentrena ni ajusta el modelo: reutiliza la capa MTP como borrador para decodificación especulativa K=1. Tras cada token confirmado, la capa MTP propone un token adicional y el modelo principal verifica ambas posiciones en una única llamada de dos posiciones. Si el borrador coincide con la elección greedy del principal se confirman dos tokens; si no, uno. La llamada de dos posiciones emplea un kernel GDN nuevo (denominado U5v) que ejecuta dos pasos de decodificación del estado gated delta-net en un solo programa.

No hay datos disponibles sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni ajustes posteriores del modelo base. La innovación destacable del paquete es la integración de la especulación MTP en el motor sellado de un solo slot sobre dos chips NPU RNGD, con motores de servicio alternativos publicados por el mismo autor (fbxk).

## Capacidades

- Generación de texto autoregresivo en modo greedy, con decodificación especulativa MTP K=1 opcional.
- Razonamiento y generación de código heredados del modelo base Qwen4 (capacidades específicas no documentadas en el paquete).
- Atención dispersa (sparse attention) en contextos de 4.096 tokens, con tasa de aceptación MTP de 0,924 en el conjunto de prompts de 4.096 tokens.
- Ejecución sobre NPU FuriosaAI RNGD (dos chips) mediante el motor sellado de un solo slot.
- Capacidad de medición reproducible: el paquete incluye arnés pre-registrado, estadísticas por bloque y shadow-run de aceptación (0,8289 en NPU frente a 0,8286 en CPU).
- No se documentan tool calling, function calling, soporte de agentes, visión, audio, modo thinking ni capacidades multilingües.

## Casos de uso

- Investigación en decodificación especulativa: el paquete permite reproducir un experimento pre-registrado de MTP K=1 con motor, arnés y pesos incluidos, para validar tasas de aceptación y ganancias de TPOT en NPU.
- Evaluación de hardware FuriosaAI RNGD: sirve para comparar rendimiento y consumo energético por token con y sin especulación sobre dos tarjetas RNGD (138,6 W → 137,4 W de potencia media, con reducción de J/token de 2,584 a 1,915).
- Medición de eficiencia energética en despliegues NPU: el hartware de muestreo incluido permite calcular integrando la potencia de ambas tarjetas joules por token y joules por petición (330,8 J → 245,1 J en la petición primaria).
- Benchmarking interno de kernels GDN: el kernel U5v de dos posiciones permite estudiar el coste de ejecutar dos pasos de estado en un único programa frente a dos llamadas.
- Integración base para motores de servicio: aunque este paquete no incluye servidor HTTP, sirve como referencia para conectar la ruta MTP a los paquetes de servicio del autor (32K 4-slot, 98K 1-slot o KV dinámico experimental).
- Reproducción de experimentos con control estadístico: bloques pareados a nivel de proceso y veredicto con cota inferior del 95 % permiten auditar resultados de aceleración en entornos de investigación.

## Benchmarks y rendimiento

| Prompt set | Tokens de salida | Ratio TPOT (ejecución informada) | Cota inferior 95 % unilateral | Primera ejecución | Aceptación MTP |
|---|---|---|---|---|---|
| Prompt de 1.024 tokens (primario) | 128 | 1,417 | 1,374 | 1,449 (1,391) | 0,841 |
| Prompt de 4.096 tokens (sparse attention) | 128 | 1,485 | 1,463 | 1,549 (1,495) | 0,924 |
| 14 prompts de chat | 256 | 1,376 | 1,349 | 1,410 (1,375) | 0,784 |

Mediana de TPOT por proceso (arm A → arm B): 16,63 → 11,60 ms (1.024), 17,68 → 11,88 ms (4.096) y 16,03 → 11,68 ms (chat). La mediana de TTFT sube ligeramente con MTP: 302 → 346 ms, 1.431 → 1.469 ms y 183 → 199 ms; la guarda pre-registrada del prompt primario se cumplió (+39,7 ms frente a un límite de 46,0 ms).

| Prompt set | J/token, MTP off → on (mediana) | Potencia media de dos tarjetas, W | J por petición | Ratio off/on, media geométrica de 12 bloques | Cota inferior 95 % unilateral |
|---|---|---|---|---|---|
| Prompt de 1.024 tokens, 128 tokens de salida | 2,584 → 1,915 | 138,6 → 137,4 | 330,8 → 245,1 | 1,379 | 1,347 |
| 14 prompts de chat, 256 tokens de salida | 2,303 → 1,715 | 138,9 → 140,5 | 589,7 → 439,1 | 1,340 | 1,327 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Hardware objetivo: dos chips NPU FuriosaAI RNGD; no es ejecutable en GPU estándar sin adaptación del motor.
- Repo de 67,0 GB, coherente con pesos FP8 de un MoE de ~35B más cachés de compilación; no se documenta la distribución exacta entre pesos y cachés.
- VRAM/DRAM por tarjeta: no disponible.
- GPU recomendadas: no aplica; no hay información sobre ejecución en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; el paquete está sellado para NPU.
- Opciones de despliegue: motor sellado de un solo slot incluido en el paquete (capacidad por petición de 32.768 tokens); para servir el modelo, usar los paquetes fbxk del autor (32K 4-slot, 98K 1-slot, KV dinámico experimental).
- Latencia y throughput medidos: TPOT mediano de 11,60 ms (MTP activado, prompt de 1.024 tokens, un solo slot, greedy) y TTFT mediano de 346 ms; throughput agregado no disponible.
- Consumo: 138,6 W de media en las dos tarjetas con MTP desactivado y 137,4 W con MTP activado en el caso primario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-RNGD-2chip-mtp-k1-experimental | ~35B totales / ~3B activos | 32.768 tokens en el motor incluido | TPOT 11,60 ms con MTP K=1 en dos RNGD; ratio 1,417x | Apache-2.0 solo para código de motor y arnés | Paquete experimental en Hugging Face |
| Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k | Mismo modelo base | 32K, 4 slots | Servidor de producción certificado (según autor) | No disponible | Paquete de servicio del mismo autor |
| Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot | Mismo modelo base | 98K, 1 slot | Servidor de producción certificado (según autor) | No disponible | Paquete de servicio del mismo autor |
| Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental | Mismo modelo base | KV dinámico | Experimental | No disponible | Paquete del mismo autor |

Los tres paquetes fbxk comparables son del mismo autor y del mismo modelo base; en la información disponible no hay modelos de terceros en la misma categoría (especificación sobre NPU RNGD) para comparar.

## Limitaciones y advertencias

- Paquete experimental y no certificado; el propio autor indica que no es un servidor.
- No incluye servidor HTTP; para servir el modelo deben usarse los paquetes fbxk.
- La ruta MTP no se ha conectado a los motores de servicio del autor; no se han probado peticiones concurrentes, batching, sampling ni contextos largos con MTP.
- Las certificaciones de los paquetes de 32K y 98K no se aplican a este paquete.
- Las mediciones se limitan a decodificación greedy de una petición a la vez, con longitud de salida fija y fin de secuencia ignorado.
- La licencia Apache-2.0 solo cubre código de motor y arnés; las cachés compiladas y los ficheros de kernel derivados del SDK de FuriosaAI tienen condiciones distintas, lo que introduce riesgo legal en uso comercial si se redistribuyen.
- La medición energética no incluye potencia de host ni de CPU (no medible en el contenedor del autor); la ejecución de energía tuvo una carga de host no relacionada (loadavg 18,9-23,1) registrada por el autor.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; el paquete no evalúa calidad de las respuestas, solo latencia y consumo.
- Idiomas soportados: no disponibles.
- El tokenizador y la compatibilidad con el ecosistema transformers convencional no están documentados; el paquete es específico de NPU FuriosaAI.

## Enlaces

- Hugging Face: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-RNGD-2chip-mtp-k1-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Espejo de código fuente (solo lectura): https://github.com/alexxony/fbxk-qwen4-rngd/tree/main/mtp-k1-exp
- Paquete de servicio 32K 4-slot: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k
- Paquete de servicio 98K 1-slot: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot
- Paquete KV dinámico experimental: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental
