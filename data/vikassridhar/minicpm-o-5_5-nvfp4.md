# vikassridhar/MiniCPM-o-5_5-NVFP4

## Resumen

MiniCPM-o 5.5 NVFP4 es una conversion comunitaria, realizada por Vikas Sridhar, del modelo multimodal MiniCPM-o 5.5 de OpenBMB. Se trata de un modelo any-to-any de 35B parametros totales con 3B activos (arquitectura MoE, 40 capas, 256 expertos por capa) que conserva intactos los componentes de vision, audio y voz del modelo original. La modificacion consiste en convertir los expertos enrutados a NVFP4 empaquetado (W4A16) mientras el resto de tensores permanece en BF16.

El interes de esta publicacion es que reduce el peso de los expertos de BF16 a FP4 mediante busqueda de escalas por bloques y refinamiento por minimos cuadrados, lo que rebaja los requisitos de almacenamiento y memoria en GPUs con soporte NVFP4. Sin embargo, no es una release oficial de OpenBMB y su formato requiere cargadores especificos que soporten MiniCPM-o 5.5 junto con W4A16 NVFP4 por experto y proyecciones gate/up separadas.

Se distribuye bajo licencia Apache 2.0 y esta orientado a despliegues experimentales de inferencia multimodal en ingles y chino. No incluye metricas end-to-end de calidad, solo comprobaciones de reconstruccion a nivel de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (any-to-any) con vision, audio y voz; 40 capas MoE con 256 expertos por capa |
| Parametros totales | 35B (modelo base 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo pesos (W4A16): NVFP4 E2M1 empaquetado, grupos de 16, escalas por bloque FP8 E4M3 y escala global por matriz de experto; resto de tensores en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (56 shards, 25 599 853 772 bytes) y ONNX; codigo custom, tokenizador y vocoder incluidos |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal orientado a tareas any-to-any (texto, imagen, audio y voz). Consta de 40 capas MoE con 256 expertos cada una, de los cuales el modelo activa aproximadamente 3B parametros sobre un total de 35B. Esta cada es la publicada en el modelo upstream (35B-A3B); la conversion no introduce cambios estructurales en el backbone ni en los encoders de vision o audio.

En esta variante, los expertos enrutados de las 40 capas MoE se convierten de BF16 a NVFP4 empaquetado, separando las proyecciones gate y up en matrices individuales. El proceso utiliza una busqueda de escalas por bloques basada en error cuadratico y un refinamiento por minimos cuadrados, en lugar de un redondeo al vecino mas cercano. Las activaciones no se calibraron para FP4 (`input_scale` = 1), por lo que el esquema es de cuantizacion solo de pesos (W4A16), sin cuantizacion del KV cache. El error relativo L2 medio de reconstruccion de pesos es 0.08212 (maximo 0.08450) sobre 124 521 claves de tensor indexadas y 30 720 proyecciones cuantizadas. No se ha publicado informacion sobre el dataset, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en multimodalidad any-to-any (entrada y salida en texto, imagen, audio y voz segun el modelo upstream).
- Vision por computador: interpretacion de imagenes (componentes de vision conservados del modelo original).
- Audio y voz: procesamiento de audio y sintesis de voz (vocoder incluido en el repositorio).
- Conversacion multi-turno en ingles y chino.
- No se confirma en la informacion disponible soporte explicito de tool calling, function calling o agentes.
- No se confirma en la informacion disponible capacidades de generacion de codigo o matematicas especificas.
- No se confirma en la informacion disponible un modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente multimodal any-to-any en ingles y chino: el modelo recibe y genera texto, imagen, audio y voz en un unico pipeline, adecuado para interfaces conversacionales con entrada de voz e imagen.
- Transcripcion y respuesta por voz: al incluir componentes de audio y vocoder, puede utilizarse en aplicaciones de dictado o interaccion vocal, siempre que se use un cargador compatible con NVFP4 y MiniCPM-o 5.5.
- Descripcion de imagenes en entornos con memoria limitada: la cuantizacion FP4 de expertos reduce la huella de memoria en GPUs con soporte NVFP4, permitiendo servir vision en hardware de gama alta o data center con menor margen de VRAM.
- Investigacion sobre cuantizacion NVFP4: el repositorio incluye `verification.json` con 124 521 claves indexadas y 30 720 proyecciones cuantizadas, util para validar tecnicas W4A16 en MoE multimodales.
- Evaluacion comparativa de cuantizacion: sirve como punto de partida para medir degradacion end-to-end frente al modelo BF16 en tareas de vision, audio y lenguaje (no hay metricas publicadas de estas pruebas).
- Despliegue educativo o prototipado: el modelo esta en safetensors y ONNX, con codigo custom y tokenizador incluidos, lo que facilita experimentos locales con licencia Apache 2.0 sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las comprobaciones existentes son a nivel de reconstruccion de pesos (error L2 relativo medio 0.08212, maximo 0.08450), no puntuaciones de precision en lenguaje, vision o audio, y no deben interpretarse como resultados del modelo BF16 upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el repositorio ocupa 26.9 GB de safetensors en disco, excluyendo activos de runtime; no es una estimacion de memoria de ejecucion).
- GPU recomendadas: no disponible explicitamente; el formato NVFP4 requiere GPUs con soporte nativo de FP4, como las de arquitectura Blackwell (serie B200/GB200) u otras compatibles con NVFP4.
- Cabe en GPU consumer: no disponible; depende del soporte NVFP4 del hardware y del cargador utilizado.
- Opciones de despliegue: no disponible en la informacion proporcionada. Se indica que se necesita un cargador que soporte MiniCPM-o 5.5 y W4A16 NVFP4 por experto con gate/up separados; no se verifica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica modelos comparables de la misma categoria (multimodal any-to-any MoE de ~35B) con datos de rendimiento o contexto publicados en esta ficha.

## Limitaciones y advertencias

- No es una release oficial de OpenBMB: es una conversion comunitaria que modifica la representacion de pesos y la configuracion asociada.
- Riesgo de alucinacion: no se han evaluado metricas end-to-end del modelo cuantizado; la degradacion de calidad frente al BF16 es desconocida.
- El formato NVFP4 con gate/up separado puede no ser un reemplazo directo de las recetas BF16 del modelo upstream; el ejemplo original de carga BF16 no esta verificado para esta variante.
- Activas no calibradas para FP4 (`input_scale` = 1) y sin cuantizacion del KV cache; el rendimiento en contextos largos no esta documentado.
- Idiomas limitados a ingles y chino; no hay confirmacion de soporte en castellano.
- Revision de componentes personalizados: el repositorio incluye codigo Python custom y activos de vocoder serializados que deben revisarse antes de cargar en produccion.
- Fijar una revision concreta para reproducibilidad, dado que el recuento de parametros no esta verificado y el repositorio puede actualizarse.
- Licencia Apache 2.0: permite uso comercial, pero los componentes heredados del modelo upstream y el codigo custom deben cumplir la atribucion correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vikassridhar/MiniCPM-o-5_5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio de codigo original: https://github.com/OpenBMB/MiniCPM-o
- Revision del modelo base citada: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/b2edea784972888c43d42ce5c76d97ea5814d4b9
- Archivo de verificacion: https://huggingface.co/vikassridhar/MiniCPM-o-5_5-NVFP4/blob/main/verification.json
- Licencia: https://huggingface.co/vikassridhar/MiniCPM-o-5_5-NVFP4/blob/main/LICENSE
