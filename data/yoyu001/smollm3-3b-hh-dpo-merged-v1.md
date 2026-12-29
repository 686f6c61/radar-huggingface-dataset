# yoyu001/smollm3-3b-hh-dpo-merged-v1

## Resumen

smollm3-3b-hh-dpo-merged-v1 es un ajuste fino mediante DPO de SmolLM3-3B, el modelo de 3.000 millones de parametros de HuggingFaceTB. Lo publica el usuario yoyu001 como material didactico para la unidad 2 del programa smol-course de Hugging Face, y su proposito es demostrar un flujo completo de alineacion: entrenamiento con QLoRA sobre 3.000 pares de preferencia del dataset Anthropic/hh-rlhf, fusion del adaptador con los pesos base y publicacion del modelo resultante.

El resultado es un checkpoint de conversacion en formato transformers (safetensors) que conserva la arquitectura y el tamano del modelo base, pero con el comportamiento de estilo y preferencias desplazado hacia las respuestas de hh-rlhf. La relevancia es principalmente practica y educativa: ofrece un ejemplo reproducible y ligero (un adaptador LoRA sobre un modelo de 3B) de como aplicar DPO con TRL sin infraestructura de gran escala.

El modelo se publica bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional. No se dispone de datos sobre idiomas soportados ni de especificaciones detalladas de contexto en la informacion proporcionada; se remite a las caracteristicas del modelo base SmolLM3-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 3B (denominacion del modelo base: HuggingFaceTB/SmolLM3-3B); recuento de parametros sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (documentada en el modelo base, no en esta ficha) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se guardan en fp16 (fusion en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B y se alinea con DPO (Direct Preference Optimization) usando la libreria TRL sobre 3.000 pares de preferencia extraidos de Anthropic/hh-rlhf. El entrenamiento se realizo con QLoRA, es decir, un adaptador de baja rango cuantizado (identificado como yoyu001/smollm3-3b-hh-dpo-qlora-v1), que posteriormente se fusiono con los pesos base en precision fp32 y se exporto en fp16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset mas alla de los 3.000 pares citados, hiperparametros de DPO, ni si se aplicaron tecnicas adicionales como RLHF o SFT previo. La unica innovacion tecnica documentada es el propio procedimiento de fusion y publicacion, orientado a la ensenanza en la unidad 2 de smol-course.

## Capacidades

- Generacion de texto conversacional, con respuestas ajustadas al estilo de preferencias de Anthropic/hh-rlhf.
- Razonamiento y conocimiento general disponibles a traves del modelo base; no se documentan capacidades especificas adicionales en esta ficha.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidad especial: es un modelo de alineacion por DPO; no se menciona modo de razonamiento tipo etiquetas think ni capacidades de vision o audio.

## Casos de uso

- Prototipado de chatbots conversacionales: el modelo puede usarse como punto de partida para integrar un asistente de chat en aplicaciones de bajo coste, dado su tamano de 3B y su licencia Apache 2.0.
- Educacion y formacion en alineacion: sirve como ejemplo reproducible para ensenar el flujo QLoRA + DPO + fusion de pesos en cursos y talleres (es su proposito declarado en smol-course).
- Evaluacion comparativa de tecnicas de alineacion: permite comparar directamente contra SmolLM3-3B base resultados en TruthfulQA, HellaSwag y ARC-Challenge, al haber publicado metricas de ambos.
- Generacion de respuestas en entornos de investigacion sobre preferencias: adecuado para experimentos de estilo y utilidad percibida con datasets de preferencia en una GPU de consumo.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en fp16, puede servirse en pipelines de transformers o cuantizarse para entornos de inferencia modestos, siempre que se verifiquen las limitaciones de licencia y calidad.
- Base para continuar el ajuste: el adaptador QLoRA original (yoyu001/smollm3-3b-hh-dpo-qlora-v1) y este modelo fusionado permiten seguir experimentando con datasets de preferencia adicionales sin partir de cero.

## Benchmarks y rendimiento

Datos publicados en la model card (zero-shot, lighteval 0.13.0, prompts en texto plano, fp16):

| Benchmark | Base (SmolLM3-3B) | DPO (este modelo) |
|---|---|---|
| TruthfulQA mc1 | 37.7 | 38.1 |
| TruthfulQA mc2 | 53.9 | 54.2 |
| HellaSwag | 67.9 | 68.4 |
| ARC-Challenge | 50.5 | 50.8 |

Las mejoras son pequenas (entre +0,3 y +0,5 puntos) en los cuatro benchmarks reportados. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no proporcionada por el autor. Como referencia general, un modelo de 3B en fp16 suele requerir del orden de 6-8 GB de VRAM para inferencia, pero esta cifra no esta verificada en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Ajuste en GPU de consumo: no confirmado por el autor; el entrenamiento original con QLoRA sugiere viabilidad en GPU de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: compatible con transformers (pipeline text-generation); otras herramientas como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yoyu001/smollm3-3b-hh-dpo-merged-v1 | 3B (denominacion; sin verificar) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes a la fecha) |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | Documentada en su model card | Apache 2.0 | Hugging Face |
| yoyu001/smollm3-3b-hh-dpo-qlora-v1 (adaptador) | Adaptador LoRA (no fusionado) | Depende del base | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre Anthropic/hh-rlhf con solo 3.000 pares, el ajuste puede sobrerrepresentar patrones de estilo de esos datos.
- Riesgo de alucinacion: no evaluado especificamente; las mejoras en TruthfulQA son marginales (37.7 a 38.1 en mc1).
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada; hereda las del modelo base SmolLM3-3B.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia; el autor no incluye avisos adicionales.
- Caveats para produccion: modelo sin descargas ni likes en el momento de la ficha; sin documentacion de hiperparametros, evaluacion fuera de los cuatro benchmarks reportados ni pruebas de robustez; recuento de parametros sin verificar por el autor; uso previsto principalmente educativo.
- El contenido de la model card es material de referencia; no se han aportado datos adicionales sobre seguridad o filtros de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoyu001/smollm3-3b-hh-dpo-merged-v1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de codigo del autor: https://github.com/YOYU001/smollm3-3b-hh-dpo
- Adaptador QLoRA: https://huggingface.co/yoyu001/smollm3-3b-hh-dpo-qlora-v1
- Dataset utilizado: https://huggingface.co/datasets/Anthropic/hh-rlhf
