# Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L

## Resumen

franken-qwen05b-hybrid-10f9e1eb-30L es un modelo de lenguaje de 0,5B de parametros creado por Theunixroot mediante un proceso de fusion evolutiva ("frankenmerge") sin gradientes, a partir de dos modelos base de Qwen: Qwen2.5-0.5B-Instruct y Qwen2.5-Coder-0.5B-Instruct. El resultado es un transformer de arquitectura Qwen2ForCausalLM estandar, ampliado a 30 capas (frente a las 24 de los modelos originales) y con unos 583,5 millones de parametros, que combina capas del modelo instruct y del coder mediante mezclas lineales y pasos recurrentes ("looping").

El objetivo es obtener un modelo hibrido pequeno que conserve tanto la capacidad conversacional y de generacion de JSON del modelo instruct como la capacidad de fill-in-the-middle (FIM) del modelo coder, sin necesidad de entrenamiento con gradientes: todo el proceso se ejecuto de forma local en una sola NVIDIA GeForce GTX 1050 (2 GB de VRAM) con coste cero. La relevancia practica es que demuestra una via de bajo coste para especializar modelos pequenos y desplegables en GPUs de consumo.

El modelo se distribuye en safetensors bfloat16 con licencia Apache 2.0, junto a un repositorio GGUF companion con cuantizaciones BF16, Q8_0 y Q4_K_M para equipos con poca memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2ForCausalLM (decoder-only), 30 capas, con mezclas lineales entre capas y pasos recurrentes (looping) |
| Parametros totales | 583.507.072 (~575M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de la familia Qwen2.5 como referencia: 32.768 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | BF16 (safetensors principal); GGUF en BF16, Q8_0 y Q4_K_M en repositorio companion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF en repo companion |

## Arquitectura y entrenamiento

No hay entrenamiento por gradientes: es un "zero-gradient evolutionary Franken-model" (genoma `10f9e1eb174d3038`) evolucionado autonomamente con la herramienta `franken-evo` en una GTX 1050 de 2 GB. La anatomia de 30 pasos parte de `embed_src=Coder` y 3 capas protegidas (`[0, 1, 23]`): contiene 27 capas puras del modelo Coder, ninguna capa pura del modelo Instruct y 3 fusiones `LINEAR(Instruct, Coder)` en las capas recurrentes L4-L5 (aproximadamente 66-70% Instruct y 30-34% Coder). Se anadieron 7 pasos recurrentes (`loop_1`, `loop_2`, `loop_4`, `loop_6`), se elimino por completo `Coder:L18` (paso de L17 a L19) y se podaron subcapas a cero exacto (`down_proj` en el paso 7 y `o_proj` en el paso 8).

La linea evolutiva declarada es: `base_coder` (24L) → `insert_loop` (25L) → `continuous_refine` (25L) → `insert_loop` (27L) → `prune_layer` (26L) → `insert_loop` (28L) → `blend_linear` (28L) → `continuous_refine` (28L) → `insert_loop` (31L) → `prune_layer` (30L) → `continuous_refine` (30L). Los pesos se exportaron con "alpha-folded" desde FP32 a bfloat16 (diferencia maxima absoluta de 0,0 frente a `VirtualFrankenModel`); en comprobaciones de recarga con bf16 frente a fp32 en CPU, la coincidencia de top-1 es verdadera y el `mean_abs_diff` de logits es 0,07807. El genoma declarativo completo va incluido como `genome.json`.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del modelo instruct base.
- Generacion de JSON estricto (especialidad del linaje instruct; ver dominio Evo JSON y G3 JSON en los benchmarks).
- Fill-in-the-middle (FIM), heredado del modelo coder.
- Razonamiento formal y tareas de codigo limitadas (resultados mixtos respecto a cada modelo base).
- Soporte de plantilla de chat (`apply_chat_template`) con roles system/user.
- Compatibilidad con endpoints compatibles y text-generation-inference.
- Carga estandar con `transformers` sin `trust_remote_code`.
- No se declaran capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Generacion de JSON en APIs: con un prompt de sistema estricto ("raw JSON generator API"), el modelo genera objetos JSON validos sin fences Markdown; los resultados de JSON en el dominio G3 (9/12) indican buena fiabilidad para este uso.
- Relleno de codigo (FIM) en editores: el modelo conserva capacidad FIM parcial (50% en Evo FIM, 38,9% en G3 FIM), suficiente para experimentacion en asistentes de autocompletado locales.
- Prototipado en GPU de consumo: gracias a su tamano de ~0,5B en bfloat16 y a las cuantizaciones GGUF Q8_0/Q4_K_M, puede ejecutarse en GPUs de 2 GB como la GTX 1050 usada para su creacion.
- Investigacion sobre fusion evolutiva de modelos: el `genome.json` y la lineage documentada permiten reproducir y estudiar el proceso sin gradientes.
- Evaluacion comparativa de tecnicas de merging: sirve como caso de estudio de frankenmerge con loopeo, poda de capas y mezcla lineal de subcapas.
- Demostraciones offline y privadas: su ejecucion local y coste cero lo hacen adecuado para entornos sin acceso a API o en los que se prioriza la privacidad de los datos.

## Benchmarks y rendimiento

Evaluaciones 100% locales en FP32, greedy (temperatura 0), con `holdout_suite.json` aislado y nunca visto durante la evolucion. Con N=44, cada caso equivale a 2,27 puntos.

| Modelo | Capas | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) | Gap Evo→G3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (`234b01397c2d23b7`) | 24 | 30/84 (35,7%) | 0/36 (0,0%) | 19/26 (73,1%) | 11/22 (50,0%) | 17/44 (38,6%) | 2/18 (11,1%) | 9/12 (75,0%) | 6/14 (42,9%) | +2,9 pts |
| Qwen2.5-Coder-0.5B-Instruct (`e3212a4ce64fe0a1`) | 24 | 33/84 (39,3%) | 23/36 (63,9%) | 0/26 (0,0%) | 10/22 (45,5%) | 16/44 (36,4%) | 8/18 (44,4%) | 0/12 (0,0%) | 8/14 (57,1%) | -2,9 pts |
| 10f9e1eb174d3038 (este modelo) | 30 | 42/84 (50,0%) | 18/36 (50,0%) | 18/26 (69,2%) | 6/22 (27,3%) | 21/44 (47,7%) | 7/18 (38,9%) | 9/12 (75,0%) | 5/14 (35,7%) | -2,3 pts |

No se dispone de resultados en benchmarks estandar de terceros (MMLU, HumanEval, GSM8K); las cifras anteriores corresponden a la suite propia del autor.

## Requisitos de hardware

- VRAM estimada: ~1,1 GiB para los pesos bfloat16 (1112,99 MiB segun la model card); adicionalmente hay que sumar cache KV (no especificada). Con Q8_0 y Q4_K_M la huella se reduce aún más.
- GPUs recomendadas: para bfloat16, GPUs con al menos 2 GB efectivos; la GTX 1050 (Pascal sm_61, 2 GB) se uso para la evolucion, por lo que para ese caso el autor recomienda usar las builds GGUF Q8_0/Q4_K_M en lugar de bfloat16.
- Cabe en GPU de consumo: si, en tarjetas de 2 GB o mas usando cuantizaciones GGUF; en bfloat16, en cualquier GPU de al menos 2 GB que soporte el tipo nativo o conversiones.
- Opciones de despliegue: `transformers` (codigo de ejemplo incluido), text-generation-inference, endpoints compatibles y llama.cpp/Ollama u otros runtimes GGUF a traves del repo companion Q8_0/Q4_K_M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Licencia | Evo (84) | G3 (44) | Formato |
|---|---|---:|---|---|---:|---:|---|
| Este modelo (10f9e1eb) | ~583,5M | 30 | No disponible | Apache 2.0 | 50,0% | 47,7% | safetensors BF16 + GGUF |
| Qwen2.5-0.5B-Instruct | ~0,5B | 24 | 32.768 (referencia Qwen2.5) | Apache 2.0 | 35,7% | 38,6% | safetensors + GGUF |
| Qwen2.5-Coder-0.5B-Instruct | ~0,5B | 24 | 32.768 (referencia Qwen2.5) | Apache 2.0 | 39,3% | 36,4% | safetensors + GGUF |

La ventaja de este hibrido se concentra en evaluacion interna propia: mejora en agregado sobre ambos bases (50,0% frente a 35,7% y 39,3% en Evo; 47,7% frente a 38,6% y 36,4% en G3), pero cede FIM frente al Coder puro (50,0% vs 63,9% en Evo FIM) y cede en razonamiento formal (27,3% en Evo Formal frente a 45,5%-50,0% de los bases).

## Limitaciones y advertencias

- Escala pequena (0,5B): no esperar capacidades de razonamiento complejo, uso de herramientas ni contextos largos fiables.
- Riesgo de alucinacion alto en un modelo tan pequeno; todo codigo o JSON generado debe validarse antes de usar en produccion.
- Evaluacion acotada: suite propia con N=44 en G3 (cada caso = 2,27 pts), sin benchmarks estandar ni evaluacion multilingue declarada.
- Idiomas: no se especifican; se desconoce el soporte real fuera del ingles.
- Rendimiento desigual: retrocede frente a los modelos base en FIM y razonamiento formal, pese a mejorar en agregado; no sustituye al Coder para tareas FIM exigentes.
- Licencia Apache 2.0 heredada de los bases, que permite uso comercial, pero la procedencia de una fusion evolutiva sin entrenamiento conviene revisarla para productos criticos.
- Para GPUs Pascal sm_61 o de 2 GB, la model card recomienda las builds GGUF Q8_0/Q4_K_M en lugar de bfloat16.
- Contexto efectivo no documentado; usar ventanas cortas y prompts muy estructurados como muestra el ejemplo de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L
- Repositorio GGUF companion: https://huggingface.co/Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L-GGUF
- Herramienta franken-evo: https://github.com/TheUnixRoot/franken-evo
- Modelo base instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base coder: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
