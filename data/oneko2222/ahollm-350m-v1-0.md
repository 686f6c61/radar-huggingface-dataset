# oneko2222/AhoLLM-350M-v1.0

## Resumen

AhoLLM-350M-v1.0 es un modelo de lenguaje causal de tipo decoder-only con 350 millones de parametros, desarrollado por el usuario oneko2222 y publicado en Hugging Face bajo el identificador oneko2222/AhoLLM-350M-v1.0. Se trata de un modelo pequeno orientado a generacion de texto y conversacion, con etiquetas que indican soporte para japones e ingles y un enfoque en instrucciones conversacionales. Por su tamano, esta disenado para ejecutarse en hardware modesto, incluyendo GPUs de consumo e incluso CPU con cuantizacion.

El modelo se publica con pesos en safetensors y GGUF, lo que facilita su despliegue tanto en entornos de transformers como en llama.cpp u Ollama. Los datasets referenciados en las etiquetas (fineweb-2-edu-japanese, fineweb-edu y llm-jp/magpie-sft-v1.0) sugieren un entrenamiento en dos fases: preentrenamiento sobre corpus educativos filtrados en japones e ingles, y un ajuste supervisado posterior con datos sinteticos de tipo Magpie. La licencia declarada en las etiquetas es Apache 2.0, aunque el campo de licencia de la model card aparece como no disponible.

La relevancia de este modelo radica en su caracter compacto y multilingue (japones/ingles) con soporte de conversacion y pesos GGUF listos para inferencia local. Es un candidato para prototipado rapido, despliegue en dispositivos con recursos limitados y experimentacion con modelos pequenos en japones, un nicho con menos opciones que el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (causal-lm) |
| Parametros totales | 350M (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible; niveles concretos no disponibles |
| Idiomas soportados | japones (ja) e ingles (en) segun etiquetas |
| Licencia | Apache 2.0 (segun etiquetas); campo de licencia de la model card no disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only estandar, etiquetado como causal-lm y con la etiqueta custom_code, lo que indica que requiere codigo personalizado para cargarse en transformers. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion especificos (por ejemplo, si emplea RoPE, GQA o atencion lineal). Tampoco se especifica la longitud de contexto nativa.

En cuanto al entrenamiento, las etiquetas apuntan a tres fuentes de datos: hotchpotch/fineweb-2-edu-japanese y HuggingFaceFW/fineweb-edu para preentrenamiento sobre corpus web filtrados por calidad educativa, y llm-jp/magpie-sft-v1.0 para un ajuste supervisado con instrucciones sinteticas generadas al estilo Magpie. No se indica el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencias. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto causal en japones e ingles.
- Conversacion multi-turno (etiqueta conversational).
- Ajuste a instrucciones mediante SFT con datos tipo Magpie.
- Generacion de texto general; no se documentan capacidades especificas de razonamiento avanzado, codigo o matematicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking o etiquetas think: no disponible.
- Despliegue local via GGUF (llama.cpp, Ollama y similares).

## Casos de uso

- Prototipado de chatbots en japones: el modelo puede gestionar conversaciones basicas en japones gracias a su ajuste conversacional y a su preentrenamiento sobre corpus japones filtrado, adecuado para demos y pruebas de concepto en local.
- Asistentes embebidos en dispositivos con recursos limitados: con 350M de parametros y pesos GGUF, puede ejecutarse en CPU o en GPUs de gama baja, lo que permite integrarlo en aplicaciones de escritorio o moviles sin infraestructura cloud.
- Generacion de texto en japones para contenidos cortos: redaccion de descripciones, respuestas y borradores donde no se requiere un modelo grande y se prioriza la latencia y el coste.
- Experimentacion academica con modelos pequenos multilingues: sirve como linea base para investigar tecnicas de ajuste, cuantizacion o evaluacion en japones e ingles.
- Filtrado y clasificacion de texto asistida: puede utilizarse para generar etiquetas o resumenes breves en pipelines de preprocesamiento, aunque con supervision y validacion humanas.
- Traduccion asistida japones-ingles de frases cortas: su entrenamiento bilingue permite generar traducciones aproximadas en entornos de bajo coste, siempre con revision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16): aproximadamente 0,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica alrededor de 1-1,5 GB.
- VRAM estimada con cuantizacion GGUF de 4 bits: aproximadamente 0,2-0,3 GB para pesos, mas overhead; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales e incluso en CPU.
- Opciones de despliegue: transformers (requiere custom_code), llama.cpp, Ollama y otros runners compatibles con GGUF. vLLM y TGI no estan confirmados para esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AhoLLM-350M-v1.0 | 350M | no disponible | ja, en | Apache 2.0 (segun etiquetas) | safetensors, GGUF |
| TinyLlama-1.1B | 1,1B | 2048 | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 0,5B | 32K | multilingue (incluye ja) | Apache 2.0 | safetensors, GGUF |
| Llm-jp-3-150M | 150M | no disponible | ja, en | Apache 2.0 | safetensors |

La comparativa es orientativa: no se dispone de datos de rendimiento de AhoLLM-350M-v1.0 para contrastar con estas alternativas. Qwen2.5-0.5B ofrece mayor contexto documentado y soporte multilingue amplio; TinyLlama y llm-jp-3 son referencias habituales en el rango de modelos pequenos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre corpus web filtrado es probable que herede sesgos de dichas fuentes.
- Riesgo de alucinacion: alto en un modelo de 350M, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte se limita a japones e ingles, sin garantias en otros idiomas.
- Restricciones de licencia: las etiquetas indican Apache 2.0, pero el campo de licencia de la model card aparece como no disponible; conviene verificar antes de uso comercial.
- Requiere custom_code para cargarse en transformers, lo que puede complicar la integracion en pipelines estandar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni informes de uso en produccion.
- No se documentan evaluaciones de seguridad, alineacion ni robustez frente a prompts adversarios.
- No apto para tareas que requieran razonamiento avanzado, codigo o matematicas sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneko2222/AhoLLM-350M-v1.0
- Dataset de preentrenamiento japones: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset de preentrenamiento ingles: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
