# vllm-sr/mobius-1-INT4

## Resumen

MOBIUS-1-INT4 es la version cuantizada a 4 bits de MOBIUS-1, un modelo fundacional de decisiones ("decision model") multimodal de 30B nominales publicado por vllm-sr bajo licencia Apache-2.0. A diferencia de los LLM generativos, no produce texto: lee una entrada (texto o JSON, imagen, video de hasta 10 minutos o PDF de hasta 50 paginas) una sola vez y responde simultaneamente hasta 4.096 preguntas, cada una con su probabilidad asociada.

La arquitectura se basa en un transformer con torre de vision y una cabeza de lectura (readout) de 1,7M de parametros que sustituye a la LM head; el modelo completo ronda los 28,4B de parametros (26,51B solo el modelo de lenguaje). La cuantizacion INT4 W4A16 en grupos de 128 (GPTQ) reduce los pesos del modelo de lenguaje a 15,7 GB y el pico de VRAM a 20,7-26,0 GiB por peticion.

Es relevante porque elimina la generacion autoregresiva y el parseo de salidas en tareas de clasificacion, extraccion, verificacion, deteccion de relaciones, deteccion de objetos y tracking, lo que lo orienta a guardrails, routing de modelos, evaluacion automatica, grounding para RAG y document intelligence. La version de diciembre de 2026 es la variante INT4 del modelo base, con el runtime vLLM-SR y una API gratuita disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision y adaptador, mas readout de 1,7M de parametros en lugar de LM head |
| Parametros totales | ~28,4B (26,51B modelo de lenguaje + torre de vision + adaptador + readout); nombrado 30B segun su base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 posiciones (entrada y pregunta mas larga); hasta 1,6 megapixeles por imagen, hasta 64 imagenes por peticion |
| Tipos de cuantizacion | INT4 W4A16 (GPTQ), grupos de 128, simetrico, activaciones en BF16; 416 proyecciones del decoder cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), custom_code |

## Arquitectura y entrenamiento

MOBIUS-1 emplea un transformer multimodal en el que la torre de vision y su adaptador procesan imagenes, fotogramas de video y paginas de PDF (estas ultimas junto con su capa de texto). En lugar de una LM head, el modelo incorpora un readout de 1,7M de parametros que produce distribuciones de probabilidad sobre preguntas planteadas en lenguaje natural: opciones multiples (hasta 255), si/no, niveles de puntuacion (hasta 10) y, mediante extensiones, extraccion de campos, spans, verificacion de respaldo, relaciones entre entidades (96 tipos), cajas delimitadoras y tracking en video.

Cada extension anade unos 0,1B de parametros (la de relaciones unos 0,3B) con su propio adaptador y cabezas, sin alterar las respuestas del nucleo congelado. En esta version INT4, las 416 proyecciones del decoder estan cuantizadas en grupos de 128 (simetrico, GPTQ, activaciones BF16), mientras que los embeddings, las normalizaciones, el readout en FP32 y los modulos de vision permanecen sin cuantizar. No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Decisiones zero-shot en lenguaje natural sin fine-tuning ni plantillas de prompt: eleccion (hasta 255 opciones), si/no y puntuacion (hasta 10 niveles).
- Extraccion de campos normalizados (texto, numero, fecha) con posicion y probabilidad.
- Etiquetado de spans (token classification) para todo tipo de menciones de las etiquetas indicadas.
- Verificacion de respuestas contra su fuente, devolviendo las palabras no respaldadas (util para deteccion de alucinaciones).
- Extraccion de relaciones entre dos entidades, con 96 tipos de relacion disponibles.
- Deteccion de objetos mediante cajas delimitadoras descritas en texto y tracking a traves de video.
- Entradas multimodales: texto o JSON, imagenes (hasta 1,6 MP, hasta 64 por peticion), video (hasta 10 minutos) y PDF (hasta 50 paginas).
- Hasta 4.096 preguntas por peticion con el runtime vLLM-SR; hasta 128 por llamada a `model.decide()`.
- Sin generacion autoregresiva: las salidas son probabilidades sobre las preguntas, lo que evita parseo de texto.
- Casos etiquetados en la model card: PII detection, content-safety, hallucination-detection, information-extraction, relation-extraction.
- No hay datos explicitos sobre soporte de tool calling o agentes multi-paso; las etiquetas mencionan "agents and tool use" como ambito de aplicacion.

## Casos de uso

- Guardrails de contenido y seguridad: el modelo evalua con probabilidad si una entrada es segura, sensible o de riesgo mediante preguntas si/no y puntuacion de niveles, sin generar texto que pueda filtrarse.
- Deteccion de PII y cumplimiento normativo: extraccion de spans de datos personales (nombres, identificadores, direcciones) con posicion y confianza para automatizar redaccion o clasificacion en pipelines documentales.
- Verificacion de grounding para RAG: dada una respuesta y su contexto recuperado, el modelo Verify indica si esta respaldada y que palabras no lo estan, util como filtro previo a mostrar respuestas.
- Document intelligence de facturas y contratos: extraccion de campos normalizados (importes, fechas, clausulas) y relaciones entre entidades sobre PDFs de hasta 50 paginas, leyendo paginas como imagen junto con su capa de texto.
- Routing de modelos y evaluacion automatica: con hasta 4.096 preguntas por peticion, clasificacion de consultas por intencion, dificultad o dominio para dirigir trafico a distintos modelos, y puntuacion de calidad como recompensa o metrica.
- Analisis de video para vision por computador: seguimiento (Track) de objetos descritos en texto a lo largo de videos de hasta 10 minutos y localizacion (Box) en fotogramas, para indexado y busqueda visual.
- Construccion de grafos de conocimiento: extraccion de relaciones entre entidades con 96 tipos sobre texto o PDF para poblar grafos sin modelos generativos.
- Deteccion de alucinaciones en evaluacion de LLMs: comprobacion masiva de respuestas frente a fuentes en pipelines de QA o curvas de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona una seccion "Results" enlazada, pero los valores no aparecen en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: pesos del modelo de lenguaje 15,7 GB en INT4; descarga de 19,5 GB incluyendo modulos de vision; pico de GPU con pesos empaquetados y una peticion a la vez de 20,7 GiB en peticiones tipicas y 26,0 GiB en la peticion mas larga (62.812 tokens).
- GPU recomendadas: no disponible en detalle; el modelo es compatible con endpoints, lo que sugiere despliegue en GPU de centro de datos con al menos ~26 GiB de VRAM.
- GPU de consumo: no disponible de forma explicita; con 20,7-26,0 GiB de pico, modelos como RTX 4090 (24 GB) quedarian en el limite o por debajo del requisito del caso mas largo.
- Despliegue: runtime vLLM-SR (mencionado en la card) y compatibilidad con transformers; llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobius-1-INT4 (este) | ~28,4B | 65.536 | Decisiones multimodales sin generacion | Apache-2.0 | HF (23,4 GB), API gratuita, Space |
| mobius-1 (BF16) | ~28,4B | 65.536 | Decisiones multimodales sin generacion | Apache-2.0 | HF |
| mobius-1-FP8 | ~28,4B | 65.536 | Decisiones multimodales sin generacion | Apache-2.0 | HF |

Otras alternativas de la misma categoria (modelos de decisiones zero-shot o VLM de clasificacion/extraction) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas abiertas; solo distribuciones de probabilidad sobre preguntas definidas de antemano.
- Sesgos conocidos: no disponibles; el modelo se entrena para puntuar probabilidades, que pueden heredar sesgos del dataset de entrenamiento no publicado.
- Riesgo de alucinacion: reducido por diseno al no generar texto, pero las probabilidades pueden estar mal calibradas en dominios fuera de distribucion.
- Idiomas soportados: no disponibles; no confirmado el rendimiento multilingue.
- Contexto: 65.536 posiciones para entrada y pregunta mas larga; videos limitados a 10 minutos, PDFs a 50 paginas, imagenes a 1,6 MP y 64 por peticion; 4.096 preguntas por peticion solo con el runtime vLLM-SR (128 con `model.decide()`).
- Licencia Apache-2.0: permite uso comercial, pero el modelo requiere `custom_code` y `compressed-tensors`, lo que anade dependencias al despliegue.
- Recuento de parametros sin verificar segun la propia metadata de Hugging Face; no inferir tamano de pesos ni VRAM a partir de ese dato.
- Pico de VRAM de 26,0 GiB en el caso mas largo puede superar GPUs de 24 GB; planificar en funcion del maximo de tokens por peticion.
- Estado del modelo: creado el 22 de diciembre de 2026 y actualizado el 25 de diciembre de 2026, con 208 descargas y 8 likes; historial limitado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vllm-sr/mobius-1-INT4
- Modelo base (BF16): https://huggingface.co/vllm-sr/mobius-1
- Version FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Space de demostracion: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
