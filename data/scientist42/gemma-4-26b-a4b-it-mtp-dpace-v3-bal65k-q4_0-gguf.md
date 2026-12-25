# Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF

## Resumen

Este repositorio contiene un drafter MTP (Multi-Token Prediction) de 4 capas y 277 MiB para `gemma-4-26B-A4B-it-qat`, pensado para decodificación especulativa sin pérdida (`lossless`, `TVD = 0`) en `llama.cpp` con el modo `--spec-type draft-mtp`. Lo publica el usuario Scientist42 (organización/alias no verificada) sobre la base de los modelos de Google, y su función no es generar respuestas finales por sí mismo: acelera la inferencia del target `gemma-4-26B-A4B-it-qat` proponiendo tokens que luego se verifican de forma exacta contra el modelo objetivo.

La aportación técnica concreta de esta v3 es una tabla `d2t` equilibrada de 65.536 filas que sustituye el auto-slicing ascendente por defecto de llama.cpp sobre el vocabulario de 262.144 tokens de Gemma-4. Según el autor, eso reduce la tasa de fuera de vocabulario en prosa alemana del 15,23 % al 2,73 % sin aumentar el consumo de VRAM respecto al corte automático de 65K, y mantiene planas las métricas en código, matemáticas y JSON.

Es relevante ahora porque el QAT de Gemma 4 en Q4_0 y los drafters MTP específicos para arquitecturas no estándar son la vía práctica para llevar un MoE de ~26B con 4B activos a latencias interactivas y throughput de 284-503 tok/s en una única RTX 3090 con 24 GB, sin recurrir a cuantizaciones agresivas de mayor pérdida. No obstante, las cifras publicadas corresponden a un fork propio de llama.cpp y no a la versión upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTP (multi-token prediction) de 4 capas como drafter de decodificación especulativa para `gemma-4-26B-A4B-it-qat` |
| Parametros totales | no disponible (tamaño del artefacto: 277 MiB el drafter principal; 37 MiB el sidecar opcional `d2t`) |
| Parametros activos | no disponible para el drafter; el modelo objetivo base es A4B (no se detalla el número) |
| Longitud de contexto | 131.072 tokens declarados en la cabecera GGUF del drafter (verificado en vivo hasta 57,3K) |
| Tipos de cuantizacion | Q4_0 (drafter y sidecar) |
| Idiomas soportados | en, de (tags); capacidades multilingües del modelo base, no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); `mtp-gemma-4-26B-dpace-v3-d2t-bal65k-Q4_0.gguf` y `g4_26b_dpace_v3_d2t_bal65k_sidecar.gguf` |

## Arquitectura y entrenamiento

El drafter es una red de 4 capas acoplada a las capas KV del modelo objetivo mediante la ruta `gemma4-assistant`, con horizonte de borrador recomendado `K = 3` (`--spec-draft-n-max 3 --spec-draft-p-min 0`). Su innovación principal es la tabla `d2t` (token del drafter a token del target) de 65.536 filas construida con un reparto equilibrado entre dominios (inglés, alemán, código, matemáticas, JSON y STEM), denominada "balanced 65K". Sin esa tabla, llama.cpp recorta el vocabulario de 262.144 tokens de Gemma 4 a los primeros 65.536 IDs ascendentes (tid <= 94.298), lo que deja fuera subpalabras de alto ID y produce un 15,23 % de OOV en prosa alemana; con la tabla equilibrada baja al 2,73 % sin coste extra de VRAM.

La verificación es exacta: los pesos del modelo objetivo no se modifican y el rechazo se aplica según la distribución del target, de modo que la distribución de salida se preserva (TVD = 0). Los datos de entrenamiento o calibración del drafter, el número de tokens utilizados y el procedimiento de RLHF/DPO no están disponibles en la información proporcionada. El autor advierte que las cifras de throughput se midieron en su fork de llama.cpp `orion/wave95-stream-push`, con FlashAttention en Q8_0, `GPU-WHILE` y ventanas de KV solo para el drafter.

## Capacidades

- Decodificación especulativa sin pérdida (`TVD = 0`) para `gemma-4-26B-A4B-it-qat`, con factor de aceleración medido de 1,25x a 1,49x frente a decodificación plana.
- Sincronización de vocabulario mediante tabla `d2t` equilibrada de 65.536 filas, con especial atención a inglés, alemán, código, matemáticas, JSON y STEM.
- Modo de decodificación greedy y muestreo oficial (`T = 1.0, k = 64, p = 0.95`) soportados en las pruebas publicadas.
- Uso en contexto largo: aceptación estable (`E[tau] = 3.05 .. 3.28`) hasta 57,3K tokens con `K = 3`.
- Ejecución en `llama-server` con flags estándar (`--jinja`, kv cache cuantizada `q8_0`, `-fa on`).
- No genera respuestas por sí solo ni incluye capacidades de visión, audio o tool calling: heredadas únicamente del modelo objetivo, no del drafter.
- Multilingüe: etiquetas `de` y `en`; el resto de idiomas no está documentado.

## Casos de uso

- Servidor de inferencia interactivo en una RTX 3090 24 GB: montar `llama-server` con el target `gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf` y el drafter MTP con `K = 3` para pasar de ~256 tok/s a ~323 tok/s en contexto de 32,8K y de ~326 tok/s a ~487 tok/s en contexto corto, sin tocar los pesos del target.
- Despliegue europeo con requisitos de calidad en alemán: la tabla `d2t` equilibrada baja el OOV en prosa alemana del 15,23 % al 2,73 %, lo que permite ofrecer inferencia acelerada en alemán sin degradar la aceptación ni la distribución de salida.
- Asistentes de código y generación de JSON estructurado: el autor reporta cero regresión en el suite `EN_CODE` (503,61 tok/s frente a 504,08 tok/s de auto-65K), así que el drafter es seguro para pipelines con salida estructurada donde no se tolera cambio de distribución.
- Atención a documentos largos en local: con ventanas de KV solo para el drafter y `K = 3`, se mantiene 1,25x de aceleración a 57,3K tokens, adecuado para resúmenes y análisis de contratos o expedientes extensos en hardware de un solo GPU.
- Evaluación comparativa de drafters: contexto de experimento reproducible (6 pares AB/BA contrabalanceados, `p_perm = 0.0312`, hashes SHA-256 publicados) para jueces técnicos que necesiten validar ganancias de decodificación especulativa en arquitecturas Gemma 4.
- Integración en herramientas de desarrollo con llama.cpp: usar el sidecar opcional `g4_26b_dpace_v3_d2t_bal65k_sidecar.gguf` (37 MiB) para sustituir la tabla `d2t` sin reinstalar el drafter completo en entornos ya desplegados.
- Benchmarking de cuantización QAT: al ser un artefacto Q4_0 alineado con el QAT del target, sirve para medir el impacto real de la cuantización en tareas multilingües comparando frente al vocabulario completo de 262K.

## Benchmarks y rendimiento

Los datos provienen de pruebas del autor en una RTX 3090 24 GB (`VmSwap = 0 kB`, `TVD = 0`), sin dejar de lado que se midieron en un fork de llama.cpp.

Vocabulario retenido y aceptación (N = 2.048 tokens):

| Metrica | Auto-65K | Bal-65K (v3) | Referencia 262K |
| :--- | ---: | ---: | ---: |
| OOV en prosa alemana | 15,23 % | 2,73 % | 0,00 % |
| Acierto top-1 (k=1) en aleman | 61,52 % | 70,12 % (+8,59 pp) | 71,68 % |
| E[tau_4] en aleman | 2,284 | 2,641 (+15,65 %) | 2,728 |
| Delta no-DE (codigo/matas/JSON) | 0,00 pp | -0,39 a +0,39 pp | 0,00 pp |

Gate AB/BA contrabalanceado (6 pares, p_perm = 0,0312 en los suites alemanes):

| Suite | Modo | Auto-65K | Bal-65K (v3) | 262K completo | Ganancia vs Auto-65K |
| :--- | :--- | ---: | ---: | ---: | ---: |
| DE_PURE | Greedy | 318,90 tok/s | 351,17 tok/s | 339,22 tok/s | +10,12 % (6/6) |
| DE_MIX | Greedy | 344,20 tok/s | 364,83 tok/s | 352,36 tok/s | +5,99 % (6/6) |
| EN_CODE | Greedy | 504,08 tok/s | 503,61 tok/s | 483,79 tok/s | -0,09 % (plano) |
| DE_PURE | Muestreo oficial (T=1,0, k=64, p=0,95) | 351,19 tok/s | 380,02 tok/s | n/a | +8,22 % (6/6) |
| DE_MIX | Muestreo oficial | 323,53 tok/s | 340,34 tok/s | n/a | +5,20 % (6/6) |
| EN_CODE | Muestreo oficial | 460,86 tok/s | 461,18 tok/s | n/a | +0,08 % (plano) |

Verificación en contexto largo (K = 3, greedy, paridad bit-exacta):

| Longitud de contexto | Decodificacion plana | Bal-65K K=3 | Aceleracion | E[tau] |
| ---: | ---: | ---: | ---: | ---: |
| 128 | 326,28 tok/s | 487,17 tok/s | 1,49x | 3,20 |
| 16,4K | 277,77 tok/s | 380,77 tok/s | 1,37x | 3,28 |
| 32,8K | 256,52 tok/s | 322,61 tok/s | 1,26x | 3,05 |
| 57,3K | 227,60 tok/s | 284,83 tok/s | 1,25x | 3,28 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible; todas las métricas son de aceptación y throughput del mecanismo especulativo.

## Requisitos de hardware

- VRAM del drafter: 277 MiB para el GGUF principal y 37 MiB para el sidecar opcional, más el KV del drafter cuantizado en `q8_0` cuando se activa `-ctkd q8_0 -ctvd q8_0`.
- VRAM total: dominada por el target `gemma-4-26B-A4B-it-qat` en Q4_K_XL (tamaño exacto no disponible en la información proporcionada); las pruebas se hicieron en una RTX 3090 de 24 GB con `VmSwap = 0 kB`.
- GPU recomendadas: RTX 3090 24 GB como configuración validada; GPUs de 24 GB o más (RTX 4090, A5000, A6000) son candidatas razonables, no verificadas. No se han publicado pruebas con A100, H100 ni otros aceleradores.
- Opciones de despliegue: `llama-server` de llama.cpp con `--spec-type draft-mtp`, `-ngl 99 -ngld 99`, `-fa on`, KV en `q8_0` y `-c 32768`. vLLM, TGI y Ollama no aparecen soportados ni documentados.
- Latencia y throughput: 284,83-503,61 tok/s según contexto y suite con `K = 3` en el fork del autor; la versión stock de llama.cpp obtiene la misma aceptación exacta pero menor tasa absoluta (cifra no publicada).

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Contexto | Licencia | Disponibilidad |
| :--- | :--- | ---: | ---: | :--- | :--- |
| Drafter MTP D-PACE v3 Bal-65K (este) | Drafter especulativo | 277 MiB | 131.072 | Apache 2.0 | GGUF en HF |
| Drafter D-PACE auto-65K (baseline del autor) | Drafter especulativo | no disponible | 131.072 (compartido) | no disponible | citado en la model card |
| Referencia de vocabulario completo 262K | Configuración de drafter | no disponible | 131.072 (compartido) | no disponible | citado en la model card |
| Target `gemma-4-26B-A4B-it-qat` | Modelo final | MoE 26B / 4B activos | no disponible | Apache 2.0 (según tags) | `unsloth/gemma-4-26B-A4B-it-qat-GGUF` |

No hay datos suficientes en la información proporcionada para comparar este drafter con props de terceros (por ejemplo, drafters MTP de otras familias) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Es un componente auxiliar: no sustituye al modelo objetivo y solo aporta valor emparejado con `gemma-4-26B-A4B-it-qat`.
- Las cifras de throughput publicadas se obtuvieron en un fork de llama.cpp (`orion/wave95-stream-push`) con FlashAttention en Q8_0, `GPU-WHILE` y ventanas de KV solo para el drafter. En llama.cpp stock la aceptación exacta se mantiene, pero el tok/s absoluto es menor.
- Caveat de contexto largo en llama.cpp stock: sin ventanas de KV solo para el drafter, cada ronda lee toda la caché KV del contexto K veces y el modo especulativo cae por debajo de la decodificación plana a partir de ~28K tokens con `K = 6`. Para contexto > 28K, usar `K = 3` y ventanas de KV del drafter.
- El autor recomienda explícitamente `K = 3` para contexto largo; `K = 6` no es adecuado en upstream.
- La cabecera GGUF declara 131.072 tokens de contexto, pero la verificación en vivo publicada llega solo hasta 57,3K.
- Los beneficios en alemán están medidos; la mejora real frente al auto-slicing en otros idiomas no europeos no está documentada y debe validarse antes de usarlo en esos entornos.
- Riesgo de alucinación del modelo objetivo intacto: la decodificación sin pérdida preserva la distribución del target, no la mejora.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo día; publicador no verificado y modelo joven, por lo que conviene auditar los hashes SHA-256 publicados antes de desplegar.
- No se detalla la composición del conjunto de calibración de la tabla `d2t`, lo que limita la reproducibilidad independiente del reparto "balanced 65K".
- Licencia Apache 2.0 según los metadatos; el texto de atribución de la model card aparece truncado, así que conviene revisar la licencia del modelo base de Google antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF
- Modelo base (QAT Q4_0 sin cuantizar): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Target GGUF usado en las pruebas: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
