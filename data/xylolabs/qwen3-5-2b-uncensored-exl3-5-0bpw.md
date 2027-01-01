# Xylolabs/Qwen3.5-2B-Uncensored-EXL3-5.0bpw

## Resumen

Xylolabs/Qwen3.5-2B-Uncensored-EXL3-5.0bpw es una cuantizacion en formato EXL3 de 5 bits por peso (5.0 bpw) del modelo Qwen/Qwen3.5-2B, publicada por el usuario Xylolabs en Hugging Face. Se trata de un modelo de generacion de texto conversacional derivado del Qwen3.5-2B de Alibaba, ajustado para eliminar mecanismos de rechazo ("uncensored") y empaquetado especificamente para el motor de inferencia ExLlamaV3, que es la libreria declarada en los metadatos del repositorio.

El objetivo practico de esta publicacion es ofrecer una version de Qwen3.5-2B que ocupe aproximadamente 2,7 GB en disco, manteniendo la arquitectura transformer y el comportamiento conversacional del modelo base, de modo que pueda ejecutarse en GPUs con poca memoria de video. La cuantizacion EXL3 de ExLlamaV3 esta disenada para GPUs NVIDIA modernas, aprovechando kernels especificos de bajo nivel para minimizar la perdida de calidad frente a pesos en media precision.

Es relevante porque Qwen3.5 es la generacion mas reciente de la familia Qwen, y esta variante permite desplegar un modelo de 2B en entornos de investigacion o desarrollo con recursos limitados, aunque con las salvedades propias de un ajuste "uncensored" y de una cuantizacion agresiva a 5 bits. El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) |
| Parametros totales | 1.349.063.488 (según metadatos del Hub; etiquetado como 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 5.0 bits por peso (5-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-2B, un transformer autoregresivo de la familia Qwen de Alibaba. Los metadatos del Hub indican un total de 1.349.063.488 parametros en pesos completos, etiquetado comercialmente como 2B. Esta version concreta no se ha entrenado desde cero: es una cuantizacion post-entrenamiento en EXL3 a 5.0 bits por peso, generada con las herramientas de ExLlamaV3.

La informacion proporcionada no detalla el proceso de ajuste "uncensored" aplicado sobre el modelo base (tipo de dataset, metodo de alineacion, si hubo RLHF o DPO) ni los datos de entrenamiento originales del Qwen3.5-2B (numero de tokens, composicion del dataset, tecnicas de decodificacion especulativa o atencion). No se dispone de informacion sobre innovaciones tecnicas adicionales mas alla de la propia cuantizacion EXL3.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la tarea declarada (text-generation, conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-2B, aunque no se detallan en la informacion disponible.
- Multilingues: no disponible (no se han declarado idiomas en la model card).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponible; los tags no indican modalidades adicionales.
- Comportamiento "uncensored": el ajuste busca reducir los rechazos del modelo base, lo que puede afectar la fiabilidad de las respuestas.

## Casos de uso

- Prototipado de asistentes conversacionales en local: un modelo de ~1,35 mil millones de parametros cuantizado a 5 bits ocupa ~2,7 GB, lo que permite cargarlo en una GPU de consumo y agilizar iteraciones sobre prompts y plantillas conversacionales.
- Investigacion sobre alineacion y seguridad: comparar el comportamiento de una variante "uncensored" frente al Qwen3.5-2B original permite estudiar el efecto de los ajustes de rechazo en tareas sensibles.
- Generacion de texto en entornos con VRAM limitada: util para aplicaciones de resumen, reescritura o generacion creativa en GPUs de gama media con ExLlamaV3 como backend.
- Pruebas de rendimiento de ExLlamaV3: el formato EXL3 esta optimizado para inferencia en GPU NVIDIA; este checkpoint sirve para evaluar latencia y throughput de kernels EXL3 en modelos 2B.
- Entornos aislados sin acceso a API: al ser un modelo local con licencia Apache 2.0, puede desplegarse en servidores internos o air-gapped, siempre que se acepte la condicion gated en Hugging Face.
- Experimentos de destilacion o analisis de representaciones: un checkpoint de 1,35B en 5 bits facilita inspeccionar pesos y activaciones en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,7 GB de pesos en EXL3 5.0 bpw; en inferencia se anade la cache KV, por lo que una estimacion prudente ronda los 3-4 GB para contextos cortos y crece con la longitud de contexto (dato exacto no disponible).
- GPUs recomendadas: GPUs NVIDIA con soporte de ExLlamaV3 (arquitecturas Ampere, Ada y Hopper). Una RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 pueden ejecutarlo sobradamente; las A100 y H100 son validas pero desproporcionadas para un modelo de 2B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA con >=4-6 GB de VRAM, siempre que el backend ExLlamaV3 soporte la arquitectura concreta.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato), y via TabbyAPI u otros servidores compatibles con exllamav3. vLLM, llama.cpp y Ollama no soportan EXL3 de forma nativa (no disponible confirmacion en la informacion proporcionada).
- Latencia y throughput: no disponibles; no se publican mediciones en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-EXL3-5.0bpw | 1.349.063.488 | No disponible | EXL3 5.0 bpw | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-2B | ~2B (etiquetado) | No disponible | Pesos completos (FP/BF16) | Apache 2.0 | Publico |
| Otros modelos 2B cuantizados (p. ej. variantes GGUF de Qwen) | ~2B | No disponible | GGUF Q4_K_M / Q5_K_M (4-5 bits) | Apache 2.0 | Publico (no verificado en esta busqueda) |

No se dispone de datos de benchmarks ni de informacion sobre otros modelos comparables dentro de la informacion suministrada.

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste pretende eliminar rechazos del modelo base, lo que puede incrementar la probabilidad de contenido inapropiado, incorrecto o dañino y reduce la utilidad en despliegues de produccion sin filtros adicionales.
- Alucinacion: al ser una cuantizacion de un modelo de 2B, cabe esperar una mayor propension a fabricar datos frente a modelos mayores, especialmente en tareas factuales.
- Cuantizacion a 5 bits (EXL3): introduce perdida de precision respecto al checkpoint en FP/BF16; el impacto exacto en calidad no esta documentado en el repositorio.
- Idiomas: no se han declarado idiomas soportados; no se puede confirmar el rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del repositorio gated y de la licencia del modelo base Qwen3.5-2B.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatizacion de pipelines de descarga.
- Disponibilidad de software: el formato EXL3 depende de ExLlamaV3; si el backend no actualiza su soporte, el modelo puede quedar inutilizable en otros frameworks.
- Repositorio reciente y sin traccion (0 descargas, 0 likes en el momento del analisis): no hay retroalimentacion de la comunidad que valide su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de ExLlamaV3 (backend de inferencia; enlace no proporcionado en la busqueda, no disponible)
