# smoothovalrock/Qwen4-35B-A3B-Plato-v5

## Resumen

Qwen4-35B-A3B-Plato-v5 es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario smoothovalrock bajo el identificador `smoothovalrock/Qwen4-35B-A3B-Plato-v5`. Se distribuye en formato GGUF para su uso con llama.cpp y esta orientado a tareas de programacion, uso agentico, tool calling y razonamiento con modo de pensamiento ("efficient-thinking"). El autor lo presenta como una familia de variantes (v5.5 y v5.6) con deltas quirurgicos, proyeccion de rechazo de tres puertas ("3-gate refusal projection") y una LoRA de rango 2 de 2,09 MiB.

El modelo es un MoE (Mixture of Experts) de 35B parametros totales con 3B activos, segun la nomenclatura A3B del identificador. La model card destaca resultados declarados por el autor: 100% (32/32) en tool calling multi-turno estricto, 95,60% en MATH-500 y 83,33% en AIME 2024 para la variante v5.5, asi como una reduccion del 40% en truncamientos en el benchmark Agentic-96 a 4K. El repositorio principal ocupa 199,6 GB y actua como hub canonico de deltas, parchers y benchmarks, derivando a repositorios separados con los GGUF listos para ejecutar.

La relevancia actual del modelo radica en su enfoque en despliegue eficiente en hardware de consumo: el autor publica configuraciones verificadas para GPUs de 16 GB y 24 GB, con tecnicas como MTP (multi-token prediction) integrado, carga perezosa desde NVMe y separacion del embedding por capas (PLE) en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 35B (segun nomenclatura del identificador; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 8K y 16K verificados en los comandos de ejemplo; maximo no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ4_XS, F16 (promocion de writers); esquema Unsloth Dynamic v3.5 (UD3.5) |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas, destilacion, evaluaciones y model card; pesos base Qwen/Qwen4-35B-A3B bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF de 2,09 MiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales con 3B activos. El ajuste fino de Plato v5 se describe como un conjunto de "450-Matrix Deltas" y una LoRA de rango 2 de 2,09 MiB, acompanado de una "3-gate refusal projection" (proyeccion de rechazo de tres puertas) y patchers propios. La model card menciona tambien destilacion como parte del proceso, aunque no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

Las innovaciones tecnicas destacadas por el autor incluyen: MTP (multi-token prediction) integrado para decodificacion especulativa con `--spec-type draft-mtp`, soporte de "efficient-thinking" (modo de razonamiento eficiente), y una variante "Heretic-Uncensored" con writers promocionados a F16. Se menciona tambien una variante "Plato-v3-Duplex" con un "Voice Thinker" full-duplex de 80 ms, aunque no se detalla su arquitectura. No se especifican datos sobre RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento ("efficient-thinking").
- Programacion: el autor reporta 85,37% en HumanEval+ (variante IQ2_XXS) y 87,20% (variante IQ4_XS).
- Tool calling y function calling: 100% (32/32) en tool calling multi-turno estricto para v5.6 en configuracion IQ4_XS; 96,88% en IQ2_XXS.
- Uso agentico y razonamiento multi-paso: reduccion del 40% en truncamientos del benchmark Agentic-96 a 4K.
- Matematicas: 95,60% en MATH-500 y 83,33% en AIME 2024 (v5.5); 92,40% MATH-500 y 94,60% en v5.6 segun variante.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Variante "uncensored" con proyeccion de rechazo modificada (3-gate refusal projection) para reducir rechazos.
- Decodificacion especulativa mediante MTP integrado (hasta 286-290 tok/s en IQ4_XS, 244 tok/s en IQ2_XXS con PLE en RAM, 135,7 tok/s con mmap+lazy en RX 7900 XTX).
- Variante separada con capacidad de voz full-duplex (Plato-v3-Duplex, 80 ms), no incluida en este repositorio.

## Casos de uso

- Agentes de programacion autonoma: el modelo soporta tool calling estricto multi-turno (100% en 32/32 segun el autor) y puede integrarse en bucles agenticos que editan codigo, ejecutan tests y consultan herramientas, con contexto de 8K-16K suficiente para sesiones de edicion acotadas.
- Asistentes de codigo en IDE local: con cuantizacion IQ2_XXS cabe en 13,03 GiB de VRAM a 8K de contexto, permitiendo autocompletado y generacion de funciones en equipos con GPU de 16 GB (por ejemplo, RX 7900 XTX) sin depender de la nube.
- Pipelines de CI/CD con revision de codigo: el modelo puede analizar diffs y generar comentarios o parches en ingles, aprovechando su rendimiento en HumanEval+ (85-87%) y su capacidad de seguir instrucciones estructuradas.
- Razonamiento matematico asistido: con 95,60% en MATH-500 y 83,33% en AIME 2024 (v5.5), es adecuado para tutoria o resolucion de problemas de nivel competitivo en un entorno local.
- Automatizacion de atencion al cliente tecnica en ingles: el tool calling multi-turno permite orquestar consultas a APIs (estado de pedidos, tickets) en conversaciones de varias rondas con contexto de 8K-16K.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: la variante IQ4_XS (19,36 GiB de trunk) ofrece el mejor equilibrio calidad/velocidad (286-290 tok/s con MTP) para tareas de generacion y agentes en produccion interna.
- Escenarios que requieren menor censura: la variante Heretic-Uncensored esta pensada para aplicaciones donde los filtros estandar de rechazo resultan demasiado restrictivos, como investigacion de seguridad o generacion de contenido tecnico sensible.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Plato v5.5 | Plato v5.6 (IQ2_XXS) | Plato v5.6 (IQ4_XS) |
|---|---|---|---|
| MATH-500 | 95,60% | 92,40% | 94,60% |
| AIME 2024 | 83,33% | no disponible | no disponible |
| HumanEval+ | no disponible | 85,37% | 87,20% |
| Tool calling multi-turno estricto | no disponible | 96,88% | 100,00% (32/32) |
| Agentic-96 (truncamientos a 4K) | no disponible | -40% | no disponible |
| Throughput con MTP | no disponible | 244 tok/s (PLE en RAM) | 286-290 tok/s |

Datos de rendimiento adicionales: 135,7 tok/s con MTP frente a 82,7 tok/s sin MTP en RX 7900 XTX con mmap y lazy mode; VmRSS del host reducido de 4464 MiB a 1799 MiB con `--load-mode mmap --lazy-mode on`.

## Requisitos de hardware

- VRAM estimada: 13,03 GiB a 8K de contexto con IQ2_XXS (11,86 GiB de trunk en VRAM + 10,73 GiB de PLE en RAM del host); aproximadamente 20,6 GiB a 8K con IQ4_XS (19,36 GiB de trunk + 10,73 GiB de PLE en CPU o carga perezosa).
- GPU recomendadas: RX 7900 XTX (verificada por el autor), GPUs de 16 GB (con PLE en RAM o carga perezosa desde NVMe), GPUs de 24 GB (configuracion flagship con IQ4_XS), y GPUs de 32 GB o mas.
- Cabe en GPU de consumo: si, en GPUs de 16 GB y 24 GB con las cuantizaciones IQ2_XXS e IQ4_XS respectivamente, siempre que se disponga de 16-32 GB de RAM del sistema para el PLE.
- Apple Silicon: el selector de hardware de la model card menciona niveles de 24 GB y 36-64 GB+ en Mac, aunque no se detallan comandos especificos.
- Opciones de despliegue: llama.cpp / llama-server (formato GGUF nativo), con soporte de `--jinja`, `--spec-type draft-mtp`, `--load-mode mmap`, `--lazy-mode on` y `-ot per_layer_token_embd=CPU`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 244 tok/s con MTP y PLE en RAM (16 GB GPU + 32 GB RAM); 286-290 tok/s con MTP en IQ4_XS (24 GB GPU); 135,7 tok/s en RX 7900 XTX con mmap y lazy mode.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de referencia explicito es el modelo base Qwen/Qwen4-35B-A3B, del que este finetune hereda arquitectura y pesos (Apache-2.0), pero no se ofrecen cifras del base para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5 | 35B totales / 3B activos | 8K-16K verificados | MITNC-1.0 (deltas) + Apache-2.0 (base) | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles segun la metadata; no hay evidencia de capacidades multilingues.
- El recuento de parametros (35B totales / 3B activos) procede de la nomenclatura del identificador y no ha sido verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente; las cifras de MATH-500, AIME, HumanEval+ y tool calling deben tratarse con cautela.
- Riesgo de alucinacion no cuantificado; no se publican evaluaciones de fidelidad o factualidad.
- La variante "uncensored" con proyeccion de rechazo modificada puede producir contenido que los filtros estandar bloquearian; requiere revision y politicas de uso en produccion.
- Licencia MITNC-1.0 (MIT + No Claude) para los deltas y artefactos del autor: restringe el uso con Claude; los pesos base siguen bajo Apache-2.0. Es necesario revisar el archivo LICENSE antes de uso comercial.
- El repositorio principal ocupa 199,6 GB y es un hub de deltas y benchmarks; los GGUF listos para ejecutar estan en repositorios separados, lo que puede complicar la descarga y el versionado.
- El contexto verificado en los ejemplos es de 8K-16K; el maximo real no esta documentado, lo que limita escenarios que requieran ventanas muy largas.
- El despliegue con PLE en RAM o carga perezosa desde NVMe anade dependencia de la memoria del host y de la velocidad del almacenamiento; el rendimiento puede degradarse en configuraciones sin NVMe rapido.
- Sesgos conocidos: no se documentan en la informacion disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- GGUF de programacion y agentes: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- GGUF Heretic-Uncensored: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Repositorio slim 16 GB / 24 GB (IQ2_XXS): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
- Variante de voz full-duplex: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia MITNC-1.0: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5/blob/main/LICENSE
