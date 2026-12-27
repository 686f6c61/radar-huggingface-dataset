# Xylolabs/clef-2-Sushi-STQ-4bpw

## Resumen

clef-2-Sushi-STQ-4bpw es una version cuantizada a 4 bits por peso (4 bpw) del modelo Cloudflare/clef-2, publicada por Xylolabs mediante su metodo STQ (Sushi) y empaquetada en el formato de pesos de Sushi. El modelo base es un modelo de decision multimodal de tipo qwen4_moe, segun las etiquetas del repositorio, orientado a tareas de image-text-to-text, y la cuantizacion busca reducir el coste de almacenamiento e inferencia manteniendo la fidelidad respecto al modelo original en precision BF16.

El pack publicado ocupa 61,01 GB en el repositorio, de los que 16,26 GB corresponden a pesos de expertos, y requiere descargar 10 shards ngram (`ngram-00000` a `ngram-00009`) desde Cloudflare/clef-2 para completar el conjunto de pesos. Segun la model card, el checkpoint alcanza una divergencia KL media por token de 0,0682 frente a 0,1209 de la variante a 3 bpw, con un 89,2 % de coincidencia Top-1 y 49/49 aciertos en la comprobacion de decision.

La relevancia de esta ficha es practica: permite desplegar una cuantizacion de 4 bpw de un modelo MoE grande con fidelidad documentada frente al BF16, aunque el autor no detalla parametros totales, contexto ni datos de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta qwen4_moe); detalles de la arquitectura del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (4 bpw), esquema STQ/Sushi; etiqueta 8-bit en el repositorio, discrepancias no aclaradas por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack Sushi con shards de expertos y shards ngram aparte) |

## Arquitectura y entrenamiento

La etiqueta principal indica una arquitectura `qwen4_moe`, es decir, un transformer con mezcla de expertos segun las convenciones de nomenclatura del repositorio, aunque la model card no describe capas, numero de cabezas, dimensiones ni numero de expertos. El pipeline declarado es `image-text-to-text`, por lo que el modelo base integra entrada de imagen y texto, y las etiquetas lo identifican como `decision-model` de Cloudflare.

No se publica informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, el uso de RLHF o DPO ni innovaciones de atencion o decodificacion. Lo que si documenta el autor es el proceso de cuantizacion: pesos STQ a 4 bpw para el runtime Sushi, con mediciones de fidelidad frente al modelo upstream en BF16 sobre WikiText-2, conversaciones y texto reservado, evaluando divergencia KL media por token, coincidencia Top-1 y coincidencia en una comprobacion de decision.

## Capacidades

- Generacion de texto y razonamiento de tipo modelo de lenguaje, segun la tarea inferida del pipeline y del modelo base.
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`).
- Modelo de decision: la model card reporta una comprobacion especifica de coincidencia de decisiones (49/49 aciertos).
- Capacidades de mezcla de expertos: el pack separa explicitamente pesos de expertos (16,26 GB) del resto.
- Soporte de tool calling, function calling, agentes, modo de razonamiento extendido o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue de un modelo de decision multimodal en produccion: la cuantizacion a 4 bpw reduce el espacio en disco a 61,01 GB frente a los pesos BF16 del modelo base, lo que facilita servir el modelo en nodos con almacenamiento limitado manteniendo un 89,2 % de coincidencia Top-1 con el original.
- Clasificacion y enrutado de contenido visual y textual: al ser un modelo etiquetado como `decision-model` y con pipeline `image-text-to-text`, puede emplearse para decidir entre categorias o acciones a partir de una imagen y un texto de entrada.
- Evaluacion de cuantizaciones en pipelines de investigacion: el repositorio incluye datos de divergencia KL y Top-1 por checkpoint (3 bpw frente a 4 bpw), utiles para comparar el impacto de la compresion en tareas reales antes de adoptar una variante.
- Integracion con agentes de programacion: la model card ofrece un flujo de descarga pensado para que un agente de codigo ejecute la descarga del pack y de los shards ngram, lo que permite automatizar el aprovisionamiento del modelo en entornos de desarrollo.
- Experimentacion local con el runtime Sushi: el repositorio `beamivalice/sushi` y la guia de Model Zoo permiten cargar el pack en el runtime compatible y reproducir las metricas publicadas.
- Servir el modelo en entornos con memoria restringida: la variante a 4 bpw ocupa menos que el BF16 upstream y, segun el autor, mejora la fidelidad frente a la variante a 3 bpw (KL 0,0682 frente a 0,1209), lo que la hace preferible cuando se busca un equilibrio entre coste y calidad.

## Benchmarks y rendimiento

La model card incluye una comparativa interna entre dos cuantizaciones del mismo modelo, sin comparar con modelos externos:

| Checkpoint | Peso total | Peso de expertos | KL media por token | Top-1 de tokens | Coincidencias de decision | KL de decision |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sushi STQ 3 bpw | 56,98 GB | 12,24 GB | 0,1209 | 85,8 % | 49/49 | 0,0011 |
| Sushi STQ 4 bpw | 61,01 GB | 16,26 GB | 0,0682 | 89,2 % | 49/49 | 0,0007 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 61,01 GB en pesos de 4 bpw, mas los 10 shards ngram descargados de Cloudflare/clef-2, cuyo tamano no se detalla.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el tamano del pack (61,01 GB) supera la VRAM habitual de tarjetas de consumo, pero el autor no publica requisitos oficiales.
- Opciones de despliegue: runtime Sushi segun la model card (repositorio `beamivalice/sushi` y guia de Model Zoo de Xylolabs); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Bits por peso | KL media por token | Top-1 | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Xylolabs/clef-2-Sushi-STQ-4bpw | 61,01 GB | 4 | 0,0682 | 89,2 % | Apache 2.0 | Hugging Face |
| Xylolabs/clef-2-Sushi-STQ-3bpw | 56,98 GB | 3 | 0,1209 | 85,8 % | Apache 2.0 | Hugging Face |
| Cloudflare/clef-2 (BF16) | no disponible | 16 (BF16) | referencia | referencia | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la model card; las metricas publicadas miden fidelidad respecto al BF16, no correccion factual.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia Apache 2.0 del modelo base se mantiene sin cambios segun la model card; el archivo NOTICE recoge las modificaciones de la cuantizacion y debe revisarse antes de redistribuir.
- El pack no es autocontenido: requiere descargar los shards `ngram-00000` a `ngram-00009` desde Cloudflare/clef-2 en una revision concreta y verificar los SHA-256 antes de usar el modelo.
- Existe una discrepancia entre la etiqueta `8-bit` del repositorio y la cuantizacion declarada a 4 bpw; el autor no la explica.
- El rendimiento solo se ha caracterizado con metricas de fidelidad frente al modelo base, no con tareas de evaluacion estandar, por lo que no hay garantias publicadas sobre calidad en aplicaciones concretas.
- El despliegue depende del runtime Sushi; no se documenta compatibilidad con stack de inferencia habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante de 3 bpw: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-3bpw
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-sushi-stq-4bpw/
- Runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: BENCHMARKS.md dentro del repositorio del modelo
