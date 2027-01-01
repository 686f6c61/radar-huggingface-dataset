# sl-hapy/Salist-Pocket-2B

## Resumen

Salist-Pocket-2B es un modelo multimodal de tipo image-text-to-text desarrollado por Salist Labs (sl-hapy), disenado para inferencia en dispositivo (on-device) y orientado a entornos moviles. Con aproximadamente 1.882 millones de parametros, combina capacidades de vision, generacion de texto y tool-calling en un unico paquete distribuido principalmente en formato GGUF y con soporte para LiteRT-LM, lo que facilita su despliegue en dispositivos con recursos limitados.

El modelo esta especializado en persian (fa) e ingles (en), lo que lo convierte en una opcion poco comun para aplicaciones que requieren comprension de imagenes y conversacion en persian sin depender de la nube. Incluye soporte para modo de razonamiento (etiquetas think) y capacidades de llamada a herramientas, lo que lo hace adecuado para asistentes personales, agentes ligeros y tareas de automatizacion en el dispositivo.

Su relevancia actual radica en la creciente demanda de modelos pequenos con vision y tool-calling ejecutables localmente, donde la privacidad y la latencia son criticas. El repositorio tiene un tamano de 41,9 GB, lo que sugiere la inclusion de multiples variantes cuantizadas y artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; no se detalla la arquitectura interna) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; variantes especificas no detalladas) |
| Idiomas soportados | persian (fa), ingles (en) |
| Licencia | polyform-strict-1.0.0 |
| Formato de pesos | GGUF (con soporte LiteRT-LM) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion o componentes de vision). Los metadatos indican que se trata de un modelo multimodal de pipeline image-text-to-text con etiquetas que apuntan a capacidades de vision, tool-calling y modo de razonamiento (etiquetas think).

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El autor referencia el dataset sl-hapy/salist-persian-benchmarks, asociado a la evaluacion del modelo en tareas en persian, pero no se especifica si se uso para entrenamiento o solo para evaluacion.

## Capacidades

- Generacion de texto y conversacion multiturno en persian e ingles.
- Comprension de imagenes y respuesta multimodal (image-text-to-text).
- Soporte de tool-calling / function calling.
- Modo de razonamiento con etiquetas think.
- Capacidades de agente y razonamiento multi-paso (segun etiquetas de la model card).
- Orientado a inferencia on-device y despliegue en movil.
- Compatibilidad con endpoints (tag "endpoints_compatible").

## Casos de uso

- Asistente personal movil en persian: el modelo puede ejecutarse en el dispositivo para responder preguntas y describir imagenes capturadas por la camara, manteniendo los datos localmente.
- Accesibilidad para personas con discapacidad visual: descripcion de escenas o lectura de texto en imagenes en tiempo real, con respuestas en persian o ingles sin conexion.
- Automatizacion de tareas con tool-calling en apps moviles: el modelo puede invocar funciones locales (calendario, contactos, notificaciones) mediante function calling integrado en la aplicacion.
- Chatbot de atencion al cliente en persian: conversaciones multiturno con contexto limitado por la ventana no especificada, adecuado para consultas frecuentes en mercados de habla persian.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, recibos o formularios mediante entrada multimodal y salida estructurada.
- Agente ligero de automatizacion en el borde: combinacion de vision y razonamiento multi-paso para tareas como clasificacion de imagenes y ejecucion de acciones encadenadas en dispositivos con recursos reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset sl-hapy/salist-persian-benchmarks, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otros) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~1,88 mil millones de parametros, las variantes GGUF cuantizadas (4-8 bits) deberian situarse en el rango de aproximadamente 1-2 GB de memoria, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el enfoque on-device y LiteRT-LM sugiere ejecucion en CPU/NPU de moviles y GPUs integradas.
- Cabe en GPU consumer: previsiblemente si (modelo de ~2B parametros), pero no se confirman modelos concretos (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: GGUF (compatible con llama.cpp/Ollama en funcion de la variante), LiteRT-LM para movil; vLLM/TGI no confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Multimodal |
|---|---|---|---|---|---|
| Salist-Pocket-2B | ~1,88B | no disponible | fa, en | polyform-strict-1.0.0 | Si (vision) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; no se pueden establecer comparaciones cuantitativas fiables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo esta orientado a persian e ingles, por lo que su rendimiento en otros idiomas puede ser limitado.
- Riesgo de alucinacion: no cuantificado; como modelo de ~2B parametros, es esperable un riesgo relevante en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte linguistico se limita a persian e ingles.
- Restricciones de licencia: Polyform Strict 1.0.0 es una licencia restrictiva; el uso comercial puede estar limitado y requiere revision legal antes de produccion.
- Caveats para produccion: no se publican benchmarks ni detalles de arquitectura/entrenamiento, lo que dificulta la evaluacion rigurosa; el tamano del repo (41,9 GB) implica multiples artefactos y requisitos de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B
- README en ingles: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Space de demostracion: https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- GitHub: https://github.com/sl-HapY/salist-pocket
- Web del autor: https://salist.ir
- Telegram: https://t.me/salistai
- Apoyo financiero (Daramet): https://daramet.com/salist
