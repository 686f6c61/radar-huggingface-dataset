# Rithaji-AI/devajith-4b-GGUF

## Resumen
devajith-4b-GGUF es un modelo de lenguaje con capacidad de vision, publicado por Rithaji-AI, derivado de Qwen3.5-4B y convertido a formato GGUF para su ejecucion en llama.cpp. Se trata de un ajuste fino (finetune) de la familia Qwen3.5 de 4B de parametros, distribuido junto a su proyector multimodal (mmproj) en F16, lo que permite inferencia local tanto en modo solo texto como multimodal. El repositorio ocupa 4,2 GB.

El modelo es relevante para quienes necesitan desplegar capacidades de vision-lenguaje en hardware de consumo, ya que el formato GGUF cuantizado Q4_K_M reduce el peso de los casi 4.326 millones de parametros a un tamano manejable para tarjetas graficas de gama media. El autor no publica informacion detallada sobre el dataset de entrenamiento, los idiomas soportados ni la licencia, lo que limita las garantias de uso en produccion.

La conversion se realizo con Unsloth, que ademas se empleo para acelerar el entrenamiento del finetune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, vision-language según tag del repo) |
| Parametros totales | 4.326.350.848 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos del modelo) y F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen3.5-4B, etiquetada en el repositorio como vision-language-model, con un componente proyector multimodal independiente (archivo mmproj en F16) que se carga junto al modelo principal. Los pesos cuantizados utilizan Q4_K_M, una cuantizacion de 4 bits con mezcla de precisiones, pensada para balances entre calidad y memoria.

El finetune y la conversion a GGUF se realizaron con Unsloth, herramienta que segun la model card permitio entrenar el modelo en la mitad de tiempo. No se han publicado detalles sobre la composicion del dataset, el numero de tokens de entrenamiento, si se aplicaron tecnicas como RLHF o DPO ni sobre innovaciones en atencion o decodificacion.

## Capacidades
- Generacion de texto conversacional, segun el tag "conversational".
- Procesamiento multimodal imagen + texto mediante el proyector mmproj.
- Inferencia en llama.cpp con soporte de plantilla de chat (flag `--jinja`).
- Uso en modo solo texto con `llama-cli` y multimodal con `llama-mtmd-cli`.
- Compatibilidad declarada con endpoints ("endpoints_compatible").
- Capacidad de tool calling y agentes: no disponible.
- Razonamiento avanzado y matematicas especificos: no disponible (no se detallan).

## Casos de uso
- Descripcion y analisis de imagenes en local: usar `llama-mtmd-cli` con el mmproj F16 para consultar sobre imagenes sin enviar datos a servicios en la nube.
- Asistentes conversacionales offline: integrar el GGUF Q4_K_M en una aplicacion de escritorio con llama.cpp para conversaciones de bajo coste en consumer hardware.
- Prototipado rapido de aplicaciones multimodales: permite validar ideas de VLM en 4 GB de disco antes de migrar a modelos de mayor escala.
- Educacion y experimentacion: entorno asequible para instrutirse en pipelines de VLM y cuantizacion con Unsloth y llama.cpp.
- Automatizacion de tareas de OCR o lectura de documentos en entornos sin conectividad.
- Evaluacion de finetunes: comparar el comportamiento de un finetune de Qwen3.5-4B con respecto al modelo base en tareas concretas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para Q4_K_M: del orden de 3-4 GB para pesos, mas el overhead de contexto y el mmproj F16 (de aproximadamente decenas a stub de cientos de MB segun el componente), en torno a 4-6 GB en total.
- Cabe en GPU consumer como RTX 3060 12 GB, RTX 4070 y RTX 4090.
- Tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`); Ollama solo mediante la creacion de un modelo unificado bf16 con Modelfile (no soporta mmproj separados en la fecha de la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| devajith-4b-GGUF | 4.326 M | no disponible | no disponible | GGUF |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | safetensors/GGUF segun publicacion |
| Modelos VLM 4B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos base o comparables a partir de la informacion suministrada.

## Limitaciones y advertencias
- Licencia no declarada: no puede confirmarse la legalidad del uso comercial; comprobar con el autor antes de desplegar.
- Sin datos de idiomas: se desconoce si el finetune conserva la cobertura multilingue del Qwen3.5 original.
- Sin benchmarks ni evaluacion de alucinacion: no hay garantia de calidad del finetune.
- Repositorio con 0 descargas y 0 likes: modelo reciente sin validacion de la comunidad.
- Ollama no soporta mmproj separados; se requiere el modelo bf16 unificado, lo que aumenta el consumo.
- La cuantizacion Q4_K_M introduce perdida de precision inevitable en tareas sensibles (OCR fino, razonamiento numerico).
- Contexto real y comportamiento en conversaciones largas no documentados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Rithaji-AI/devajith-4b-GGUF
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
