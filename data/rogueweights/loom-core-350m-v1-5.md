# RogueWeights/Loom-Core-350M-v1.5

## Resumen
Loom-Core-350M-v1.5 es un modelo de lenguaje entrenado desde cero por RogueWeights (335,2 M de parámetros, 1,7 GB de repositorio) que se presenta como un "Core OS" neuronal: una base compacta que se complementa en tiempo de inferencia con "Knowledge Cartridges" (adaptadores de conocimiento de ~1-2 MB) y "Silicon Co-Processors" (módulos de 0 bytes que delegan en rutinas deterministas: ALU, lógica, utilidades, ciencia y sandbox de Python).
Su valor diferencial es la arquitectura `LoomVResLoopV15AsymRad`, un transformer con bucle ("looped transformer") de profundidad efectiva variable (12L..68L, según el número de iteraciones `k`), puerta radial-contractiva asimétrica, memoria asociativa nativa ("Memory B") y mezcla temporal `KeyShift`. El modelo está optimizado para Apple Silicon vía MLX y se distribuye en pesos FP32 y en una cuantización propia de 4 bits (`GeoQ4`, 324,75 MB) con decodificación de hasta 261,4 tok/s (k=2) en hardware Apple Silicon.
El problema que resuelve es el de disponer de un modelo embebible y auditable (runtime `loom` y escáner estático `scry`) que combine un núcleo pequeño con capacidades de cálculo exacto y sustitución de conocimiento sin reentrenamiento, algo relevante para despliegues locales y para investigación sobre arquitecturas con peso compartido entre iteraciones. La licencia Apache-2.0 facilita su uso comercial y su estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoomVResLoopV15AsymRad: transformer con bucle (2L prelude + 4L core × k + 2L exit), d=1536, 24Q/6KV, puerta radial-contractiva asimétrica Block-V0, KeyShift, NoPE w=3 |
| Parametros totales | 335,2 M |
| Parametros activos | no disponible (no es MoE; comparte pesos entre iteraciones del bucle) |
| Longitud de contexto | no disponible (vocabulario BPE de 32K; no se declara longitud máxima de contexto) |
| Tipos de cuantizacion | FP32 (1,34 GB) y GeoQ4 4-bit (324,75 MB); los cartridges usan Q3/Q4 propios |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`weights_fp32.safetensors`), GeoQ4 propio; cartridges en `.safetensors`; conos en `.npz` |

## Arquitectura y entrenamiento
El núcleo es un transformer con bucle de profundidad efectiva entre 12L y 68L: 2 capas de preludio, un bloque de 4 capas que se itera `k` veces y 2 capas de salida. Incorpora una puerta `Block-V0` radial-contractiva asimétrica (ratio Split-RAM de 44,88×), atención con 24 cabezas de consulta y 6 de clave/valor, codificación posicional NoPE con inducción esférica de ancho 3 (`w=3`), mezcla temporal causal `KeyShift` y un banco de hechos asociativo con compuerta denominado "Memory B". El vocabulario es BPE de 32K tokens.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Como innovación destacable, el sistema separa el núcleo congelado (mismo SHA-256, "0.0 drift") de los cartridges de conocimiento que se montan en caliente, y de los "Silicon Co-Processors" que resuelven tareas exactas (aritmética, lógica Z3/SymPy, utilidades de stdlib, química/física, sandbox de Python con guardas AST) con 0 bytes de pesos. Se reporta una perplejidad de validación de 6,0961 (NLL 1,8076) y 4,5727 en SmolTalk test (4,5101 con el cartridge `chat_instruct`), frente a 6,81 y 8,18 en v1.4.

## Capacidades
- Generación de texto en modo chat interactivo mediante el cartridge `chat_instruct`, con streaming por SSE.
- Generación de SQL y consultas sobre SQLite en vivo: `sql_analyst_v1` eleva la tasa de SQL exacto de 0/50 a 19/50 y consigue 11/24 exactos sobre base de datos real en la evaluación reportada.
- Aritmética y matemáticas de 6 a 9 dígitos mediante co-procesador ALU (31/32, 8/8 en casos difíciles como `987×654`, `12!`, `2¹⁶`).
- Lógica formal, SMT con Z3 y SymPy: 32/32 en SAT, ILP, CRT, RREF y cálculo.
- Utilidades de sistema: hexadecimal, bitwise, CIDR, fechas, SHA-256, expresiones regulares.
- Física y química deterministas: masa molar IUPAC, estequiometría, unidades SI, constantes CODATA.
- Ejecución de Python en sandbox aislado con guardas AST (`python -I`), con 7/7 ataques bloqueados.
- Razonamiento multi-paso: 100 % en saltos de 1 y 2 y 98,4 % en 3 saltos (GeoQ4, k=4); copia exacta del 100 % a 1× y 3× longitud.
- Ruteo de conocimiento entre 16 dominios y 3 donantes con el cartridge `atlas16` (29/256 enrutado, 43/256 oráculo).
- Sustitución instantánea de hechos en Memory B (0,22 s para 1.281 hechos, 93,8 % EM en N=1.024).
- Mecanismo de abstención ante preguntas desconocidas (6/6 en `chat_instruct`, 18/18 con caché epistémica).
- Servidor local compatible con OpenAI (`/v1/chat/completions`) y cambio en caliente de cartridges (`/v1/cartridges`).
- No se documentan capacidades de visión, audio ni tool calling genérico.

## Casos de uso
- Asistente de consulta SQL local: montando `sql_analyst_v1` sobre el mismo núcleo GeoQ4 de 325 MB, el sistema traduce preguntas en lenguaje natural a SQL y, con el co-procesador SQLite de 0 bytes, ejecuta la consulta contra una base de datos embebida en Apple Silicon, bloqueando inyecciones SQL (4/4 bloqueadas en la evaluación).
- Chat local en portátil Apple: el binario `loom native chat` descarga automáticamente los 325 MB de GeoQ4 y fija `chat_instruct`, con lo que se obtiene chat en streaming sin GPU dedicada a 157-261 tok/s según el número de iteraciones `k`.
- Explicación técnica de documentación: con `tech_explain_v1` el modelo usa el mismo núcleo y un adaptador de ~2 MB, útil para resúmenes de manuales y tutoriales sin reentrenar.
- Cálculo determinista dentro de una aplicación: las consultas aritméticas, de unidades, fechas o hash se derivan al co-procesador correspondiente (AUROC de 1,0 en ALU y ciencia), evitando errores de cálculo típicos de modelos pequeños.
- Automatización de CTL y pruebas de código: el sandbox de Python aislado con guardas AST permite ejecutar fragmentos generados por el modelo en un entorno controlado (7/7 ataques bloqueados), apropiado para pipelines locales de verificación.
- Sustitución de base de conocimiento en producción: mediante Memory B se recargan 1.281 hechos en 0,22 s con el núcleo congelado, lo que permite actualizar una ficha de producto o catálogo sin reentrenar ni tocar los pesos.
- Auditoría de modelos: el escáner estático `scry` opera en CPU sin GPU (`scry-watch --once`), lo que sirve para revisiones de integridad de sha256 y de conos geométricos antes de desplegar.
- Enrutado epistémico y abstención: con la caché oracle (3,89 ms, sin SGD) se evita escalar a modelos mayores en un 88,9 % de las consultas desconocidas en el conjunto evaluado.

## Benchmarks y rendimiento

| Metrica | v1.4 | v1.5 (AsymRad + Memory B + KeyShift) |
|---|---|---|
| val_ppl / val_nll final | 6,81 | 6,0961 / 1,8076 |
| Split-RAM V0 / cabezas muertas / NaN | 40,4× / 0/192 / 0 | 44,88× / 0/192 / 0 |
| 1 / 2 / 3 saltos no vistos (GeoQ4, k=4) | 100 / 100 / 100 % | 100,0 / 100,0 / 98,4 % |
| Copia corta / 3× larga | 100 / 100 % | 100,0 / 100,0 % |
| Trazas Python 4 y 8 pasos (k=4) | 62,5 / 31,2 % | 64,1 / 32,8 % |
| $S_5$ disjunto 4 pasos (N=128, bruto / eos-mask) | 9,4 % (68,8 % eos prematuro) | 17,2 / 20,3 % (9,4 % eos prematuro) |
| PPL test SmolTalk base | 8,18 | 4,5727 (4,5101 con `chat_instruct`) |
| Throughput Apple Silicon GeoQ4 (k=2 / 4 / 8) | 264,6 / 165,6 / 91,5 tok/s | 261,4 / 156,8 / 88,5 tok/s |

| Tarea con cartridge/co-procesador | Nucleo v1.5 solo | Con complemento |
|---|---|---|
| SQL multi-tabla + SQLite en vivo | 0/50 SQL, 0/24 BD | 19/50 (38 %) exacto; 20/24 válido, 11/24 exacto en BD; PPL 8,63 → 1,24 (-85,6 %) |
| Conocimiento en 16 dominios (atlas16) | 0/256 | 29/256 enrutado, 43/256 oráculo |
| Aritmética 6-9 dígitos | 2/32 (0/8 duros) | 31/32 (96,9 %), 8/8 duros |
| Lógica formal, Z3 y SymPy | 0/32 | 32/32 (100 %) |
| Utilidades tipo "utility belt" | 0/36 | 35/36 (97,2 %) |
| Física y química | 0/32 | 32/32 (100 %) |
| Sandbox Python con guardas AST | 4/20 greedy | 7/20 visible (5/20 estrictamente oculto) |
| Oracle epistémico + caché Memory B | 0/18 desconocidas | 18/18 → 3,89 ms, -88,9 % escalados |
| Intercambios instantáneos en Memory B | se abstiene | 93,8 % EM (N=1.024); 9/12 exactos (N=1.293) |

Los benchmarks anteriores son los declarados por el autor en la model card; no se ha realizado verificación independiente.

## Requisitos de hardware
- VRAM/RAM: GeoQ4 ocupa 324,75 MB; FP32 ocupa 1,34 GB. Los cartridges añaden entre 1 y 2 MB y los conos 13 KB cada uno.
- GPU recomendadas: el soporte nativo es Apple Silicon con MLX (memoria unificada). No es necesario GPU dedicada: el rango de 325 MB cabe en iPhones recientes, Macs con 8 GB de memoria unificada y GPUs de gama básica.
- En GPUs NVIDIA/AMD no se documenta backend; el modelo es un formato propio MLX/safetensors y no se anuncia compatibilidad con CUDA.
- Cabe en GPU consumer: si, siempre que se disponga de un runtime compatible (MLX o una conversión propia a llama.cpp, no documentada).
- Despliegue: `loom` v0.9.0+ para inferencia y servidor HTTP OpenAI-compatible (`loom native serve --geoq4 --port 8790`); `scry` v0.8.0+ para auditoría estática en CPU. No se anuncian vLLM, TGI, llama.cpp ni Ollama.
- Rendimiento: 261,4 tok/s (k=2), 156,8 tok/s (k=4) y 88,5 tok/s (k=8) en Apple Silicon con GeoQ4, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Loom-Core-350M-v1.5 | 335,2 M (bucle, profundidad efectiva 12-68L) | no disponible | Apache-2.0 | Pesos FP32 y GeoQ4, cartridges y co-procesadores propios |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 tokens | Apache-2.0 | Transformer denso estándar, ampliamente soportado (llama.cpp, vLLM, Ollama) |
| SmolLM2-360M-Instruct | 361 M | 2.048 tokens | Apache-2.0 | Mencionado en la model card como referencia (SmolTalk test PPL 8,18 en v1.4) |
| no disponible (comparables de arquitectura con bucle) | no disponible | no disponible | no disponible | No hay datos sobre otros transformers con bucle en la información suministrada |

La comparación de rendimiento con Qwen y SmolLM2 no está presente en la información disponible; el único contraste explícito es el PPL sobre SmolTalk que el autor reporta entre v1.4 y v1.5.

## Limitaciones y advertencias
- Los benchmarks son autodeclarados por el autor y se han medido con su runtime propietario `loom`; no se ha verificado de forma independiente.
- La arquitectura de bucle (`k` iteraciones) introduce un compromiso entre calidad y velocidad: se pasa de 261,4 tok/s con k=2 a 88,5 tok/s con k=8.
- El formato está ligado a MLX y a una librería propia (`rogueweights-loom`), por lo que su portabilidad fuera de Apple Silicon está sin documentar.
- No se especifican longitud de contexto, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar riesgos de alucinación en dominios abiertos.
- Los resultados de tareas "duras" (SQL, lógica, matemáticas, química) dependen de los co-procesadores deterministas, no de los pesos del modelo: sin ellos, el núcleo puntúa cercano a cero en varias pruebas.
- El sandbox de Python ejecuta código generado; aunque se reportan 7/7 ataques bloqueados con guardas AST, debe mantenerse en aislamiento (`python -I`) y no confiar únicamente en el filtro.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE, especialmente si se distribuyen los cartridges derivados de los donantes citados (Qwen-397B, Ergo-1.1T, Nemotron).
- El repositorio ofrece 0 descargas y 0 me gusta en el momento de la consulta: no hay evidencia de uso de la comunidad ni incidencias reportadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.5
- Runtime Loom: https://github.com/rogueweights/loom
- Escáner Scry: https://github.com/rogueweights/scry
- Web del proyecto: https://rogueweights.com
- Instalación MLX: `pip install "git+https://github.com/rogueweights/loom.git@v0.9.0#egg=rogueweights-loom[mlx]"`
- No se han proporcionado papers, blogs ni demos adicionales en la información disponible.
