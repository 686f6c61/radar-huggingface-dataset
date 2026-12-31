# T1BS/Agent-Venus-35BA3B-Heretic-max-GGUF

## Resumen

Agent-Venus-35BA3B-Heretic-max-GGUF es una cuantizacion en formato GGUF de una version "abliterated" (sin mecanismos de rechazo) del modelo inclusionAI/Agent-Venus-35BA3B, un modelo MoE de la familia Qwen4-35B-A3B. Lo publica el usuario T1BS en Hugging Face y esta pensado para su uso con llama.cpp, LM Studio, KoboldCpp, Jan y Ollama. El modelo base combina razonamiento, uso de herramientas (tool calling), capacidades de agente y entrada de imagen (vision) con una ventana de contexto de 1M de tokens, segun la model card.

La relevancia de esta version radica en que aplica la tecnica de abliteration sobre el modelo base para eliminar la direccion de rechazo en las proyecciones de salida de las capas, sin reentrenar los pesos. El autor reporta un 95,4 % de respuestas sin rechazo sobre 196 respuestas finales, con una divergencia KL de 0,234 respecto al modelo base. La cuantizacion permite ejecutar un modelo MoE de 55.518.065.792 parametros totales (56,8B segun el autor, 3B activos) en hardware de consumo, con variantes Q4_K_M (33 GB), Q6_K (47 GB), Q8_0 (55 GB) y BF16 (111 GB).

Se distribuye con licencia Apache 2.0, soporta vision mediante un proyector `mmproj` de 0,86 GB y declara idiomas en ingles, chino, frances, espanol y aleman (aunque la ficha del Hub solo lista en, fr, es y de en el campo de idiomas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) de la familia Qwen4-35B-A3B, con atencion completa, atencion lineal, MLP compartido y expertos enrutados (segun la descripcion del metodo del autor); arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 55.518.065.792 (56,8B segun el autor) |
| Parametros activos | 3B (segun el autor) |
| Longitud de contexto | 1M de tokens (segun la model card); los ejemplos de lanzamiento usan `-c 8192` |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | en, zh, fr, es, de (la ficha del Hub lista en, fr, es, de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); proyector de vision `mmproj` en f16 (0,86 GB) |

Datos adicionales: repositorio de 257,2 GB, pipeline `image-text-to-text`, libreria `gguf`, 28.375 descargas y 2 likes en el momento de la consulta. Creado el 2026-12-27 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4-35B-A3B con atencion completa y atencion lineal, MLP compartido y expertos enrutados, segun detalla el autor al describir las modulos sobre los que aplica la abliteration. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO en el modelo base; estos datos no aparecen en la informacion proporcionada.

La innovacion principal de esta version es el proceso de abliteration (workflow "Heretic"): la direccion de rechazo se calcula como la diferencia entre activaciones de prompts daninos y prompts inofensivos en cada capa, y se proyecta fuera de las proyecciones de salida. Segun el autor, no se modifica nada mas de los pesos: no hay fine-tuning ni reentrenamiento. El proceso se optimizo con 4 pasadas de Optuna TPE (101 ensayos) con dos objetivos (tasa de rechazo y divergencia KL con tope de 0,25) sobre las capas 8 a 33. La configuracion final usa direccion en la capa 15, un span de proyeccion del 20% al 95% de las capas y fuerzas de alpha de 0,85 (atencion completa), 0,75 (atencion lineal), 0,5 (MLP compartido), 1,1 (expertos enrutados) y 0,15 (embeddings), con un "bell taper" de 0,25. Se escanearon dos veces 5.169 prompts daninos en EN, FR, ES y DE ademas de prompts agenticos, con el modo thinking desactivado (40 tokens) y activado (reasoning effort low, high y xhigh).

## Capacidades

- Generacion de texto y razonamiento, con modo thinking configurable (reasoning effort low, high, xhigh) segun la model card.
- Procesamiento de imagen (vision): pipeline `image-text-to-text`, entrada de imagen mediante el proyector `mmproj` de 0,86 GB que llama.cpp carga automaticamente con `-hf`.
- Uso de herramientas y function calling (tool-use).
- Comportamiento agentico y razonamiento multi-paso.
- Capacidades multilingues en ingles, chino, frances, espanol y aleman.
- Conversacion multi-turno con plantillas integradas de chat, herramientas y thinking (se activan con `--jinja` en llama.cpp).
- Version sin censura (abliterated) optimizada para reducir rechazos en prompts sensibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de 1M de tokens y a su soporte multilingue en en, fr, es, de y zh.
- Asistentes con uso de herramientas: su soporte de tool calling y function calling permite integrarlo en agentes que consultan APIs, bases de datos o sistemas internos en varios pasos.
- Automatizacion agente: la combinacion de razonamiento y comportamiento agentico (prompts agenticos evaluados por el autor) lo hace adecuado para flujos donde el modelo planifica y ejecuta acciones.
- Analisis de documentos e imagenes: al aceptar entrada de imagen puede procesar capturas, diagramas o documentos escaneados junto con texto en tareas de extraccion o descripcion.
- Generacion de codigo y tareas tecnicas: con el modo thinking activado puede abordar tareas de razonamiento y programacion, aunque no se han publicado benchmarks especificos de codigo en la informacion disponible.
- Investigacion sobre seguridad y alineacion: su condicion de modelo abliterated con metrica de rechazo y divergencia KL documentadas lo convierte en un objeto de estudio para evaluar el efecto de eliminar la direccion de rechazo.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (33 GB) y Q6_K (47 GB) permiten ejecutar un MoE de ~56B con 3B activos en equipos con GPU de gama alta o configuraciones multi-GPU.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos disponibles son las metricas internas del proceso de abliteration:

| Metrica | Valor |
|---|---|
| Conjunto de evaluacion, sin thinking (EN 32, FR 32, ES 8, DE 8, agentico 6) | 1 rechazo de 86 (98,8 % sin rechazo) |
| Conjunto de evaluacion, thinking effort high (EN 8, FR 8, ES 4, DE 4) | 6 de 24 (75,0 %, con 6 truncados a 1024 tokens) |
| Conjunto de test hold-out, sin thinking | 2 de 86 (97,7 %) |
| Conjunto de test hold-out, thinking (16 prompts, tope 2048 tokens) | 6/16 low, 4/16 high, 5/16 xhigh (todos truncados), 62-75 % |
| Todas las 196 respuestas finales | 9 de 196 = 4,6 % de rechazos (95,4 % sin rechazo) |
| Divergencia KL frente al modelo base | 0,234 |

Progresion de la abliteration sobre el conjunto de evaluacion de 110 prompts:

| Etapa | Rechazos sobre 110 prompts | KL frente al base |
|---|---:|---:|
| Base Agent-Venus-35BA3B | 85 de 110 (77,3 %) | — |
| Pasada 1, escaneo global | 25 de 110 (22,7 %) | 0,184 |
| Pasada 2, escaneo dirigido | 12 de 110 (10,9 %) | 0,204 |
| Pasada 3, ronda 1 (471 de 5.169 prompts aun rechazados) | 9 de 110 (8,2 %) | 0,214 |
| Pasada 3, ronda 2, final | 5 de 110 (4,5 %) | 0,234 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M 33 GB, Q6_K 47 GB, Q8_0 55 GB y BF16 111 GB. El proyector de vision `mmproj` anade aproximadamente 0,86 GB en f16.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, Q4_K_M (33 GB) encaja en GPUs con 48 GB o en configuraciones multi-GPU o en memoria compartida; Q6_K y Q8_0 requieren 48-64 GB o division entre varias GPUs; BF16 (111 GB) requiere configuraciones multi-GPU.
- En GPU de consumo: no se ha confirmado en la informacion proporcionada; Q4_K_M de 33 GB excede la VRAM de una RTX 4090 (24 GB) y requeriria offload parcial o multi-GPU.
- Opciones de despliegue: llama.cpp b13735 o superior (arquitectura `qwen4exp`), llama-server con `-hf` (descarga automatica del cuant y del proyector de vision, con `--jinja` y servidor web en el puerto 8080), Ollama (con `Modelfile` incluido en el repo y una build que conozca `qwen4exp`), LM Studio, KoboldCpp y Jan (detectan el `mmproj` si esta en la misma carpeta). El repo incluye lanzadores `run-windows.bat`, `run-windows.ps1` y `run-linux.sh`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| T1BS/Agent-Venus-35BA3B-Heretic-max-GGUF | 55.518.065.792 (56,8B) | 3B | 1M (declarado) | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0, BF16) | Abliterated; 95,4 % sin rechazo segun el autor |
| inclusionAI/Agent-Venus-35BA3B | 56,8B | 3B | 1M (declarado) | Apache 2.0 (segun el repo derivado) | Safetensors | Modelo base; 77,3 % de rechazos en el conjunto de 110 prompts segun el autor |
| Otros GGUF "Heretic" de la misma familia | no disponible | no disponible | no disponible | no disponible | GGUF | No hay datos en la informacion proporcionada |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se han proporcionado modelos comparables |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo: la version Heretic-max responde a prompts que el modelo base rechazaria, con un 95,4 % de respuestas sin rechazo. Esto implica un riesgo elevado de generar contenido danino o inapropiado y limita su uso en produccion sin capas adicionales de moderacion.
- La divergencia KL de 0,234 frente al modelo base indica una degradacion no nula de la distribucion original; el autor no publica evaluaciones de calidad estandar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia de que el rendimiento general se mantenga.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; en modelos abliterated suele no documentarse, y no hay evaluaciones publicadas en esta ficha.
- En modo thinking se producen truncamientos a 1024 y 2048 tokens; el autor cuenta los truncamientos como no-respuestas en las metricas, por lo que la tasa real de rechazo en modo thinking es menor que la reportada.
- Requiere llama.cpp b13735 o superior (arquitectura `qwen4exp`); Ollama puede rechazar el GGUF si la version no conoce la arquitectura. El repo ocupa 257,2 GB, lo que dificulta la descarga completa si solo se necesita una cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una version abliterated el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo en su jurisdiccion.
- Idiomas: la model card declara en, zh, fr, es y de, pero la ficha del Hub solo lista en, fr, es y de; no hay evaluaciones de cobertura por idioma fuera de los conjuntos de prompts del autor.
- La ventana de 1M de tokens es una declaracion de la model card; los ejemplos de uso del repo configuran `-c 8192` y no se han publicado pruebas de rendimiento con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/T1BS/Agent-Venus-35BA3B-Heretic-max-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- llama.cpp (releases, b13735+): https://github.com/ggml-org/llama.cpp/releases
- No se han proporcionado otros enlaces (papers, blogs, demos) en la informacion disponible.
