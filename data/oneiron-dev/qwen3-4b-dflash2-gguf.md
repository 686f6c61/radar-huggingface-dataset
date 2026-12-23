# oneiron-dev/Qwen3-4B-DFlash2-GGUF

## Resumen

Qwen3-4B-DFlash2-GGUF es un modelo borrador (*draft model*) publicado por oneiron-dev para acelerar la inferencia de Qwen/Qwen3-4B en llama.cpp mediante decodificación especulativa. No es un modelo generativo independiente: se ejecuta en paralelo al modelo objetivo, propone hasta 11 tokens siguientes y Qwen3-4B los verifica en un solo paso, conservando el prefijo coincidente. El resultado medido por el autor es un aumento de 242,99 a 464,16 tokens/s (1,91x) en una RTX 4090 con un único usuario y decodificación greedy sobre 80 prompts de MT-Bench.

El artefacto se distribuye en formato GGUF con cuantizaciones Q4_0 y Q4_K_M, requiere llama.cpp b12377 o superior (soporte de `--spec-type draft-dflash2`) y añade unos 1,1 GB de VRAM sobre el consumo del modelo objetivo. Los metadatos del Hub indican 884.116.736 parámetros en los pesos y un repositorio de 5,4 GB. Su relevancia actual radica en que permite reducir la latencia de un modelo de 4B en hardware de consumo sin cambiar el modelo base ni su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (DFlash2) sobre Qwen3-4B; arquitectura interna no detallada |
| Parametros totales | 884.116.736 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada para el borrador; el benchmark usa `-c 4096` en el modelo objetivo y KV del borrador acotada (ALL-SWA-2048) |
| Tipos de cuantizacion | Q4_0 (archivo recomendado `Q4_0-mix-d2t98k`) y Q4_K_M (alternativa con menor consumo de VRAM) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un *drafter* especializado en decodificación especulativa: genera candidatos de hasta 11 tokens (`--spec-draft-n-max 11`) que el modelo objetivo valida conjuntamente en un único paso de forward. La model card no describe la arquitectura interna del borrador (transformer, atención lineal u otra), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se empleó RLHF o DPO. Tampoco se documenta el proceso de destilación o alineación respecto a Qwen3-4B.

Los detalles técnicos publicados se centran en el despliegue: la variante recomendada usa una KV cache del borrador acotada (ALL-SWA-2048) y una mezcla de cuantización Q4_0; existe una alternativa Q4_K_M con menor huella de memoria y rendimiento casi idéntico. El autor indica que el borrador está entrenado específicamente para Qwen3-4B y no funciona con otros modelos. Para muestreo no greedy debe añadirse `--spec-draft-sampling probabilistic`.

## Capacidades

- Aceleración de la generación de texto de Qwen3-4B mediante decodificación especulativa en llama.cpp.
- Propuesta de hasta 11 tokens candidatos por paso, verificados en bloque por el modelo objetivo.
- Compatibilidad con decodificación greedy y, mediante flag adicional, con muestreo probabilístico.
- Funcionamiento como modelo auxiliar junto a Qwen3-4B; no genera texto de forma autónoma.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias: hereda exclusivamente las del modelo objetivo.
- No incluye modo de razonamiento ni etiquetas think propias.

## Casos de uso

- Inferencia local de un solo usuario en GPU de consumo: con una RTX 4090 y Qwen3-4B en Q4_K_M, el borrador eleva el throughput de 242,99 a 464,16 tokens/s, lo que reduce la latencia percibida en asistentes interactivos y chat en tiempo real.
- Generación de código asistida en el IDE: al acelerar la decodificación token a token, mejora la respuesta percibida en autocompletado y explicación de fragmentos, siempre que el usuario sea único y la VRAM disponible supere en ~1,1 GB la del modelo base.
- Procesamiento por lotes de prompts de evaluación o benchmarking: útil para ejecutar suites como MT-Bench o conjuntos propios de forma más rápida en una sola GPU, manteniendo el mismo modelo objetivo.
- Servicios de chat de baja concurrencia: en despliegues con pocos usuarios simultáneos, la decodificación especulativa reduce el tiempo hasta el primer token completo y la latencia media; el autor advierte que con múltiples usuarios puede ser más eficiente el batch decoding.
- Prototipado y pruebas de pipelines de generación en llama.cpp: permite medir el impacto de la decodificación especulativa en un entorno reproducible con los comandos documentados (`llama-server` con `--spec-type draft-dflash2`).
- Despliegue en entornos con VRAM ajustada: la variante Q4_K_M ofrece un consumo menor con rendimiento cercano, adecuada para GPUs donde el archivo Q4_0 recomendado no deja margen suficiente.

## Benchmarks y rendimiento

| Metrica | Qwen3-4B solo | Qwen3-4B + DFlash2 | Mejora |
|---|---|---|---|
| Throughput ponderado (tokens/s) | 242,99 | 464,16 | 1,91x |
| Mejora maxima en matematicas | no disponible | no disponible | hasta 2,882x |
| VRAM pico | no disponible | 4422 MiB | +1,1 GB aprox. |

Condiciones del benchmark: RTX 4090, un único usuario, 80 prompts de MT-Bench (`question.jsonl`, 8 categorías equilibradas), decodificación greedy, `-c 4096`, KV cache `q8_0`, orden simétrico A/B/B/A con dos baselines en frío (dispersión cold-repeat del 0,02 %). Profundidad de borrador `--spec-draft-n-max 11`. El autor indica que la comparación con el drafter DFlash v1 de Anbeeld sobre los mismos prompts dio un resultado más rápido para esta versión, pero no se publican cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM adicional: aproximadamente 1,1 GB sobre el consumo de Qwen3-4B; pico medido de 4422 MiB en el benchmark con RTX 4090.
- GPU recomendada: RTX 4090 (configuración medida). No se documentan mediciones en A100, H100 ni otras GPU.
- GPU de consumo: cabe en tarjetas con margen suficiente sobre el modelo objetivo; la variante Q4_K_M reduce el consumo y es la opción indicada si falta VRAM.
- Despliegue: llama.cpp b12377 o superior con `llama-server` y `--spec-type draft-dflash2`. No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 464,16 tokens/s ponderados en RTX 4090 con un usuario; el autor advierte que estas cifras corresponden a los ajustes del benchmark, no a los valores por defecto del servidor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-DFlash2-GGUF | Borrador especulativo para Qwen3-4B | 884.116.736 | no disponible | 464,16 tok/s con Qwen3-4B en RTX 4090 (1,91x) | Apache 2.0 | Hugging Face, GGUF |
| Drafter DFlash v1 de Anbeeld | Borrador especulativo | no disponible | no disponible | Mas lento que DFlash2 segun el autor (sin cifras) | no disponible | no disponible |
| Qwen3-4B (modelo objetivo) | Modelo generativo | 4B | no disponible en la informacion | 242,99 tok/s en solitario en RTX 4090 | Apache 2.0 | Hugging Face, GGUF |

No se dispone de datos de otros borradores comparables (por ejemplo, borradores de tipo EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con Qwen3-4B; no es compatible con otros modelos.
- No es un modelo generativo autónomo: requiere el modelo objetivo y llama.cpp b12377 o superior.
- La verificación de varios tokens a la vez puede alterar empates cercanos entre tokens, de modo que el texto generado puede diferir del que produciría Qwen3-4B en solitario incluso con decodificación greedy. Si se necesita exactitud literal, debe omitirse el borrador.
- La aceleración está pensada para un único usuario; con múltiples usuarios concurrentes el batch decoding puede ser más rápido.
- Consume ~1,1 GB adicionales de VRAM, lo que puede impedir su uso en GPUs con poco margen de memoria.
- Los idiomas soportados se limitan a inglés según los metadatos; no se documentan capacidades multilingües propias.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad específicas del borrador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen3-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio no registra likes y la model card no incluye información sobre el proceso de entrenamiento ni sobre evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF/resolve/main/oneiron-release.json
- GGUF de Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B-GGUF
