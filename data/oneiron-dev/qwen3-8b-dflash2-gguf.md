# oneiron-dev/Qwen3-8B-DFlash2-GGUF

## Resumen

Qwen3-8B-DFlash2-GGUF es una conversión a formato GGUF de un modelo borrador (draft model) diseñado para decodificación especulativa sobre Qwen3-8B. Lo publica el usuario `oneiron-dev` (Oneiron) y deriva de `arbora-anon/arbora-qwen3-8b-dflash2-drafter`, un checkpoint DFlash2 con `block_size=16`. No es un modelo de propósito general: es un acelerador que se carga junto al modelo objetivo para proponer tokens que el modelo grande verifica en paralelo.

El problema que resuelve es el coste de inferencia en local. Con un modelo objetivo de 8B en cuantización Q4_K_M, la decodificación autoregresiva queda limitada por el ancho de banda de memoria; un borrador que acierta varios tokens por paso multiplica el throughput efectivo sin cambiar la calidad del texto final. Frente a los borradores DFlash v1 públicos, este checkpoint declara una mejora de 1,545x adicional en tokens por segundo.

La relevancia práctica está en que funciona con `llama.cpp` upstream (build `b12377` o superior) mediante `--spec-type draft-dflash2`, sin parches ni cambios en el cliente. Se distribuye en dos cuantizaciones, Q4_K_M y Q8_0, con licencia Apache 2.0, y está pensado para un único usuario en GPUs de 8 GB a 24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 (`block_size=16`) sobre arquitectura Qwen3; comparte embeddings y `lm_head` con el modelo objetivo |
| Parametros totales | 1.169.573.120 (dato del repo en safetensors); el borrador GGUF Q4_K_M ocupa 692.674.528 bytes y el Q8_0 1.249.239.008 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada de forma independiente; en las pruebas se usó `-c 4096` y el autor advierte que el rendimiento cae en prompts de varios miles de tokens |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | en (heredado del modelo objetivo Qwen3-8B) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`qwen3-8b-dflash2-Q4_K_M.gguf`, `qwen3-8b-dflash2-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en DFlash2, una variante con `block_size=16` que propone bloques de tokens candidatos para que el modelo objetivo los verifique en una sola pasada. Comparte los embeddings de entrada y la cabeza `lm_head` con Qwen3-8B, de modo que el vocabulario y el espacio de representación son idénticos a los del objetivo. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO.

La innovación principal es la integración nativa en `llama.cpp` mediante el tipo de especulación `draft-dflash2`, que permite cargar el borrador con `-md` y verificar múltiples tokens por paso. El autor reporta que, en la ejecución de referencia, la longitud media de aceptación en vivo fue de 4,15 tokens con Q4_K_M y 4,20 con Q8_0, frente a 2,52 del borrador DFlash v1 comparable. También se documenta el uso de `--spec-draft-sampling probabilistic` para muestreo no greedy y la opción `-kvu` para concurrencia moderada.

## Capacidades

- Aceleración de decodificación especulativa sobre Qwen3-8B: propone tokens que el modelo objetivo valida, multiplicando el throughput efectivo.
- Generación de texto heredada del objetivo: el texto final lo produce Qwen3-8B, por lo que conserva sus capacidades de chat, razonamiento, código y matemáticas.
- Compatibilidad con `llama.cpp` upstream desde el build `b12377`, sin parches ni modificaciones del cliente.
- Soporte de decodificación greedy y de muestreo probabilístico (`--spec-draft-sampling probabilistic`).
- Funcionamiento en un solo GPU con el modelo objetivo cuantizado, orientado a un único usuario.
- No incorpora tool calling, visión, audio ni modo de razonamiento propios: esas capacidades dependen exclusivamente del modelo objetivo Qwen3-8B.

## Casos de uso

- Asistencia de código en local: con Qwen3-8B como objetivo y este borrador cargado con `-md`, un desarrollador obtiene respuestas de autocompletado y generación de funciones en una sola GPU, con una mejora medida de 2,342x en la categoría coding frente a la decodificación plana.
- Razonamiento matemático interactivo: la categoría math es la que más se beneficia (3,100x, longitud de aceptación 6,30), lo que lo hace adecuado para resolver problemas paso a paso en un portátil con GPU de 8-12 GB.
- Extracción de datos estructurados: en la categoría extraction se midió 2,596x; útil para convertir documentos en JSON o tablas en pipelines locales donde la latencia importa.
- Chat de un solo usuario con contexto moderado: con `-c 4096` y caché KV en `q8_0`, encaja en 6.554 MiB de VRAM pico junto al objetivo Q4_K_M, por lo que cabe en GPUs consumer de 8 GB.
- Servidor personal de inferencia: desplegado con `llama-server` en el puerto 18080, sirve como backend compatible con endpoints para herramientas de desarrollo sin depender de la nube.
- Evaluación de técnicas de decodificación especulativa: sirve como referencia reproducible para comparar DFlash2 frente a DFlash v1 o `ngram-mod` en un mismo build de `llama.cpp`.

## Benchmarks y rendimiento

Resultados del run `NE-069-qwen3-8b-mtbench80-v2` sobre `question.jsonl` (80 prompts, 8 categorías equilibradas, decodificación greedy, un usuario, `-c 4096`, caché KV `q8_0`, RTX 4090, `llama.cpp` upstream). Orden A/B/B/A con dos baselines en frío (dispersión A/A del 7,18%).

| Arm | tok/s ponderados | vs Plain (IC bootstrap) | vs `ngram-mod` | vs DFlash v1 | Long. aceptación en vivo |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 129,51 | baseline | — | — | — |
| `ngram-mod` | 131,49 | 1,015x | baseline | — | — |
| Anbeeld DFlash v1 | 175,73 | 1,357x | — | baseline | 2,52 |
| Arbora DFlash2 Q4_K_M | 271,47 | 2,099x [1,991; 2,218] | 2,065x | 1,545x | 4,15 |
| Arbora DFlash2 Q8_0 | 254,51 | 1,968x [1,869; 2,076] | 1,936x | 1,448x | 4,20 |

Desglose por categoría para Q4_K_M (diez prompts por categoría):

| Categoría | vs Plain | Long. aceptación en vivo |
|---|---:|---:|
| coding | 2,342x | 4,54 |
| extraction | 2,596x | 4,95 |
| humanities | 1,796x | 3,57 |
| math | 3,100x | 6,30 |
| reasoning | 2,177x | 4,32 |
| roleplay | 1,688x | 3,31 |
| stem | 1,867x | 3,81 |
| writing | 1,865x | 3,69 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un borrador y la calidad final corresponde al objetivo Qwen3-8B.

## Requisitos de hardware

- VRAM pico medida: 6.554 MiB con objetivo `Qwen3-8B-Q4_K_M.gguf`, borrador ganador y caché KV `q8_0` a `-c 4096`.
- Cabe en GPUs consumer de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y holgadamente en 12-24 GB (RTX 4070 Ti, RTX 4090, A10, L4).
- GPU de referencia en las pruebas: RTX 4090, con 271,47 tok/s ponderados en Q4_K_M.
- Despliegue con `llama.cpp` (`llama-server`) build `b12377` o superior; requiere `-ngl 99 -ngld 99 -fa on --spec-type draft-dflash2`.
- Para dos a cuatro slots concurrentes: `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso, la decodificación plana es más rápida.
- No se documentan opciones para vLLM, TGI u Ollama; el soporte está limitado a `llama.cpp`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relativo | Licencia |
|---|---|---:|---|---|---|
| Arbora DFlash2 Q4_K_M (este) | Borrador DFlash2, `block_size=16` | 1,17B | no disponible | 2,099x vs plain; 1,545x vs DFlash v1 | apache-2.0 |
| Arbora DFlash2 Q8_0 (este) | Borrador DFlash2, `block_size=16` | 1,17B | no disponible | 1,968x vs plain; 1,448x vs DFlash v1 | apache-2.0 |
| Anbeeld DFlash v1 (`Anbeeld/Qwen3-8B-DFlash-b16-GGUF`) | Borrador DFlash v1, `n_max=15` | no disponible | no disponible | 1,357x vs plain; aceptación 2,52 | no disponible en la información |
| `ngram-mod` (nativo de `llama.cpp`) | Especulación por n-gramas | no aplica | no aplica | 1,015x vs plain | nativa de `llama.cpp` |

## Limitaciones y advertencias

- Prompts largos: la KV del borrador con atención completa crece con la longitud del prompt y la aceptación cae; el autor recomienda desactivar `-md` en entradas de varios miles de tokens.
- Concurrencia alta: con batching pesado, la decodificación plana supera a la especulativa; hay que ajustar `--spec-draft-n-max` y las opciones de caché.
- Empates cercanos en greedy: la verificación multi-fila puede invertir argmax en empates próximos dentro de matmuls cuantizados; el autor verificó que las divergencias del run tenían margen de logit superior a 0,50.
- Dependencia estricta de `llama.cpp` `b12377` o superior y del flag `--spec-type draft-dflash2`; no funciona en otros runtimes sin adaptación.
- Solo declara inglés (`en`) como idioma; el multilingüismo depende del objetivo Qwen3-8B, no del borrador.
- Es un modelo auxiliar: no debe usarse solo para generar texto, ya que su función es proponer tokens al objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar también la licencia del checkpoint base `arbora-anon/arbora-qwen3-8b-dflash2-drafter` y del objetivo Qwen3-8B.
- Sin descargas ni likes en el momento de la consulta y con fecha de creación futura en los metadatos (2026-12-06), lo que indica un artefacto muy reciente y con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint borrador original: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- Borrador DFlash v1 comparado: https://huggingface.co/Anbeeld/Qwen3-8B-DFlash-b16-GGUF
- GGUF del objetivo: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://oneiron.dev
