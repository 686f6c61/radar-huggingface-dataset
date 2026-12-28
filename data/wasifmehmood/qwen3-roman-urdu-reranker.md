# WasifMehmood/qwen3-roman-urdu-reranker

## Resumen

WasifMehmood/qwen3-roman-urdu-reranker es un modelo de reordenamiento (reranker) para recuperacion de informacion en roman urdu, un fine-tuning mediante LoRA del modelo Qwen/Qwen3-Reranker-0.6B. El modelo se ha entrenado sobre 20.000 consultas en roman urdu derivadas de MS MARCO (80.000 pares: un positivo y tres negativos duros obtenidos mediante BM25 entre los 100 mejores candidatos). El checkpoint publicado en la raiz del repositorio es el modelo fusionado (merged) en bf16 correspondiente a la receta ajustada a la profundidad de validacion (seed 42), e incluye en la carpeta `adapters/` los siete adaptadores LoRA de las distintas ejecuciones.

El problema que resuelve es el reordenamiento de pasajes recuperados por un sistema de busqueda (tipicamente BM25) para consultas escritas en roman urdu, una variante escrita en alfabeto latino del urdu muy frecuente en entornos digitales de Pakistan. El modelo puntua cada par consulta-pasaje mediante la diferencia de logits entre los tokens "yes" y "no" con el prompt estandar de Qwen3-Reranker, devolviendo una puntuacion continua utilizable para ordenar resultados.

Es relevante porque el roman urdu esta poco cubierto por los rerankers multilingues convencionales, y este trabajo documenta de forma transparente una comparativa frente a BM25 y frente a un reranker mT5-base, asi como el efecto de la profundidad de muestreo de negativos durante el entrenamiento. La arquitectura subyacente es un transformer causal de tipo Qwen3 en su variante Reranker de 0,6 B de parametros; la longitud de contexto y el numero exacto de parametros del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) en variante Reranker, fine-tuning LoRA fusionado |
| Parametros totales | 0,6 B (segun el nombre del modelo base Qwen/Qwen3-Reranker-0.6B; recuento no detallado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; en la evaluacion del paper se usaron como maximo 320 tokens por par |
| Tipos de cuantizacion | bf16 (modelo publicado); se reporta evaluacion en 8 bits con optimum-quanto; no se listan otras cuantizaciones |
| Idiomas soportados | Roman urdu (ur); el modelo base Qwen3 es multilingue, pero el fine-tuning se ha realizado especificamente para roman urdu |
| Licencia | No disponible a nivel de modelo publicado; el modelo base Qwen3-Reranker-0.6B es Apache 2.0 y los datos de entrenamiento (MS MARCO traducido) son solo para investigacion no comercial |
| Formato de pesos | safetensors (modelo fusionado en bf16 en la raiz; adaptadores LoRA en `adapters/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Reranker-0.6B, un transformer causal de 0,6 B de parametros adaptado como reranker mediante una cabeza de clasificacion binaria yes/no implementada sobre los logits del vocabulario. El fine-tuning se realiza con LoRA de rango r=16, alpha=32 y dropout 0,05 aplicado a las proyecciones q/k/v/o/gate/up/down, con AdamW, learning rate 1e-4, 5 % de warm-up, 2.500 pasos, batch efectivo de 32 y autocast en bf16 sobre una unica NVIDIA L4.

El conjunto de entrenamiento contiene 20.000 consultas en roman urdu de MS MARCO traducido (Butt, Varanasi y Neumann, 2025), con pares generados a partir de un positivo y tres negativos duros obtenidos por BM25 de entre los 100 mejores candidatos. La receta "depth-matched" ajusta la profundidad de muestreo de negativos a la profundidad que se reordena en test (100), y el checkpoint se selecciona en validacion a profundidad 100. Se comparan recetas con negativos de los 50 mejores y validacion a profundidad 30, con perdida pointwise y ranking. Los pesos finales son el adaptador fusionado correspondiente a la receta depth-matched con seed 42.

## Capacidades

- Reordenamiento punto a punto de pares consulta-pasaje: devuelve una puntuacion continua (diferencia de logits entre "yes" y "no") que ordena resultados de busqueda.
- Evaluado sobre consultas en roman urdu con el prompt estandar de Qwen3-Reranker.
- Uso como segunda etapa de pipelines de recuperacion de informacion (por ejemplo, reordenar el top 100 de BM25).
- El prompt del sistema puede personalizarse mediante el campo `Instruct` (en la evaluacion se usa "Given a web search query, retrieve relevant passages that answer the query").
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision, audio ni modo thinking; su uso previsto es exclusivamente como reranker.
- Multilenguaje limitado al ambito del modelo base; el fine-tuning solo cubre roman urdu.

## Casos de uso

- Buscadores de contenido en roman urdu: reordenar el top 100 devuelto por BM25 o por un retriever disperso para mejorar la precision en las primeras posiciones; adecuado porque el modelo fue entrenado especificamente sobre consultas y pasajes en roman urdu de MS MARCO.
- Motores de busqueda web o de foros de Pakistan: aplicar el modelo como etapa de reranking sobre candidatos recuperados por un indice invertido clasico, mejorando el orden de presentacion al usuario.
- Sistemas de preguntas y respuestas (QA) en roman urdu: seleccionar el pasaje mas relevante de una lista de documentos candidatos antes de pasarlo a un modelo generador de respuestas.
- Asistentes de atencion al cliente con base de conocimiento en roman urdu: priorizar los articulos de la base que mejor responden a la consulta del usuario antes de generar la respuesta.
- Busqueda sobre archivos de soporte tecnico o correo electronico: reordenar documentos recuperados por coincidencia lexica cuando las consultas estan escritas en roman urdu coloquial.
- Pipelines de investigacion en recuperacion de informacion: usar el modelo o los adaptadores LoRA como baseline reproductible para experimentos con el dataset Roman Urdu MS MARCO.
- Aplicaciones de bajo coste computacional: un modelo de 0,6 B con pesos bf16 puede servir de reranker en entornos con una sola GPU o incluso en CPU para volumenes moderados.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 consultas de test reordenando el top 100 de BM25 sobre una muestra de 522.317 pasajes (según la model card):

| Sistema | MRR@10 | Recall@10 |
|---|---|---|
| BM25 | 0,238 | 0,348 |
| Qwen3-Reranker-0.6B, zero-shot | 0,275 | 0,412 |
| Primera receta (negativos top 50, validacion a profundidad 30), media de 3 seeds | 0,272 | 0,422 |
| Este modelo (receta depth-matched, seed 42) | 0,322 | 0,447 |
| Receta depth-matched, media de 3 seeds | 0,310 | 0,440 |
| Este modelo en 8 bits (optimum-quanto) | 0,319 | 0,444 |
| mT5-base reranker (Butt et al., 2025) | 0,393 | 0,498 |

Notas de los resultados segun el autor: el mT5-base reranker obtiene puntuaciones superiores a este modelo en el mismo test; el checkpoint publicado es el mejor de tres seeds, por lo que la media de tres seeds (0,310 MRR@10) es una estimacion mas justa de la receta. Las puntuaciones corresponden a una muestra de corpus y no son comparables con los numeros de MS MARCO sobre coleccion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 0,6 B en bf16, la estimacion aproximadamente seria de 1,5-2 GB de VRAM (no confirmada en la informacion; el indice indica que no se debe inferir VRAM a partir del recuento de parametros sin verificar).
- GPU recomendadas: el autor entrenó con una NVIDIA L4; al ser un modelo pequeno, GPU de gama media (por ejemplo, RTX 3060 o superior) o incluso CPU para lotes pequenos serian viables, aunque no se confirma en la documentacion.
- Cabe en GPU consumer con seguridad por tamano (0,6 B de parametros), aunque la informacion disponible no lo afirma explicitamente.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer` (codigo de ejemplo en la model card); PEFT para cargar los adaptadores LoRA; compatible con endpoints (tag `endpoints_compatible`). No se menciona soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; en la evaluacion se puntua el top 100 por consulta sobre 522.317 pasajes, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR@10 (muestra de test) | Recall@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (qwen3-roman-urdu-reranker) | 0,6 B | No disponible | 0,322 (seed 42) / 0,310 (media 3 seeds) | 0,447 / 0,440 | No disponible en el modelo; base Apache 2.0; datos solo investigacion no comercial | Hugging Face + GitHub |
| Qwen3-Reranker-0.6B zero-shot | 0,6 B | No disponible | 0,275 | 0,412 | Apache 2.0 | Hugging Face (Qwen) |
| mT5-base reranker (Mavkif/roman-urdu-mt5-mmarco) | Base mT5 | No disponible en la ficha | 0,393 | 0,498 | No disponible en la ficha | Hugging Face |
| BM25 (baseline clasico) | No aplica | No aplica | 0,238 | 0,348 | No aplica | Implementaciones multiples |

## Limitaciones y advertencias

- El reranker mT5-base de Butt et al. (2025) obtiene mejores resultados (0,393 MRR@10 frente a 0,322) sobre el mismo test, por lo que este modelo no es el estado del arte en roman urdu.
- El checkpoint publicado es el mejor de tres seeds; la media de tres seeds (0,310 MRR@10) refleja de forma mas realista el rendimiento esperable de la receta.
- Resultados medidos sobre una muestra de 522.317 pasajes y no comparables con numeros de MS MARCO sobre coleccion completa.
- Los datos de entrenamiento proceden de MS MARCO traducido, que Microsoft publica solo para investigacion no comercial; la licencia del modelo publicado no esta indicada y hereda esta restriccion sobre los datos.
- La model card advierte de que el codigo de ejemplo corto no trunca pasajes largos; el paper uso un maximo de 320 tokens por par, y se recomienda usar el codigo de scoring de los notebooks del repositorio de GitHub.
- No se documentan sesgos ni riesgos de alucinacion especificos; el uso previsto es de clasificacion y no de generacion, lo que reduce el riesgo de alucinacion pero no lo elimina si se usa fuera de su ambito.
- El modelo esta entrenado solo para roman urdu a partir de datos derivados de MS MARCO; su rendimiento puede degradarse en otros dialectos, idiomas o dominios distintos.
- El tag de parametros indica que el recuento no esta verificado; no se debe asumir VRAM exacta sin comprobacion.
- La informacion disponible no detalla el tamano de contexto nativo del modelo base ni soporte optimizado en motores de inferencia tanto en vLLM como en llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/WasifMehmood/qwen3-roman-urdu-reranker
- Repositorio GitHub (codigo, ranked lists y puntuaciones por consulta): https://github.com/Wasif-M/qwen3-roman-urdu-reranker
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Reranker mT5-base comparable: https://huggingface.co/Mavkif/roman-urdu-mt5-mmarco
