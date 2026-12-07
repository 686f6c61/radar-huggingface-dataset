# ngqtrung/video-hopchain-8b-standard-rl

## Resumen

Video-HopChain-8B-Standard-RL es un ajuste fino de Qwen3-VL-8B-Instruct desarrollado por Nguyen Quang Trung (y colaboradores) como parte del trabajo de investigacion Video-HopChain, centrado en razonamiento multi-salto sobre video. Este checkpoint concreto corresponde a la etapa 1 del pipeline: un entrenamiento con GRPO (RLVR) sobre una mezcla general de QA de video, sin datos del dataset Video-HopChain y sin el mecanismo Confidence-Gated Exploration (CGE) que define al modelo final. Es, por tanto, la fila "+ standard RL" de la Tabla 1 del paper y sirve como linea base y como punto de partida de las dos ejecuciones de segunda etapa.

El modelo conserva la arquitectura multimodal de Qwen3-VL-8B-Instruct (transformer vision-language con 8.767 millones de parametros en BF16) y anade un comportamiento de razonamiento estructurado: genera la cadena de pensamiento entre etiquetas think y deposita la respuesta final en un bloque answer con formato boxed. Su interes practico es doble: para investigadores, permite reproducir los resultados del paper y aislar la contribucion del RL estandar frente al RL con CGE; para desarrolladores, ofrece un modelo de video QA de 8B con licencia Apache 2.0 y mejoras medibles sobre la base en benchmarks como Video-MME o Video-Holmes.

La relevancia actual radica en que el razonamiento multi-salto sobre video (preguntas que requieren encadenar evidencia de varios momentos o entidades del video) sigue siendo un punto debil de los VLM, y este checkpoint documenta con detalle el efecto de un RL estandar antes de introducir datos y exploracion especificos de la tarea. El contexto de evaluacion es amplio: 33.792 tokens y hasta 100 frames por video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL), multimodal image/video-text-to-text |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 33.792 tokens en evaluacion; maxima del modelo base no especificada en la informacion disponible |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagenes y video junto con texto y genera respuestas en lenguaje natural. Sobre esa base se aplica un ajuste con GRPO (Group Relative Policy Optimization), una variante de RLVR (RL con verificacion programatica de recompensas), sobre una mezcla de 105.993 filas de QA general de video: LLaVA-Video (72.421), STAR (11.455), CLEVRER (8.220), NExT-QA (7.549) y PerceptionTest (6.348). El entrenamiento se realiza a 24 frames por video.

Este checkpoint no vio datos de Video-HopChain ni empleo Confidence-Gated Exploration (CGE); esa es precisamente la diferencia con el modelo final Video-HopChain-8B, que parte de aqui para una segunda etapa. La innovacion tecnica documentada en el trabajo es el CGE, ausente en este checkpoint, y el formato de razonamiento estructurado (cadena de pensamiento entre etiquetas think y respuesta final en un bloque answer con boxed) que el modelo aprende a producir durante el RL. Los pesos se distribuyen en BF16 y el entrenamiento se realizo con la libreria transformers.

## Capacidades

- Razonamiento sobre video: responde preguntas sobre contenido audiovisual, incluyendo preguntas que requieren encadenar evidencia de varios momentos del video (multi-hop), aunque sin el entrenamiento especifico del modelo final.
- Razonamiento estructurado: genera cadena de pensamiento entre etiquetas think y respuesta final en formato answer con boxed, tal como se entreno.
- Comprension de imagen y texto: hereda las capacidades image-text-to-text de Qwen3-VL-8B-Instruct.
- Procesamiento de videos largos en la evaluacion: hasta 100 frames por video con 33.792 tokens de contexto y hasta 16.384 tokens generados.
- Capacidades generales del modelo base (codigo, matematicas, conocimiento general) no verificadas de forma independiente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el razonamiento multi-salto se aborda a nivel de contenido de video, no de orquestacion de herramientas.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en razonamiento de video: usar este checkpoint como linea base reproducible de la Tabla 1 del paper para aislar el efecto del RL estandar frente al RL con CGE y frente al modelo base.
- Punto de partida para ajustes de segunda etapa: el autor lo indica explicitamente como inicio de ambas ejecuciones de segunda etapa, incluido el entrenamiento que produce Video-HopChain-8B.
- Analisis de video para control de calidad o inspeccion: formular preguntas sobre secuencias grabadas (por ejemplo, verificar pasos de un proceso en una linea de produccion) aprovechando el contexto de 33.792 tokens y el muestreo de hasta 100 frames.
- Descripcion y resumen de contenido audiovisual: generar resumenes y respuestas detalladas sobre videos de formato largo, con razonamiento explicito que facilita la auditoria de la respuesta.
- Evaluacion comparativa de VLM: emplearlo como referencia en pipelines de evaluacion con lmms-eval sobre Video-MME, PerceptionComp, Video-MMMU, Video-Holmes, VCRBench, MMR-V, LongVideo-Reason y VRBench.
- Prototipado de asistentes sobre video en investigacion academica: al tener licencia Apache 2.0 y pesos en safetensors, se integra en entornos de experimentacion con transformers sin restricciones de uso comercial.
- Generacion de datos sinteticos de QA de video: usar el modelo para producir pares pregunta-respuesta con razonamiento sobre clips, utiles para aumentar datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados en porcentaje, evaluados con lmms-eval a 100 frames por video, con un maximo de 501.760 pixeles por frame, contexto de 33.792 tokens y hasta 16.384 tokens generados. "In-domain" es el split retenido de 1.000 preguntas de Video-HopChain. VCRBench se reporta en su subconjunto de opcion multiple.

| Modelo | Video-MME | PerceptionComp | Video-MMMU | Video-Holmes | VCRBench | MMR-V | LongVideo-Reason | VRBench | media | in-domain |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct | 64,0 | 28,1 | 63,5 | 40,7 | 32,0 | 42,7 | 72,6 | 74,7 | 52,3 | 13,4 |
| Este modelo (+ standard RL) | 65,8 | 34,3 | 63,0 | 47,4 | 35,9 | 43,4 | 76,1 | 77,6 | 55,4 | 13,4 |
| Video-HopChain-8B (final) | 69,2 | 37,4 | 67,5 | 48,6 | 44,9 | 46,6 | 78,9 | 81,0 | 59,3 | 23,2 |

El RL estandar aporta una mejora media de 3,1 puntos sobre el modelo base (55,4 frente a 52,3), con incrementos notables en PerceptionComp (+6,2), Video-Holmes (+6,7) y LongVideo-Reason (+3,5), pero sin ganancia en el split in-domain (13,4 en ambos), que solo mejora con la segunda etapa y el CGE.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo para los pesos, mas memoria para el procesador visual, el cache KV y los frames de video; en la practica se recomienda un minimo de 24 GB y, para contextos largos (33.792 tokens) con muchos frames, 40-80 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion con contexto completo y 100 frames; RTX A6000 (48 GB) como opcion de gama profesional.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantizacion (por ejemplo, 8 bits) o con contextos y numero de frames reducidos; en BF16 completo no cabe con holgura. En tarjetas de 16 GB seria necesaria cuantizacion a 4-8 bits, no publicada oficialmente.
- Despliegue: transformers con Qwen3VLForConditionalGeneration y AutoProcessor (ruta documentada por el autor); vLLM, TGI, llama.cpp u Ollama no estan documentados en la informacion disponible para esta arquitectura concreta.
- Latencia y throughput: no disponibles. El coste dominante es el procesamiento de frames de video y la generacion de hasta 16.384 tokens de razonamiento por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en 8 benchmarks de video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Video-HopChain-8B-Standard-RL) | 8,77 B | 33.792 tokens en evaluacion | 55,4 | Apache 2.0 | Hugging Face (59 descargas) |
| Qwen3-VL-8B-Instruct | 8 B (clase) | no disponible | 52,3 | Apache 2.0 (segun modelo base) | Hugging Face |
| Video-HopChain-8B (final) | 8,77 B (clase) | 33.792 tokens en evaluacion | 59,3 | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3-VL-8B y sus derivados del paper, unicos modelos con datos verificables en la informacion proporcionada. No se dispone de resultados de benchmarks para otros VLM de tamano similar en este contexto de evaluacion.

## Limitaciones y advertencias

- No incorpora datos de Video-HopChain ni el mecanismo Confidence-Gated Exploration, por lo que rinde claramente peor que el modelo final en preguntas multi-salto (13,4 frente a 23,2 en in-domain).
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen3-VL hereda los sesgos del corpus de entrenamiento del modelo base, no evaluados aqui.
- Alucinacion: el modelo genera cadenas de razonamiento largas (hasta 16.384 tokens) y respuestas en formato boxed; no hay evaluacion de fidelidad de la evidencia citada respecto a los frames del video.
- Formato de salida: requiere el mismo system prompt usado en entrenamiento (disponible en las filas del dataset) para producir correctamente las etiquetas think y el bloque answer; usarlo con otro prompt puede degradar el formato.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct y de los datasets de entrenamiento (LLaVA-Video, STAR, CLEVRER, NExT-QA, PerceptionTest) antes de un despliegue productivo.
- Madurez: 59 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigacion, no un modelo orientado a produccion.
- Coste de inferencia: el contexto de 33.792 tokens y los 100 frames de evaluacion implican requisitos de memoria elevados que limitan su uso en GPU de consumo sin cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/video-hopchain-8b-standard-rl
- Modelo final: https://huggingface.co/ngqtrung/Video-HopChain-8B
- Dataset: https://huggingface.co/datasets/ngqtrung/Video-HopChain
- Paper (arXiv): https://arxiv.org/abs/2609.25773
- Pagina del proyecto: https://ngquangtrung57.github.io/video-hopchain-page/
- Codigo: https://github.com/ngquangtrung57/video-hopchain
- Coleccion: https://huggingface.co/collections/ngqtrung/video-hopchain
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
