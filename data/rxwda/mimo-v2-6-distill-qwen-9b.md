# Rxwda/MiMo-V2.6-Distill-Qwen-9B

## Resumen

MiMo-V2.6-Distill-Qwen-9B es un modelo multimodal de 9.409.813.744 parametros (9,4 B) desarrollado por Xiaomi MiMo mediante ajuste fino supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo. El checkpoint se publica como punto de partida para investigacion abierta en aprendizaje por refuerzo agentico, y cubre cuatro dominios explicitos: codigo, tareas generales de agente, codigo visual y ciberseguridad.

El modelo se distribuye en safetensors para transformers, con pipeline image-text-to-text y plantilla de chat propia (MiMo v2.6). Su relevancia actual reside en que combina un tamano de 9 B parametros —desplegable en GPUs de consumo alta— con mejoras sustanciales frente a la base Qwen3.5-9B en benchmarks agenticos: SWE Pro pasa de 32,0 a 44,6 (avg@3), Toolathlon-Verified de 25,9 a 35,2 y AutomationBench de 5,0 a 30,3. Los resultados publicados en la model card corresponden a conjuntos internos de evaluacion en varios casos.

La ficha se publica en el repositorio Rxwda/MiMo-V2.6-Distill-Qwen-9B (0 descargas, 0 likes en el momento de la consulta), con licencia MIT y tamano de repositorio de 18,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-9B (no se detalla la configuracion interna) |
| Parametros totales | 9.409.813.744 (9,4 B) |
| Parametros activos | No aplica (no es MoE según los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (safetensors en precision completa/BF16 en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT (con aviso de uso y restricciones adicionales no vinculantes publicadas por el autor) |
| Formato de pesos | Safetensors |
| Modelo base | Qwen/Qwen3.5-9B (relacion: finetune) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Plantilla de chat | MiMo v2.6 (incluida en el checkpoint) |
| Repositorio | Tamano 18,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, una arquitectura transformer multimodal con 9,4 B parametros y soporte image-text-to-text. Sobre esa base se ha aplicado un ajuste fino supervisado con datos generados por Xiaomi MiMo (SFT), sin que la informacion disponible detalle el numero de capas, atencion utilizada (completa, lineal, sliding window), cabezas de atencion ni el encoder de Vision. Tampoco se indica si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa; si se menciona un "reasoning parser" especifico de MiMo (`--reasoning-parser mimo`) en el ejemplo de SGLang, lo que sugiere un modo de razonamiento explicito activable via plantilla de chat.

El conjunto de datos de SFT contiene 77,4 B tokens totales, de los cuales 27,2 B son tokens con contribucion a la perdida (loss-bearing). La distribucion por dominio es: Code 23,2 B (29,9 %, con 7,3 B loss-bearing), Cyber 11,0 B (14,2 %, 4,8 B loss-bearing), General 22,0 B (28,5 %, 5,7 B loss-bearing) y Visual 21,2 B (27,4 %, 9,4 B loss-bearing). Un detalle importante es que el modo de pensamiento se activa mediante `enable_thinking` en los `chat_template_kwargs`, por lo que la model card usa etiquetas think para separar el razonamiento del texto final devuelto en `content`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito (activado mediante `enable_thinking: True` en la plantilla de chat).
- Generacion y reparacion de codigo, orientada a tareas agenticas con ejecucion real (SWE Verified y SWE Pro).
- Code visual: el checkpoint pertenece al pipeline image-text-to-text y se evalua en el benchmark interno MiMo Visual Coding (mini), con 64,0 avg@1 frente a 61,7 de Qwen3.5-9B.
- Tool calling y function calling, tal como reflejan los benchmarks Toolathlon-Verified (35,2) y Terminal Bench 2.1 (37,1).
- Automatizacion general de agentes y workflows multi-paso (AutomationBench 30,3; JobBench 18,3; OfficeQA 19,5).
- Ciberseguridad en tareas evaluadas por MiMo Cyber (mini), con 31,3 avg@3 frente a 5,7 de la base.
- Capacidades multilingues: no disponible en la informacion.
- Modo de razonamiento separado en dos flujos (`reasoning_content` y `content`) compatible con la API OpenAI a traves de SGLang.

## Casos de uso

- Automatizacion de tareas de ingenieria en repositorios reales: el modelo se entrena sobre datos orientados a SWE (SWE Pro 44,6 y SWE Verified 61,1), por lo que es adecuado para pipelines que reciben una issue, localizan los archivos relevantes, editan y ejecutan tests dentro de un ciclo multi-paso.
- Agentes de terminal y DevOps: Terminal Bench 2.1 (37,1) y AutomationBench (30,3) indican que el modelo puede encadenar comandos, interpretar la salida y corregir errores, integrable en un bucle de ejecucion controlado por herramientas.
- Orquestacion de llamadas a herramientas: Toolathlon-Verified (35,2) frente a 25,9 de la base lo hace util para agentes que coordinan APIs, navegacion o servicios externos con varios turnos de tool calling.
- Analisis de documentos con entrada visual: el pipeline image-text-to-text permite procesar capturas, diagramas o paginas escaneadas; el benchmark interno de codigo visual (64,0) sugiere utilidad en tareas de transcripcion de UI o diagramas a codigo.
- Automatizacion de oficina y tareas administrativas: OfficeQA (19,5) y JobBench (18,3) son relevantes para agentes que calculan, consultan documentos o completan formularios en entornos internos, siempre con supervision humana.
- Revision de seguridad y analisis de codigo malicioso: la inversion de 4,8 B de tokens loss-bearing en el dominio Cyber y la mejora en MiMo Cyber (mini) lo hacen apropiado para triaje de vulnerabilities y analisis de muestra, respetando la restriccion del autor de no usarlo para actividad maliciosa.
- Investigacion en RL agentico: el checkpoint se publica explicitamente como base para experimentos de reinforcement learning, util para reproducir pipelines de entrenamiento o servir como inicializacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (SFT checkpoint frente a Qwen3.5-9B base). Los benchmarks marcados con † son conjuntos internos de evaluacion.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
| Code | SWE Verified | avg@3 | 60,0 | 61,1 |
| Code | SWE Pro | avg@3 | 32,0 | 44,6 |
| Code | MiMo Code (mini)† | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini)† | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini)† | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini)† | avg@1 | 61,7 | 64,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta en la model card. Como referencia por tamano (9,4 B parametros): ~19 GB en BF16/FP16, ~10 GB en cuantizacion de 8 bits y ~6 GB en cuantizacion de 4 bits, sin contar cache KV ni componentes de vision.
- GPU recomendadas: la model card no detalla una lista de GPU, pero para un modelo de 9,4 B en BF16 el requisito minimo de VRAM es ~19 GB, lo que encaja en A100 40 GB, H100 80 GB, L40S 48 GB y RTX A6000 48 GB. Para cuantizaciones de 4/8 bits cabe en RTX 3090/4090 (24 GB) y en GPUs de 16 GB en cuantizacion baja.
- Compatibilidad con GPU de consumo: probable en RTX 3090/4090/5090 y en GPUs de 16 GB si se aplica cuantizacion de 4 bits y el contexto no es muy largo. No confirmado por el autor.
- Opciones de despliegue: la model card proporciona un ejemplo con SGLang (`sglang serve --model-path XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B --reasoning-parser mimo --host 0.0.0.0 --port 30000`). Compatible con el cliente OpenAI a traves de la API `/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Disponibilidad | Rendimiento agentico |
|---|---:|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B | 9,4 B | No disponible | MIT | Codigo, agentes, cyber, visual | Hugging Face (Rxwda) | SWE Pro 44,6; Terminal Bench 37,1 |
| Qwen3.5-9B (base) | 9,4 B (base) | No disponible | No disponible | General multimodal | Hugging Face | SWE Pro 32,0; Terminal Bench 27,0 |
| MiMo-V2.6-Pro-RL | No disponible | No disponible | No disponible | RL agentico self-improvement | Hugging Face (XiaomiMiMo) | No disponible |

Otras alternativas de tamano similar en la categoria agentica no se han encontrado en la informacion proporcionada, por lo que no se comparan.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no detalla analisis de sesgos. Al entrenar sobre datos generados por MiMo puede heredar sesgos presentes en esos datos y en Qwen3.5-9B.
- Riesgo de alucinacion: el modelo pasa de 9,0 a 19,5 en OfficeQA y de 2,6 a 18,3 en JobBench, pero ambos siguen por debajo del 20 %, lo que implica que las respuestas en tareas de oficina y automatizacion requieren verificacion.
- Limitaciones de contexto e idioma: no se informa de la ventana de contexto maxima ni de los idiomas soportados; debe probarse antes de su uso en produccion con lenguas distintas del ingles.
- Licencia MIT: permisiva para uso comercial, pero el autor publica un aviso de uso (Use Restrictions) que prohibe usos ilicitos, militares, actividad maliciosa en ciberseguridad, infraccion de derechos de terceros y ejecucion autonoma de acciones de alto riesgo sin supervision humana. El propio aviso indica que no modifica la licencia aplicable ni impone condiciones adicionales; a efectos legales, MIT sigue siendo la licencia, pero conviene revisar el aviso antes de superficies sensibles.
- Restriccion operativa relevante: exige no ejecutar acciones de alto riesgo de forma autonoma sin autorizacion y supervision humana; encaja con casos de uso en los que el modelo propone pero un humano valida.
- Metadatos: el pipeline es image-text-to-text pero no se detallan capacidades ni resolucion de imagen, por lo que conviene validar el componente visual antes de usarlo en produccion.
- Repositorio de terceros: la ficha corresponde a Rxwda/MiMo-V2.6-Distill-Qwen-9B, con 0 descargas y 0 likes; la model card recomienda usar XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y SGLang con soporte para Qwen3.5. Es una copia de investigacion, no un canal oficial.
- Modo de razonamiento: `enable_thinking: True` debe activarse por plantilla de chat; si se omite, los resultados de benchmarks con trazado de pensamiento no seran reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rxwda/MiMo-V2.6-Distill-Qwen-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de referencia oficial (RL): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- Sitio de MiMo (Xiaomi): https://mimo.xiaomi.com/
- Contacto legal / derechos: mimo-legal@xiaomi.com
