# SoraionAI/Sora-Hawk-Mini

## Resumen

Sora-Hawk-Mini es un modelo de vision y documentos desarrollado por SoraionAI, un ajuste fino de Qwen3-4B-Instruct-2507 orientado a tareas de OCR, lectura de facturas, documentos e imagenes con respuestas conversacionales en ingles e hinglish (hindi-ingles). Con 4.022.468.096 parametros totales segun los metadatos del Hub y distribuido en cuantizacion GGUF Q4_K_M, el modelo se posiciona como un asistente multimodal ligero para ejecucion local sin dependencias de API.

El modelo hereda la arquitectura transformer de Qwen3 y anade capacidades de vision y OCR mediante un ajuste fino supervisado sobre 850 ejemplos de identidad y 2000 ejemplos de vision, segun la model card. Su relevancia radica en cubrir el nicho de procesamiento documental multilingue (ingles e hindi) con despliegue en hardware de consumo mediante llama.cpp, Ollama o LM Studio, y con licencia Apache 2.0 que permite uso comercial sin restricciones.

La longitud de contexto, el pipeline exacto y los datos detallados de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3-4B-Instruct-2507), con adaptacion multimodal para vision y OCR |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica distribucion publicada) |
| Idiomas soportados | Ingles (en), hindi (hi), con soporte de hinglish segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio); incluye Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros con licencia Apache 2.0. Sobre esa base, SoraionAI realizo un ajuste fino supervisado con 850 ejemplos de identidad del asistente (Sora-Hawk) y 2000 ejemplos de vision orientados a OCR, lectura de facturas, documentos e imagenes. La conversion a GGUF se realizo con Unsloth, lo que indica un flujo de cuantizacion post-entrenamiento sin modificacion de la arquitectura base.

No se especifica en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF, DPO o preferencia humana. Tampoco se documenta si el modelo integra un proyector visual especifico o si la capacidad de vision proviene de la configuracion multimodal nativa de Qwen3. La model card menciona el uso de `llama-mtmd-cli` para inferencia multimodal, lo que confirma que el GGUF incluye pesos de proyeccion visual compatibles con el pipeline mtmd de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y hindi, con soporte de hinglish segun la model card.
- Vision por computador: interpretacion de imagenes, fotos y capturas de pantalla.
- OCR y extraccion de texto de facturas, documentos y recibos.
- Explicacion de documentos y facturas en lenguaje sencillo.
- Conversacion multi-turno con modo conversacional (tag `conversational`).
- Compatible con `llama-cli --jinja` para texto y `llama-mtmd-cli --jinja` para multimodal.
- Compatible con endpoints compatibles OpenAI segun la etiqueta `endpoints_compatible`.
- Soporte de plantilla de chat Jinja (requiere `--jinja` en llama.cpp).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de facturas y recibos: el modelo puede recibir una imagen de una factura, extraer los campos relevantes mediante OCR y explicar el desglose de importes en ingles o hinglish, usando la cuantizacion Q4_K_M para ejecucion local en portatil o estacion de trabajo.
- Gestion documental para pequenas empresas: digitalizacion de documentos escaneados con respuestas conversacionales sobre el contenido, aprovechando el soporte de OCR y la licencia Apache 2.0 para uso comercial sin coste de licencia.
- Asistente personal de lectura de documentos en hindi e ingles: el modelo explica contratos, formularios o notificaciones en lenguaje sencillo, cubriendo el caso de usuarios que necesitan traduccion y simplificacion en hinglish.
- Integracion en pipelines de automatizacion con Ollama: gracias al Modelfile incluido y a la compatibilidad con endpoints compatibles OpenAI, el modelo se puede desplegar detras de una API interna para clasificar o resumir imagenes recibidas por correo.
- Capturas de pantalla y soporte tecnico: interpretacion de screenshots de errores o interfaces para diagnosticar problemas en ingles o hinglish en entornos de soporte de primer nivel.
- Aplicaciones offline sin limites de API: ejecucion con `llama-mtmd-cli` en entornos sin conectividad, como dispositivos en campo o zonas con acceso restringido a internet, para lectura de documentos escaneados.
- Prototipado rapido de asistentes multimodales: base de 4B parametros en GGUF Q4_K_M para validar flujos de vision-OCR antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la distribucion publicada es Q4_K_M (aproximadamente 2,5 GB de archivo, segun el tamano del repo); con overhead de contexto y proyector visual se estima un consumo de entre 3 y 4,5 GB de VRAM para contextos moderados. No se proporcionan cifras oficiales.
- GPU recomendadas: por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y RTX 4090; tambien en A100 y H100 para despliegues con mayor concurrencia. No hay recomendaciones oficiales en la informacion proporcionada.
- Cabe en GPU de consumo: si, en modelos con al menos 6-8 GB de VRAM para la cuantizacion Q4_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (Modelfile incluido), LM Studio. vLLM y TGI no estan documentados para esta distribucion GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision / OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sora-Hawk-Mini | 4.022.468.096 | no disponible | Si (OCR, documentos, imagenes) | Apache 2.0 | GGUF en Hugging Face, Ollama Modelfile |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | No (texto) | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| Otros modelos de vision-OCR ligeros de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con alternativas de vision-OCR del mismo rango no esta disponible en la informacion proporcionada. El principal diferencial documentado de Sora-Hawk-Mini frente a su base Qwen3-4B-Instruct-2507 es la adicion de capacidades de vision, OCR y soporte de hinglish mediante ajuste fino, empaquetado en un unico GGUF multimodal.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Qwen3, hereda los sesgos de la base.
- Riesgo de alulcinacion: no cuantificado; en tareas de OCR y lectura de facturas, la extraccion de campos numericos requiere validacion humana antes de uso en procesos contables.
- Cobertura idiomatica limitada a ingles e hindi (y hinglish); no se documenta soporte para castellano ni otros idiomas.
- El ajuste fino es reducido (850 ejemplos de identidad + 2000 de vision), lo que sugiere un dominio estrecho; puede degradar el rendimiento en tareas ajenas al OCR documental.
- Solo se publica la cuantizacion Q4_K_M en GGUF; no hay safetensors ni cuantizaciones superiores (Q8, FP16) para evaluar la perdida por cuantizacion.
- No se documenta la longitud de contexto efectiva; los documentos extensos pueden truncarse sin advertencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion comunitaria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3 debe cumplir tambien su propia licencia Apache 2.0.
- Requiere `--jinja` en llama.cpp para el formato correcto de las plantillas de chat; omitirlo puede degradar respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Hawk-Mini
- Web del autor: https://www.soraionai.in
