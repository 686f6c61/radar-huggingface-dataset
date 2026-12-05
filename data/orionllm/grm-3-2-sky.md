# OrionLLM/GRM-3.2-Sky

## Resumen

GRM-3.2-Sky es un modelo multimodal de tipo image-text-to-text desarrollado por OrionLLM, presentado como el buque insignia de su familia GRM. Se construye como un fine-tuning del modelo base deepreinforce-ai/Ornith-1.0-35B (tambien referenciado como ornith-ai/Ornith-1.0-35B en las etiquetas), y esta orientado especificamente a tareas agenticas de horizonte largo y a problemas de razonamiento de alta dificultad: retos de programacion complejos, matematicas avanzadas y logica rigurosa.

El modelo cuenta con 35.107.181.936 parametros totales (unos 35,1 mil millones), empaquetados en safetensors con un tamano de repositorio de 70,2 GB, lo que sugiere pesos en precision bf16/fp16. La arquitectura declarada en las etiquetas es qwen3_5_moe, es decir, una variante de mezcla de expertos (MoE) de la familia Qwen 3.5, aunque la model card no detalla el numero de parametros activos ni la configuracion de expertos.

Su relevancia actual radica en el enfoque explicito sobre la fiabilidad en sesiones extendidas de agentes: el autor lo posiciona como una mejora sustancial frente a GRM-2.6-Plus en la mitigacion de la deriva, la inconsistencia y la perdida de estado de objetivo a lo largo de muchos pasos de uso de herramientas, planificacion y autocorreccion. Se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial, y admite entrada de imagen junto con texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mezcla de expertos de la familia Qwen 3.5, segun etiquetas) |
| Parametros totales | 35.107.181.936 (aproximadamente 35,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que GRM-3.2-Sky emplea una arquitectura de mezcla de expertos (MoE) etiquetada como qwen3_5_moe, con 35,1 mil millones de parametros totales. Al tratarse de un fine-tuning sobre deepreinforce-ai/Ornith-1.0-35B, la mayor parte de la arquitectura y del preentrenamiento procede del modelo base; OrionLLM no documenta en la model card el numero de parametros activos por token, el numero de expertos, la dimension oculta ni la ventana de contexto nativa.

Tampoco se detallan los datos de entrenamiento: no se especifica el volumen de tokens, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion. La model card menciona que el modelo esta optimizado para mantener coherencia y fidelidad de tarea en flujos agenticos largos, y que corrige modos de fallo observados en su predecesor (deriva e inconsistencia), pero no se aportan detalles tecnicos sobre el metodo empleado para lograrlo. No se documentan innovaciones como decodificacion especulativa, atencion lineal o modos de pensamiento explicitos.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Razonamiento de alta dificultad en matematicas avanzadas, logica con multiples restricciones y problemas de varios pasos.
- Programacion robusta: manejo de bases de codigo complejas, tareas multiarchivo, depuracion, refactorizacion y sesiones largas de terminal o de agente de codigo.
- Tareas agenticas de horizonte largo: planificacion sostenida, uso de herramientas y autocorreccion a lo largo de muchas interacciones sin perder el estado del objetivo.
- Razonamiento multi-paso estructurado y paso a paso en problemas dificiles.
- Soporte de tool calling / function calling: no se detalla explicitamente en la model card, aunque el enfoque agentico lo implica; tratar como no confirmado.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, vision adicional): solo se confirma la entrada de imagen; el resto no disponible.

## Casos de uso

- Agentes de codificacion autonoma: el modelo esta disenado para sesiones largas de terminal y edicion multiarchivo, por lo que puede integrarse en pipelines de CI/CD o en entornos de desarrollo asistido donde deba mantener el contexto del repositorio durante muchos pasos.
- Depuracion y refactorizacion de bases de codigo grandes: su capacidad declarada para tareas multiarchivo permite analizar dependencias, localizar fallos y proponer parches coherentes en proyectos extensos.
- Resolucion de problemas matematicos avanzados: adecuado para asistentes de investigacion o herramientas educativas que requieran razonamiento paso a paso con verificacion intermedia.
- Automatizacion de flujos de trabajo multi-paso con herramientas: su optimizacion para horizonte largo lo hace util en orquestadores de agentes que encadenan busquedas, llamadas a API y verificaciones durante decenas de turnos.
- Analisis de documentos e imagenes tecnicas: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o figuras y razonar sobre ellas junto con texto.
- Razonamiento logico con multiples restricciones: util en validacion de reglas de negocio, planificacion de recursos o sistemas expertos donde haya que sostener varias condiciones simultaneas.
- Asistencia en investigacion y prototipado: para explorar hipotesis, generar codigo de experimentos y revisar resultados en ciclos iterativos largos.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks con resultados declarados por el autor. Se reproducen a continuacion los datos disponibles; las celdas con guion no fueron publicadas.

| Benchmark | GRM-3.2-Sky | GPT-5.6-Luna | Sonnet 5 | Qwen3.6-27B | Muse-Glimmer-30B | DeepSeek-V4-Flash |
|---|---|---|---|---|---|---|
| MMLU-Pro (conocimiento multidisciplinar) | 89,5 | — | — | 86,2 | — | 86,2 |
| MMLU-Redux (conocimiento general) | 96,9 | — | — | 93,5 | — | — |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K, SWE-bench ni de otras evaluaciones agenticas con valores numericos; la model card solo incluye una figura de evaluacion de rendimiento agentico sin cifras textuales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 70 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB.
- En cuantizacion de 8 bits: en torno a 35-40 GB de VRAM; en 4 bits: aproximadamente 18-22 GB, aunque los tipos de cuantizacion no estan documentados por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 con 24 GB cada una o 2x A6000).
- Cabe en GPU de consumo solo con cuantizacion agresiva (4 bits) y posiblemente con offloading; una RTX 4090 de 24 GB no admite los pesos completos en precision nativa.
- Opciones de despliegue: vLLM y TGI para servidores con suficiente VRAM; llama.cpp u Ollama si se generan cuantizaciones GGUF (no confirmadas por el autor); transformers para integracion directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GRM-3.2-Sky | 35,1 mil millones (MoE) | no disponible | Apache 2.0 | Multimodal image-text-to-text, orientado a agentes de horizonte largo |
| Qwen3.6-27B | 27 mil millones (segun denominacion) | no disponible | no disponible | Referencia en la tabla de benchmarks del autor; MMLU-Pro 86,2 |
| Muse-Glimmer-30B | 30 mil millones (segun denominacion) | no disponible | no disponible | Incluido como comparador por el autor; sin cifras publicadas en la tabla |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | Comparador del autor; MMLU-Pro 86,2 |

Los datos de los modelos comparables provienen unicamente de la tabla de la model card; no se dispone de informacion independiente sobre sus especificaciones completas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un fine-tuning de un modelo base no identificado en detalle, puede heredar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni tasas de alucinacion; en tareas de codigo y matematicas conviene verificar las salidas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un rendimiento multilingue o sesiones de una longitud concreta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base deepreinforce-ai/Ornith-1.0-35B, cuyos terminos no se detallan aqui.
- Los benchmarks presentados son declarados por el autor y no han sido verificados de forma independiente; ademas, varios comparadores carecen de cifras, lo que limita la comparacion.
- El numero de parametros activos y la configuracion MoE no se publican, lo que dificulta estimar costes reales de inferencia.
- La model card no documenta el formato de prompt, las plantillas de chat ni el soporte confirmado de tool calling, aspectos criticos para despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrionLLM/GRM-3.2-Sky
- Coleccion GRM-3.2: https://huggingface.co/collections/OrionLLM/grm-32
- Demo de chat: https://grape.skinnertopia.com/chat
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B
