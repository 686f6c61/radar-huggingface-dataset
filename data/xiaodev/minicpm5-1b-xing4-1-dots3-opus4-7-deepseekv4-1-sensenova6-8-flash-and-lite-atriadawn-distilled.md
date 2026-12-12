# XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled

## Resumen

MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled es un ajuste fino por destilacion offline del modelo base openbmb/MiniCPM5-1B, publicado por el usuario XiaoDev en Hugging Face. El objetivo declarado es dotar a un modelo de 1.080 millones de parametros de capacidades de razonamiento (cadenas de pensamiento) que no poseia el modelo base, mediante la imitacion de trazas de razonamiento generadas por modelos mayores.

La receta combina dos ramas de destilacion supervisada (SFT offline) entrenadas por separado sobre conjuntos de cadenas de pensamiento distintos: una sobre 8.124 trazas de razonamiento de Claude Opus 4.7 y otra sobre 6.384 trazas del conjunto RDG (HanReason Mosaic). Los dos conjuntos de pesos resultantes se interpolan con una fusion 88/12 y se integran en el modelo base. El autor reporta una mejora de +6,12 puntos porcentuales en MMLU-ProX-Lite-zh (de 24,32 % a 30,44 %).

Es relevante como ejemplo de destilacion de razonamiento a escala muy reducida y por las optimizaciones de inferencia documentadas (recorte de prefijo KV por buckets, CUDA Graphs, verificacion especulativa adaptativa, fusion Triton de RoPE y escritura KV), que triplican el throughput en una GPU de consumo. No obstante, el propio autor advierte que el 30 % de acierto en examenes profesionales no es una precision fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de MiniCPM5-1B; detalles internos no disponibles) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la evaluacion usa un presupuesto de 1.024 tokens de pensamiento; la demo de inferencia usa 8.192 de pensamiento + 2.048 de respuesta) |
| Tipos de cuantizacion | no disponible (repo con pesos safetensors, probablemente BF16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de MiniCPM5-1B (OpenBMB) y no introduce cambios estructurales: el trabajo es exclusivamente de ajuste fino por destilacion. El metodo es una destilacion offline por ramas con fusion posterior. La rama A se entrena con SFT sobre 8.124 trazas de razonamiento de Claude Opus 4.7 (pensamiento mas respuesta final). La rama B se entrena sobre 6.384 trazas CoT del conjunto RDG, extraidas de HanReason Mosaic 228K (227.762 registros chinos de pregunta-respuesta-CoT generados por seis modelos, muestreando 160 registros por dominio en 42 dominios). Los dos conjuntos de pesos resultantes se interpolan (fusion 88/12) y se integran en el modelo base.

No se documentan el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si hubo RLHF o DPO; la informacion disponible solo describe SFT sobre trazas. La innovacion tecnica destacable no esta en el modelo sino en el runtime de inferencia descrito en la model card: recorte de prefijo KV por buckets (la atencion lee solo hasta el extent comprometido), CUDA Graphs capturados por par (anchura de verificacion, extent), busqueda adaptativa de prefijos con verificacion en bloque (candidato que empieza en 4 tokens, duplica al aceptarse todo y se reduce a la mitad si se acepta menos de la mitad), KV estatico compartido entre capas con reutilizacion de grafos y prefill troceado en bloques de 512 tokens, y un kernel Triton fusionado de RoPE y escritura KV que preserva los redondeos BF16.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento con cadena de pensamiento (etiquetas think) destilado de trazas de modelos mayores.
- Resolucion de preguntas de conocimiento profesional y academico (evaluado en MMLU-ProX-Lite-zh).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad nativa; el modo de pensamiento permite cadenas internas, pero no se describe integracion con herramientas.
- Capacidades multilingues limitadas a zh y en segun los metadatos.
- Capacidades especiales: modo de pensamiento con presupuesto de tokens configurable (1.024 tokens en evaluacion; 8.192 + 2.048 en la demo de inferencia). Sin vision ni audio.

## Casos de uso

- Razonamiento ligero en dispositivos con recursos limitados: con 1.080 millones de parametros, el modelo cabe en GPUs de consumo (la model card lo prueba en una RTX 4060 Laptop) y puede ejecutar tareas de razonamiento corto en local sin depender de la nube.
- Procesamiento de preguntas de dominio en chino: el entrenamiento con HanReason Mosaic (42 dominios) lo hace util para responder consultas tecnicas o academicas en chino con una traza de razonamiento explicita.
- Prototipado de pipelines de destilacion: sirve como referencia reproducible de destilacion por ramas y fusion de pesos para investigadores que quieran replicar el metodo con otros modelos base.
- Evaluacion de tecnicas de decodificacion especulativa: las optimizaciones de runtime documentadas (verificacion en bloque, CUDA Graphs, recorte KV) son directamente reutilizables en otros modelos pequeños con llama-like.
- Generacion de explicaciones paso a paso para tutoria o documentacion tecnica: el formato de traza de pensamiento mas respuesta final permite obtener justificaciones intermedias en ingles y chino.
- Filtrado y anotacion de datos de razonamiento: puede emplearse como generador de cadenas CoT a bajo coste para preetiquetar corpus, dado su reducido coste de inferencia.
- Baseline de investigacion en eficiencia: util para comparar el impacto de la destilacion frente al modelo base en un mismo hardware y presupuesto de tokens.

## Benchmarks y rendimiento

| Benchmark | Modelo base (MiniCPM5-1B) | Este modelo | Diferencia |
|---|---:|---:|---:|
| MMLU-ProX-Lite-zh (588 preguntas, 0-shot, greedy, 1.024 tokens de pensamiento) | 143/588 (24,32 %) | 179/588 (30,44 %) | +6,12 pp |

Rendimiento de inferencia medido en RTX 4060 Laptop (chat en vivo, presupuesto 8.192 de pensamiento + 2.048 de respuesta):

| Configuracion | Tiempo de decodificacion | Throughput | Relativo |
|---|---:|---:|---:|
| Antes | 41,62 s | 32,70 TPS | 1,00x |
| Recorte de prefijo efectivo por buckets | 13,40 s | 101,55 TPS | 3,11x |
| Mas fusion pointwise en Triton | 11,94 s | 115,82 TPS | 3,49x (experimental) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en BF16 (tamano del repo) mas la cache KV; con cuantizacion a 8 bits cabria en torno a 1,1-1,3 GB y a 4 bits en torno a 0,6-0,7 GB (estimacion a partir del numero de parametros; no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; el autor valida una RTX 4060 Laptop. Para mayor throughput, A100 o H100 permiten procesar lotes mayores.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070 y superiores con BF16; en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente) y endpoints compatibles; llama.cpp, Ollama y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: 101,55 TPS en RTX 4060 Laptop con las optimizaciones de recorte de prefijo y CUDA Graphs; 115,82 TPS con la fusion Triton experimental; 32,70 TPS sin optimizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| MiniCPM5-1B-Xing4.1-...-Distilled (este modelo) | 1.080 M | no disponible | MMLU-ProX-Lite-zh 30,44 % | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-1B (base) | 1.080 M | no disponible | MMLU-ProX-Lite-zh 24,32 % | no disponible en la informacion | Hugging Face |
| Alternativas de ~1B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos frente al modelo base; no se han identificado en la informacion proporcionada otros modelos de tamano similar con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- Precision limitada: el propio autor advierte que el 30 % en examenes profesionales "no es una precision en la que confiar"; el modelo no es apto para tareas de alta exigencia sin verificacion humana.
- Riesgo de alucinacion: al ser un ajuste por destilacion de trazas de modelos mayores sobre un modelo de 1B, puede reproducir razonamientos plausibles pero incorrectos con alta confianza.
- Sesgos: los datos de entrenamiento son mayoritariamente chinos (HanReason Mosaic) y trazas de un modelo propietario (Opus 4.7); pueden transferirse sesgos de dominio e idioma.
- Limitacion de idioma: solo chino e ingles; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto: no se documenta la longitud maxima de contexto nativa; la evaluacion usa solo 1.024 tokens de pensamiento y la demo 8.192 + 2.048, por lo que el comportamiento en contextos muy largos no esta validado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (OpenBMB) y de los datasets de destilacion (el conjunto HanReason Mosaic es CC BY-SA 4.0, lo que puede imponer obligaciones de compartir-al-igual sobre obras derivadas).
- Madurez: 93 descargas y 0 likes en el momento de la consulta; es un experimento de un autor individual, sin validacion independiente ni soporte.
- Nomenclatura: el nombre del modelo es excesivamente largo y hace referencia a modelos que no forman parte del pipeline real (DeepSeekV4.1, SenseNova, AtriaDawn), lo que puede inducir a error sobre su composicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de trazas de Opus 4.7: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset HanReason Mosaic 228K: https://www.kaggle.com/datasets/xiaodev/hanreasonmosaic228k
- Benchmark MMLU-ProX-Lite: https://huggingface.co/datasets/li-lab/MMLU-ProX-Lite
