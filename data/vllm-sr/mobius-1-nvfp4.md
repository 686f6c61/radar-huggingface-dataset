# vllm-sr/mobius-1-NVFP4

## Resumen

MOBIUS-1 NVFP4 (`vllm-sr/mobius-1-NVFP4`) es la version cuantizada en 4 bits del modelo MOBIUS-1 (aproximadamente 30B) de vllm-sr, denominado por sus autores como un "modelo fundacional de decisiones" (foundation decision model). A diferencia de un modelo generativo convencional, no produce texto libre: lee una entrada una sola vez (texto, JSON, imagen, video o PDF) y responde hasta 4.096 preguntas simultaneas devolviendo, para cada una, la etiqueta elegida y su probabilidad.

La arquitectura combina un modelo de lenguaje de 26,51B con una torre de vision y un readout de apenas 1,7M parametros que sustituye a la cabeza LM clasica. El sistema es extensible mediante modulos (extraccion de campos, etiquetado de spans, verificacion de alucinaciones, relaciones, deteccion de objetos y seguimiento en video), cada uno con su adaptador y cabezas.

Es relevante ahora porque propone un paradigma alternativo a la generacion autoregresiva para tareas de clasificacion, enrutado, guardrails y grounding en RAG, y porque esta version NVFP4 reduce los pesos del modelo de lenguaje a 16,9 GB, lo que permite desplegarlo en una sola GPU NVIDIA Blackwell (medido en GB200) con unos 24,5 GiB de VRAM en pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision, adaptador y readout de decision (1,7M parametros) en lugar de cabeza LM |
| Parametros totales | ~28,4B con la torre de vision (LLM de 26,51B); nombrado 30B por su modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 posiciones para la entrada y la pregunta mas larga |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones FP4 en grupos de 16 con escalas FP8; pesos GPTQ, `nvfp4-pack-quantized`); el proyecto ofrece tambien BF16, FP8 e INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ); `custom_code` |

## Arquitectura y entrenamiento

El modelo se apoya en un LLM de 26,51B parametros al que se anaden una torre de vision con su adaptador y un readout de 1,7M parametros que sustituye a la cabeza LM. Sobre el nucleo congelado se enchufan extensiones (Extract, Span, Verify, Relation, Box, Track), cada una con aproximadamente 0,1B de parametros (la de Relation ronda los 0,3B). La cuantizacion NVFP4 afecta a 416 proyecciones del decodificador; quedan sin cuantizar los embeddings de tokens, todas las normalizaciones, el readout FP32 y los modulos de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco documenta innovaciones de inferencia como decodificacion especulativa o atencion linear; el rasgo distintivo es el mecanismo de lectura unica con hasta 4.096 preguntas por peticion y probabilidades explicitas por cada opcion.

## Capacidades

- Clasificacion zero-shot de tipo eleccion multiple: hasta 255 opciones por pregunta, con probabilidad de cada opcion.
- Preguntas de si/no y puntuacion sobre escalas de hasta 10 niveles, devolviendo la etiqueta, el nivel esperado y la distribucion de probabilidades.
- Extraccion de campos normalizados (texto, numero o fecha) con su posicion y probabilidad.
- Etiquetado de spans (token classification) para cada mencion de una etiqueta indicada.
- Verificacion de afirmaciones contra su fuente (deteccion de alucinaciones), senalando las palabras no respaldadas.
- Extraccion de relaciones entre entidades dentro de un catalogo de 96 tipos.
- Deteccion de objetos (Box) en imagenes y seguimiento (Track) en videos.
- Entradas multimodales: texto o JSON, imagenes de hasta 1,6 megapixeles (hasta 64 por peticion), videos de hasta 10 minutos y PDFs de hasta 50 paginas (texto y capa de imagen).
- Hasta 4.096 preguntas por peticion con el runtime vLLM-SR, sin generacion de texto.
- Aplicable a deteccion de PII, moderacion de contenido, evaluacion automatica y senales de recompensa.

## Casos de uso

- Guardrails y moderacion de contenido: por ejemplo, comprobar si un texto cumple politicas de uso mediante preguntas de si/no o escalas de riesgo, obteniendo la probabilidad de cada categoria sin costes de generacion libre.
- Grounding en RAG y deteccion de alucinaciones: dado un documento fuente y una respuesta candidata, la extension Verify indica si la afirmacion esta respaldada y marca las palabras no soportadas, util para filtrar respuestas antes de mostrarlas.
- Enrutado de modelos y agentes: con las preguntas de eleccion multiple, un enrutador puede decidir que modelo o herramienta atender a una consulta y exponer la confianza de la decision para aplicar umbrales.
- Extraccion documental (document AI): procesar PDFs de hasta 50 paginas con las extensiones Extract y Span para recuperar campos como importes o fechas normalizados, junto con su ubicacion y probabilidad.
- Cumplimiento y privacidad: detectar datos personales (PII) con Span o Yes/No, y construir grafos de conocimiento con Relation sobre noticias o contratos.
- Vision y video: localizar objetos descritos en imagenes (Box) y seguirlos en videos de hasta 10 minutos (Track), por ejemplo para analisis de videos de vigilancia o catalogacion de contenido audiovisual.
- Evaluacion automatica de modelos: usar las preguntas de puntuacion para asignar niveles de calidad o utilidad a respuestas generadas, sirviendo como senal de recompensa en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell con compute capability 10.0 o superior (medido en GB200); la cuantizacion NVFP4 W4A4 no es ejecutable en generaciones anteriores.
- Pesos del modelo de lenguaje en NVFP4: 16,9 GB; descarga total con los modulos de vision: 20,7 GB.
- VRAM en pico con los seis modulos cargados y una peticion a la vez: 24,5 GiB en peticiones tipicas de texto.
- No cabe en GPU de consumo actuales por el requisito de Blackwell; los modelos BF16, FP8 e INT4 del proyecto son alternativas para otros entornos.
- Despliegue con el runtime vLLM-SR (hasta 4.096 preguntas por peticion); la model card no documenta soporte de llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vllm-sr/mobius-1-NVFP4 (este) | ~28,4B (~30B nominales) | 65.536 posiciones | NVFP4, BF16, FP8, INT4 | Apache-2.0 | Hugging Face, Space, API gratuita |
| vllm-sr/mobius-1 (base BF16) | ~28,4B | 65.536 posiciones | BF16 | Apache-2.0 | Hugging Face |
| vllm-sr/mobius-1-FP8 | ~28,4B | 65.536 posiciones | FP8 | Apache-2.0 | Hugging Face |
| vllm-sr/mobius-1-INT4 | ~28,4B | 65.536 posiciones | INT4 | Apache-2.0 | Hugging Face |

No se dispone de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell (compute capability 10.0+); no puede ejecutarse en A100, H100 ni GPU de consumo RTX.
- Es un modelo de decision, no generativo: no produce texto libre, por lo que no sirve como sustituto de un LLM conversacional.
- Las preguntas cuentan con probabilidades explicitas, pero la calibracion de esas probabilidades no esta documentada; conviene validar los umbrales en produccion.
- Idiomas soportados no disponibles: la cobertura multilingue es incierta y debe probarse empiricamente.
- No hay benchmarks publicados en la informacion disponible, lo que impide estimar su calidad frente a alternativas.
- La model card se trunca y no detalla sesgos conocidos ni restricciones adicionales; la licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la ficha del modelo base.
- La cuantizacion NVFP4 puede degradar precision frente a la version BF16 en tareas sensible a margenes estrechos.

## Enlaces

- Hugging Face (esta variante NVFP4): https://huggingface.co/vllm-sr/mobius-1-NVFP4
- Modelo base completo (tarjeta principal): https://huggingface.co/vllm-sr/mobius-1
- Version BF16: https://huggingface.co/vllm-sr/mobius-1
- Version FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Version INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
- Space de demostracion: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
