# sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-Code es un drafter (modelo borrador) de decodificación especulativa basado en difusión por bloques (DFlash2) y afinado por el usuario sh0wie a partir de TensorFold/NemoChonk-Nano-95B-A7B-DFlash2. Con 921,7 millones de parámetros y 1,84 GB en safetensors BF16 (repo de 3,7 GB), no es un modelo generativo autonomo: su funcion es proponer tokens candidatos para acelerar la inferencia de un modelo objetivo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview, 95B totales, 7B activos) cuantizado en Q4-MXFP4 sobre Apple Silicon mediante chonkmetal.

El problema que resuelve es la caida de aceptacion del drafter generico DFlash2 en cargas de trabajo de agentes de programacion: trazas con etiquetas think, diffs, implementaciones en varios lenguajes y prefijos multi-turno de repositorios con etiquetas tool results y tool calls. El afinado se realiza 100% on-policy sobre 945 trayectorias generadas por el propio objetivo Q4, con alineacion exacta a los puntos de lectura de bloque `[0, 10, 19, 29, 39]`, `block_size=16` y un CandidateSelector de rango 256 y top-32, manteniendo el mismo esquema de 81 tensores que el drafter original.

Es relevante porque promete decodificacion especulativa sin perdidas (0 discrepancias de paridad greedy frente al objetivo autoregresivo) con ganancias medibles en Apple M4 Max: hasta 2,95x de aceleracion en `TREE_6` y 3,53x en `TREE_16`, con mejoras del 16-19% en repositorios multi-turno no vistos. Licencia Apache 2.0, creado el 22 de diciembre de 2026 y con 194 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2: drafter de difusion por bloques con denoiser y CandidateSelector (block_readout en `[0, 10, 19, 29, 39]`, `block_size=16`, selector de rango 256 / top-32); base qwen3 |
| Parametros totales | 921.720.064 (921,7M) |
| Parametros activos | no disponible (no es MoE; el 95B-A7B del nombre corresponde al modelo objetivo) |
| Longitud de contexto | no disponible (el decodificador usa ventana circular Layer-4 de 4096 tokens en chonkmetal; contexto nativo del drafter no disponible) |
| Tipos de cuantizacion | No cuantizado: safetensors BF16 (1,84 GB); objetivo alineado a Q4-MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); integracion via chonkmetal (Apple Silicon / Metal) |

## Arquitectura y entrenamiento

El modelo es un drafter de difusion por bloques DFlash2 que predice bloques de 16 tokens en paralelo y los valida contra el objetivo autoregresivo, con un CandidateSelector que puntua un arbol de candidatos (modos LINEAR y TREE_6, TREE_8, TREE_12, TREE_16). Conserva el mismo esquema de 81 tensores y los puntos de lectura de bloque `[0, 10, 19, 29, 39]` del DFlash2 base de TensorFold, por lo que es un reemplazo directo sin cambios de integracion.

El afinado es puro on-policy sobre el objetivo: 945 trayectorias generadas por NemoChonk-Nano-95B-A7B-Preview en Q4-MXFP4, cubriendo Python, Rust, TypeScript, Go, Metal/C++, SQL, ediciones de fichero completo, depuracion y prefijos reales de repositorios multi-turno con `reasoning_effort=low` y `off`. Los logits profesor Top-32 se extrajeron directamente del checkpoint Q4-MXFP4 (92,4% de coincidencia top-1 de rollout; los tokens frontera restantes se supervisan con KL Top-32). Se empleo un optimizador de 5 grupos con escalado RMS y un ancla L2-SP normalizada por escala para evitar explosion de pesos en las matrices `kernel_projection` de `GroupedDynamicCausalConv` (RMS ~0,003) y en los codebooks del CandidateSelector (RMS ~0,0085), limitando la deriva relativa maxima a 2,55% en los 81 tensores. El entrenamiento conjunto del denoiser y del CandidateSelector con Soft-KL alinea tanto los logits marginales como las probabilidades de recorrido de arbol bigrama para `TREE_6` y `TREE_8`.

## Capacidades

- Decodificacion especulativa sin perdidas: 0 discrepancias de paridad greedy frente al objetivo autoregresivo Nano-95B.
- Prediccion de bloques de 16 tokens con aceptacion verificada en modos lineales (`LINEAR_8`) y de arbol (`TREE_6` con 5 nodos maximos por defecto, hasta `TREE_16` con 15 nodos).
- Especializacion en codigo y flujos de agentes: ediciones de fichero completo, diffs, implementaciones en Python, Rust, TypeScript, Go, Metal/C++ y SQL.
- Soporte de prefijos multi-turno con etiquetas think, de resultados de herramienta (tool results) y de llamadas a herramienta (tool calls), con `reasoning_effort=low` y `off`.
- Integracion con servicio multi-lane por lotes en chonkmetal (M = B * 16 borrador en una sola pasada).
- Compatibilidad con ventana circular Layer-4 de 4096 tokens para contexto largo sin perdida de aceptacion.
- No tiene capacidades generativas propias, multimodales, de tool calling autonomo ni multilingues declaradas: solo actua como borrador.

## Casos de uso

- Aceleracion de agentes de programacion en Apple Silicon: desplegar el drafter junto a `NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX` mediante `chonkmetal serve --drafter` para elevar de 2,76x a 2,95x la aceleracion en `TREE_6` (136,6 tok/s frente a 127,4 tok/s).
- Edicion de ficheros completos en local: tareas de refactorizacion con prompts largos (16,7K tokens) que alcanzan 87,6 tok/s de decodificacion y 1.175 tok/s de prefill con ventana de 4096.
- Repositorios multi-turno con resultados de herramientas: flujos de varios pasos donde el drafter obtiene 3,402x de aceptacion en `TREE_8` sobre repositorios no vistos, frente a 2,866x del drafter generico.
- Servicio concurrente multipista: atender 2 a 4 pistas en paralelo con DFlash2 por lotes, con 154,2 tok/s en B=2 y 173,5 tok/s en B=4, frente a 106,0 y 143,6 tok/s sin lotes.
- Inferencia determinista de codigo estructurado (JSON, plantillas): sondas de guardia deterministicas a 175,6 tok/s en modo estructurado y 151,5 tok/s en codigo paralelo.
- Evaluacion comparativa de drafters: benchmark de aceptacion (AL) y KL sobre conjuntos reservados con 448 anclas por division para validar nuevos fine-tunes.
- Prototipado de decodificacion especulativa con arbol: recorrido `TREE_6`/`TREE_8` con probabilidades de arbol alineadas para investigar politicas de seleccion de candidatos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card (Apple M4 Max, 128 GB, 546 GB/s, objetivo Q4-MXFP4, 0 discrepancias de paridad greedy).

Sweep de chonkmetal sobre LRU de Rust:

| Modo | Stock TensorFold DFlash2 | DFlash2-Code | Delta |
|---|---:|---:|---:|
| `LINEAR_8` | 2,65x AL (107,8 tok/s) | 2,89x AL (117,7 tok/s) | +0,24x AL (+9,1%) |
| `TREE_6` (`max_nodes=5`) | 2,76x AL (127,4 tok/s) | 2,95x AL (136,6 tok/s) | +0,19x AL (+9,2 tok/s) |
| `TREE_8` (`max_nodes=7`) | 3,10x AL (124,5 tok/s) | 3,26x AL (135,2 tok/s) | +0,16x AL (+10,7 tok/s) |
| `TREE_12` (`max_nodes=11`) | 3,26x AL | 3,43x AL | +0,17x AL |
| `TREE_16` (`max_nodes=15`) | 3,43x AL | 3,53x AL | +0,10x AL |

Cargas de servicio (objetivo Q4-MXFP4 + DFlash2-Code):

| Carga | Rendimiento | Aceptacion (AL) | Notas |
|---|---:|---:|---|
| Sondas deterministas (`structured` / `code` / `para_coding`) | 175,6 / 152,4 / 151,5 tok/s | 3,57x / 3,41x / 3,71x | media en caliente de 3 sondas: 162,5 tok/s |
| Codigo real en contexto largo (16,7K, T=0,0) | 87,6 tok/s (prefill 1.175 tok/s) | 2,91x | +18,9% con ventana W=4096 |
| Codigo real en contexto largo (31,0K, T=0,0) | 66,2 tok/s (prefill 1.075 tok/s) | 2,08x | +18,4%; 55,3 tok/s a T=0,35 (AL=2,03) |
| 2 pistas por lotes (B=2, K=2) | 154,2 tok/s (77,1/pista) | 2,03x | +45,5% frente a multipista sin lotes (106,0 tok/s) |
| 3 pistas por lotes (B=3, K=2) | 147,1 tok/s (49,0/pista) | 2,11x | +16,7% frente a 126,1 tok/s |
| 4 pistas por lotes (B=4, K=1) | 173,5 tok/s (43,4/pista) | 1,69x | +20,8% frente a 143,6 tok/s |

Evaluacion reservada sin solapamiento con entrenamiento (448 anclas por division):

| Division | Metrica | Stock TensorFold DFlash2 | DFlash2-Code | Ganancia |
|---|---|---:|---:|---:|
| Codigo aislado y ediciones de fichero completo (32 tareas) | `TREE_8` AL / KL | 3,174x / 1,680 | 3,255x / 1,517 | +0,081x / -0,163 KL |
| Repositorios multi-turno (13 repos no vistos) | `LINEAR_8` AL | 2,569x | 3,071x | +0,502x (+19,5%) |
| Repositorios multi-turno (13 repos no vistos) | `TREE_6` AL | 2,674x | 3,116x | +0,442x (+16,5%) |
| Repositorios multi-turno (13 repos no vistos) | `TREE_8` AL / KL | 2,866x / 1,916 | 3,402x / 1,390 | +0,536x (+18,7%) / -0,526 KL |
| Repositorios multi-turno (13 repos no vistos) | `TREE_12` AL | 3,067x | 3,650x | +0,583x (+19,0%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de calidad del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: el drafter pesa 1,84 GB en BF16 (3,7 GB el repo completo); debe sumarse a la memoria del objetivo Q4-MXFP4 de 95B.
- GPU recomendadas: el autor solo documenta Apple Silicon (M4 Max, 128 GB, 546 GB/s) mediante chonkmetal con Metal; no se documentan GPU Nvidia ni AMD.
- Cabe en GPU de consumidor: si en Apple Silicon con 128 GB, por la suma con el objetivo; para el drafter en solitario, 1,84 GB BF16 es trivial, pero no tiene utilidad sin el objetivo.
- Opciones de despliegue: `chonkmetal serve --model ... --drafter ...` sobre Apple Silicon; vLLM, llama.cpp, Ollama y TGI no estan soportados ni documentados.
- Latencia y throughput: 136,6 tok/s en `TREE_6` con LRU de Rust; 175,6 tok/s en sondas estructuradas; 87,6 tok/s con prompt de 16,7K y 66,2 tok/s con 31,0K; prefill de 1.175 y 1.075 tok/s respectivamente; 154,2 tok/s agregados en B=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (TREE_8 AL) | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2-Code (este) | 921,7M | no disponible (ventana de 4096 en chonkmetal) | 3,402x en repos no vistos; 3,26x en LRU | Mistral 5 Nano 95B-A7B Q4-MXFP4 | Apache 2.0 | Hugging Face (194 descargas) |
| TensorFold DFlash2 (base) | 921,7M (mismo esquema de 81 tensores) | no disponible | 2,866x en repos no vistos; 3,10x en LRU | General, mismo objetivo | Apache 2.0 (segun el repo derivado) | Hugging Face |
| MTP-3 nativo del objetivo | no disponible | no disponible | se cita como referencia a superar en Apple Silicon; cifra no disponible | Mistral 5 Nano | no disponible | incluido en el checkpoint Q4-MXFP4-MTP-MLX |

## Limitaciones y advertencias

- Es un drafter, no un modelo autonomo: sin el objetivo NemoChonk-Nano-95B-A7B-Preview en Q4-MXFP4 no produce texto util.
- La alineacion esta optimizada para el checkpoint Q4-MXFP4 concreto y para chonkmetal en Apple Silicon; el rendimiento con otras cuantizaciones, backends o GPU puede degradarse y no esta medido.
- 0 discrepancias de paridad se verifica solo en modo greedy; a temperaturas no nulas (T=0,35) la aceptacion cae (2,03x en contexto de 31K).
- En contexto largo la aceptacion baja de 2,91x (16,7K) a 2,08x (31,0K), con rendimiento de 66,2 tok/s.
- Entrenado exclusivamente con 945 trayectorias de programacion; no hay evidencia de generalizacion a otros dominios ni idiomas naturales, y los idiomas soportados no estan declarados.
- Riesgo de alucinacion no aplicable al drafter en si (los tokens se validan contra el objetivo), pero la calidad final depende del objetivo.
- El CandidateSelector y la proyeccion de kernel son sensibles a escala (RMS muy bajas); modificaciones propias del fine-tune pueden romper la estabilidad.
- Licencia Apache 2.0 permite uso comercial del drafter, pero la licencia y condiciones del modelo objetivo y de chonkmetal deben verificarse por separado.
- El campo `pipeline` no esta definido en el Hub y las descargas son bajas (194); no hay validacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
- Modelo base: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Objetivo Q4-MXFP4: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
