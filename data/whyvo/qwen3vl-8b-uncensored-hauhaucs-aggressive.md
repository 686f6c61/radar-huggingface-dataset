# whyvo/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3VL-8B-Uncensored-HauhauCS-Aggressive es una derivacion sin censura del modelo multimodal Qwen3-VL-8B de Qwen, publicada en Hugging Face por el usuario whyvo a partir del trabajo de HauhauCS. El modelo combina comprension de imagenes y generacion de texto en un unico conjunto de pesos de 8.190.735.360 parametros, con una ventana de contexto declarada de 256K tokens.

La propuesta es eliminar los rechazos (refusals) del modelo base sin alterar datasets ni capacidades: segun el autor, conserva el comportamiento original salvo por la supresion de las negativas. Se distribuye unicamente en formato GGUF (desde BF16 hasta Q4_K_M) junto con un fichero mmproj en F16 necesario para la entrada de imagenes.

Su relevancia practica es acotada pero concreta: permite ejecutar un VLM de 8B en hardware de consumo mediante llama.cpp, LM Studio o koboldcpp, en entornos donde el modelo original rechaza peticiones. Existe ademas una variante Balanced orientada a tareas agenticas y de codigo, y esta variante Aggressive, con un nivel de desinhibicion mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base transformer multimodal (vision-language) de la familia Qwen3-VL |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | 256K tokens (segun la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector multimodal mmproj en F16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unica distribucion disponible) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-VL-8B original: un modelo de lenguaje transformer de 8B parametros acoplado a un codificador visual mediante un proyector (mmproj). Para procesar imagenes en llama.cpp es obligatorio cargar el fichero mmproj en F16 (1,1 GB) junto con los pesos principales. El contexto declarado es de 256K tokens.

No se han publicado detalles sobre el procedimiento de ajuste ni sobre la composicion del dataset empleado para eliminar los rechazos. La model card afirma explicitamente que no se modificaron datasets ni capacidades y que el resultado conserva "el 100% de lo que pretendian los autores originales - simplemente sin los rechazos". No hay informacion sobre RLHF, DPO, SFT ni sobre el numero de tokens utilizado. El autor describe el resultado como un ajuste "lossless" (sin perdida) respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes (vision-language): descripcion, respuesta a preguntas sobre imagenes y tareas multimodales, siempre que se cargue el fichero mmproj.
- Ventana de contexto de 256K tokens, adecuada para documentos e historiales largos.
- Supresion de rechazos (uncensored), con variante Aggressive de mayor profundidad que la Balanced.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional en formatos GGUF.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible como dato verificado en la informacion proporcionada; el autor recomienda usar la variante Balanced para tareas agenticas y de codigo, lo que sugiere que Aggressive puede degradar la fiabilidad en esos escenarios.

## Casos de uso

- Asistente multimodal local en hardware de consumo: carga del GGUF Q4_K_M (4,7 GB) junto con el mmproj F16 (1,1 GB) en llama.cpp, LM Studio o koboldcpp para responder preguntas sobre imagenes sin depender de APIs externas.
- Analisis de documentacion visual en entornos aislados (air-gapped): con 256K de contexto se pueden procesar lotes de imagenes junto con texto extenso en una sola sesion, sin conexion a servicios en la nube.
- Investigacion y evaluacion del comportamiento de modelos sin censura: el modelo permite estudiar sistematicamente que cambia al eliminar los rechazos, comparando las salidas de la variante Aggressive, la Balanced y el Qwen3-VL-8B original.
- Aplicaciones creativas y de contenido editorial: generacion de descripciones sobre imagenes y texto en dominios donde el modelo base rechaza peticiones legitimas (ficcion, arte, critica).
- Prototipado rapido de pipelines VLM: la distribucion en GGUF con cuantizaciones desde Q4_K_M hasta BF16 permite iterar en portatil o estacion de trabajo y escalar a BF16 para evaluacion de calidad.
- Despliegue en entornos con chino e ingles como idiomas de trabajo: el soporte bilingue en y zh cubre escenarios de documentacion y atencion en ambos idiomas.
- Tareas de fiabilidad critica o agentica: el autor recomienda explicitamente la variante Balanced en lugar de la Aggressive, por lo que Aggressive no seria la opcion adecuada aqui.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~16 GB; Q8_0 ~8,2 GB; Q6_K ~6,3 GB; Q4_K_M ~4,7 GB. A estos valores hay que sumar el fichero mmproj F16 de 1,1 GB para entrada de imagenes y el espacio de contexto activo (el contexto de 256K consume memoria adicional considerable).
- GPU recomendadas: para BF16, GPUs con 24 GB o mas (RTX 4090, RTX 3090, A100, H100); para Q8_0, 12-16 GB; para Q4_K_M, GPUs de 8 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cualquier cuantizacion; en GPUs de 8 GB con Q4_K_M y contexto reducido; en GPUs de 12 GB con Q6_K o Q4_K_M y contexto medio.
- Opciones de despliegue: llama.cpp (ejemplo documentado con llama-cli y el flag --mmproj), LM Studio, koboldcpp y endpoints compatibles. No se documenta soporte directo para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3VL-8B-Uncensored-HauhauCS-Aggressive (este modelo) | 8B | 256K | GGUF (BF16 a Q4_K_M) | Apache 2.0 | Variante sin censura, con mmproj F16 para vision |
| Qwen3VL-8B-Uncensored-HauhauCS-Balanced | 8B | 256K | No disponible | Apache 2.0 (presumible) | Variante menos agresiva, recomendada para tareas agenticas y de codigo |
| Qwen/Qwen3-VL-8B (base) | 8B | 256K (segun este modelo derivado) | Pesos originales | Apache 2.0 | Modelo original de Qwen; conserva los rechazos |

No hay datos de benchmarks para comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no haber datos de entrenamiento publicados, no se puede evaluar el efecto del ajuste sobre sesgos del modelo base.
- Riesgo de alucinacion: debe asumirse el habitual en modelos de 8B, agravado por la ausencia de benchmarks y de evaluacion independiente.
- Limites de idioma: solo ingles y chino; no hay soporte documentado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la redistribucion de una obra derivada requiere cumplir las obligaciones de la licencia (incluida la atribucion).
- Caveat de produccion: el autor de la model card recomienda la variante Balanced para tareas agenticas y de codigo; la Aggressive se asocia a mayor tasa de rechazos eliminados y menor fiabilidad en esos escenarios.
- Estado del repositorio: 0 descargas, 0 likes y un unico commit creado y actualizado el 2026-12-26; no hay evidencia de uso ni validacion por terceros.
- La vision depende de cargar el mmproj; sin el, el modelo funciona solo como modelo de texto.
- El contexto de 256K exige memoria adicional significativa; en hardware de consumo habra que reducirlo.
- No se documenta el procedimiento de desafinado del modelo, por lo que no es posible auditar que no se hayan introducido degradaciones imprevistas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/whyvo/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive
- Variante Balanced: https://huggingface.co/HauhauCS/Qwen3VL-8B-Uncensored-HauhauCS-Balanced
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B
- Discord del autor: https://discord.gg/SZ5vacTXYf
