# Tiendat88/granite-embedding-107m-multilingual-mlx-6bit

## Resumen

Esta ficha describe `Tiendat88/granite-embedding-107m-multilingual-mlx-6bit`, una conversion comunitaria a 6 bits en formato MLX del modelo de embeddings `ibm-granite/granite-embedding-107m-multilingual` de IBM. El modelo original es un encoder XLM-RoBERTa de 107 millones de parametros disenado para generar representaciones vectoriales de texto y resolver tareas de similitud semantica y recuperacion (pipeline `sentence-similarity`). La version aqui descrita reduce el peso del repo a unos 87 MB (0,1 GB en Hugging Face) para ejecutarse en Apple silicon mediante la libreria `mlx-embeddings`.

La relevancia practica es acotada pero clara: permite ejecutar busqueda semantica local en Mac con chip Apple sin depender de servicios externos, manteniendo cotas de calidad muy cercanas al original segun las mediciones del autor de la conversion. No es un modelo generativo: no hace chat ni tool calling; su salida es un vector normalizado por texto, y la similitud se calcula con producto escalar o coseno.

Conviene tener presente que se trata de una cuantizacion no oficial, con 0 descargas y 0 likes en el momento de la consulta, y que las metricas declaradas corresponden a un conjunto evaluado en ingles con corpus reducidos, por lo que no son comparables con rankings publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), segun tag `xlm-roberta` |
| Parametros totales | 107 millones (segun nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma oficial; la model card usa truncado a 512 tokens en sus ejemplos y evaluaciones |
| Tipos de cuantizacion | 6 bits en formato MLX |
| Idiomas soportados | en, ar, cs, de, es, fr, it, ja, ko, nl, pt, zh (12 idiomas) |
| Licencia | apache-2.0 (heredada del modelo original) |
| Formato de pesos | MLX (safetensors, libreria `mlx`) |

Datos adicionales: tamano del repo 0,1 GB (87 MB segun la model card); libreria `mlx`; pipeline `sentence-similarity`; modelo base `ibm-granite/granite-embedding-107m-multilingual` con relacion `quantized`.

## Arquitectura y entrenamiento

La arquitectura corresponde a un encoder XLM-RoBERTa del modelo base de IBM, del que esta version solo cambia la precision de los pesos: cuantizacion a 6 bits para MLX, orientada a inferencia en Apple silicon. No se dispone de informacion sobre el proceso de cuantizacion mas alla del resultado (tamano y metricas), ni sobre calibracion, grupos de cuantizacion o recetas empleadas.

Respecto al entrenamiento del modelo original, la model card de esta conversion remite explicitamente a la ficha de `ibm-granite/granite-embedding-107m-multilingual` para detalles de entrenamiento, limitaciones y citacion, y no reproduce esa informacion. Por tanto, el numero de tokens de entrenamiento, la composicion del dataset y si hubo tecnicas de ajuste como contrastive learning, RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se documenta ninguna innovacion tecnica adicional en la conversion.

Un detalle operativo relevante de la implementacion: el autor indica que el modelo utiliza el vector del primer token (CLS) como embedding, y advierte de no emplear `text_embeds` de la libreria, que aplica mean pooling sobre esta arquitectura y daria resultados distintos.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Busqueda semantica de documentos mediante producto escalar o similitud coseno entre vectores normalizados.
- Soporte multilingue en 12 idiomas: ingles, arabe, checo, aleman, espanol, frances, italiano, japones, coreano, neerlandes, portugues y chino.
- Ejecucion local en Apple silicon con `mlx-embeddings`.
- No dispone de generacion de texto, razonamiento conversacional, codigo, matematicas, vision ni audio.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: indexar notas, correos o documentos del usuario y recuperar fragmentos relevantes sin enviar datos a la nube, aprovechando el bajo consumo de memoria de los pesos cuantizados a 6 bits.
- RAG (generacion aumentada por recuperacion) en prototipos sobre portatiles Apple: usar el modelo como recuperador de pasajes de hasta 512 tokens y alimentar a un LLM local o remoto con los fragmentos mas similares a la consulta.
- Clasificacion y deduplicacion de textos: calcular embeddings de tickets, incidencias o articulos y agruparlos por distancia coseno para detectar duplicados o asignar categorias.
- Sistemas de recomendacion basados en contenido: representar titulos y descripciones y ordenar candidatos por similitud con el historial del usuario.
- Moderacion y control de calidad de datasets: detectar pares casi identicos o consultas repetidas antes de entrenar otros modelos.
- Baterias de evaluacion de recuperacion en desarrollo: montar un banco de pruebas offline con corpus pequenos (cientos o miles de documentos) para comparar configuraciones de chunking, truncado y normalizacion en distintos idiomas.
- Busqueda multilingue en bases documentales: consultar en un idioma y recuperar pasajes en otro de los 12 idiomas cubiertos, siempre que la calidad en ese par haya sido validada por el equipo.

## Benchmarks y rendimiento

La model card reporta mediciones propias unicamente en ingles, con corpus reducidos y textos truncados a 512 tokens. Segun la propia advertencia del autor, los corpus estan muestreados, los resultados no son comparables con leaderboards publicos y no se han medido otros idiomas.

| Modelo | Tamano | XQuAD en nDCG@10 (subir) | SciFact nDCG@10 (subir) | Coseno con el original (subir) |
|---|---|---|---|---|
| Original | 214 MB | 96,3 | 72,3 | – |
| Conversion MLX 8 bits | 114 MB | 96,3 | 72,3 | 0,9999 |
| Conversion MLX 6 bits (este modelo) | 87 MB | 96,4 | 71,9 | 0,9986 |

Condiciones declaradas: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2000 documentos muestreados de un corpus de 5183. No hay datos de MMLU, HumanEval ni GSM8K porque el modelo no es generativo ni evaluable en esas tareas.

## Requisitos de hardware

- No hay cifras oficiales de VRAM o memoria unificada en la informacion proporcionada; el repo ocupa 0,1 GB y la model card indica 87 MB de pesos.
- El modelo esta pensado para Apple silicon mediante MLX, con memoria unificada compartida entre CPU y GPU; no se especifican chips minimos.
- No se indica compatibilidad con GPU NVIDIA ni AMD; los pesos estan en formato MLX, no en GGUF ni en safetensors estandar de PyTorch.
- Cabe en cualquier equipo Apple moderno por el reducido tamano de pesos, aunque no se publican requisitos minimos concretos.
- Opciones de despliegue: `mlx-embeddings` (la unica documentada), requiriendo `pip install mlx-embeddings` y `transformers` para el tokenizador. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles. El ejemplo de uso ejecuta lotes de textos con `padding_side="right"`, truncado a 512 tokens y normalizacion L2 del vector CLS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/granite-embedding-107m-multilingual-mlx-6bit | 107 M | 512 tokens usados en evaluacion (oficial no disponible) | XQuAD en 96,4; SciFact 71,9 | apache-2.0 | MLX, 6 bits, 87 MB, comunidad |
| ibm-granite/granite-embedding-107m-multilingual (original) | 107 M | no disponible | XQuAD en 96,3; SciFact 72,3 | apache-2.0 | Oficial, 214 MB |
| Tiendat88/granite-embedding-107m-multilingual-mlx-8bit | 107 M | no disponible | XQuAD en 96,3; SciFact 72,3 | apache-2.0 | MLX, 8 bits, 114 MB, comunidad |

No se incluyen otros modelos de embeddings comparables porque no aparecen datos sobre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria y no oficial; el autor declara explicitamente que no esta afiliado a los autores originales del modelo.
- En el momento de la consulta el repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Las metricas publicadas proceden de corpus muestreados y reducidos: segun el propio autor, las puntuaciones son mas altas que sobre el corpus completo y no son comparables con tablas publicas de referencia.
- Solo se ha medido ingles; el rendimiento en los otros 11 idiomas declarados no tiene validacion publicada.
- El truncado a 512 tokens implica perdida de informacion en documentos largos si no se aplica fragmentacion previa.
- Uso obligado del vector del token CLS: utilizar `text_embeds` de la libreria aplica mean pooling y degrada la representacion respecto al comportamiento esperado.
- No es un modelo generativo: no debe usarse para chat, resumen, traduccion ni respuesta a preguntas sin un componente adicional.
- La cuantizacion a 6 bits introduce una deriva medible frente al original: coseno 0,9986 en lugar de 0,9999 de la version de 8 bits, con una ligera caida en SciFact (71,9 frente a 72,3).
- Restricciones de licencia: apache-2.0 heredada del original; en la informacion proporcionada no constan restricciones adicionales para uso comercial, pero conviene revisar los terminos del modelo base de IBM.
- Los pesos estan en formato MLX y no son portables directamente a entornos CUDA ni a runtimes GGUF sin una conversion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card remite a la ficha del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/granite-embedding-107m-multilingual-mlx-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Conversion 8 bits: https://huggingface.co/Tiendat88/granite-embedding-107m-multilingual-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
