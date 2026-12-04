# vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-5.03bpw

## Resumen

MiniCPM5-15B-A2.5B-SAGE-REXL3-5.03bpw es una cuantizacion EXL3/REXL3 del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario vcruz305. El modelo base es un Mixture-of-Experts disperso de la familia MiniCPM5 de OpenBMB, disenado especificamente para agentes que se ejecutan en dispositivo (telefonos y PC), con 15.000 millones de parametros totales y 2.500 millones activos por token. Esta version concreta comprime los pesos a 5.03 bits por peso mediante un metodo propio denominado SAGE (no publicado), reduciendo la huella en dispositivo a 9.30 GiB.

La relevancia de este empaquetado es practica: permite cargar un MoE de 15B con 512K tokens de contexto nativo en GPUs de consumo de 12-24 GB, manteniendo una fidelidad alta respecto al checkpoint original (97.07% de acuerdo top-1 y divergencia KL media de 0.0053). Incluye ademas un borrador especulativo DSpark opcional en un repositorio hermano, que acelera la decodificacion a costa de unos 0.30 GiB adicionales de pesos.

El modelo esta pensado para cargas de trabajo de agente: razonamiento multi-paso, uso de herramientas y generacion de codigo, con soporte nativo de ingles y chino y capacidad multilingue. Su licencia Apache 2.0, heredada del modelo base, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM: MoE de 28 capas (1 densa + 27 dispersas), 160 expertos enrutados top-16 + 1 experto compartido, GQA con compuertas |
| Parametros totales | 15.0B (modelo base); 4.994.152.672 parametros reales en el checkpoint safetensors cuantizado |
| Parametros activos | 2.5B |
| Longitud de contexto | 524.288 tokens (512K nativo) |
| Tipos de cuantizacion | EXL3/REXL3 a 5.03 bits por peso (metodo SAGE, mixto de precision); borrador especulativo DSpark a 4.12 y 3.17 bpw |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (2 shards de tronco), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso con 28 capas, de las cuales una es densa y 27 son dispersas. Cada capa dispersa enruta cada token a 16 de 160 expertos mas un experto compartido, lo que da los 2.5B parametros activos sobre los 15B totales. Usa atencion GQA con compuertas (gated GQA), lo que reduce el coste de cache KV. El modelo base introduce el entrenamiento nativo de prefetch-routing (LES 1.0), que mejora la precision de prediccion de expertos en aproximadamente un 11%, clave para la inferencia en dispositivo.

Esta ficha concreta no entrena el modelo: solo cambia la precision numerica de los tensores. El autor aplica SAGE, un esquema de cuantizacion de precision mixta para EXL3 cuyo metodo no esta publicado. Los tensores usan distintos valores de K de EXL3 y los kernels leen K de cada tensor en tiempo de carga. No se dispone de datos sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general de proposito multiple.
- Capacidades de agente de codigo y de trabajo general; compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso y uso de herramientas orientado a flujos de agente.
- Capacidad multilingue con soporte nativo de ingles y chino.
- Inferencia local en dispositivo con datos privados sin salir del equipo.
- Decodificacion especulativa opcional mediante el borrador DSpark (5 capas), con 97.07% de acuerdo top-1 frente al modelo fuente.
- No se documentan en la informacion disponible capacidades de vision ni de audio para este modelo.

## Casos de uso

- Agente de codigo en local: el modelo puede integrarse en arneses tipo Claude Code o Codex para asistir en edicion y refactorizacion de codigo sin enviar el codigo del usuario a la nube, gracias a su perfil de agente y a los 2.5B parametros activos.
- Asistente de escritorio con contexto largo: con 512K tokens de contexto y una huella de 9.30 GiB, cabe en una RTX 4090 de 24 GB y permite analizar repositorios o documentos extensos completos en una sola ventana.
- Despliegue en portatil con GPU de 16 GB: la tabla del autor indica que el contexto completo de 512K cabe sin borrador especulativo en 16 GB, lo que habilita asistentes de documento y correo totalmente offline.
- Atencion al cliente multilingue: el soporte de ingles, chino y capacidad multilingue permite gestionar conversaciones multi-turno con contexto largo en entornos donde la privacidad impide usar APIs externas.
- Generacion aumentada por recuperacion (RAG) de gran volumen: el contexto de 512K reduce la necesidad de trocear documentos y permite inyectar muchos fragmentos recuperados en una sola pasada.
- Prototipado e investigacion de MoE: al ser un empaquetado EXL3 cargable con exllamav3, sirve para experimentar con enrutamiento disperso y decodificacion especulativa en hardware de consumo.
- Inferencia en dispositivo movil: el modelo base esta disenado para telefonos (52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria, 30 tokens/s con unos 3 GB), lo que abre la puerta a asistentes embebidos.

## Benchmarks y rendimiento

La informacion disponible incluye metricas de fidelidad de la cuantizacion frente al checkpoint fuente, no benchmarks de tareas:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 (greedy) | 97.07% |
| Divergencia KL media | 0.0053 |
| Bits por peso | 5.03 |
| Huella en dispositivo | 9.30 GiB / 9.99 GB |
| Coste de cache KV Q4 | 8.064 B/token (9.504 B/token con borrador) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion. La model card del modelo base afirma que es "el mejor LLM por debajo de 20B", pero el texto proporcionado esta truncado y no incluye las cifras concretas.

## Requisitos de hardware

- VRAM para pesos: 9.30 GiB (9.99 GB) en dispositivo, en 2 shards de tronco.
- GPU de 12 GB: contexto maximo estimado de ~150K sin borrador y ~90K con borrador; no cabe el contexto completo de 512K (necesitaria ~15.0-16.1 GiB).
- GPU de 16 GB: contexto completo de 512K sin borrador; ~480K con borrador; VRAM total ~15.0 GiB sin borrador y ~16.1 GiB con borrador.
- GPU de 24 GB (RTX 4090, RTX 3090): contexto completo de 512K con cache KV Q4 o Q8; VRAM total ~15.0-16.1 GiB (Q4) y ~18.8-20.5 GiB (Q8).
- GPU de 32 GB o mas, 48 GB o 1x DGX Spark: contexto completo con cache Q4, Q8 o BF16; VRAM total hasta ~24.8-27.8 GiB con BF16.
- Cache KV: 8.064 B/token en Q4 en las 28 capas; 9.504 B/token emparejado con el borrador DSpark de 5 capas (+0.30 GiB de pesos del borrador).
- Scratch de runtime: aproximadamente 1.5 GiB adicionales.
- Despliegue: libreria exllamav3 (carga mediante `Model.from_directory`). No se documentan en la informacion disponible otras rutas como vLLM, llama.cpp u Ollama para este formato EXL3.
- Latencia y throughput: no disponibles para esta cuantizacion en GPU; el modelo base reporta 52 tokens/s en iPhone 18 Pro Max y 30 tokens/s con unos 3 GB de memoria.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de esta cuantizacion ni de cifras completas del modelo base en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas no esta disponible. A continuacion se comparan parametros y contexto con el propio modelo fuente y con el borrador especulativo asociado:

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Este empaquetado (SAGE REXL3 5.03bpw) | 15.0B (4.99B reales en safetensors) | 2.5B | 512K | EXL3 safetensors | Apache 2.0 |
| openbmb/MiniCPM5-15B-A2.5B (fuente) | 15.0B | 2.5B | 512K | safetensors BF16 | Apache 2.0 |
| vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3 (borrador) | 5 capas | no aplica | no disponible | EXL3 safetensors | Apache 2.0 |

Comparativa con modelos de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, lo que dificulta auditar como se asigno la precision mixta entre tensores.
- Aunque el acuerdo top-1 es del 97.07%, existe una degradacion respecto al modelo fuente que puede acumularse en generaciones largas o tareas sensibles.
- El modelo base no documenta en la informacion disponible sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma mas alla del soporte de ingles y chino; conviene asumir los riesgos habituales de un LLM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales que conviene revisar en su model card.
- El despliegue esta ligado a exllamav3 y al formato EXL3; no hay soporte documentado para otros runtimes en esta informacion.
- El contexto completo de 512K exige al menos 16 GB de VRAM y crece de forma lineal con la cache KV (8.064 B/token en Q4), por lo que conversaciones muy largas consumen VRAM rapidamente.
- El borrador especulativo DSpark anade 0.30 GiB y reduce el contexto maximo en GPUs de 12 GB y 16 GB.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-5.03bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Borrador especulativo DSpark: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003 (citada en los tags): https://arxiv.org/abs/2602.09003
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
