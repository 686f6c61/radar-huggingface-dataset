# RogueWeights/loom-cartridges-qwen4-q4

## Resumen

`RogueWeights/loom-cartridges-qwen4-q4` es un repositorio de "cartuchos" de conocimiento y habilidad en cuantizacion Q4, empaquetados como safetensors y distribuidos con la libreria `mlx` para Apple Silicon. No es un modelo autonomo en el sentido habitual: son adaptadores de conocimiento/especializacion que se montan sobre un sistema llamado `LoomCore`, definido en la model card como `Qwen4-35B-A3B` en configuracion de 4 buses, sin cargar los 17,9 GB del PLE ni el modelo donante completo de 35B.

El repositorio agrupa 17 paquetes `.loomcart` descubiertos mediante tecnicas que el autor denomina `scry`, con mecanismos de descubrimiento declarados (`static_scry_3d_dc`, `static_scry_3d_blind`, `manifold_scry_3d`) y comparadores etiquetados (`prompt_rms_baseline`, `random_ctrl`). Cada cartucho contiene entre 198 y 1330 expertos dispersos (MoE) y ocupa entre 350 MB y 2,35 GB en Q4, sumando un total de 33,9 GB en el repositorio.

La relevancia es experimental: el autor reporta aislamiento causal de dominios de conocimiento dentro de una arquitectura MoE mediante rutado selectivo de expertos, con resultados medidos sobre el propio sistema de evaluacion (PPL en WikiText-2, ARC-Challenge, GSM8K). El repositorio no publica resultados de benchmarks estandar frente a modelos base comparables, por lo que su aplicabilidad practica fuera del entorno `LoomCore` queda sin demostrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (expertos dispersos sobre `LoomCore` `Qwen4-35B-A3B`); formato de cartucho safetensors para libreria MLX |
| Parametros totales | No disponible como modelo unico; 17 cartuchos con 198-1330 expertos cada uno; repo de 33,9 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 declarada en el nombre del repositorio y en la model card; no se detallan variantes (por ejemplo, Q4_0, Q4_K) |
| Idiomas soportados | No disponibles como lista formal; la model card menciona cartuchos de vocabulario en finlandes, suajili y arabe, entre otros, sin garantizar capacidades multilingues generales |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (paquetes `.loomcart` con `schema_version: "1.0"`) |

## Arquitectura y entrenamiento

Los cartuchos se describen como subconjuntos de expertos MoE extraidos o destilados del modelo base `Qwen4-35B-A3B` y de su sistema `LoomCore`. El autor declara tres mecanismos de descubrimiento distintos:

- `static_scry_3d_dc`: sin prompts, sin texto y sin pases forward; produce cartuchos `Base-Glue` de limpieza DC con PPL de 180,3 en Gate 1A.
- `static_scry_3d_blind`: descubrimiento no supervisado de comunidades mediante "pelado ortogonal de Base-Glue" y modularidad de Louvain con `Q = 0,652`, identificando cinco comunidades ciegas etiquetadas por dominio.
- `manifold_scry_3d`: entrenamiento sobre texto crudo no estructurado (sin plantillas de pregunta-respuesta y sin pases forward del modelo donante de 35B), con cartuchos de 512 expertos y 906 MB en Q4.

El papel del "host" en las pruebas es un `Qwen3.5-4B Q4` actuando como co-procesador en un entorno de chat de ida y vuelta con `N = 120` y cero fugas de datos. El autor reporta diferencias significativas frente a "Host Alone" (`p = 0,0127`) y frente a controles aleatorios disjuntos (`p = 0,0118`), y preservacion de `WikiText-2` (`18,41 -> 19,67`), `ARC-Challenge` (89/100, 0 discordantes) y `GSM8K` (13/50 frente a 12/50) bajo montaje forzado.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la innovacion de arquitectura mas alla del "4-Bus OS" y el rutado de expertos por cartucho, por lo que cualquier afirmacion sobre el metodo interno de descubrimiento debe tomarse como autoinformada por el autor.

## Capacidades

- Generacion de texto dentro del entorno `LoomCore` (el cartucho no funciona como modelo independiente).
- Conocimiento especializado por dominio mediante montaje selectivo: matematicas (`hard_mult_2x2`, `hex_binary_math`), SQL, CLI de Unix/Python, estadistica y probabilidad, ingenieria y fisica, ciencias de la vida, finanzas y derecho, ficcion y videojuegos.
- Vocabulario y terminologia en idiomas concretos: finlandes, suajili, arabe, japones (kanji) y coreano (hangul), segun los cartuchos listados.
- Dominio tecnico nuevo en `v0.5.0`: interpretabilidad mecanica de transformers (circuitos, cabezas de induccion, superposicion), estadistica espectral y analisis de matrices aleatorias (`Marchenko-Pastur`), kernels GPU en Metal/MLX y Triton, ciberseguridad aplicada (mitigaciones binarias, JWT), informacion cuantica (`Lindblad`).
- Capacidad de "falsificacion activa" mediante conmutadores `[R]` en `loom console` para verificar si la mejora proviene del cartucho o del host.
- Verificacion de integridad: `loom verify` con comprobacion SHA-256 de cada paquete.
- No se declara soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Especializacion de un asistente local sobre `LoomCore` en Apple Silicon: montar tan solo los cartuchos relevantes (por ejemplo `python_unix_cli` y `sql_patterns`, 906 MB cada uno) para reforzar esas tareas concretas sin cargar un modelo de 35B completo.
- Evaluacion comparativa de "cartuchos de conocimiento" como tecnica de research: emplear `random_ctrl` y `prompt_rms_baseline` junto a los cartuchos `manifold_scry_3d` para reproducir las pruebas reportadas y verificar con `p`-valores si el lifting observado supera a un control aleatorio disjunto.
- Investigacion en interpretabilidad mecanica: desplegar `ai_mech_interp_transformers` para analizar cabezas de induccion y superposicion dentro de un host local (Qwen3.5-4B Q4) sin servidores GPU.
- Reproduccion de articulos sobre rutado MoE: usar los cartuchos de comunidades ciegas (`blind_c16`, `blind_c10`, etc.) para experimentar con aislamiento causal de dominios dentro de un modelo base y publicar resultados reproducibles con `loom verify`.
- Pipecode/cli DevOps en estaciones Mac: montar `gpu_kernels_mlx_triton` sobre un host ligero para asistir en tareas de escritura de kernels Metal/MLX/Triton, dado que el autor reporta un `Jaccard 0,295` de solapamiento frente al cartucho de matematicas.
- Educacion tecnica y formacion interna: emplear cartuchos de dominio acotado (probabilidad y estadistica, fisica e ingenieria, ciberseguridad) como material de consulta en un entorno de chat cerrado, con la ventaja de que el host puede permanecer en 4B y la memoria total queda por debajo de 1 GB por cartucho.
- Demostraciones de "chimera" o co-procesamiento debil: combinar varios cartuchos `scry` sobre un host pequeno (el autor reporta PPL de 142,6 al apilar cinco cartuchos `scry` sobre `Base-Glue`) para mostrar lifting de conocimiento con un host de inferencia modesto.

## Benchmarks y rendimiento

Los unicos datos publicados provienen de la model card y se refieren a evaluaciones propias en el entorno `LoomCore`, no a benchmarks estandar publicados contra modelos comparables. Se reproducen tal como aparecen, sin modificarlos ni extrapolarlos.

| Cartucho | Mecanismo | Expertos | Tamano Q4 | Resultado reportado |
|---|---|---:|---:|---|
| `static_base_glue_dc_rwcf__qwen4_L04` | `static_scry_3d_dc` | 1330 | 2,35 GB | PPL Gate 1A 180,3 (frente a 180,7 con 22 prompts); 142,6 apilado con 5 cartuchos `scry` |
| `hard_mult_2x2__manifold_scry_3d__L04__k512` | `manifold_scry_3d` | 512 | 906 MB | 87,5% frente a 25,0% solo router (+62,5 pp); 20,8% control aleatorio |
| `arabic_vocab__manifold_scry_3d__L04__k512` | `manifold_scry_3d` | 512 | 906 MB | 87,5% (empata con baseline `prompt_rms_baseline` de 35B); 0,0% control |
| `python_unix_cli__manifold_scry_3d__L04__k512` | `manifold_scry_3d` | 512 | 906 MB | 79,2% (83,3% estatico puro sin texto); 4,2% control |
| `sql_patterns__manifold_scry_3d__L04__k512` | `manifold_scry_3d` | 512 | 906 MB | 54,2%; 12,5% control; resuelve `SELECT DISTINCT` zero-shot |
| `finnish_vocab__manifold_scry_3d__L04__k512` | `manifold_scry_3d` | 512 | 906 MB | 50,0% (0,0% control); `p = 0,0042` en `N=120` Co-Processor |
| `swahili_vocab__manifold_scry_3d__L04__k512` | `manifold_scry_3d` | 512 | 906 MB | 45,8% (4,2% control); `p = 0,0013` frente a control |
| `blind_c16_law_econ_gov` | `static_scry_3d_blind` | 343 | 607 MB | 87,5% con `+glue`; 0,0% control |
| `blind_c10_biochem_bio_med` | `static_scry_3d_blind` | 372 | 658 MB | 75,0% con `+glue`; 0,0% control; lifting zero-shot de `insulin` |
| `blind_c23_prob_stats_math` | `static_scry_3d_blind` | 454 | 803 MB | Sin valor numerico en la informacion disponible |
| `blind_c26_engineering_physics` | `static_scry_3d_blind` | 562 | 995 MB | Sin valor numerico en la informacion disponible |
| `blind_c18_fiction_film_games` | `static_scry_3d_blind` | 198 | 350 MB | Sin valor numerico en la informacion disponible |

Metricas publicas del host bajo montaje forzado, reportadas por el autor: `WikiText-2` (18,41 -> 19,67), `ARC-Challenge` (89/100, 0 discordantes) y `GSM8K` (13/50 frente a 12/50).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BBH) contra modelos base comparables en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada por cartucho en Q4: entre 350 MB y 2,35 GB segun el paquete; el repositorio completo ocupa 33,9 GB en disco. Requiere ademas el host `LoomCore` (definido en la model card como un sistema `Qwen4-35B-A3B` de 4 buses sin cargar el PLE de 17,9 GB ni el donante de 35B).
- GPU recomendadas: no disponibles de forma explicita; la libreria es `mlx` y los tags apuntan a Apple Silicon, por lo que todo apunta a chips de la serie M (M1 a M4) de Apple, con memoria unificada suficiente para el host mas el cartucho.
- Compatibilidad consumer: encaja en Apple Silicon consumer (series M) por tamano de cada cartucho individual, pero no es ejecutable en GPU NVIDIA ni en tarjetas consumer tipo RTX 4090 por el formato `mlx`/`loomcart`.
- Opciones de despliegue: `LoomCore` con `loom console`, `loom verify` para integridad de paquetes y bundles `--bundle ai-research`, `--bundle stem-demos`, `--bundle blind`, `--bundle chimera` y `--bundle comparators`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno de evaluacion declarado: co-procesador `Qwen3.5-4B Q4` como host en `N=120` de chat de ida y vuelta; no se aportan tiempos absolutos.

## Comparativa con modelos similares

No hay modelos publicos directamente comparables en la informacion proporcionada: este repositorio no distribuye pesos base, sino cartuchos MoE para un sistema propietario (`LoomCore`) que referencia un `Qwen4-35B-A3B` no enlazado. Las comparaciones mas proximas son con LoRA adapters Q4 y tecnicas similares de especializacion, pero los datos aportados con comparadores internos son los siguientes:

| Alternativa declarada por el autor | Tamano/estructura | Resultado relativo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `prompt_rms_baseline` (etiquetado como comparador) | 35B, baseline empirico con 22 prompts | Referencia; iguala al cartucho `arabic_vocab` (87,5%) | Apache 2.0 (mismo repo) | Si, incluido en el repo |
| `random_ctrl` (control aleatorio disjunto) | Disjunto, sin expertos seleccionados | 0,0%-20,8% segun tarea | Apache 2.0 (mismo repo) | Si, incluido en el repo |
| Router-only sin cartucho (`manifold_scry_3d` vs router) | Host sin montaje | 25,0% frente a 87,5% en `hard_mult_2x2` | Apache 2.0 | Si, baseline interno |
| `Host Alone` (Qwen3.5-4B Q4 sin montaje) | 4B host | `p = 0,0127` a favor del montaje `manifold_scry_3d` | No disponible | Host `Qwen3.5-4B Q4` no esta en este repo |

Comparativa externa (por ejemplo Qwen 3 MoE, DeepSeek-V3-Lite o adaptadores LoRA publicos): no disponible en la informacion suministrada.

## Limitaciones y advertencias

- Los resultados son autoinformados por el autor y solo 0 descargas y 0 likes en el momento de generar esta ficha, sin revision externa ni el conjunto de benchmarks habitual de la comunidad.
- No es un modelo autonomo ejecutable: depende del entorno `LoomCore` y de su host declarado; la aplicabilidad fuera de ese sistema no esta documentada.
- No se detalla la longitud de contexto, los idiomas oficialmente soportados, el numero de tokens de entrenamiento ni la composicion del dataset, lo que impide evaluar sesgos y alucinaciones de forma independiente.
- Los cartuchos por dominio estan etiquetados con mecanismos como `static_scry_3d_blind` y `manifold_scry_3d`; su interpretacion causal requiere reproducir el experimento, no basta con la model card.
- La licencia es Apache 2.0 (permite uso comercial), pero el repositorio depende de pesos base (`Qwen4-35B-A3B`, `Qwen3.5-4B Q4`) cuyas condiciones de licencia no se especifican aqui y deben verificarse por separado.
- La cuantizacion Q4 introduce perdida de precision; el autor reporta PPL de 180,3 en Gate 1A y un empeoramiento en `WikiText-2` (18,41 -> 19,67) bajo montaje forzado, que conviene considerar en tareas sensibles a la perplexity.
- Existe riesgo de alucinacion en dominios donde los resultados reportados son bajos (por ejemplo `swahili_vocab` 45,8% y `finnish_vocab` 50,0%) y no hay evaluacion independiente de su uso productivo.
- El uso de `random_ctrl` y `prompt_rms_baseline` en bundles es parte del diseno del autor para falsacion activa; sin ese paso, la ganancia atribuida a un cartucho puede reflejar el host o la plantilla y no el cartucho.
- No se documentan recomendaciones de despliegue fuera de Apple Silicon (`mlx`), lo que limita el uso en produccion con GPU NVIDIA.
- Existen etiquetas de razonamiento tipo think en el ecosistema Qwen; no se detalla si el sistema `LoomCore` los maneja de forma especifica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RogueWeights/loom-cartridges-qwen4-q4
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo adicionales, demos ni enlaces al sistema `LoomCore` o `rogueweights`.
