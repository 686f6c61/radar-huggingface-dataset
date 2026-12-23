# oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF

## Resumen

`oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF` es una conversión a GGUF del modelo borrador (drafter) DFlash2 de `rasyosef`, pensada para acelerar la inferencia de `google/gemma-4-E2B-it` en llama.cpp mediante decodificación especulativa. El drafter es un modelo auxiliar pequeño que propone varios tokens candidatos y el modelo objetivo los verifica en un solo paso, aceptando los que coinciden. Con 323.042.560 parámetros de pesos completos y un repositorio de 0,6 GB, el artefacto está etiquetado como `superseded` en favor de `oneiron-dev/gemma-4-E2B-it-MTP-GGUF`.

El autor reporta una mejora de velocidad de 1,40x en un benchmark propio (223,49 frente a 312,31 tokens/s) sobre una RTX 4090 con un único usuario, 80 prompts de MT-Bench y decodificación greedy. El uso conjunto de Gemma 4 E2B y el drafter consumió unos 2,9 GB de memoria de GPU (3000 MiB de pico). La licencia declarada es Apache 2.0 y el idioma soportado es inglés.

Es relevante porque documenta el estado de la decodificación especulativa en llama.cpp con el tipo `draft-dflash2` (requiere `b12377` o superior) y porque el propio autor advierte de que una alternativa más nueva (MTP, con 1,61x y 1,79x según la prueba) es más rápida y consume menos VRAM, por lo que este repositorio solo tiene sentido si se necesita DFlash2 en concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (drafter) para decodificación especulativa; arquitectura interna no disponible |
| Parametros totales | 323.042.560 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como valor propio del drafter; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q8_0 (archivo `gemma-4-e2b-it-dflash2-Q8_0.gguf`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna ni del proceso de entrenamiento del drafter en la información proporcionada. Lo que sí se especifica es su función: es un modelo borrador que se ejecuta junto a `google/gemma-4-E2B-it` y predice los siguientes tokens; Gemma verifica hasta 7 conjeturas en una sola pasada (`--spec-draft-n-max 7`) y conserva las que acepta. El autor indica que el drafter es la conversión de `rasyosef/gemma-4-E2B-it-dflash2` a GGUF para llama.cpp, con el tipo de especulación `draft-dflash2`.

El repositorio no incluye información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación técnica más allá del propio mecanismo DFlash2 de propuesta y verificación de tokens.

## Capacidades

- No genera respuestas por sí solo: actúa como modelo borrador para acelerar a `google/gemma-4-E2B-it`.
- Decodificación especulativa con verificación en un paso de hasta 7 tokens propuestos.
- Compatible con decodificación greedy (configuración del benchmark) y con muestreo no greedy añadiendo `--spec-draft-sampling probabilistic`.
- Soporte de decodificación con caché KV cuantizada (`--cache-type-k q8_0 --cache-type-v q8_0`) en el ejemplo de despliegue.
- Soporte de plantillas Jinja (`--jinja`) en el servidor de llama.cpp.
- Exclusivo para Gemma 4 E2B: no funciona con otros modelos objetivo.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento para el drafter.

## Casos de uso

- Aceleración de inferencia en un único usuario: con un solo flujo de generación, la decodificación especulativa con DFlash2 reduce el tiempo por token; el autor reporta 1,40x en RTX 4090 (223,49 a 312,31 tokens/s) con prompts de MT-Bench y decodificación greedy.
- Despliegue local con llama.cpp: el comando documentado descarga Gemma 4 E2B en Q4_K_M y el drafter en Q8_0, y arranca `llama-server` con `--spec-type draft-dflash2`, lo que permite levantar un endpoint compatible con la API de OpenAI (`endpoints_compatible`).
- Generación de texto interactiva en inglés: el drafter está limitado a inglés, por lo que encaja en asistentes conversacionales y tareas de texto en ese idioma donde la latencia por token es el cuello de botella.
- Escenarios de carga matemática o de razonamiento corto: el autor reporta que el rango de aceleración va de 1,190x en roleplay a 1,781x en matemáticas, por lo que las tareas con salidas más predecibles obtienen mayor beneficio.
- Reproducción de benchmarks de decodificación especulativa: el repositorio incluye comandos completos de lanzamiento (contexto 4096, `-np 1`, `-fa on`, caché KV q8_0) para replicar las mediciones con 80 prompts de MT-Bench.
- Evaluación de alternativas de drafter: útil como referencia para comparar DFlash2 frente a MTP (`oneiron-dev/gemma-4-E2B-it-MTP-GGUF`) en términos de velocidad y memoria de GPU.
- Integración en pipelines de CI/CD para pruebas de regresión de latencia: permite medir tokens/s con y sin drafter usando los mismos prompts y fijar umbrales de rendimiento.

## Benchmarks y rendimiento

| Metrica | Gemma 4 E2B solo | Con DFlash2 | Mejora |
|---|---|---|---|
| Velocidad de decodificación (tokens/s) | 223,49 | 312,31 | 1,40x |
| Rango de aceleración por tarea | - | - | 1,190x (roleplay) a 1,781x (matemáticas) |
| Memoria de GPU pico | - | 3000 MiB (unos 2,9 GB con Gemma) | - |

Condiciones del benchmark: RTX 4090, un único usuario, 80 prompts de MT-Bench, decodificación greedy, tasas ponderadas con los ajustes de benchmark (no los valores por defecto del servidor). El autor indica que la alternativa MTP midió 1,61x en la misma prueba y 1,79x en una prueba distinta, y advierte de que la diferencia entre 1,40x y 1,79x no debe interpretarse como exacta porque proceden de prompts de test diferentes.

## Requisitos de hardware

- VRAM estimada: unos 2,9 GB (3000 MiB de pico) para Gemma 4 E2B en Q4_K_M junto al drafter en Q8_0, según el test del autor.
- GPU recomendadas: RTX 4090 es la GPU usada en las mediciones; no se publican resultados para A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: sí, con alrededor de 3 GB de VRAM en el escenario medido.
- Opciones de despliegue: llama.cpp (`llama-server`) con `llama.cpp b12377` o superior, usando `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`, `-ngl 99 -ngld 99`, `-fa on` y caché KV `q8_0`.
- Latencia y throughput: 312,31 tokens/s con drafter frente a 223,49 tokens/s sin él, en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Velocidad reportada | Memoria | Licencia | Estado |
|---|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF` | Drafter DFlash2 en GGUF | 323.042.560 | 1,40x (312,31 tokens/s) | ~2,9 GB con Gemma | Apache 2.0 | Superseded |
| `oneiron-dev/gemma-4-E2B-it-MTP-GGUF` | Drafter MTP en GGUF | No disponible | 1,61x en la misma prueba; 1,79x en otra | Menor que DFlash2 según el autor | No disponible | Recomendado por el autor |
| `rasyosef/gemma-4-E2B-it-dflash2` | Drafter DFlash2 original | No disponible | No disponible | No disponible | No disponible | Origen de la conversión |

## Limitaciones y advertencias

- Repositorio marcado como `superseded`: el autor recomienda `oneiron-dev/gemma-4-E2B-it-MTP-GGUF`, más rápido y con menor consumo de memoria de GPU.
- Solo funciona con `google/gemma-4-E2B-it`; no es compatible con otros modelos objetivo.
- La decodificación especulativa puede alterar el texto: verificar varios tokens a la vez puede deshacer un empate casi exacto entre dos tokens, de modo que la redacción de Gemma puede cambiar incluso con decodificación greedy. Si se necesita exactamente el texto de Gemma sin drafter, hay que prescindir de la especulación.
- Beneficio orientado a un único usuario: para servir a varios usuarios puede ser más rápido usar decodificación por lotes.
- Requiere `llama.cpp b12377` o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- Idioma limitado a inglés.
- No se documentan sesgos, tasas de alucinación ni evaluación de seguridad del drafter.
- Las cifras de aceleración provienen de un benchmark propio con prompts concretos (80 prompts de MT-Bench) y no de los valores por defecto del servidor.
- Licencia Apache 2.0 declarada en el repositorio; no se detallan restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Drafter MTP que lo sustituye: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-GGUF
- Drafter DFlash2 original: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
- GGUF de Gemma 4 E2B usado en el ejemplo: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF/resolve/main/oneiron-release.json
