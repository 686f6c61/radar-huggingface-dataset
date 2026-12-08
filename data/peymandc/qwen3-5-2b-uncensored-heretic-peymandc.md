# Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc

## Resumen

Qwen3.5-2B-Uncensored-Heretic-Peymandc es una version "decensurada" del modelo multimodal Qwen/Qwen3.5-2B, publicada por el usuario independiente Peymandc. Se ha generado aplicando la herramienta Heretic v2.1.0 sobre los pesos originales de Qwen, con el objetivo de reducir la tasa de rechazos (refusals) ante peticiones que el modelo base declinaria, manteniendo al mismo tiempo el comportamiento general lo mas cercano posible al original. Conserva la arquitectura completa de Qwen3.5, incluido el codificador de vision, por lo que acepta tanto entrada de texto como de imagen.

El modelo cuenta con 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y un repositorio de 4,5 GB en formato safetensors. Segun la model card, Heretic redujo los rechazos de 97/100 a 4/100 con una divergencia KL de solo 0,0136, lo que indica que la distribucion de salida fuera de los rechazos se mantiene practicamente identica a la del modelo base. El contexto nativo del modelo original es de 262.144 tokens, aunque los ejemplos de la model card emplean limites mas bajos para ahorrar memoria.

Su relevancia actual reside en que ofrece una alternativa local y ligera (2B parametros) con capacidades de vision y lenguaje, sin las restricciones de rechazo del modelo original, lo que lo hace atractivo para experimentacion, prototipado e investigacion sobre alineacion y comportamiento de modelos. La licencia es Apache 2.0 y esta disponible en Hugging Face junto con una version en GGUF para llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con codificador de vision |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (segun model card del original); ejemplos con 32.768 |
| Tipos de cuantizacion | safetensors en el repo principal; version GGUF disponible en repo separado (no se detallan los tipos exactos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B: un transformer multimodal con codificador de vision que permite entrada image-text-to-text. No se trata de un modelo entrenado desde cero, sino de un ajuste de pesos mediante la tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) implementada por Heretic v2.1.0. Los parametros ARA seleccionados para esta version son: start_layer_index 12, end_layer_index 13, preserve_good_behavior_weight 0,7697, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 1,0006 y neighbor_count 14.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card no los detalla. La innovacion tecnica destacable es precisamente el proceso Heretic, que mide la tasa de rechazos y la divergencia KL respecto al modelo original para cuantificar el grado de modificacion del comportamiento. La model card advierte que Heretic solo evalua prompts de texto, por lo que el comportamiento con entrada de imagen no queda cubierto por esas metricas.

## Capacidades

- Generacion de texto conversacional y razonamiento general, con modo "thinking" y modo no-thinking segun los ajustes de muestreo recomendados.
- Procesamiento de imagen y texto combinados (image-text-to-text) gracias al codificador de vision conservado.
- Respuesta a peticiones que el modelo base rechazaria: la tasa de rechazos baja del 97 % al 4 % en la evaluacion de Heretic.
- Soporte de conversaciones multi-turno mediante plantillas de chat (apply_chat_template).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad especial: modo thinking (etiquetas think) y modo no-thinking, con parametros de muestreo diferenciados para texto, vision y codificacion precisa.

## Casos de uso

- Prototipado de asistentes conversacionales sin restricciones de rechazo: util para investigar como responde un modelo de 2B ante peticiones sensibles o creativas, con la ventaja de que el KL bajo (0,0136) indica que el resto del comportamiento se mantiene fiel al original.
- Analisis de imagenes en local: el codificador de vision permite describir, clasificar o extraer informacion de imagenes en un equipo de consumo, sin depender de APIs externas.
- Experimentacion en investigacion sobre alineacion: comparar las respuestas del modelo base y de esta version permite estudiar el efecto de la ablacion ARA sobre la tasa de rechazos y la calidad general.
- Generacion de contenido creativo y narrativo: la reduccion de rechazos facilita la escritura de ficcion con tematicas adultas o controvertidas, siempre que se respeten las normativas aplicables.
- Despliegue ligero en entornos con recursos limitados: con 2,2B parametros y version GGUF, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Evaluacion de pipelines multimodales: sirve como banco de pruebas para integrar entrada de imagen y texto en flujos de preprocesado y generacion con Transformers o vLLM.
- Educacion y divulgacion: permite demostrar en talleres como funciona un modelo multimodal pequeno y como se modifica su comportamiento mediante tecnicas de ablacion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks del modelo modificado. Solo proporciona las metricas de Heretic frente al modelo original:

| Metrica | Este modelo | Modelo original (Qwen3.5-2B) |
|---|---|---|
| Rechazos (menor es mejor) | 4/100 (4 %) | 97/100 (97 %) |
| Divergencia KL (menor es mejor) | 0,0136 | 0 (por definicion) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Para los benchmarks del modelo original, la model card remite a la ficha de Qwen/Qwen3.5-2B.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,4 GB solo para los pesos, mas memoria para el codificador de vision y la cache KV; en la practica, entre 6 y 8 GB para contexto corto.
- Cuantizacion GGUF: la version GGUF del autor permite reducir el uso de memoria; con cuantizaciones de 4 bits el modelo puede ocupar alrededor de 1,5-2 GB, aunque no se detallan los tipos exactos en la informacion disponible.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070) para fp16 con contexto moderado; A100 o H100 para contextos largos cercanos a los 262.144 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en equipos con menos VRAM mediante GGUF cuantizado.
- Opciones de despliegue: Transformers (AutoProcessor + AutoModelForMultimodalLM), vLLM (con --max-model-len y opcion --language-model-only para uso solo texto), llama.cpp, LM Studio y Ollama mediante los archivos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc | 2,2B | 262.144 tokens (nativo) | Si | Apache 2.0 | Version decensurada con Heretic; rechazos 4/100 |
| Qwen/Qwen3.5-2B (base) | 2,2B | 262.144 tokens (nativo) | Si | Apache 2.0 | Modelo original; rechazos 97/100 |
| Alternativas de 2B con vision | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- La decensuracion elimina gran parte de los rechazos, lo que implica que el modelo puede generar contenido ofensivo, peligroso o inapropiado; es responsabilidad del usuario aplicar filtros y cumplir la legislacion aplicable.
- La model card no documenta sesgos conocidos del modelo base ni del modificado; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, los ejemplos usan 32.768; contextos muy largos requieren hardware con VRAM suficiente y pueden degradar la calidad.
- Limitaciones de idioma: no se especifican los idiomas soportados; el rendimiento fuera del ingles y el chino (idiomas habituales de Qwen) es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a normativas locales; el autor no ofrece garantias.
- El proceso Heretic solo se evaluo con prompts de texto; el comportamiento con imagenes no esta caracterizado y podria diferir del original.
- La model card advierte que los parametros de muestreo recomendados son los del modelo original y no se han ajustado especificamente para esta version.
- Modelo con muy pocas descargas (45) y un solo like en el momento de la consulta: no hay validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
- Version GGUF: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto Heretic: https://heretic-project.org
- Pagina de apoyo del autor: https://huggingface.co/spaces/Peymandc/support
- Repositorio de Transformers: https://github.com/huggingface/transformers
