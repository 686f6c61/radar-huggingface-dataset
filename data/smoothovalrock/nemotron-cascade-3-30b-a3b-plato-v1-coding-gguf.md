# smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B Plato v1 Coding GGUF es una cuantizacion en formato GGUF del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario smoothovalrock. Se trata de un ajuste derivado del modelo base de NVIDIA que combina una arquitectura hibrida NemotronH (capas Mamba-2 y capas de atencion global con MoE) con una destilacion especifica orientada a codificacion y uso agentico. El modelo base cuenta con 31.577.940.288 parametros totales y aproximadamente 3.000 millones de parametros activos, con una longitud de contexto nativa de 1 millon de tokens.

La relevancia de esta variante radica en su enfoque de eficiencia computacional: el autor reporta reducciones del 57 % en el numero de tokens necesarios para resolver tareas ("matched-solve tokens") y mejoras notables en herramientas de llamada a funciones paralelas (BFCL de 56,2 % a 82,8 %) y en LiveCodeBench v6, segun la informacion de la model card. Ademas, incluye un LoRA conmutador de 1,5 MiB para alternar una version sin censura, y se distribuye en cuantizaciones GGUF listas para usar con llama.cpp, Ollama y LM Studio.

El modelo esta orientado a un unico idioma, ingles, y se publica bajo una licencia dual: MITNC-1.0 para los cambios propios del autor y OpenMDW-1.1 para los pesos base upstream de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida NemotronH (Mamba-2 + atencion global + MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3.000 millones (MoE, 128 expertos por capa) |
| Longitud de contexto | 1.000.000 de tokens (nativa) |
| Tipos de cuantizacion | GGUF con variantes Q4_0-Q8Trunk, FiskQ-Q5_0 entre otras; matrices troncales en Q8_0 y routers MoE en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los cambios propios; OpenMDW-1.1 para los pesos base de NVIDIA |
| Formato de pesos | GGUF (safetensors para el modelo base upstream) |
| Tamano del repositorio | 115,2 GB |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Biblioteca | GGUF |
| Descargas | 1.942 |
| Fecha de creacion | 2026-12-25 |
| Fecha de actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

El modelo base Nemotron-Labs-Cascade-3-30B-A3B presenta una arquitectura hibrida NemotronH compuesta por 23 capas de SSM Mamba-2, 6 capas de atencion global sin posicionamiento (Global-NoPE con 2 cabezas KV) y 23 capas MoE de 128 expertos cada una con activacion `relu2`. De los 52 niveles totales, solo 6 asignan cache KV, lo que reduce el uso de memoria de contexto aproximadamente 16 veces respecto a un transformer estandar de 30B. Segun la model card, el 93 % de los parametros (29,37B / 31,58B) reside en los expertos enrutados de las capas MoE.

El ajuste Plato v1 se realizo mediante destilacion dual desde los profesores DeepSeek-V4.1-Flash-1214 y Amazon Ergo 1.1T, usando proyeccion lineal CKA sin sesgo y GRPO bimodal ("Dr. GRPO"). La intervencion se concentra exclusivamente en las 116 matrices troncales puras (24 de atencion Global-NoPE, 46 de Mamba-2 y 46 de expertos compartidos) mediante LoRA con rango 64, asi como en los 23 routers MoE en FP32 sin cuantizar. No se modifico ninguno de los 2.944 expertos enrutados (0 / 2.944), con el objetivo de evitar la "putrefaccion" por cuantizacion del MoE. Se incluye ademas un LoRA conmutador de 1,5 MiB para alternar a la variante sin censura.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo de pensamiento ("thinking mode") controlado por etiquetas think.
- Generacion de codigo en tareas de LiveCodeBench v6, algoritmos y poliglotas, segun reporta el autor.
- Llamada a funciones y herramientas paralelas (BFCL reportado de 82,8 % tras el ajuste).
- Uso agentico y razonamiento en multiples pasos, orientado a entornos de terminal (Terminal-Bench 2.1 en el modelo base).
- Capacidad de codificacion agentica en entornos locales (suite de 16 tareas en RX 7900 XTX).
- Ventana de contexto extendida de 1M tokens para revisiones de repositorios largos.
- Optimizacion de eficiencia de tokens: modo "efficient-thinking" y "token-efficient" segun las etiquetas de la model card.
- LoRA conmutador incluido para eliminar filtros de censura de forma opcional.
- No consta soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Revision de repositorios de codigo extensos: la ventana nativa de 1M tokens permite cargar proyectos completos y analizar dependencias cruzadas sin troceado manual, aprovechando la cache KV reducida (solo 6 capas con asignacion KV).- Asistentes de autocompletado agentico en IDE: el modelo soporta llamadas a herramientas y multi-step reasoning, por lo que puede integrarse en plugins tipo Continue o Cline que ejecutan acciones sobre el sistema de ficheros.- Pipelines de generacion de codigo con llamadas a funciones paralelas: con BFCL del 82,8 % en herramientas paralelas, es adecuado para orquestar APIs en flujos de trabajo donde se invocan varias funciones simultaneamente.- Despliegue local en equipos de desarrollo: con cuantizaciones GGUF de 16-24 GB y un rendimiento reportado de ~143 tok/s en una GPU de 24 GB, es viable ejecutarlo en estaciones de trabajo con RTX 4090, RX 7900 XTX o similares sin depender de la nube.- Atencion al cliente tecnica especializada: la combinacion de contexto largo, llamada a herramientas y razonamiento en multiples pasos permite integrarlo en sistemas de soporte que consultan documentacion o sistemas internos mediante function calling.- Agentes de automatizacion en terminal: el modelo hereda capacidades para entornos de terminal del base (85,3 % en Terminal-Bench 2.1), util para agentes que ejecutan comandos y verifican resultados.- Destilacion y evaluacion comparativa: el LoRA de 1,5 MiB y el metodo "Plato's Key" permiten aplicar el ajuste sobre他の GGUFs de Cascade-3 existentes, util para investigacion sobre destilacion sin reentrenamiento masivo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card del ajuste Plato v1 frente al modelo base:

| Benchmark | Base Cascade-3 | Plato v1 | Variacion |
|---|---|---|---|
| BFCL (tools paralelas) | 56,2 % | 82,8 % | +26,6 pp |
| LiveCodeBench v6 | 6,2 % | 15,6 % | 2,5x |
| MMLU-Pro Graduate STEM | 70,3 % | 79,7 % | +9,4 pp |
| Poliglota + Algos duros (RX 7900 XTX, 16 tareas) | 8 / 16 | 9 / 16 | +1 |
| Algos duros (RX 7900 XTX, 10 tareas) | 4 / 10 | 6 / 10 | +50 % |
| Tareas retenidas (320 tareas) | 60,0 % | 65,6 % | +18 en neto (McNemar p = 0,0505) |

Otras metricas citadas para el modelo base: 95,3 % en SWE-bench Pro V2 y 85,3 % en Terminal-Bench 2.1. El modelo base se distribuye en 320 tareas retenidas con un rendimiento nativo de ~143,9 tok/s en una unica GPU.

Reduccion de tokens: -57,0 % en tokens para resolver tareas equivalentes (2,33x mas rapido), con -32,4 % en tokens en las tareas de algoritmos duros del conjunto local.

## Requisitos de hardware

- VRAM estimada: cuantizaciones Q4 a Q5 de un modelo de ~31,58B parametros requieren aproximadamente 16-24 GB de VRAM; el autor menciona variantes GGUF listas para ejecutar de 16 GB, 20 GB y 24 GB.
- GPU recomendadas: segun el autor, funciona en una RX 7900 XTX (24 GB) con ~143 tok/s nativos en una unica GPU; tambien encaja en RTX 4090 (24 GB), A6000, H100 y A100 segun el perfil de cuantizacion.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas como RTX 4090 o RX 7900 XTX usando cuantizaciones Q4/Q5. Las variantes Q8 y mayores probablemente necesiten 32-48 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (`ollama run hf.co/...:FiskQ-Q5_0`), LM Studio (`lms get ...`) y cualquier runtime compatible con GGUF. La model card recomienda el flag `--jinja` para plantillas de chat.
- Latencia y throughput estimados: ~143,9 tok/s nativos en GPU unica segun el autor. El ahorro de tokens del ajuste Plato v1 se traduce en respuestas 2,33 veces mas rapidas en terminos de tiempo hasta solucion.

## Comparativa con modelos similares

| Aspecto | Nemotron-Cascade-3-30B-A3B Plato v1 | Base Nemotron-Labs-Cascade-3-30B-A3B | Otros MoE ~30B activos (~3B) |
|---|---|---|---|
| Parametros totales | 31,58B | 31,58B | variable |
| Parametros activos | ~3B | ~3B | variable |
| Contexto | 1M | 1M | tipicamente 128K-256K |
| BFCL tools paralelas | 82,8 % | 56,2 % | no disponible en la informacion |
| LiveCodeBench v6 | 15,6 % | 6,2 % | no disponible en la informacion |
| SWE-bench Pro V2 | no disponible | 95,3 % | no disponible |
| Terminal-Bench 2.1 | no disponible | 85,3 % | no disponible |
| Licencia | MITNC-1.0 / OpenMDW-1.1 | OpenMDW-1.1 | variable |
| Formato de pesos | GGUF | safetensors (base) | variable |
| Idioma principal | ingles | ingles | variable |

Los datos de modelos comparables (como variantes Qwen MoE o DeepSeek ligeros) no estan en la informacion proporcionada; se recomienda consultar los benchmarks publicados por sus respectivos autores para comparar.

## Limitaciones y advertencias

- Sesgos: no hay informacion publicada sobre evaluaciones de sesgos; el modelo solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin ajuste adicional.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir contenido verosimil pero incorrecto; en codigo y llamadas a functions conviene validar resultados con tests automatizados antes de aplicarlos en produccion.
- Tendencias de razonamiento: la model card reporta que el modelo base puede entrar en bucles de autoduda de 3.072-4.096 tokens durante el bloque think; conviene configurar limites de tokens y validar el comportamiento con presupuestos acotados.
- Licencia dual: los cambios propios del autor estan bajo MITNC-1.0 (MIT con restriccion "No Claude"), que prohibe usos asociados a Claude. Los pesos base de NVIDIA estan bajo OpenMDW-1.1. Cualquier uso comercial debe revisar ambas condiciones; el uso en productos derivados esta sujeto a la licencia mas restrictiva.
- Modelo no oficial de NVIDIA: se trata de un ajuste derivado, no avalado por NVIDIA; el autor del ajuste es un usuario individual de Hugging Face (smoothovalrock). Conviene auditar los pesos antes de desplegarlos en produccion.
- Tareas agenticas y ejecucion de comandos: como cualquier modelo de estas caracteristicas, ejecutar acciones del modelo en terminal o sistemas de ficheros requiere aislamiento y permit-list por parte del orquestador.
- Idioma unico: no se han publicado evaluaciones multilingues; el rendimiento en castellano puede degradarse notablemente respecto al ingles.
- Eficiencia en produccion: la ventana de 1M tokens es nativa pero el coste de memoria de contexto no se especifica para cada cuantizacion concreta; verificar con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Hermano sin censura: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF
- Repositorio GitHub del metodo: https://github.com/Clifford-Swartz/platos-key
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Muse-Glimmer-1.5-30B-Plato-v2: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Qwen4-35B-A3B-Plato-v5: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
