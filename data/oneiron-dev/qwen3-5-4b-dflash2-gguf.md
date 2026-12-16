# oneiron-dev/Qwen3.5-4B-DFlash2-GGUF

## Resumen

Qwen3.5-4B-DFlash2-GGUF es una coleccion de cuantizaciones GGUF de un modelo borrador (draft model) para decodificacion especulativa sobre Qwen/Qwen3.5-4B, publicada por el usuario oneiron-dev. Deriva de SpaceB-Lab/Qwen3.5-4B-DFlash2 y se distribuye bajo licencia Apache 2.0. No es un modelo de proposito general: su funcion es proponer tokens candidatos en paralelo que el modelo objetivo (Qwen3.5-4B) verifica en una sola pasada, acelerando la generacion sin alterar la distribucion de salida del modelo base.

La arquitectura del borrador emplea bloques de 8 tokens (block_size=8), 6 capas con atencion de ventana deslizante de 2048 tokens (SWA-2048) y 8 taps sobre el modelo objetivo. El repositorio incluye variantes con vocabulario completo (Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2) y variantes con recorte de vocabulario mediante cabezas reducidas `d2t` de 65K, 98K y 131K tokens.

Su relevancia practica es inmediata: en una RTX 4090 con llama.cpp upstream, la variante Q4_K_M con cabeza `d2t` de 98K alcanza 499,10 tok/s frente a 232,19 tok/s del modelo objetivo sin borrador, un factor de 2,150x, con 4750 MiB de VRAM pico y cero divergencias codiciosas de margen amplio en el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con 6 capas de atencion de ventana deslizante (SWA-2048), bloque de 8 tokens y 8 taps sobre el modelo objetivo |
| Parametros totales | 1.117.680.128 (segun metadatos del Hub para los pesos del borrador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens por capa (6 capas SWA) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2 (con selector y convolucion causal en F16); cabezas `d2t` en Q4_0 |
| Idiomas soportados | Ingles (segun metadatos del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa disenado para Qwen/Qwen3.5-4B. Su arquitectura consta de 6 capas con atencion de ventana deslizante de 2048 tokens, un tamano de bloque de 8 tokens y 8 taps que extraen representaciones del modelo objetivo para condicionar las propuestas. El vocabulario completo del modelo base es de 248.320 tokens; las variantes VocaTrim `d2t` reducen la cabeza de salida del borrador a 65.536, 98.304 o 131.072 tokens, manteniendo la verificacion contra el vocabulario completo del objetivo.

La conversion a GGUF se realizo desde SpaceB-Lab/Qwen3.5-4B-DFlash2 mediante el script `convert_hf_to_gguf.py` de llama.cpp upstream, preservando los metadatos del tokenizador del modelo objetivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de decodificacion especulativa con recorte de vocabulario en la cabeza del borrador (`d2t`), que reduce el coste computacional de la propuesta de tokens sin degradar la aceptacion.

## Capacidades

- Generacion de tokens candidatos en paralelo para decodificacion especulativa sobre Qwen3.5-4B.
- Integracion nativa con llama.cpp upstream mediante `--spec-type draft-dflash2`, sin parches de motor ni cambios en el cliente.
- Soporte de muestreo codicioso y probabilistico en el borrador (`--spec-draft-sampling probabilistic`).
- Verificacion contra el vocabulario completo del modelo objetivo (248.320 tokens) en una sola pasada.
- Compatibilidad con cache KV cuantizada (`q8_0`) y Flash Attention (`-fa on`).
- No es un modelo de proposito general: no genera respuestas finales por si mismo, sino propuestas que el modelo objetivo valida.
- Capacidades multilingues: no disponibles mas alla del ingles declarado en metadatos.

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: cargar el borrador junto a Qwen3.5-4B-Q4_K_M con `-md` y `--spec-type draft-dflash2` para multiplicar por 2,15x el throughput en una RTX 4090, reduciendo coste por token en despliegues de un solo usuario.
- Servidores de chat de baja latencia: con `llama-server` y `-np 1`, el borrador permite servir conversaciones interactivas con tiempos de respuesta por debajo de los obtenidos con el modelo objetivo solo, manteniendo la calidad de salida del modelo base.
- Generacion de codigo asistida: la categoria coding alcanza 548,92 tok/s (2,363x frente a plano) con longitud de aceptacion de 4,35 tokens, adecuada para autocompletado en IDE y pipelines de CI/CD.
- Extraccion estructurada de datos: la categoria extraction logra 598,58 tok/s (2,578x) con aceptacion de 4,80 tokens, util para procesar lotes de documentos con salida JSON o tabular.
- Razonamiento matematico por lotes: la categoria math alcanza 621,92 tok/s (2,680x) con aceptacion de 5,01 tokens, el mejor rendimiento por categoria, adecuado para evaluaciones masivas de problemas aritmeticos.
- Despliegue en hardware consumer: el borrador anade solo 1460 MiB de VRAM sobre los 3290 MiB del objetivo (4750 MiB pico con cache KV q8_0), lo que permite ejecutar el conjunto completo en una unica RTX 4090.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye resultados frente a `ngram-mod` y DFlash v1, util para seleccionar la estrategia de aceleracion en funcion de la carga de trabajo.

## Benchmarks y rendimiento

Evaluacion en RTX 4090 con llama.cpp upstream sobre `question.jsonl` (80 prompts de MT-Bench, 8 categorias balanceadas, decodificacion codiciosa, un usuario, cache KV `q8_0`, profundidad de borrador `--spec-draft-n-max 7`):

| Variante | Tok/s ponderados | vs plano | vs DFlash v1 Q4_K_M | Longitud de aceptacion | VRAM pico (MiB) | Divergencias |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones frias) | 232,19 | baseline | — | — | — | — |
| `ngram-mod` | 232,30 | 1,000x | — | — | — | — |
| DFlash v1 Q4_K_M | 466,98 | 2,011x | baseline | 4,27 | — | — |
| DFlash2 Q8_0 (vocab completo) | 461,75 | 1,989x | 0,989x | 3,96 | 4782 | 0 |
| DFlash2 Q4_K_M (vocab completo) | 477,93 | 2,058x | 1,024x | 3,94 | 4422 | 0 |
| DFlash2 Q4_0-mix (vocab completo) | 476,78 | 2,053x | 1,021x | 3,94 | 4480 | 0 |
| DFlash2 Q4_0_D2 (vocab completo) | 476,48 | 2,052x | 1,020x | 3,95 | 4612 | 0 |
| DFlash2 Q4_0_D2 + d2t-65K Q4_0 | 486,74 | 2,096x | 1,042x | 3,81 | 4830 | 0 |
| DFlash2 Q4_0_D2 + d2t-98K Q4_0 | 496,46 | 2,138x | 1,063x | 3,92 | 4938 | 0 |
| DFlash2 Q4_0_D2 + d2t-131K Q4_0 | 493,42 | 2,125x | 1,057x | 3,92 | 5048 | 0 |
| DFlash2 Q4_K_M + d2t-98K Q4_0 | 499,10 | 2,150x | 1,069x | 3,92 | 4750 | 0 |
| DFlash2 Q4_0-mix + d2t-98K Q4_0 | 498,94 | 2,149x | 1,068x | 3,92 | 4808 | 0 |

Desglose por categoria de la variante ganadora (DFlash2 Q4_K_M + d2t-98K Q4_0):

| Categoria | Tok/s ponderados | vs plano | Longitud de aceptacion |
|---|---:|---:|---:|
| coding | 548,92 | 2,363x | 4,35 |
| extraction | 598,58 | 2,578x | 4,80 |
| humanities | 390,98 | 1,684x | 3,00 |
| math | 621,92 | 2,680x | 5,01 |
| reasoning | 516,52 | 2,226x | 4,06 |
| roleplay | 461,38 | 1,986x | 3,60 |
| stem | 440,03 | 1,894x | 3,42 |
| writing | 516,85 | 2,228x | 4,10 |

Muestreo no codicioso (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo plano 231,59 tok/s; borrador codicioso 480,60 tok/s (2,075x, aceptacion 3,77); borrador probabilistico 437,07 tok/s (1,887x, aceptacion 3,40).

## Requisitos de hardware

- VRAM pico del conjunto completo (objetivo Qwen3.5-4B-Q4_K_M + borrador ganador + cache KV q8_0): 4750 MiB en RTX 4090.
- VRAM del objetivo solo: 3290 MiB; sobrecoste del borrador: 1460 MiB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con amplio margen; tambien en GPUs de 8 GB o superiores segun la cuantizacion del objetivo.
- GPU recomendadas: RTX 4090 para los resultados publicados; A100, H100 o RTX 3090 son compatibles con llama.cpp aunque no hay mediciones publicadas en esas tarjetas.
- Despliegue: llama.cpp upstream con soporte de `--spec-type draft-dflash2`; el ejemplo usa `llama-server` con `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput estimado: 499,10 tok/s con decodificacion codiciosa en RTX 4090; 480,60 tok/s con muestreo no codicioso y borrador codicioso.
- Latencia: no disponible de forma explicita; el throughput de 499,10 tok/s implica aproximadamente 2 ms por token en el escenario medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tok/s en RTX 4090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DFlash2-GGUF (este) | 1.117.680.128 | SWA-2048 (6 capas) | 499,10 (Q4_K_M + d2t-98K) | Apache 2.0 | GGUF en Hugging Face |
| DFlash v1 Q4_K_M (Anbeeld/Qwen3.5-4B-DFlash-GGUF) | no disponible | no disponible | 466,98 | no disponible en la informacion | GGUF en Hugging Face |
| `ngram-mod` (borrador n-gramas de llama.cpp) | no aplica | no aplica | 232,30 | nativa de llama.cpp | incluida en llama.cpp |
| Objetivo plano Qwen3.5-4B-Q4_K_M | no disponible (modelo base de 4B) | no disponible | 232,19 | Apache 2.0 (Qwen3.5-4B) | GGUF en Hugging Face (unsloth) |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse junto a Qwen3.5-4B y un llama.cpp con soporte de `--spec-type draft-dflash2`; sin el motor adecuado no es utilizable.
- Los benchmarks publicados corresponden a un unico entorno (RTX 4090, llama.cpp upstream, cache KV q8_0, un usuario) y no garantizan el mismo factor de aceleracion en otras GPUs, cargas concurrentes o contextos mas largos.
- La ventana deslizante de 2048 tokens por capa limita la capacidad del borrador de condicionar propuestas en contextos muy largos; la aceptacion puede degradarse fuera del rango evaluado.
- El idioma declarado es unicamente ingles; no hay datos sobre el comportamiento del borrador con prompts en castellano u otros idiomas.
- El muestreo probabilistico del borrador reduce la aceleracion (1,887x frente a 2,075x con borrador codicioso) y la longitud de aceptacion (3,40 frente a 3,77).
- La variante Q4_0_D2 con cabeza d2t-131K consume mas VRAM (5048 MiB) y rinde ligeramente peor que d2t-98K (493,42 frente a 499,10 tok/s).
- Riesgo de alucinacion: no aplica de forma directa porque el modelo objetivo verifica cada token; las divergencias codiciosas de margen amplio reportadas son cero en el conjunto evaluado, pero no se ha medido en dominios fuera de MT-Bench.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y el borrador original SpaceB-Lab/Qwen3.5-4B-DFlash2 tienen sus propias condiciones que deben verificarse antes de produccion.
- El repositorio no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Borrador original: https://huggingface.co/SpaceB-Lab/Qwen3.5-4B-DFlash2
- Cuantizacion GGUF del objetivo (ejemplo de descarga): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- DFlash v1 GGUF (comparativa): https://huggingface.co/Anbeeld/Qwen3.5-4B-DFlash-GGUF
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
