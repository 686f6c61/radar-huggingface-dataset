# Sentovara/Sentinel-3Bv3-GGUF

## Resumen

Sentinel-3Bv3-GGUF es la version cuantizada en formato GGUF del modelo Sentinel-3Bv3, un modelo de 3B parametros orientado a function calling y tool use, desarrollado por Sentovara (liderado por Jonathan Harriss). El modelo esta disenado para conversaciones multi-turno en las que el asistente debe encadenar varias llamadas a herramientas, arrastrar resultados entre pasos y detectar cuando falta una herramienta o un dato. Segun la model card, duplica la puntuacion multi-turno de su predecesor Sentinel-3Bv2 en BFCL v4 (18,63 % frente a 9,25 %).

El repositorio contiene dos cuantizaciones (Q4_K_M y Q8_0) generadas con llama.cpp a partir de los pesos originales, junto con un Modelfile y ajustes de chat para Ollama. El modelo base es SmolLM3-3B de Hugging Face (licencia Apache 2.0) y esta publicado bajo Apache 2.0 por Sentovara Ltd. Su relevancia practica reside en que permite ejecutar un modelo de tool calling multi-turno de 3B parametros en hardware de consumo, con integracion directa en Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B; detalles de capas no disponibles) |
| Parametros totales | 3.075.098.624 (aproximadamente 3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1,9 GB) y Q8_0 (3,3 GB); conversion intermedia a F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (Sentovara Ltd.) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es una adaptacion de SmolLM3-3B, un transformer decoder-only de aproximadamente 3,07B parametros. La model card de esta pagina GGUF no detalla la arquitectura interna (numero de capas, dimensiones, atencion), los datos de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos remiten a la pagina del modelo base Sentinel-3Bv3.

La innovacion destacable de esta version es el enfoque de entrenamiento y ajuste hacia tool calling multi-turno: el modelo esta optimizado para encadenar llamadas consecutivas, propagar resultados de herramientas entre pasos y pedir informacion faltante cuando ninguna herramienta disponible encaja. La model card menciona un "no-thinking mode" (modo sin etiquetas think) como el modo en que se midieron todas las puntuaciones de benchmark. Las cuantizaciones se generaron con llama.cpp (commit 467be7e230bcba3ba9464fd6b3e594b3c6ed1beb) mediante `convert_hf_to_gguf.py --outtype f16` seguido de `llama-quantize`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: devuelve llamadas estructuradas en el campo `tool_calls` de Ollama cuando se aplican los ajustes del Modelfile; sin ellos, las llamadas aparecen como texto con etiquetas `tool_call` en la respuesta.
- Multi-turno con encadenamiento de llamadas: varias llamadas en una misma respuesta y propagacion de resultados entre pasos.
- Deteccion de ausencia de herramienta: declina cuando ninguna herramienta disponible encaja con la peticion.
- Solicitud de datos faltantes: pide un detalle ausente antes de continuar.
- Modo sin razonamiento explicito (no-thinking), que es el modo evaluado en los benchmarks.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio, codigo especializado ni matematicas avanzadas.

## Casos de uso

- Agentes de automatizacion de tareas internas: el modelo puede encadenar varias llamadas a APIs (consulta de estado, actualizacion de registro, notificacion) en una sola conversacion y arrastrar los resultados entre pasos, lo que encaja con su puntuacion multi-turno en BFCL v4.
- Asistentes de atencion al cliente con integracion de herramientas: gestiona conversaciones multi-turno, consulta el estado de un pedido mediante una herramienta y pide el numero de referencia si falta, comportamiento explicitamente entrenado.
- Enrutamiento de peticiones en pipelines de back office: decide si existe una herramienta adecuada y declina cuando no la hay, evitando llamadas erroneas en flujos con catalogo de herramientas acotado.
- Despliegue local en estaciones de trabajo: con Q4_K_M (1,9 GB) cabe en GPUs de consumo como la RTX 4060 citada en las pruebas del autor, y se ejecuta con Ollama o llama.cpp sin infraestructura cloud.
- Prototipado de agentes en entornos con requisitos de privacidad: al ejecutarse en local con pesos abiertos Apache 2.0, permite iterar sobre disenos de tool calling sin enviar datos a terceros.
- Evaluacion comparativa de estrategias de function calling: su tamano reducido y su doble cuantizacion facilitan experimentos reproducibles frente a modelos mayores en tareas de seleccion y encadenamiento de herramientas.

## Benchmarks y rendimiento

| Benchmark | Sentinel-3Bv3 | Sentinel-3Bv2 |
|---|---|---|
| BFCL v4 (multi-turno) | 18,63 % | 9,25 % |

Notas: las puntuaciones se midieron sobre los pesos originales en formato Hugging Face, no sobre los ficheros GGUF. No se han publicado resultados de benchmarks para las cuantizaciones Q4_K_M ni Q8_0 en la informacion disponible. La model card indica que Sentinel-3Bv2 sigue ligeramente por delante en preguntas individuales con una lista corta de herramientas, sin cifras concretas en esta pagina.

Pruebas funcionales del autor en Ollama 0.40.22 (Windows, RTX 4060) con el Modelfile del repositorio:

| Prueba | Q4_K_M | Q8_0 |
|---|---|---|
| Llamada unica devuelta en `tool_calls` | pass | pass |
| Dos llamadas en una respuesta | pass | pass |
| Declina cuando ninguna herramienta encaja | pass | pass |
| Ida y vuelta: llamada, resultado, respuesta final | pass | pass |
| Chat plano sin herramientas | pass | pass |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para Q4_K_M y 3,3 GB para Q8_0 en pesos, mas el overhead de contexto KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: el autor verifico el funcionamiento en una RTX 4060; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia poder cargar Q4_K_M, y con 6 GB o mas Q8_0.
- Cabe en GPU de consumo: si, incluida la gama RTX 4060 y similares.
- Opciones de despliegue: Ollama (`ollama run hf.co/Sentovara/Sentinel-3Bv3-GGUF:Q4_K_M` o `ollama create` con el Modelfile), llama.cpp y, segun la model card, LM Studio (no probado por el autor). No se mencionan vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput: no disponibles; solo se reporta que Q4_K_M es "mas pequeno y rapido" que Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-3Bv3-GGUF | 3,07B | no disponible | Tool calling multi-turno | Apache 2.0 | GGUF en Hugging Face; Ollama |
| Sentinel-3Bv2-GGUF | no disponible | no disponible | Tool calling (mejor en preguntas simples con lista corta) | Apache 2.0 | GGUF en Hugging Face |
| SmolLM3-3B (modelo base) | 3B | no disponible en esta ficha | LLM generalista | Apache 2.0 | Hugging Face |

La informacion disponible no incluye comparativas con otros modelos de tool calling de tamano similar (por ejemplo, familias Qwen o Llama), por lo que no se aportan cifras frente a ellos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La puntuacion BFCL v4 multi-turno (18,63 %) es baja en terminos absolutos, aunque duplique la de la version anterior; conviene validar en el dominio concreto antes de produccion.
- Las puntuaciones de benchmark corresponden a los pesos originales en formato Hugging Face, no a los ficheros GGUF; el rendimiento de las cuantizaciones no esta medido.
- LM Studio no fue probado por el autor; solo Ollama 0.40.22 y llama.cpp.
- El comportamiento de tool calling estructurado depende de aplicar el Modelfile o los ajustes de chat de Ollama; sin ellos, las llamadas se devuelven como texto con etiquetas `tool_call`, lo que rompe integraciones que esperan JSON estructurado.
- El modelo opera en modo sin etiquetas think; no se documenta un modo de razonamiento explicito.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- La longitud de contexto no esta publicada en esta pagina, lo que impide dimensionar conversaciones largas con muchas herramientas.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; el modelo base SmolLM3-3B tambien es Apache 2.0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sentovara/Sentinel-3Bv3-GGUF
- Modelo base (pesos originales): https://huggingface.co/Sentovara/Sentinel-3Bv3
- Version anterior: https://huggingface.co/Sentovara/Sentinel-3Bv2-GGUF
- Modelo base original SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
