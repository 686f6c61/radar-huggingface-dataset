# oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF

## Resumen

DFlash2 es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev como cuantizaciones GGUF compatibles con llama.cpp. No es un modelo conversacional autonomo: es un componente auxiliar que se acopla a `Qwen/Qwen3.6-35B-A3B` para acelerar su inferencia mediante decodificacion especulativa de tipo DFlash2, una variante de block-wise speculative decoding con `block_size=8`, 6 capas de ventana deslizante y 8 taps sobre las capas del modelo objetivo.

El modelo resuelve un problema de rendimiento muy concreto: la inferencia autoregresiva token a token de un MoE de 35B de parametros totales es lenta incluso con pocos parametros activos. DFlash2 propone varios tokens por paso y los valida contra el modelo objetivo, alcanzando 349,28 tok/s frente a 191,86 tok/s del objetivo en solitario sobre MT-Bench (1,821x), con 4,28 tokens aceptados por paso y cero divergencias greedy atribuibles al borrador.

La relevancia practica esta en que se integra en llama.cpp upstream sin parches: basta cargar el draft con `-md` y activar `--spec-type draft-dflash2`. El repo incluye variantes de vocabulario completo y variantes con vocabulario recortado (VocaTrim `d2t` de 65K y 98K tokens) para reducir el coste del cabezal de salida del borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 speculative draft (transformer con 6 capas de ventana deslizante, block_size=8, 8 target taps) sobre Qwen3.6-35B-A3B |
| Parametros totales | 660.534.784 (dato de safetensors del repo; el modelo objetivo Qwen3.6-35B-A3B tiene 35B en el nombre, no confirmado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2, y cabezales VocaTrim d2t-65K/d2t-98K en Q8_0 y Q4_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador es un transformer ligero de 6 capas con atencion de ventana deslizante que predice bloques de 8 tokens condicionados por 8 taps sobre las capas del modelo objetivo (arquitectura DFlash2). Se convirtio desde `incoai/Qwen3.6-35B-A3B-DFlash2` con `convert_hf_to_gguf.py` de llama.cpp, preservando los taps de capa objetivo con indexacion 1-based, las secciones de dimension M-RoPE y los metadatos del tokenizer objetivo de forma verbatim.

Las variantes VocaTrim recortan el vocabulario del cabezal del borrador a 65.536 o 98.304 tokens (frente a los 248.320 del vocabulario completo) mediante un mapeo `d2t`, manteniendo el cuerpo en Q4_0_D2 con proyector selector y convolucion causal en F16. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el autor solo documenta la evaluacion sobre MT-Bench y un conjunto sintetico de desarrollo de 8 prompts para fijar `--spec-draft-n-max 7`.

## Capacidades

- Decodificacion especulativa: propone bloques de tokens que el modelo objetivo valida, con aceptacion media de 4,28 tokens por paso en greedy.
- Integracion nativa en llama.cpp upstream mediante `--spec-type draft-dflash2`, sin parches de motor ni cambios en el cliente.
- Compatibilidad con cualquier GGUF de `Qwen3.6-35B-A3B` como modelo objetivo (probado con `UD-IQ4_XS`).
- Soporte de muestreo no greedy: modo greedy (`--spec-draft-sampling greedy`) y probabilistico (`--spec-draft-sampling probabilistic`).
- No genera respuestas de forma autonoma: no es un modelo conversacional, de codigo ni de razonamiento por si mismo.
- Sin soporte de tool calling, agentes, vision ni audio (fuera de su funcion de borrador).
- Multilingue: no disponible; la model card declara unicamente `en`.

## Casos de uso

- Servicio de inferencia de Qwen3.6-35B-A3B en produccion: cargar el draft junto al objetivo con `-md` y `--spec-type draft-dflash2` para casi duplicar el throughput (1,821x) sin tocar el codigo de la aplicacion ni el motor.
- Chat interactivo de baja latencia: con `-c 4096`, `-np 1`, `-fa on` y KV cache en `q8_0`, el par objetivo+borrador mantiene tiempos de respuesta aceptables en una unica RTX 4090 con 18.722 MiB de VRAM pico.
- Cargas de trabajo de matematicas y extraccion de datos: son las categorias con mayor ganancia (448,83 tok/s y 2,338x en math; 408,70 tok/s y 2,134x en extraction), ideales para pipelines de generacion masiva de respuestas cortas y estructuradas.
- Generacion de codigo en CI/CD: 386,54 tok/s y 2,015x en la categoria coding, adecuado para tareas de autocompletado o generacion de tests en lote donde el coste por token importa.
- Despliegue en hardware consumer: el par completo cabe en una GPU de 24 GB, lo que permite servir un MoE de 35B cuantizado a velocidades proximas a las de un modelo mucho menor.
- Evaluacion comparativa de tecnicas de aceleracion: el repo documenta brazos con `ngram-mod`, Q8_0, Q4_K_M y VocaTrim, lo que sirve como referencia reproducible para medir el impacto de cada variante en tok/s, longitud de aceptacion y VRAM.
- Reduccion de VRAM en entornos ajustados: las variantes VocaTrim d2t-65K Q4_0 ocupan menos que el vocabulario completo (343,97 tok/s, 18.858 MiB) a costa de una ligera perdida de aceptacion (3,94 tokens por paso).

## Benchmarks y rendimiento

Medido en la ejecucion `NE-435-qwen36-35b-a3b-dflash2-eval-r2` sobre 80 prompts MT-Bench, decodificacion greedy, usuario unico, KV cache `q8_0`, en RTX 4090 con llama.cpp upstream. El objetivo es `Qwen3.6-35B-A3B-UD-IQ4_XS`.

| Brazo | tok/s ponderado | vs Plain | Long. aceptacion | VRAM pico (MiB) | Divergencias draft |
|---|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones en frio) | 191,86 | baseline | — | — | — |
| `ngram-mod` | 190,29 | 0,992x | — | — | — |
| Q8_0 de la comunidad (aminya) | 347,73 | 1,812x | 4,31 | — | — |
| DFlash2 Q8_0 (vocab completo) | 345,72 | 1,802x | 4,31 | 18.780 | 0 |
| DFlash2 Q4_K_M (vocab completo) | 348,09 | 1,814x | 4,27 | 18.538 | 0 |
| DFlash2 Q4_0-mix (vocab completo) | 349,02 | 1,819x | 4,28 | 18.596 | 0 |
| DFlash2 Q4_0_D2 (vocab completo) | 349,28 | 1,821x | 4,28 | 18.722 | 0 |
| Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 342,95 | 1,788x | 3,96 | 18.922 | 0 |
| Q4_0_D2 + VocaTrim d2t-98K Q8_0 | 348,92 | 1,819x | 4,06 | 19.054 | 0 |
| Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 343,97 | 1,793x | 3,94 | 18.858 | 1 |
| Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 352,06 | 1,835x | 4,06 | 18.958 | 1 |

Desglose por categoria del brazo Q4_0_D2 (vocab completo):

| Categoria | tok/s ponderado | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 386,54 | 2,015x | 4,78 |
| extraction | 408,70 | 2,134x | 5,11 |
| humanities | 280,20 | 1,460x | 3,37 |
| math | 448,83 | 2,338x | 5,68 |
| reasoning | 368,93 | 1,921x | 4,53 |
| roleplay | 280,69 | 1,464x | 3,39 |
| stem | 338,99 | 1,768x | 4,12 |
| writing | 355,77 | 1,854x | 4,38 |

Muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts): objetivo solo 191,90 tok/s; draft greedy 339,41 tok/s (1,769x, 4,16 de aceptacion); draft probabilistico 333,18 tok/s (1,736x, 4,08 de aceptacion). El sobrecoste del borrador sobre el objetivo solo es de 1.588 MiB de VRAM pico.

## Requisitos de hardware

- VRAM estimada: 18.722 MiB pico para el par objetivo `UD-IQ4_XS` + borrador Q4_0_D2 + KV cache `q8_0`; el objetivo solo consume 17.134 MiB y el borrador anade 1.588 MiB.
- GPU recomendadas: RTX 4090 (medida en los benchmarks); cualquier GPU con al menos 20 GB de VRAM libre para esta configuracion.
- Cabe en GPU consumer de 24 GB; no cabe en GPUs de 16 GB con esta combinacion de cuantizaciones y contexto 4096.
- Despliegue: llama.cpp upstream con soporte de `--spec-type draft-dflash2`, usando `llama-server` con `-ngl 99 -ngld 99 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 7 --spec-draft-p-min 0`. No se documentan otros motores (vLLM, TGI, Ollama) en la informacion disponible.
- Throughput: 349,28 tok/s en MT-Bench greedy con el mejor brazo; 342,95 a 352,06 tok/s en las variantes VocaTrim.
- Tamano de los ficheros: desde 314.976.224 bytes (Q4_K_M) hasta 723.707.968 bytes (d2t-98K Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 Q4_0_D2 (este repo) | 660.534.784 | no disponible | 349,28 tok/s, 1,821x, 4,28 aceptacion | apache-2.0 | GGUF en HF |
| DFlash2 Q8_0 de aminya | no disponible | no disponible | 347,73 tok/s, 1,812x, 4,31 aceptacion | no disponible | GGUF en HF |
| `ngram-mod` (draft nativo de llama.cpp) | no aplica | no disponible | 190,29 tok/s, 0,992x | no aplica | incluido en llama.cpp |
| DFlash2 Q4_K_M (misma familia) | 660.534.784 | no disponible | 348,09 tok/s, 1,814x, 4,27 aceptacion | apache-2.0 | GGUF en HF |

La comparacion con otros borradores especulativos de la misma categoria (EAGLE, Medusa, lookahead) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de `Qwen3.6-35B-A3B`; no puede usarse para generar respuestas por si mismo.
- Requiere una version de llama.cpp con `--spec-type draft-dflash2`; versiones anteriores no lo cargaran.
- Las variantes VocaTrim (`d2t`) usan un vocabulario reducido y pierden aceptacion (3,94 a 4,06 tokens por paso frente a 4,28) y, en el caso de d2t-65K Q4_0, registran 1 divergencia greedy especifica del borrador.
- El rendimiento depende de la categoria: las ganancias caen a 1,460x en humanities y 1,464x en roleplay, frente a 2,338x en math.
- El muestreo probabilistico reduce la aceleracion a 1,736x; el modo greedy es el mas rapido (1,769x).
- Idioma declarado unicamente `en`; el comportamiento en otros idiomas no esta documentado.
- El rendimiento se midio con un unico usuario (`-np 1`); el comportamiento con batching concurrente no esta disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo objetivo Qwen3.6-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible, al no ser un modelo generativo independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo base del borrador: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- GGUF del objetivo usados en los benchmarks: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Borrador Q8_0 de la comunidad: https://huggingface.co/aminya/Qwen3.6-35B-A3B-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
