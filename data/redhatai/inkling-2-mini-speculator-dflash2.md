# RedHatAI/Inkling-2-Mini-speculator.dflash2

## Resumen

Inkling-2-Mini-speculator.dflash2 es un modelo borrador (draft model) de decodificacion especulativa entrenado por RedHatAI para acelerar la inferencia del modelo verificador thinkingmachines/Inkling-2-Mini. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que el verificador valida en paralelo, reduciendo el numero de pasos de decodificacion secuencial y aumentando el throughput sin alterar la distribucion de salida del modelo base.

El checkpoint emplea la tecnica DFlash2, implementada en la libreria Speculators del proyecto vLLM, y se sirve mediante el metodo `dflash` de decodificacion especulativa de vLLM. Consta de 3 capas decoder densas con 385,8 millones de parametros en BF16, atencion con 24 cabezas de consulta y 8 cabezas KV (dimension 128), hidden size de 2.304 y FFN de 9.216, sobre un vocabulario de 201.024 entradas.

Su relevancia practica es directa: con bloques de borrador de tamano 8 y seleccion de candidatos de rango 256 con top 16, el modelo alcanza longitudes de aceptacion de entre 3,37 y 5,43 tokens por paso de verificacion segun el benchmark, lo que se traduce en ganancias de throughput significativas en despliegues de vLLM con el verificador Inkling-2-Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (modelo borrador de decodificacion especulativa, DFlash2) |
| Parametros totales | 385.819.392 (385,8 M) en BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma independiente; hereda la del verificador (hasta 1.048.576 tokens publicados, con pruebas experimentales hasta 1.204.224) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code) |

Especificaciones internas del borrador:

| Componente | Valor |
|---|---|
| Capas | 3 capas decoder densas |
| Atencion | 24 cabezas de consulta, 8 cabezas KV, dimension de cabeza 128 |
| Hidden size / FFN | 2.304 / 9.216 |
| IDs de captura del verificador | [0, 41, 42, 47, 48] |
| Tamano de bloque de borrador | 8, con muestreo de ancla activado |
| Selector de candidatos | Rango 256, top 16 candidatos |
| Vocabulario | 201.024 entradas, token de mascara ID 200058 |

## Arquitectura y entrenamiento

El modelo es un borrador ligero de 3 capas densas que consume los IDs de captura del verificador `[0, 41, 42, 47, 48]` y produce propuestas de tokens en bloques de 8 posiciones. La atencion usa 24 cabezas de consulta agrupadas sobre 8 cabezas KV con dimension 128, y la red feed-forward tiene 9.216 unidades internas sobre un hidden size de 2.304. El mecanismo DFlash2 incorpora muestreo de ancla y un selector de candidatos de rango 256 con top 16, disenado para mejorar la tasa de aceptacion en las posiciones mas profundas del bloque.

El entrenamiento se realizo con la libreria Speculators del proyecto vLLM, orientada a producir borradores compatibles con el motor de inferencia vLLM. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint se sirve con el metodo `dflash` de vLLM, con parametros de muestreo probabilistico del borrador y rechazo estandar, y soporta verificacion adaptativa (desactivada en la configuracion de ejemplo).

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre el verificador Inkling-2-Mini.
- Aceptacion de bloques de hasta 8 tokens por paso de verificacion, con tasas de aceptacion dependientes de la tarea.
- Funcionamiento con muestreo probabilistico del borrador (`draft_sample_method: probabilistic`) y rechazo estandar (`rejection_sample_method: standard`).
- Compatibilidad con el parser de razonamiento `inkling` del verificador.
- Soporte de contexto largo: evaluado en MRCR 8-needle con prompts de hasta 1.196.481 tokens y aceptacion estable (longitud de aceptacion agrupada de 4,558 en 800 peticiones).
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling ni agentes por si mismo, y no tiene capacidades multilingues propias mas alla de las que hereda del verificador.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: desplegar Inkling-2-Mini con `--speculative-config` apuntando a este checkpoint y `num_speculative_tokens` entre 7 y 8 para reducir la latencia por token generado en cargas de alta concurrencia (hasta 128 secuencias concurrentes en la configuracion de ejemplo).
- Servicio de razonamiento matematico: en GSM8K y Math500 la longitud de aceptacion alcanza 5,43 y 4,44 tokens por paso respectivamente, lo que hace al borrador especialmente rentable en pipelines de resolucion de problemas numericos.
- Generacion de codigo asistida: en HumanEval y MBPP la aceptacion se situa en 4,36 y 4,44 tokens por paso, adecuado para asistentes de codigo con muchos turnos cortos donde el coste de verificacion domina.
- Procesamiento de documentos largos (RAG y summarization): con aceptacion de 3,96 y 3,92 tokens por paso en SPEED-Bench, y aceptacion sostenida por encima de 4,5 en prompts de 64K a 1M tokens, es util en pipelines de recuperacion aumentada y resumen de documentacion extensa.
- Chat multi-turno y atencion al cliente: con 3,37 tokens de aceptacion en MT-Bench y 3,50 en razonamiento, permite servir conversaciones con `--max-model-len 32768` y `--max-num-seqs 128` manteniendo el throughput.
- Evaluacion comparativa de decodificacion especulativa: el checkpoint incluye metricas por posicion y por categoria (SPEED-Bench, MRCR) que permiten reproducir experimentos de aceptacion y calibrar `num_speculative_tokens` en funcion del perfil de carga.
- Reduccion de coste en clusters H100: con tensor parallel size 4 en H100, el borrador mantiene longitudes de aceptacion de 4,16 a 4,95 en prompts de 4K a 512K tokens, lo que amortiza el coste de verificacion en despliegues de gran escala.

## Benchmarks y rendimiento

Aceptacion por posicion en benchmarks publicos (80 conversaciones por benchmark; MT-Bench con dos turnos por conversacion, 160 peticiones):

| Benchmark | Peticiones | Longitud de aceptacion | Aceptacion del borrador | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 | Pos 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 80 | 5,4254 | 55,32% | 87,96% | 76,13% | 65,83% | 56,38% | 48,16% | 41,43% | 35,92% | 30,73% |
| HumanEval | 80 | 4,3609 | 42,01% | 81,91% | 64,58% | 50,43% | 39,79% | 32,13% | 26,41% | 22,13% | 18,70% |
| Math500 | 80 | 4,4385 | 42,98% | 82,26% | 65,45% | 52,25% | 42,18% | 34,01% | 27,82% | 22,22% | 17,65% |
| MBPP | 80 | 4,4364 | 42,95% | 83,17% | 66,36% | 52,63% | 41,78% | 33,39% | 26,80% | 21,76% | 17,74% |
| MT-Bench | 160 | 3,3689 | 29,61% | 75,04% | 52,90% | 36,33% | 25,19% | 18,02% | 12,96% | 9,43% | 7,02% |

Aceptacion en SPEED-Bench (limite de salida de 4.096 tokens; las peticiones cuentan llamadas al modelo, incluyendo turnos en conversaciones multi-turno):

| Categoria | Peticiones | Longitud de aceptacion | Aceptacion del borrador |
|---|---:|---:|---:|
| Coding | 89 | 4,1102 | 38,88% |
| Humanities | 16 | 2,8209 | 22,76% |
| Math | 36 | 5,1151 | 51,44% |
| Multilingual | 80 | 3,3982 | 29,98% |
| QA | 80 | 3,3672 | 29,59% |
| RAG | 105 | 3,9570 | 36,96% |
| Reasoning | 190 | 3,5043 | 31,30% |
| Roleplay | 158 | 2,8309 | 22,89% |
| STEM | 12 | 2,9936 | 24,92% |
| Summarization | 80 | 3,9225 | 36,53% |
| Writing | 84 | 2,9841 | 24,80% |
| Pooled | 930 | 3,3879 | 29,85% |

Aceptacion en contexto largo (MRCR 8-needle, 800 peticiones, 8 propuestas de borrador, temperatura 1,0, esfuerzo de razonamiento maximo, limite de salida de 4.096 tokens, tensor parallel size 4 en H100):

| Longitud de prompt | Peticiones unicas | Longitud de aceptacion agrupada |
|---|---:|---:|
| 4K-8K | 89 | 4,165 |
| 8K-16K | 89 | 4,259 |
| 16K-32K | 101 | 4,356 |
| 32K-64K | 97 | 4,517 |
| 64K-128K | 109 | 4,756 |
| 128K-256K | 98 | 4,954 |
| 256K-512K | 98 | 4,724 |
| 512K-1M | 92 | 4,516 |
| Mas de 1M | 27 | 4,810 |
| Overall | 800 | 4,558 |

El prompt mas largo evaluado fue de 1.196.481 tokens, servido con un limite de contexto experimental de 1.204.224 tokens. Con 4.096 tokens de salida, 772 peticiones encajan en el limite publicado del verificador de 1.048.576 tokens, con una longitud de aceptacion agrupada de 4,547.

## Requisitos de hardware

- El borrador pesa 385,8 M de parametros en BF16, aproximadamente 0,8 GB de checkpoint, por lo que la VRAM adicional para el borrador es inferior a 1 GB en BF16.
- La VRAM dominante la determina el verificador Inkling-2-Mini, no el borrador. La configuracion de ejemplo usa `--gpu-memory-utilization 0.88`.
- GPU de referencia en las pruebas publicadas: H100 con tensor parallel size 4 para evaluacion de contexto largo.
- La configuracion de servicio de ejemplo usa `--tensor-parallel-size 1`, por lo que el borrador puede convivir con el verificador en una sola GPU siempre que el verificador quepa.
- Opciones de despliegue: vLLM con soporte de Inkling-2-Mini y DFlash2 (metodo `dflash`). No se documentan en la informacion disponible opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; las metricas disponibles son longitudes de aceptacion y tasas de aceptacion por posicion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos frente a otros borradores de decodificacion especulativa (por ejemplo, borradores EAGLE, Medusa o draft models de otros modelos base). La comparativa directa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Es un modelo borrador, no un modelo generativo autonomo: no debe desplegarse como modelo de chat ni de generacion de texto.
- La licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del repositorio y la del modelo base thinkingmachines/Inkling-2-Mini antes de usarlo en produccion.
- La aceptacion depende fuertemente de la tarea: en Roleplay (22,89%) y Humanities (22,76%) la longitud de aceptacion cae por debajo de 3 tokens por paso, por lo que la ganancia de throughput es menor en esos dominios.
- Las tasas de aceptacion por posicion decaen con la profundidad del bloque (por ejemplo, en MT-Bench se pasa del 75,04% en la posicion 1 al 7,02% en la posicion 8), lo que limita el beneficio de aumentar `num_speculative_tokens` por encima de 8.
- Requiere una build de vLLM con soporte de Inkling-2-Mini y DFlash2 y `custom_code`, lo que restringe la portabilidad a otros motores de inferencia.
- La configuracion de ejemplo desactiva el prefix caching (`--no-enable-prefix-caching`) y la verificacion adaptativa (`enable_adaptive_verification: false`); alterar estos ajustes puede cambiar las metricas de aceptacion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del borrador; estos dependen del verificador Inkling-2-Mini.
- El checkpoint fue creado en diciembre de 2026 y actualizado el 16 de diciembre de 2026; conviene revisar revisiones posteriores antes de fijar una version en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Libreria Speculators de vLLM: https://github.com/vllm-project/speculators
- Proyecto vLLM: https://github.com/vllm-project/vllm
