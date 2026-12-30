# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantizacion NVFP4 (FP4 de 4 bits con escalado por bloques, segun el formato de NVIDIA ModelOpt) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Xylolabs en Hugging Face. El modelo resultante es conversacional y de tipo image-text-to-text: acepta imagenes y texto como entrada y genera texto. La ficha de Hugging Face indica que el proceso incluye "abliteration" (ablacion de las direcciones de rechazo en los pesos) y que el resultado se distribuye como modelo "uncensored".

El repositorio ocupa 21,5 GB, se distribuye en formato safetensors para la libreria transformers y esta marcado como endpoint-compatible. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache-2.0 y el modelo base pertenece al autor meta-models, por lo que la ficha tambien refleja la dependencia de la politica del modelo original.

Su relevancia practica es la de una variante multimodal de 30.000 millones de parametros cuantizada a FP4, pensada para reducir la huella de memoria frente a los pesos en BF16 y ejecutarse en GPUs de centro de datos con soporte de FP4. No se dispone de informacion sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: muse_glimmer; transformer multimodal image-text-to-text, detalle no especificado) |
| Parametros totales | no disponible (el identificador indica 30B, no verificado; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits con ModelOpt); la ficha tambien declara la etiqueta 8-bit |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo: 21,5 GB |

Otros atributos declarados en la ficha: pipeline image-text-to-text, etiquetas nvfp4, fp4, modelopt, quantized, abliterated, uncensored, multimodal, conversational, endpoints_compatible y region:us. Descargas: 452. Likes: 1. Creado el 2026-12-21 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

No se ha publicado informacion detallada en la informacion disponible sobre la arquitectura interna del modelo base: se desconoce si emplea atencion completa, atencion lineal, mezcla de expertos o una combinacion hibrida, asi como el numero de capas, cabezas o dimensiones ocultas. La etiqueta de arquitectura registrada es `muse_glimmer`, y el pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa imagenes y texto de forma conjunta.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO en el modelo base. Lo que si es verificable en la ficha es el postprocesado aplicado por Xylolabs: cuantizacion NVFP4 mediante ModelOpt (FP4 de 4 bits con escalado por bloques, orientada a GPUs con aceleracion de FP4) y ablacion de pesos para reducir el comportamiento de rechazo. La ficha referencia dos articulos en arXiv (2504.13181 y 2609.19969) como documentacion asociada, pero su contenido no se ha podido consultar en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multirroldo (etiqueta conversational).
- Comprension de imagenes y texto combinados: el pipeline es image-text-to-text, por lo que admite entrada visual junto a instrucciones textuales.
- Respuestas con rechazo reducido por ablacion de pesos (etiqueta abliterated/uncensored), lo que cambia el perfil de respuesta en solicitudes que el modelo base rechazaria.
- Capacidad de ejecucion con transformers y compatibilidad declarada con endpoints (endpoints_compatible).
- Soporte de cuantizacion NVFP4/FP4 para inferencia de baja precision.
- No se especifica soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades de audio.
- Idiomas soportados: no disponibles.

## Casos de uso

- Analisis de documentos e imagenes en un flujo de revision interna: el modelo acepta pares imagen-texto y puede resumir capturas, graficos o paginas escaneadas junto a una pregunta textual, usando transformers como runtime y pesos safetensors de 21,5 GB.
- Anotado y descripcion de imagenes a escala en pipelines de datos: al ser un modelo conversational image-text-to-text, puede generar descripciones y etiquetas para conjuntos de imagenes en un proceso por lotes sobre GPUs con soporte FP4.
- Asistente conversacional con entrada visual en entornos de investigacion: util para prototipar dialogos en los que el usuario adjunta imagenes y mantiene contexto entre turnos; no se dispone de la longitud de contexto para dimensionar sesiones largas.
- Evaluacion de tecnicas de abliteracion y cuantizacion: el modelo sirve como objeto de estudio para comparar el efecto de la ablacion y del FP4 frente al modelo base meta-models/Muse-Glimmer-1.5-30B en tareas de seguridad, calidad y coherencia.
- Generacion de texto en entornos con memoria limitada frente a BF16: los pesos FP4 reducen la huella respecto a la precision completa, lo que permite desplegar una variante de 30B en GPUs donde la version BF16 no cabria.
- Pruebas de despliegue en infraestructura NVIDIA con aceleracion FP4: la cuantizacion ModelOpt NVFP4 esta pensada para GPUs que ejecutan FP4 de forma nativa, por lo que es adecuada para validar latencia y throughput en ese hardware; los valores concretos no estan disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio es de 21,5 GB en safetensors, dato que sirve como referencia del espacio en disco y del piso de memoria de los pesos, pero el recuento de parametros no esta verificado y no se debe inferir VRAM exacta a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de pesos NVFP4/FP4 generados con ModelOpt, el formato esta orientado a GPUs NVIDIA con soporte nativo de FP4.
- Ejecucion en GPU de consumo: no disponible; no se confirma compatibilidad con GPUs consumer.
- Opciones de despliegue: transformers (libreria declarada) y endpoints_compatible. No se mencionan llama.cpp, Ollama, vLLM ni TGI en la informacion disponible; la cuantizacion FP4 no es un formato GGUF.
- Latencia y throughput: no disponibles.
- Acceso: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | no disponible (30B en el nombre, no verificado) | no disponible | NVFP4 / FP4 (ModelOpt) | apache-2.0 | Publicado, acceso gated |
| meta-models/Muse-Glimmer-1.5-30B | no disponible (30B en el nombre, no verificado) | no disponible | no disponible | no disponible | Modelo base referenciado |

No se dispone de datos de rendimiento, contexto ni licencia del modelo base en la informacion proporcionada, ni de otros modelos comparables de la misma categoria. La comparativa completa queda como no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay datos especificos del modelo; en general, la cuantizacion a 4 bits puede degradar la fidelidad de las respuestas frente a los pesos de referencia.
- Sesgos conocidos: no disponibles. La ablacion de pesos modifica el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido danino o inapropiado; no se documenta ninguna evaluacion de seguridad del resultado.
- El acceso esta restringido (gated): el uso requiere aceptar las condiciones en Hugging Face y el modelo base pertenece a meta-models, cuyas condiciones de uso no se detallan en la informacion disponible.
- Licencia: se declara apache-2.0 para esta variante, pero no se confirma que esa licencia sea compatible con las condiciones del modelo base; conviene verificarlo antes de un uso comercial.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el comportamiento en conversaciones o documentos extensos.
- La etiqueta 8-bit aparece junto a nvfp4/fp4 en la ficha, lo que genera ambiguedad sobre la precision real de los tensores; la informacion disponible no la resuelve.
- El recuento de parametros no esta verificado segun la propia ficha; no se debe inferir tamano de pesos ni requisitos de VRAM a partir del identificador 30B.
- No hay benchmarks publicados: no se recomienda desplegar en produccion sin una evaluacion propia de calidad y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Articulo referenciado (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Articulo referenciado (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
