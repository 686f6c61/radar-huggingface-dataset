# oneiron-dev/Qwen3.5-2B-DSpark-GGUF

## Resumen

Qwen3.5-2B-DSpark-GGUF es un modelo borrador (draft model) para decodificación especulativa en llama.cpp, publicado por oneiron-dev. No es un modelo generativo autonomo, sino un acelerador que se ejecuta junto a Qwen3.5-2B para proponer varios tokens siguientes que el modelo objetivo verifica en un unico paso. Es una conversion a GGUF del DSpark v2 de rasyosef, que originalmente se distribuia sin ficheros GGUF.

El modelo tiene 347.068.929 parametros y un vocabulario de borrador de 32.000 tokens. Segun el autor, acelera la decodificacion de Qwen3.5-2B de 422,45 a 662,14 tokens/s (1,57x) en una RTX 4090 con un solo usuario y decodificacion greedy sobre 80 prompts de MT-Bench, con un coste adicional de unos 1,3 GB de VRAM. Su relevancia actual radica en que permite reducir la latencia de inferencia en entornos de un solo usuario sin cambiar el modelo objetivo ni su calidad de forma sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (DSpark v2), no disponible el detalle interno |
| Parametros totales | 347.068.929 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo; en el ejemplo de uso se configura -c 4096) |
| Tipos de cuantizacion | Q4_0_DS2-hq4 (fichero qwen3.5-2b-dspark-v2-Q4_0_DS2-hq4.gguf) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del borrador en la informacion proporcionada. Se trata de un modelo de tipo drafter disenado especificamente para Qwen3.5-2B, con un vocabulario reducido de 32.000 tokens (frente al vocabulario completo de Qwen). Los tokens raros fuera de esa lista, principalmente multilingues o especialistas, los escribe directamente el modelo objetivo, por lo que la aceleracion es menor en ese tipo de texto.

El borrador procede de rasyosef/Qwen3.5-2B-DSpark-v2 y oneiron-dev realizo unicamente la conversion a GGUF para llama.cpp. No se han publicado datos sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable es el mecanismo DSpark de borrador multiple: el borrador propone hasta 5 tokens, Qwen3.5-2B los verifica simultaneamente y conserva el prefijo coincidente.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en llama.cpp (hasta 5 tokens por paso con `--spec-draft-n-max 5`).
- Verificacion conjunta por parte del modelo objetivo (Qwen3.5-2B), que conserva el prefijo coincidente.
- Compatible con decodificacion greedy y con sampling (1,57x en greedy, 1,39x con sampling sobre 16 prompts).
- Soporte de servidor via `llama-server` con `--spec-type draft-dspark`.
- Uso con un solo usuario; el autor indica que en escenarios multiusuario puede ser mas rapido el batch decoding.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, solo acelera al modelo objetivo.

## Casos de uso

- Inferencia interactiva de un solo usuario: desplegar Qwen3.5-2B con este borrador en `llama-server` para reducir la latencia percibida en chat o generacion de texto, aprovechando el 1,57x medido en RTX 4090.
- Asistentes locales en estaciones de trabajo: ejecutar Qwen3.5-2B en una GPU consumer con el borrador para obtener mayor throughput en tareas de generacion de codigo o redaccion sin cambiar de modelo.
- Evaluacion y benchmarking de llama.cpp: usar el par objetivo+borrador como referencia para medir el impacto de la decodificacion especulativa en distintas cargas (MT-Bench, prompts de matematicas, humanidades).
- Prototipado de aplicaciones de texto en ingles: acelerar respuestas de un modelo de 2B en demos locales donde la latencia importa y el trafico es de un unico usuario.
- Pipelines de generacion de texto por lotes pequenos: en escenarios con concurrencia baja, el borrador reduce el tiempo por token frente a la decodificacion estandar.
- Investigacion sobre decodificacion especulativa: comparar DSpark v2 con DSpark v1 u otros borradores para Qwen3.5-2B, ya que el autor reporta que v2 es mas rapido y consume menos VRAM que v1.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-2B solo | Con DSpark v2 | Mejora |
|---|---|---|---|
| Throughput (tokens/s, ponderado, RTX 4090, 1 usuario, 80 prompts MT-Bench, greedy) | 422,45 | 662,14 | 1,57x |
| Throughput con sampling (16 prompts) | No disponible | No disponible | 1,39x |
| Memoria GPU pico | No disponible | 3128 MiB | ~1,3 GB extra |
| Speedup por categoria | No disponible | No disponible | Humanidades 1,272x a matematicas 2,115x |

Medido en la ejecucion `NE-484-qwen35-2b-dspark-v2-eval-r1` sobre `question.jsonl` (80 prompts de MT-Bench). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el borrador: aproximadamente 1,3 GB sobre lo que ocupa Qwen3.5-2B; memoria GPU pico medida de 3128 MiB en el benchmark.
- GPU recomendada en las mediciones: RTX 4090 (una unidad, un usuario).
- Cabe en GPU consumer con suficiente VRAM para el modelo objetivo en Q4_K_M mas el borrador (el autor advierte de comprobar que la tarjeta tenga margen).
- Despliegue: `llama-server` de llama.cpp con soporte para `qwen35` y `--spec-type draft-dspark`; ejemplo con `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput estimado: 662,14 tokens/s con el borrador frente a 422,45 tokens/s sin el, en las condiciones del benchmark.
- No se indican requisitos para vLLM, TGI u Ollama; el formato GGUF y el flag `--spec-type draft-dspark` apuntan a llama.cpp.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-2B-DSpark-GGUF | Borrador GGUF (DSpark v2) | 347.068.929 | No disponible | 1,57x sobre Qwen3.5-2B (greedy, RTX 4090) | Apache 2.0 | Hugging Face, GGUF |
| rasyosef/Qwen3.5-2B-DSpark-v2 | Borrador original (sin GGUF) | No disponible | No disponible | Base del anterior; el autor indica que v2 es mas rapido y usa menos VRAM que v1 | No disponible | Hugging Face |
| rasyosef DSpark v1 GGUF | Borrador GGUF (v1) | No disponible | No disponible | Mas lento y con mayor consumo de VRAM que v2 segun el autor | No disponible | Hugging Face |

No se dispone de datos de otros borradores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con Qwen3.5-2B; no es compatible con otros modelos objetivo.
- El borrador cubre un vocabulario de 32.000 tokens; los tokens raros (multilingues o especialistas) los genera el modelo objetivo, reduciendo la aceleracion en ese texto.
- La verificacion conjunta de varios tokens puede alterar empates cercanos entre dos tokens, cambiando la redaccion incluso en decodificacion greedy. Si se necesita exactamente el texto de Qwen3.5-2B sin borrador, hay que omitir el drafting.
- La aceleracion medida es para un solo usuario; en serving multiusuario puede ser mas rapido el batch decoding.
- El modelo esta etiquetado solo en ingles; no hay datos de rendimiento en otros idiomas.
- Requiere una version de llama.cpp con soporte para `qwen35` y `--spec-type draft-dspark`; no funciona con builds sin esas opciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo objetivo Qwen3.5-2B.
- No se han publicado datos de entrenamiento ni de sesgos del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Borrador original DSpark v2: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-v2
- GGUF de Qwen3.5-2B usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF/resolve/main/oneiron-release.json
