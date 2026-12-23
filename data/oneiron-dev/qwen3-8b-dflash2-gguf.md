# oneiron-dev/Qwen3-8B-DFlash2-GGUF

## Resumen

Qwen3-8B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa, desarrollado por oneiron-dev a partir del drafter DFlash2 de Arbora y convertido a formato GGUF para su uso con llama.cpp. No es un modelo generativo independiente: su función es acelerar la inferencia de Qwen/Qwen3-8B prediciendo varios tokens futuros que el modelo objetivo verifica en un solo paso. El repositorio ocupa 2,0 GB y los metadatos del Hub indican 1.169.573.120 parámetros en los pesos.

El interés actual del modelo radica en que ofrece una aceleración medida de 2,10x en decodificación (de 129,51 a 271,47 tokens/s en una RTX 4090 con un solo usuario y 80 prompts de MT-Bench en decodificación greedy) sin modificar el modelo objetivo. Requiere llama.cpp b12377 o superior y el flag `--spec-type draft-dflash2`. Está publicado bajo licencia Apache 2.0 y etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa (draft model); arquitectura interna no detallada en la información disponible |
| Parametros totales | 1.169.573.120 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio; las pruebas se realizaron con `-c 4096` en el modelo objetivo |
| Tipos de cuantizacion | Q4_K_M (fichero `qwen3-8b-dflash2-Q4_K_M.gguf`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en Arbora DFlash2, convertido a GGUF por oneiron-dev. Opera junto a Qwen3-8B: el borrador propone hasta 15 tokens (`--spec-draft-n-max 15`) y el modelo objetivo los verifica simultáneamente, conservando el prefijo coincidente. El modelo base declarado es Qwen/Qwen3-8B con relación `drafter`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el mecanismo de verificación en bloque de hasta 15 tokens propuestos, que en las pruebas del autor resultó aproximadamente 1,5 veces más rápido que el drafter DFlash v1 de Anbeeld para el mismo modelo objetivo. No se detallan innovaciones adicionales de arquitectura interna.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Qwen3-8B exclusivamente.
- Verificación en bloque de hasta 15 tokens propuestos por paso del modelo objetivo.
- Compatibilidad con decodificación greedy y con muestreo probabilístico mediante `--spec-draft-sampling probabilistic`.
- Soporte de llama-server con integración directa mediante `-hfd` y `-md`.
- No es un modelo conversacional ni de propósito general: no genera respuestas por sí mismo.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento propios.

## Casos de uso

- Aceleración de inferencia local en un solo usuario: en una RTX 4090 con Qwen3-8B en Q4_K_M, el borrador eleva el rendimiento de 129,51 a 271,47 tokens/s en prompts de MT-Bench, lo que reduce la latencia percibida en asistentes interactivos de un solo usuario.
- Servidores de chat personales con llama-server: la línea de lanzamiento con `-hfd` y `-md` permite desplegar Qwen3-8B con el borrador en un único comando, adecuado para entornos domésticos o de desarrollo con una sola sesión activa.
- Evaluación comparativa de drafters: sirve como referencia para medir la ganancia de DFlash2 frente a DFlash v1 en el mismo modelo objetivo, con un factor aproximado de 1,5x según el autor.
- Experimentación con decodificación especulativa en llama.cpp: útil para investigadores que quieran reproducir el benchmark de 80 prompts de MT-Bench con decodificación greedy y KV cache en q8_0.
- Pruebas de decodificación con muestreo no greedy: con `--spec-draft-sampling probabilistic` se puede evaluar el comportamiento del borrador en escenarios de temperatura mayor.
- Integración en pipelines de generación de texto en inglés con prompts cortos: el borrador rinde mejor con entradas breves, por lo que encaja en tareas de generación de respuestas cortas o completado de texto en inglés.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tokens/s solo Qwen3-8B (Q4_K_M) | 129,51 |
| Tokens/s con DFlash2 | 271,47 |
| Aceleración | 2,10x (aproximada; dos ejecuciones del modelo solo difirieron un 7,18%) |
| Rango de speedups por categoría | 1,688x (roleplay) a 3,100x (matemáticas) |
| Memoria GPU pico | 6554 MiB |
| Configuración | RTX 4090, un usuario, 80 prompts MT-Bench, greedy, `-c 4096`, KV cache q8_0 |
| Comparación con DFlash v1 (Anbeeld) | Aproximadamente 1,5x más rápido |

Los datos provienen de la ejecución `NE-069-qwen3-8b-mtbench80-v2` sobre `question.jsonl` (80 prompts sin modificar en 8 categorías equilibradas). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo no es un generador independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,4 GB en total para Qwen3-8B Q4_K_M más el borrador; pico medido de 6554 MiB.
- GPU recomendada en las pruebas: NVIDIA RTX 4090.
- Cabe en GPU de consumo con al menos 8 GB de VRAM libres; no se especifican otros modelos probados.
- Despliegue: llama.cpp b12377 o superior mediante `llama-server` con `--spec-type draft-dflash2`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 271,47 tokens/s ponderados en RTX 4090 con un solo usuario y KV cache q8_0.
- En prompts de varios miles de tokens el borrador acierta menos y consume más memoria; el autor recomienda ejecutar Qwen sin él en esos casos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-DFlash2-GGUF (este) | 1.169.573.120 | No disponible (pruebas a 4096) | 2,10x sobre Qwen3-8B; ~1,5x sobre DFlash v1 | Apache 2.0 | GGUF en Hugging Face |
| Arbora Qwen3-8B DFlash2 drafter | No disponible | No disponible | Base del modelo convertido | No disponible | Hugging Face (arbora-anon) |
| Anbeeld DFlash v1 drafter para Qwen3-8B | No disponible | No disponible | Aproximadamente 1,5x más lento que DFlash2 | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros drafters de la misma categoría.

## Limitaciones y advertencias

- Solo funciona con Qwen3-8B; no es compatible con otros modelos objetivo.
- La aceleración está pensada para un único usuario; con varios usuarios puede ser más rápido usar decodificación por lotes.
- En prompts de varios miles de tokens el borrador acierta menos y su uso de memoria crece; el autor recomienda desactivarlo en esos casos.
- La verificación en bloque puede alterar empates cercanos entre tokens, de modo que el texto generado puede diferir del que produce Qwen3-8B en solitario incluso con decodificación greedy.
- La medición de 2,10x tiene una variabilidad del 7,18% entre ejecuciones del modelo solo; debe interpretarse como aproximadamente el doble de velocidad, no como una cifra exacta.
- Idioma limitado al inglés.
- Requiere llama.cpp b12377 o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- No se han documentado sesgos específicos del borrador; al ser un modelo auxiliar, los sesgos del texto final dependen de Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GGUF del modelo base: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Drafter original DFlash2 de Arbora: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF/resolve/main/oneiron-release.json
