# rnuthman/Caveling-2-Mini-MTPLX-Optimized-Speed

## Resumen

Caveling-2-Mini-MTPLX-Optimized-Speed es un empaquetado no oficial del modelo caveling-2-mini, un fine-tune de caveman-so sobre thinkingmachines/Inkling-2-Mini de Thinking Machines Lab. El pack lo publica el usuario rnuthman y esta pensado para ejecucion local en Apple silicon mediante MTPLX 2.13.3, la herramienta de conversion del proyecto MTPLX (forja Inkling, receta `speed`). No ha sido creado, revisado ni respaldado por caveman-so, Thinking Machines Lab ni el proyecto MTPLX.

El modelo base es multimodal (image-text-to-text) con arquitectura tipo Inkling, que combina capas de atencion, capas de expertos con enrutador, compuertas de bucle (loop gates), un codificador de vision y un drafter para decodificacion especulativa. Cuenta con 27.530.496.048 parametros totales (unos 27,5 mil millones) y el pack ocupa 17,2 GB en el repositorio, con pesos de 17,21 GB. La model card original de Caveling 2 Mini indica que solo se ajustaron las capas de atencion; el resto de tensores (expertos, enrutador, compuertas de bucle, vision y drafter) son identicos byte a byte a Inkling 2 Mini.

La relevancia de este pack es practica: reduce el coste de lectura de pesos por token al cuantizar a 8 bits las proyecciones de atencion y el vocabulario de salida, pasando de unos 5,5 GB a unos 3,7 GB por token. Mantiene los pesos NVFP4 de los primeros 20 expertos y recodifica los cuatro ultimos de MXFP8 a NVFP4. Esta orientado a desarrolladores que quieran probar el modelo en Mac con Apple silicon sin montar infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Inkling (atencion + expertos con enrutador + compuertas de bucle + codificador de vision + drafter especulativo) |
| Parametros totales | 27.530.496.048 (unos 27,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en grupos de 64 (atencion y vocabulario), NVFP4 (expertos), BF16 (proyeccion attn_sink_proj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack MTPLX, libreria mtplx) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini, del que deriva Caveling 2 Mini, emplea una arquitectura con capas de atencion, capas de expertos con enrutador, compuertas de bucle, un codificador de vision y un drafter para decodificacion especulativa. La model card de Caveling 2 Mini indica que solo se ajustaron las capas de atencion y que el resto de tensores son identicos byte a byte al modelo original; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Este pack concreto no reentrena el modelo: aplica una receta de cuantizacion. Las proyecciones de atencion de las 24 capas y el vocabulario de salida se almacenan a 8 bits en grupos de 64 (144 tensores de atencion, mas el vocabulario, 145 matrices a 8 bits en total), mientras que las 24 proyecciones `attn_sink_proj` permanecen en BF16. Los primeros 20 expertos conservan sus pesos NVFP4 publicados y los cuatro ultimos se recodifican de MXFP8 a NVFP4. El codificador de vision y el drafter DSpark conservan sus valores publicados: la construccion compara los 422 tensores de vision byte a byte y el SHA-256 del drafter contra el origen, y rechaza el pack si no coinciden (vision-audit.json). El sampler recomendado es el propio del modelo: temperatura 1.0, top-p 1.0, sin top-k.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, etiqueta conversational).
- Procesamiento de imagenes junto con texto, gracias al codificador de vision conservado del modelo base.
- Generacion de codigo, segun la etiqueta `coding` del pack.
- Decodificacion especulativa mediante el drafter DSpark incluido en el modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el pack esta optimizado para Apple silicon y reduce el peso leido por token a unos 3,7 GB, lo que permite usarlo en un portatil o estacion Mac para autocompletado y explicacion de codigo sin depender de la nube.
- Prototipado de aplicaciones multimodales: al conservar el codificador de vision, puede procesar pares imagen-texto (descripcion de capturas, extraccion de datos de documentos escaneados) en un entorno de desarrollo local.
- Evaluacion de modelos en escritorio: util para investigadores que quieran comparar el comportamiento de Caveling 2 Mini frente a Inkling 2 Mini sin montar un cluster de GPU.
- Pruebas de decodificacion especulativa: el drafter incluido permite medir el efecto del empaquetado en la velocidad de generacion en hardware Apple, aunque la model card advierte que no se han medido la aceptacion del drafter ni la concordancia con los pesos sin cuantizar.
- Desarrollo de asistentes conversacionales offline: el pipeline conversational y la licencia Apache 2.0 facilitan integrarlo en herramientas internas que deban funcionar sin conexion.
- Educacion y demos tecnicas: permite mostrar tecnicas de cuantizacion (8 bits en grupos de 64, NVFP4) y de empaquetado de modelos en charlas o talleres con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las filas de velocidad de una sola ejecucion en mtplx_runtime.json son una comprobacion de carga en un Mac, no un benchmark, y que no se han medido la aceptacion del drafter ni la concordancia con los pesos sin cuantizar de Caveling. Las cifras publicadas para packs de Inkling 2 Mini no son trasladables a este pack.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el pack esta pensado para memoria unificada de Apple silicon. Los pesos ocupan 17,21 GB, por lo que se necesita un Mac con al menos esa cantidad de memoria unificada disponible, con margen para el contexto y el runtime.
- GPU recomendadas: no se indican GPU dedicadas; el destino declarado es Apple silicon (macOS, mlx).
- Cabe en GPU de consumo: no confirmado para GPU dedicadas; en Apple silicon depende del modelo de chip y de la memoria unificada (los equipos con 24 GB o mas son el minimo razonable dado el tamano de pesos).
- Opciones de despliegue: MTPLX mediante `mtplx serve --model /ruta/al/pack`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: no disponibles. La model card solo incluye una comprobacion de carga en un Mac, sin cifras de benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caveling-2-Mini-MTPLX-Optimized-Speed (este pack) | 27,5 mil millones | no disponible | MTPLX, 8 bits + NVFP4, 17,21 GB | Apache 2.0 | Hugging Face, 127 descargas |
| caveman-so/caveling-2-mini (base) | no disponible en la informacion | no disponible | safetensors original | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (origen) | no disponible en la informacion | no disponible | safetensors original | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Pack no oficial: no ha sido creado, revisado ni respaldado por caveman-so, Thinking Machines Lab ni el proyecto MTPLX.
- La cuantizacion introduce perdida de fidelidad respecto a los pesos originales; no se ha medido la concordancia con los pesos sin cuantizar de Caveling.
- No se han medido la aceptacion del drafter ni el rendimiento real; las cifras de velocidad del runtime son una comprobacion de carga en un unico Mac.
- Las cifras publicadas para packs de Inkling 2 Mini no son aplicables a este pack.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Restricciones de uso: la licencia es Apache 2.0, pero el modelo base Inkling 2 Mini esta sujeto ademas a la politica de uso aceptable de Thinking Machines Lab.
- El modelo solo fue ajustado en las capas de atencion segun su model card; el resto de capacidades hereda el comportamiento de Inkling 2 Mini sin modificaciones.
- Dependencia de la herramienta MTPLX y de macOS/Apple silicon; no se documentan rutas de despliegue alternativas.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/rnuthman/Caveling-2-Mini-MTPLX-Optimized-Speed
- Modelo base del pack: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog o repositorio del pack: no disponibles en la informacion proporcionada.
