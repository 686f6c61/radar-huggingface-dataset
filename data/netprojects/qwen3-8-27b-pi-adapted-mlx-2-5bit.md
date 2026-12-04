# netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-2.5bit es una cuantizacion agresiva en formato MLX del modelo Qwen3.8-27B, adaptado mediante LoRA y aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como motor del agente de programacion pi. Lo publica el usuario netprojects sobre el adaptador original de harness-hub, y esta pensado exclusivamente para Apple Silicon: es una build de texto (sin codificador de vision) que ocupa 11,8 GB en disco y emplea una mezcla de precisiones por capa (2 bits en las proyecciones gate/up del MLP, 3 bits en las down, 4 bits en atencion y Gated DeltaNet, 4 bits en embeddings y capa de salida), con una media de unos 3,65 bits por peso.

El problema que resuelve es concreto: permitir ejecutar un modelo de 27.745 millones de parametros en Macs de 16 GB de memoria unificada, un escenario donde las builds de 4 bits (16,3 GB) o 6 bits (23,1 GB) no caben. El precio es una perdida de fidelidad notable frente a bf16: solo el 85,5% de los siguientes tokens coinciden con la referencia y la divergencia KL es de 0,2363, muy superior a la de las builds de 4 bits (0,0201) o 6 bits (0,0015). Es, por tanto, una opcion de compromiso para equipos con memoria limitada.

La relevancia actual viene del entrenamiento del adaptador subyacente: harness-hub lo entreno con RL para tareas de ingenieria de software y terminal, y reporta mejoras de 39,5% a 55,8% en Terminal-Bench 2.1 y de 29,4% a 62,7% en SWE-bench Pro (hard 51) frente al modelo base, con entre un 55% y un 64% menos de llamadas a herramientas por tarea. Esta build hereda ese comportamiento, aunque degradado por la cuantizacion. El autor advierte de que existe una build mas reciente (LayerFit-MLX-2.5bit) que el recomienda para este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 con atencion lineal Gated DeltaNet y capa MTP (multi-token prediction); sin codificador de vision en esta build |
| Parametros totales | 27.745.371.136 (27,75 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine group 64 con precision mixta por capa: 2 bits (gate/up del MLP), 3 bits (down del MLP), 4 bits (atencion, Gated DeltaNet, embeddings y capa de salida); media ~3,65 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-lm / mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B (revision 3756181), un transformer denso de 27,75 mil millones de parametros que incorpora proyecciones de atencion lineal Gated DeltaNet junto a la atencion habitual, y una capa MTP (multi-token prediction) que se conserva en la conversion. Sobre el se aplico el adaptador LoRA de harness-hub (revision e786f84), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en la libreria TRL para actuar como modelo de fondo del agente de codigo pi en tareas de ingenieria de software y de terminal. La conversion a MLX se hizo con mlx-vlm y en esta build se elimino el codificador de vision, dejando un modelo solo de texto.

La cuantizacion no es uniforme: el autor asigna 2 bits a las proyecciones gate y up del MLP, 3 bits a las down, y 4 bits a todas las proyecciones de atencion y de atencion lineal, incluidos embeddings y capa de salida, con cuantizacion afina y grupo de 64. El resultado son aproximadamente 3,65 bits por peso y un repositorio de 11,8 GB. Frente a la referencia bf16 (55,6 GB), esta build conserva el 85,5% de los siguientes tokens y presenta una KL de 0,2363. El adaptador se entreno y evaluo con el modo de razonamiento desactivado (thinking off) y con la API Chat Completions, no con la Responses API, un detalle operativo que el autor subraya.

## Capacidades

- Generacion de texto conversacional y de codigo en el marco del agente pi, con enfasis en tareas de terminal e ingenieria de software.
- Uso de herramientas (tool calling / function calling) mediante la API Chat Completions, formato con el que fue entrenado y evaluado.
- Razonamiento multi-paso y ejecucion de agentes: el adaptador reduce entre un 55% y un 64% las llamadas a herramientas por tarea frente al modelo base.
- Modo de razonamiento (thinking) disponible en el modelo base, pero el autor recomienda mantenerlo desactivado porque el adaptador se entreno sin el.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada en esta build (codificador eliminado).
- Capacidad de prediccion multi-token (capa MTP) heredada del modelo base.

## Casos de uso

- Reparacion de bugs en repositorios locales desde la terminal: con `pi --provider local` el modelo recibe la descripcion del fallo, inspecciona los ficheros y aplica el parche; encaja por su entrenamiento especifico en tareas de terminal y su bajo numero de llamadas a herramientas.
- Mac de 16 GB como estacion de desarrollo con agente: es la unica build de la familia que cabe en ese limite de memoria, lo que permite tener un agente de codigo local sin depender de la nube.
- Automatizacion de tareas de shell repetitivas (renombrado masivo, conversion de formatos, limpieza de directorios) mediante el bucle agente-herramienta del harness pi.
- Asistente de refactorizacion guiada por tests: el modelo puede leer los tests que fallan, localizar el codigo implicado y proponer cambios, aprovechando el entrenamiento en SWE-bench Pro.
- Prototipado de pipelines de agentes sobre mlx-lm: el servidor compatible con OpenAI que expone `mlx_lm.server` permite conectar el modelo a frameworks propios sin escribir integracion adicional.
- Evaluacion comparativa de cuantizaciones en hardware Apple: util para medir en primera persona el impacto de 2,5 bits frente a 4 o 6 bits en tareas reales de codigo antes de decidir que build desplegar.
- Entornos sin conectividad o con requisitos de privacidad: al ejecutarse integramente en local, el codigo y los datos no salen del equipo.

## Benchmarks y rendimiento

Resultados de fidelidad de cuantizacion publicados por el autor (comparacion contra la build bf16 del mismo adaptador):

| Build | Tamano | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX-8bit | 30,0 GB | 99,1% | 0,0004 |
| MLX-6bit (recomendada) | 23,1 GB | 99,0% | 0,0015 |
| MLX-4bit | 16,3 GB | 95,6% | 0,0201 |
| MLX-3bit | 13,8 GB | 91,4% | 0,0884 |
| MLX-2.5bit (esta build) | 11,8 GB | 85,5% | 0,2363 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

Resultados del adaptador original reportados por harness-hub (bajo pi, con thinking off), no medidos sobre esta cuantizacion:

| Benchmark | Modelo base | Adaptador pi |
|---|---|---|
| Terminal-Bench 2.1 | 39,5% | 55,8% |
| SWE-bench Pro (hard 51) | 29,4% | 62,7% |

No se han publicado resultados de benchmarks de esta build de 2,5 bits sobre Terminal-Bench, SWE-bench ni otras pruebas de capacidad en la informacion disponible; los datos de la segunda tabla corresponden al adaptador en bf16 y no son trasladables directamente a esta cuantizacion.

## Requisitos de hardware

- Memoria: 11,8 GB de pesos; el autor la situa como build "stretch" para Macs de 16 GB, con la recomendacion de cerrar otras aplicaciones, limitar el prompt a unos miles de tokens y ampliar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (se revierte al reiniciar).
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA ni con GPUs de NVIDIA o AMD.
- En consumer GPU de PC no cabe por formato: el modelo esta en MLX, no en GGUF; para esas plataformas el autor remite a la build GGUF de la misma familia (IQ2_M de 10,2 GB para 16 GB, Q3_K_M de 13,5 GB para 24 GB).
- Despliegue: `mlx_lm.server` (servidor compatible con OpenAI, requiere mlx-lm >= 0.32.2), mlx-lm desde Python, LM Studio con backend MLX y el propio agente pi apuntando a `http://localhost:8000/v1`.
- Configuracion obligatoria: `--chat-template-args '{"enable_thinking": false}'` y tipo de API `openai-completions`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-2.5bit (esta build) | 27,75 mil M | no disponible | 11,8 GB | 85,5% mismo token, KL 0,2363 | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-pi-adapted-MLX-4bit | 27,75 mil M | no disponible | 16,3 GB | 95,6% mismo token, KL 0,0201 | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-pi-adapted-MLX-6bit | 27,75 mil M | no disponible | 23,1 GB | 99,0% mismo token, KL 0,0015 | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-pi-adapted-GGUF (IQ2_M) | 27,75 mil M | no disponible | 10,2 GB | no disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio |

La comparativa relevante es interna a la familia: esta build es la mas pequena en formato MLX y la unica que el autor situa en 16 GB, pero pierde cerca de 10 puntos de coincidencia de siguiente token frente a la de 4 bits y casi 14 frente a la de 6 bits. Para Macs de 24 GB o mas, la de 4 bits es claramente preferible. No se dispone de datos de modelos de otros fabricantes con los que comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: con KL 0,2363 frente a bf16, es la build menos fiel de la familia; el autor la describe como opcion para Macs con poca memoria, no como build recomendada.
- Build superada: el propio autor publica una version mas reciente (Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit) con bits elegidos por capa mediante LayerFit; esta se mantiene solo por compatibilidad con instalaciones existentes.
- Modo de razonamiento: el adaptador se entreno y evaluo con thinking off; activarlo puede degradar el comportamiento esperado.
- API: fue entrenado y evaluado con Chat Completions; usar la Responses API puede alterar los resultados.
- Solo texto: el codificador de vision fue eliminado, por lo que no procesa imagenes.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU de PC; requiere la build GGUF para otras plataformas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de codigo agente conviene validar los cambios con tests antes de aplicarlos.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas: no se especifica la cobertura linguistica; el entrenamiento del adaptador se orienta a tareas de terminal en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento de esta cuantizacion en produccion.
- Memoria: en Macs de 16 GB hay que limitar la longitud del prompt y ajustar el limite de memoria de la GPU; prompts largos pueden provocar presion de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build mas reciente recomendada por el autor: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build de 6 bits (recomendada por equilibrio tamano/fidelidad): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build bf16 de referencia: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF para llama.cpp, Ollama y LM Studio: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Pagina del autor con el selector de builds por Mac: https://huggingface.co/netprojects
- Adaptador original con metodo, datos y resultados completos: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del agente pi: https://github.com/earendil-works/pi
