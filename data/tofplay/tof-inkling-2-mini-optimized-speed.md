# TofPlay/Tof-Inkling-2-Mini-Optimized-Speed

## Resumen

Tof-Inkling-2-Mini-Optimized-Speed es una variante optimizada para velocidad del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario TofPlay. Se trata de un modelo multimodal de vision y codigo disenado para ejecucion local en Apple silicon mediante la libreria MTPLX (MLX), con soporte de decodificacion especulativa a traves de un bloque drafter DSpark incluido en el paquete.

La optimizacion se centra en reducir el ancho de banda de memoria leido por token: las proyecciones de atencion de las 24 capas y el vocabulario de salida se cuantizan a 8 bits en grupos de 64, lo que baja los pesos leidos por token de unos 5,5 GB a unos 3,7 GB. Las primeras 20 capas de expertos conservan sus pesos NVFP4 publicados y las cuatro ultimas se recodifican de MXFP8 a NVFP4. El paquete ocupa 17,21 GB de pesos (18,2 GB de repositorio) e incluye la torre de vision, la plantilla de tool-call y el drafter.

Su relevancia radica en que permite ejecutar un modelo multimodal con arquitectura de bucle (las 12 capas centrales se ejecutan tres veces por token) en hardware de consumo de Apple, algo poco habitual en modelos de esta categoria, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle en capas centrales (12 capas ejecutadas 3 veces por token), capas de expertos y torre de vision |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en grupos de 64 (proyecciones de atencion y vocabulario), NVFP4 (capas de expertos), MXFP8 recodificado a NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (paquete MTPLX para MLX) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, emplea una arquitectura transformer con una innovacion estructural destacable: las 12 capas centrales de las 24 totales se ejecutan tres veces por token, lo que aumenta la profundidad efectiva de computo sin incrementar el numero de capas. Ademas, incorpora capas de expertos (las 20 primeras en formato NVFP4 y las 4 ultimas recodificadas desde MXFP8) y una torre de vision para entrada image-text-to-text.

Esta variante de TofPlay no reentrena el modelo: mantiene los pesos publicados de enrutamiento, control de bucle, normalizacion, convolucion, torre de vision y drafter, y solo modifica la cuantizacion de las proyecciones de atencion y del vocabulario de salida a 8 bits en grupos de 64. El paquete incluye un drafter de bloques DSpark que habilita decodificacion especulativa, reduciendo el numero de pasos de decodificacion necesarios por token. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprension de imagenes mediante torre de vision integrada.
- Generacion y asistencia de codigo.
- Soporte de tool calling / function calling mediante plantilla incluida en el paquete.
- Decodificacion especulativa con drafter DSpark para acelerar la inferencia.
- Ejecucion local en Apple silicon mediante MLX/MTPLX.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido o thinking: no disponible.

## Casos de uso

- Asistente de codigo local en macOS: el modelo puede integrarse en editores o terminales de desarrolladores que trabajan en Apple silicon, generando y revisando codigo sin enviar datos a la nube gracias a su ejecucion local con MLX.
- Analisis de capturas de pantalla y diagramas tecnicos: la torre de vision permite describir, extraer texto o interpretar imagenes en flujos de documentacion tecnica.
- Automatizacion de agentes con tool calling: la plantilla de tool-call incluida facilita conectar el modelo con herramientas externas (ficheros, APIs, shell) en pipelines de agentes multi-paso.
- Prototipado de aplicaciones multimodales en Mac: desarrolladores que necesitan validar ideas de producto image-text-to-text sin coste de GPU en la nube pueden usar este paquete como backend local.
- Inferencia interactiva de baja latencia: la decodificacion especulativa con DSpark y la reduccion de pesos leidos por token (de ~5,5 GB a ~3,7 GB) lo hacen adecuado para sesiones conversacionales con requisitos de tiempo real en equipos de consumo.
- Evaluacion comparativa de cuantizacion: investigadores interesados en el impacto de NVFP4 y 8-bit en modelos con arquitectura de bucle pueden usar este paquete como referencia reproducible (el manifiesto registra revision de origen y hashes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 17,21 GB, por lo que se requiere un Mac con al menos 24 GB de memoria unificada para cargar el modelo completo con margen para el contexto y el drafter.
- GPU recomendadas: Apple silicon con memoria unificada amplia (Mac con chip M-series de gama alta); no esta disenado para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple silicon de gama alta; no en GPUs NVIDIA de consumo, ya que el formato MTPLX/MLX es especifico de Apple.
- Opciones de despliegue: MTPLX (libreria nativa del paquete, comando `mtplx start pi --model /path/to/downloaded/pack`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card indica una reduccion de pesos leidos por token de ~5,5 GB a ~3,7 GB como principal fuente de mejora de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tof-Inkling-2-Mini-Optimized-Speed | no disponible | no disponible | Apache 2.0 | Hugging Face (63 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas multimodales locales para Apple silicon | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete esta restringido a Apple silicon y macOS mediante MLX/MTPLX; no es portable a otros backends sin reconversion.
- La cuantizacion a 8-bit de proyecciones de atencion y vocabulario puede introducir degradacion de calidad frente al modelo base; no se publican evaluaciones que cuantifiquen dicha perdida.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se indica en la informacion disponible.
- El numero de descargas (63) y likes (0) es muy bajo, por lo que la validacion comunitaria de este paquete es practicamente nula.
- El sampler nativo usa temperatura 1.0 y top-p 1.0 sin restriccion de vocabulario; en produccion puede requerir ajuste de parametros de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/TofPlay/Tof-Inkling-2-Mini-Optimized-Speed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card original del base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/6e7c8248f75265bdd4fbab5273304243b5d8c2cb/README.md
