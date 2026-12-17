# staccs/Qwen3.5-0.8B-HoloIO-Specialists-v3

## Resumen

Qwen3.5-0.8B-HoloIO-Specialists-v3 es una coleccion de 18 adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario staccs bajo el formato propietario HoloIO MultiLoRA. Cada adaptador corresponde a una categoria tematica de hfindex (entre ellas language-fix, dialogue-care y marketing-seo) y se distribuye como un archivo `adapter.safetensors` acompanado de un `manifest.json` con hiperparametros, metricas de evaluacion y hash SHA-256 del adaptador.

El entrenamiento empleo LoRA de rango 8 y alpha 16 durante 220 pasos, con un conjunto de 260 ejemplos de entrenamiento y 60 de evaluacion, ejecutado en CPU con 64 hilos. Segun la model card, 16 de las 18 categorias mejoraron respecto al modelo base; legal y dialogue-care ya partian de 1.00 y no sufrieron regresion. Las categorias nuevas reportadas son language-fix (0.80 a 1.00), dialogue-care (1.00 a 1.00) y marketing-seo (0.80 a 1.00).

El modelo es relevante como ejemplo de especializacion ligera mediante MultiLoRA sobre un modelo pequeno de 0.8B parametros, con despliegue en linea a traves de un endpoint RPC propio. No obstante, la informacion publica es muy escasa: no se detallan los datos de entrenamiento, los idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8, alpha 16) sobre Qwen/Qwen3.5-0.8B; formato HoloIO MultiLoRA |
| Parametros totales | No disponible (modelo base de 0.8B; parametros del adaptador no especificados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un `adapter.safetensors` por categoria, con `manifest.json` asociado) |

## Arquitectura y entrenamiento

La publicacion consiste en 18 adaptadores LoRA independientes, uno por categoria de hfindex, entrenados sobre el modelo base Qwen/Qwen3.5-0.8B. Cada adaptador usa rango 8 y alpha 16, y se entreno durante 220 pasos con 260 ejemplos de entrenamiento y 60 de evaluacion, en CPU con 64 hilos. El formato de empaquetado es HoloIO MultiLoRA, con un manifiesto por categoria que registra modulos, hiperparametros, metricas `eval_base`/`eval_after` y el SHA-256 del adaptador. El resumen completo se encuentra en `specialist_v3_summary.json`.

No se especifica la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base Qwen3.5-0.8B en la informacion disponible. La innovacion principal es el uso de MultiLoRA para servir multiples especialistas sobre un mismo modelo base, con verificacion de conformidad registrada en `results/specialist_v3_conformance.json` (todas las comprobaciones marcadas como verdaderas).

## Capacidades

- Generacion de texto especializada por categoria: 18 adaptadores tematicos de hfindex, incluyendo language-fix, dialogue-care, marketing-seo y legal.
- Correccion de idioma (language-fix): mejora reportada de 0.80 a 1.00 en la metrica de evaluacion interna.
- Conversacion y atencion al cliente (dialogue-care): mantiene 1.00 sin regresion.
- Marketing y SEO (marketing-seo): mejora reportada de 0.80 a 1.00.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Correccion y normalizacion de texto en castellano: el adaptador language-fix puede aplicarse sobre el modelo base para corregir errores gramaticales y de estilo en contenidos generados, aprovechando la mejora de 0.80 a 1.00 reportada en la evaluacion interna.
- Atencion al cliente automatizada: el adaptador dialogue-care mantiene una puntuacion de 1.00 en conversaciones multi-turno, adecuado para gestionar dialogos de soporte con un modelo de 0.8B desplegable en hardware modesto.
- Generacion de contenido SEO: el adaptador marketing-seo puede emplearse para redactar titulos, meta descripciones y textos optimizados para buscadores, con la mejora de 0.80 a 1.00 reportada.
- Clasificacion y enrutamiento tematico: los 18 adaptadores permiten construir un sistema de enrutamiento por categoria que seleccione el especialista adecuado segun la consulta del usuario.
- Prototipado de asistentes especializados en entornos con recursos limitados: al ser adaptadores LoRA sobre un modelo de 0.8B, es posible servir varios especialistas en una sola GPU consumer mediante carga dinamica de adaptadores.
- Evaluacion de pipelines MultiLoRA: el repositorio incluye manifiestos con metricas `eval_base`/`eval_after` y un archivo de conformidad, util para validar infraestructura de despliegue de adaptadores multiples antes de pasar a modelos mayores.
- Integracion en servicios RPC: la model card indica que los adaptadores se sirven en un endpoint RPC propio (`https://rpc.holosol.xyz/holoio/ladder/specialist`), lo que permite consumirlos como servicio remoto en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de evaluacion por categoria:

| Categoria | eval_base | eval_after |
|---|---|---|
| language-fix | 0.80 | 1.00 |
| dialogue-care | 1.00 | 1.00 |
| marketing-seo | 0.80 | 1.00 |
| legal | 1.00 | 1.00 (sin regresion) |
| Resto de categorias (14) | No disponible | 16/18 mejoradas en total |

No se especifica la metrica exacta utilizada para estos valores ni el conjunto de evaluacion detallado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de adaptadores LoRA sobre un modelo base de 0.8B parametros, la huella es reducida y compatible con GPUs consumer, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamano del modelo base (0.8B), pero no confirmada en la informacion proporcionada.
- Opciones de despliegue: el autor indica despliegue mediante un endpoint RPC propio (`https://rpc.holosol.xyz/holoio/ladder/specialist`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- El entrenamiento se realizo en CPU con 64 hilos, lo que sugiere que la carga de entrenamiento de los adaptadores es ligera.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas de la misma categoria. La informacion proporcionada no incluye benchmarks estandar ni especificaciones detalladas del modelo base Qwen3.5-0.8B, por lo que no es posible establecer una comparativa rigurosa con otros modelos de 0.8B parametros o con otras colecciones MultiLoRA.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-HoloIO-Specialists-v3 | 0.8B (base) + 18 adaptadores LoRA | No disponible | Apache-2.0 | Hugging Face (repo de 0.3 GB) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de 0.8B parametros, el riesgo de alucinacion puede ser relevante en tareas abiertas.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la ausencia de datos sobre idiomas impide confirmar el soporte multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen3.5-0.8B de forma independiente.
- Formato propietario: el empaquetado HoloIO MultiLoRA y la libreria `custom` no son estandar; la integracion con frameworks habituales (transformers, vLLM, llama.cpp) no esta documentada.
- Metricas internas: los valores de evaluacion (0.80, 1.00) provienen de un conjunto propio de 60 ejemplos y no equivalen a benchmarks publicos; su generalizacion es incierta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Fecha de creacion y actualizacion (diciembre de 2026): verificar que la informacion siga vigente antes de adoptar el modelo en produccion.
- Despliegue dependiente de infraestructura del autor: el endpoint RPC indicado es externo y no se garantiza su disponibilidad ni su politica de privacidad.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Endpoint RPC de servicio: https://rpc.holosol.xyz/holoio/ladder/specialist
- Archivos de referencia citados en la model card: `specialist_v3_summary.json`, `results/specialist_v3_conformance.json` (disponibles en el repositorio de Hugging Face)
