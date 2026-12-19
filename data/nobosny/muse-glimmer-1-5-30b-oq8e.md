# nobosny/Muse-Glimmer-1.5-30B-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-oQ8e es una cuantizacion mixta del modelo Muse-Glimmer-1.5-30B, un modelo multimodal de aproximadamente 29,777 mil millones de parametros logicos que combina un modelo de lenguaje (27,855B) con un codificador de vision (1,922B). La cuantizacion la ha realizado el usuario nobosny mediante la herramienta oQ (oMLX v0.8.5), un esquema de cuantizacion de precision mixta que mantiene una media efectiva de 8,984 bits por peso en el checkpoint completo.

El checkpoint resultante ocupa 31,144 GiB (33,441 GB) en disco y esta empaquetado en formato MLX con tensores safetensors, orientado a la ejecucion en hardware de Apple Silicon a traves del framework MLX. El 93,541% de los pesos logicos (27,853B) se almacenan en cuantizacion afin de 8 bits con grupos de 64, mientras que el 6,459% restante (1,923B, correspondiente practicamente al codificador de vision) se conserva en BF16.

Es relevante ahora porque permite ejecutar un modelo multimodal de casi 30.000 millones de parametros con una huella de memoria de unos 31 GiB, lo que lo hace viable en equipos Apple Silicon con memoria unificada de 64 GB o superior, sin necesidad de GPUs dedicadas. No obstante, la ficha del repositorio no incluye informacion sobre el modelo base, licencia, idiomas ni resultados de benchmarks, por lo que muchos datos tecnicos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de lenguaje y componente de vision; detalles del modelo base no disponibles) |
| Parametros totales | 29,777B (27,855B lenguaje + 1,922B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: afin de 8 bits con grupo de 64 (93,541% de los pesos, 8,50 bits/peso efectivos) y BF16 (6,459% de los pesos, 16,00 bits/peso efectivos); media efectiva de 8,984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX con tensores safetensors; tamano del repo 33,5 GB (31,144 GiB de almacenamiento de pesos) |

## Arquitectura y entrenamiento

La informacion disponible corresponde unicamente al proceso de cuantizacion, no al entrenamiento del modelo base. El checkpoint contiene dos componentes claramente diferenciados segun el desglose de almacenamiento publicado: un modelo de lenguaje de 27,855B de pesos logicos que ocupa 27,564 GiB y un componente de vision de 1,922B de pesos logicos que ocupa 3,580 GiB.

La cuantizacion se realizo con oQ (oMLX v0.8.5), una herramienta de cuantizacion de precision mixta del proyecto oMLX. El esquema aplica cuantizacion afin de 8 bits con grupos de 64 a la practica totalidad de los pesos del modelo de lenguaje (27,853B, el 93,541% del total), lo que reduce el coste de almacenamiento a 8,50 bits por peso efectivos. El resto de los pesos (1,923B, el 6,459%) se mantiene en BF16 a 16,00 bits por peso, lo que en la practica preserva el codificador de vision en precision completa. El resultado es una media ponderada de 8,984 bits por peso sobre el checkpoint completo. No se dispone de informacion sobre la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el componente de lenguaje de 27,855B de parametros.
- Procesamiento de imagenes mediante el componente de vision de 1,922B de parametros, que se conserva en BF16 en esta cuantizacion.
- Capacidades multimodales derivadas de la combinacion de lenguaje y vision; el detalle concreto de tareas soportadas no esta disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas en el repositorio).
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Analisis de documentos con imagenes en local: el componente de vision en BF16 permite procesar capturas, diagramas o paginas escaneadas y combinarlas con el modelo de lenguaje para generar resumenes o extraer datos estructurados, todo dentro de un equipo Apple Silicon sin enviar datos a la nube.
- Asistente de escritorio para macOS: al estar empaquetado en MLX, el checkpoint se integra en aplicaciones nativas de Apple Silicon mediante la libreria MLX, lo que facilita asistentes locales con privacidad total de los datos.
- Prototipado de pipelines multimodales en investigacion: el modelo permite experimentar con tareas de vision-lenguaje en un solo equipo de sobremesa, con una huella de unos 31 GiB de memoria unificada, sin necesidad de infraestructura de GPU.
- Generacion de descripciones y etiquetado de imagenes a escala media: el modelo puede usarse para anotar lotes de imagenes con descripciones textuales o metadatos, aprovechando que el codificador de vision mantiene precision BF16.
- Evaluacion comparativa de cuantizaciones: al publicarse el desglose exacto de bits por componente, este checkpoint sirve como referencia para medir la perdida de calidad de la cuantizacion oQ de 8 bits frente al modelo original en BF16.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse completamente en local con MLX, encaja en escenarios donde no se permite el envio de informacion a servicios externos, como sanidad o administracion publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint ocupa 31,144 GiB (33,441 GB) en disco; en memoria unificada se necesita aproximadamente esa cifra mas el espacio de trabajo de la KV cache y los buffers de inferencia, por lo que se recomienda un minimo de 48-64 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra con 48 GB o mas de memoria unificada). No es un formato directamente ejecutable en GPUs NVIDIA o AMD sin conversion previa.
- Cabe en consumer GPU: en el ecosistema Apple, si, en equipos con 64 GB o mas de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M2/M3/M4 Max o Ultra). En GPUs de consumo convencionales (RTX 4090 con 24 GB) no cabe en este formato.
- Opciones de despliegue: MLX (libreria mlx y mlx-lm), y herramientas del ecosistema oMLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre el modelo base Muse-Glimmer-1.5-30B (licencia, contexto, benchmarks) ni sobre alternativas comparables en el mismo formato MLX, por lo que la comparativa detallada figura como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ8e | 29,777B (27,855B lenguaje + 1,922B vision) | no disponible | no disponible | MLX (safetensors) | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 8 bits con grupos de 64 introduce perdida de precision frente al modelo original en BF16; el componente de lenguaje es el afectado, mientras que la vision se mantiene en BF16.
- No se han publicado evaluaciones de calidad (benchmarks) que cuantifiquen el impacto de la cuantizacion oQ en este checkpoint concreto.
- La licencia no esta disponible en el repositorio, por lo que no se puede confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA/AMD sin conversion.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (19 de diciembre de 2026), lo que indica que es un checkpoint recien publicado y sin validacion comunitaria.
- El recuento de parametros no esta verificado por la plataforma; el tamano del repo (33,5 GB) es consistente con los 31,144 GiB de pesos declarados, pero no se han publicado pruebas independientes de que el checkpoint cargue y genere correctamente.
- Riesgo de alucinacion y sesgos: no disponible (sin documentacion del modelo base).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nobosny/Muse-Glimmer-1.5-30B-oQ8e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
