# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `roger33303` en Hugging Face. El nombre indica que se construye sobre `gpt-oss-20b`, el modelo abierto de OpenAI de arquitectura MoE con 20 mil millones de parametros totales, y que el ajuste se orienta a cubrir carencias ("gap") relacionadas con el Reglamento europeo de IA (EU AI Act). No obstante, la model card no confirma explicitamente el modelo base ni aporta detalles sobre el dataset de entrenamiento.

El repositorio tiene un tamano de 19,5 GB, lo que es coherente con un checkpoint de pesos completos o con un adaptador empaquetado junto con los pesos base, aunque la model card no aclara si se trata de un adaptador puro o de un merge. El entrenamiento se realizo con TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0 y Datasets 5.0.1, segun las versiones declaradas.

La relevancia de este modelo es limitada y experimental: cuenta con cero descargas y cero likes, no declara licencia, idiomas ni pipeline, y la informacion publicada es minima. Debe tratarse como un artefacto de investigacion privada mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (el nombre sugiere herencia de `gpt-oss-20b`, MoE, no confirmado) |
| Parametros totales | No disponible (el nombre indica 20B, no confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 19,5 GB |
| Libreria | Transformers |
| Metodo de ajuste | SFT con TRL |
| Framework | TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1, Tokenizers 0.23.1 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. El identificador sugiere que se parte de `gpt-oss-20b`, un transformer con mezcla de expertos (MoE) de OpenAI, pero esta afirmacion no aparece confirmada en la documentacion publicada. Tampoco se especifica si el artefacto es un adaptador LoRA puro o un modelo fusionado; el tamano de 19,5 GB apunta a pesos completos en precision de 16 bits o a un empaquetado que incluye el modelo base.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria TRL, segun la seccion "Training procedure" de la model card. No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, hiperparametros, ni la estrategia de enmascaramiento de perdida. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El unico contexto tematico es el sufijo "eu-ai-act-gap", que sugiere un ajuste orientado a cubrir requisitos o carencias del Reglamento europeo de IA, sin mas detalle.

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de uso con `pipeline("text-generation")` y formato de chat con roles.
- Ajuste orientado a SFT: se espera que responda a instrucciones, aunque no se documenta el formato exacto de prompt mas alla del ejemplo.
- Tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion academica sobre cumplimiento del EU AI Act: el modelo puede usarse como base para estudiar como el ajuste supervisado modifica el comportamiento de un LLM frente a requisitos regulatorios, aunque no se documenta que carencias concretas cubre.
- Prototipado de asistentes conversacionales: el ejemplo de la model card muestra un uso directo con `transformers.pipeline` para generar respuestas a preguntas abiertas, adecuado para demos internas.
- Evaluacion de adaptadores LoRA: util como caso de estudio de un artefacto entrenado con TRL y publicado con `generated_from_trainer`, para comparar pipelines de SFT.
- Reproduccion de experimentos de fine-tuning: las versiones de framework declaradas (TRL 1.14.2, Transformers 5.24.1) permiten reconstruir el entorno de entrenamiento.
- Base para ajustes posteriores: al ser un checkpoint SFT, puede servir como punto de partida para RLHF o DPO en entornos de investigacion.
- Pruebas de integracion con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede desplegarse en infraestructura de Hugging Face, util para validar pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 20B en fp16 requiere aproximadamente 40 GB de VRAM, y en cuantizacion de 4 bits en torno a 12-14 GB, pero estos calculos no estan confirmados para este artefacto concreto.
- GPU recomendadas: no disponible. Por tamano del repositorio (19,5 GB), un despliegue en fp16 requeriria GPUs con 40 GB o mas (A100 40GB, A100 80GB, H100).
- Cabe en GPU de consumo: no confirmado. En teoria, una RTX 4090 (24 GB) podria alojar una cuantizacion de 4 bits si el modelo base es de 20B, pero no se distribuyen pesos GGUF ni cuantizaciones en el repositorio.
- Opciones de despliegue: `transformers` con `device_map="auto"` (segun el ejemplo de la model card). vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | No confirmado (nombre sugiere 20B) | No disponible | No disponible | Hugging Face, 0 descargas |
| `gpt-oss-20b` (OpenAI) | 20B (MoE) | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de ~20B open source | Variable | Variable | Variable | Variable |

No se dispone de datos de rendimiento del modelo evaluado ni de comparaciones publicadas, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La model card no identifica el modelo base de forma explicita ("fine-tuned version of [None]"), lo que impide verificar la procedencia y los terminos heredados.
- No se declara licencia, lo que genera incertidumbre legal para uso comercial o redistribucion.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks ni pruebas de robustez.
- El ajuste tematico ("eu-ai-act-gap") sugiere un entrenamiento especializado, pero sin documentacion del dataset no puede verificarse que cubra realmente los requisitos regulatorios.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- El repositorio es de 19,5 GB y solo contiene safetensors; no hay cuantizaciones GGUF ni versiones optimizadas para inferencia en hardware de consumo.
- Fecha de creacion futura (2026-12-06) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
