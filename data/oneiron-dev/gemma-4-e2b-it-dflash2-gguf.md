# oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF

## Resumen

DFlash2 es un modelo borrador (draft model) en formato GGUF diseñado para acelerar la decodificación especulativa de `google/gemma-4-E2B-it` en `llama.cpp` upstream. Lo publica oneiron-dev como conversión del modelo `rasyosef/gemma-4-E2B-it-dflash2` (block_size=8), con licencia Apache 2.0. No es un modelo para uso directo como generador: es un componente auxiliar que propone bloques de tokens que el modelo objetivo verifica en una sola pasada.

El modelo resuelve un problema de latencia en inferencia local de un solo usuario: la decodificación autorregresiva token a token es el cuello de botella en GPUs de consumo. Con DFlash2 cargado junto al objetivo `gemma-4-E2B-it-Q4_K_M.gguf`, el autor reporta 312,31 tok/s frente a 223,49 tok/s de decodificación plana en una RTX 4090, es decir, una aceleración de 1,398x con intervalo de confianza bootstrap [1,347, 1,453] sobre 80 prompts no vistos.

El modelo tiene 323.042.560 parámetros reales (según safetensors del modelo base) y un repo de 0,6 GB. Se distribuye en dos cuantizaciones, Q8_0 y Q4_K_M, y requiere `llama.cpp` b12377 o superior con el flag `--spec-type draft-dflash2`. Comparte embeddings y `lm_head` con el modelo objetivo, por lo que su huella de VRAM adicional es reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | draft model para decodificación especulativa DFlash2 (block_size=8) sobre transformer Gemma-4-E2B-it |
| Parametros totales | 323.042.560 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no especificada para el draft; el ejemplo de despliegue usa `-c 4096` en el objetivo |
| Tipos de cuantizacion | Q8_0 (359.252.928 bytes) y Q4_K_M (203.043.776 bytes) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

DFlash2 es un modelo borrador de decodificación especulativa por bloques: propone un bloque de tokens (block_size=8) que el modelo objetivo verifica en una única pasada forward. El modelo base es `rasyosef/gemma-4-E2B-it-dflash2`, del que esta publicación es una conversión a GGUF, no un reentrenamiento. Comparte los embeddings y el `lm_head` con `google/gemma-4-E2B-it`, lo que explica su reducido tamaño (203-359 MB según cuantización) frente a los 323 millones de parámetros del modelo base completo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el modo `draft-dflash2` integrado en `llama.cpp` upstream, que no requiere parches ni cambios en el cliente. El autor reporta una longitud de aceptación en vivo de 3,08 tokens por paso con Q8_0 y 3,04 con Q4_K_M, y cero divergencias de gran margen en la prueba retenida.

## Capacidades

- Aceleración de decodificación especulativa del modelo objetivo `gemma-4-E2B-it` en `llama.cpp` upstream.
- Verificación por bloques de 8 tokens propuestos por el draft en una sola pasada del objetivo.
- Compatibilidad con decodificación greedy y con muestreo no greedy mediante `--spec-draft-sampling probabilistic`.
- Soporte de caché KV cuantizada (`q8_0`) y atención flash (`-fa on`) en el despliegue de referencia.
- Orientado a cargas de un solo usuario en GPU única (coding, math, reasoning, chat).
- No es un modelo generativo autónomo: no debe usarse sin el modelo objetivo.
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Aceleración de asistentes de código locales: cargar DFlash2 junto a `gemma-4-E2B-it-Q4_K_M.gguf` reduce la latencia percibida en autocompletado y generación de parches; la categoría coding reporta 1,484x con longitud de aceptación 3,22.
- Razonamiento matemático interactivo: la categoría math es la que más se beneficia (1,781x, aceptación 4,03), adecuada para cuadernos de resolución paso a paso en local.
- Extracción de información estructurada: con 1,662x y aceptación 3,78, encaja en pipelines de parsing de documentos y formularios que requieren baja latencia por petición.
- Chat de un solo usuario en GPU de consumo: con 3000 MiB de VRAM pico (objetivo Q4_K_M + draft ganador + KV q8_0 a 4096 de contexto), cabe en tarjetas de 8-12 GB y en una RTX 4090 con holgura.
- Evaluación de técnicas de decodificación especulativa: sirve como brazo de comparación frente a `ngram-mod` y Unsloth MTP en experimentos reproducibles con `llama.cpp`.
- Prototipado de agentes locales con pasos múltiples: la reducción de latencia por token permite iterar más rápido en bucles de razonamiento de varios turnos sobre el objetivo Gemma-4-E2B-it.
- Despliegue en estaciones de trabajo sin servidor dedicado: el repo de 0,6 GB y la integración sin parches simplifican la instalación en entornos de desarrollo individuales.

## Benchmarks y rendimiento

Prueba retenida del autor en run `NE-109-gemma4-e2b-mtbench80-v5`, RTX 4090, `llama.cpp` upstream, 80 prompts no vistos en 8 categorías balanceadas, decodificación greedy, un solo usuario, `-c 4096`, caché KV `q8_0`, orden A/B/B/A en cuatro bloques balanceados por categoría, con dos baselines planos en frío (dispersión A/A del 3,29%).

| Brazo | tok/s ponderado | vs Plain (IC bootstrap) | vs `ngram-mod` | Longitud de aceptación en vivo | Divergencias de gran margen |
|---|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frío) | 223,49 | baseline | — | — | — |
| `ngram-mod` | 222,91 | 0,997x | baseline | — | — |
| Unsloth MTP | 360,68 | 1,614x | — | 3,14 | — |
| DFlash2 Q4_K_M | 297,63 | 1,332x [1,283, 1,385] | 1,335x | 3,04 | 0 |
| DFlash2 Q8_0 | 312,31 | 1,398x [1,347, 1,453] | 1,401x | 3,08 | 0 |

Desglose por categoría para DFlash2 Q8_0:

| Categoría | vs Plain | Longitud de aceptación en vivo |
|---|---:|---:|
| coding | 1,484x | 3,22 |
| extraction | 1,662x | 3,78 |
| humanities | 1,295x | 2,79 |
| math | 1,781x | 4,03 |
| reasoning | 1,398x | 3,11 |
| roleplay | 1,190x | 2,66 |
| stem | 1,323x | 2,86 |
| writing | 1,242x | 2,73 |

VRAM pico con objetivo `gemma-4-E2B-it-Q4_K_M`, draft ganador y caché KV `q8_0` a `-c 4096`: 3000 MiB.

## Requisitos de hardware

- VRAM estimada: 3000 MiB pico en la configuración de referencia (objetivo Q4_K_M + draft Q8_0 + KV q8_0 a 4096 de contexto).
- GPU recomendadas: RTX 4090 (24 GB) para la medición publicada; tarjetas más pequeñas son viables para objetivos de 2B según el autor.
- Cabe en GPU de consumo: sí, con el objetivo cuantizado Q4_K_M; el draft Q4_K_M ocupa 203 MB y el Q8_0 359 MB.
- Opciones de despliegue: `llama.cpp` b12377 o superior con `llama-server`, flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`, `-ngl 99`, `-ngld 99`, `-fa on`, `--jinja`.
- Throughput: 312,31 tok/s ponderado con Q8_0 y 297,63 tok/s con Q4_K_M frente a 223,49 tok/s de decodificación plana en RTX 4090.
- Concurrencia: para dos a cuatro slots simultáneos, el autor recomienda `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso, la decodificación plana por lotes es más rápida.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Aceleración vs plano | Longitud de aceptación | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| DFlash2 Q8_0 (este) | draft DFlash2, block_size=8 | 323.042.560 (base) | 1,398x [1,347, 1,453] | 3,08 | apache-2.0 | GGUF en HF |
| DFlash2 Q4_K_M (este) | draft DFlash2, block_size=8 | 323.042.560 (base) | 1,332x [1,283, 1,385] | 3,04 | apache-2.0 | GGUF en HF |
| Unsloth MTP | draft MTP | no disponible | 1,614x | 3,14 | no disponible | no disponible en la información |
| `ngram-mod` | draft n-gramas | no aplica | 0,997x | — | integrado en llama.cpp | incluido en llama.cpp |

Unsloth MTP es más rápido que DFlash2 en esta misma prueba (1,614x frente a 1,398x), según reconoce el propio autor en la model card. `ngram-mod` no aporta aceleración medible en este escenario (0,997x).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere `google/gemma-4-E2B-it` como objetivo y no genera texto por sí solo.
- Alta concurrencia: con batching intenso, la decodificación plana por lotes supera al draft; hay que ajustar los flags indicados para 2-4 slots.
- Empates ajustados en greedy: la verificación multi-fila puede invertir argmax casi empatados en matmuls cuantizados. El autor verificó 0 divergencias con margen de logit superior a 0,50 en la prueba retenida, pero el riesgo persiste en otros prompts.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está documentado.
- Sesgos y alucinaciones: no se documentan sesgos específicos del draft; al heredar el comportamiento del objetivo, los riesgos de alucinación del modelo base aplican al resultado final.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` y del draft original `rasyosef/gemma-4-E2B-it-dflash2`.
- Requiere `llama.cpp` b12377 o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- Los datos de sesiones de investigación de agentes detrás del release se ofrecen bajo licencia comercial separada (contacto: contact@oneiron.dev).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/google/gemma-4-E2B-it
- Draft original: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
- GGUF del objetivo (ejemplo de descarga): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Sitio del autor: https://oneiron.dev
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
