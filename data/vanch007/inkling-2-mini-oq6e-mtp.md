# vanch007/Inkling-2-Mini-oQ6e-mtp

## Resumen

Inkling-2-Mini-oQ6e-mtp es una cuantizacion mixta en formato MLX del modelo thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo mixture-of-experts con bucle interno ("looped MoE") desarrollado por Thinking Machines. El checkpoint ha sido producido por el usuario vanch007 mediante la herramienta oQ (oMLX v0.8.1) con calibracion por imatrix (128 muestras x 512 tokens) y esta pensado para ejecucion local en Apple Silicon.

El modelo base tiene 26.4B parametros totales y 3.4B activos (5.4B activos efectivos a lo largo de las 3 pasadas de su bucle intermedio). Esta version cuantizada conserva un promedio efectivo de 5.352 bits por peso en el modelo de lenguaje y el codificador de vision, e incluye el borrador de decodificacion especulativa DSpark original en `mtp.safetensors` para el modo Lightning MTP de oMLX.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 26B en hardware de consumo Apple con un uso de memoria de entre 19 y 23 GiB segun el contexto, manteniendo una precision razonable gracias a la cuantizacion mixta por capas y a la preservacion de los expertos enrutados en su formato NVFP4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con bucle interno (looped MoE), codificador de vision y borrador especulativo DSpark (MTP) |
| Parametros totales | 26.4B en el modelo base; 27.024B logicos en el checkpoint cuantizado (incluye vision y borrador) |
| Parametros activos | 3.4B activos; 5.4B activos efectivos con el bucle de 3 pasadas |
| Longitud de contexto | No disponible (se han medido 1K y 16K en las pruebas de memoria) |
| Tipos de cuantizacion | Mixta: NVFP4 grupo 16, affine 6-bit grupo 64, affine 8-bit grupo 64, BF16 y FP32 (promedio 5.352 bits/peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal con un mecanismo de bucle intermedio ("inkling2_loop") que repite un bloque de capas tres veces, de modo que, aunque solo 3.4B parametros estan activos por token, el computo efectivo equivale a 5.4B parametros activos. Incluye un codificador de vision (0.318B parametros logicos) y un borrador de decodificacion especulativa DSpark (0.318B parametros) empaquetado en `mtp.safetensors` para acelerar la generacion mediante MTP (multi-token prediction).

La cuantizacion aplicada por vanch007 mantiene los expertos enrutados de las capas 0 a 19 en su formato NVFP4 original (20.384B parametros logicos, 76.3% del total), convierte los expertos MXFP8 de las capas 20 a 23 a affine 6-bit (4.077B parametros), y promueve 58 tensores sensibles no expertos (embeddings, cabeza de vocabulario y proyecciones clave de atencion) a affine 8-bit (1.572B parametros). El codificador de vision y el borrador DSpark se mantienen en BF16, mientras que el router y los controladores del bucle permanecen en FP32. El repositorio ocupa 17.9 GB y requiere oMLX 0.8.1 o superior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y resolucion de problemas, evaluado en la suite de 210 preguntas con ARC-C, CMMLU, GSM8K, MMLU-Pro y TruthfulQA.
- Procesamiento de imagenes mediante el codificador de vision integrado.
- Decodificacion especulativa acelerada mediante el borrador DSpark (MTP) incluido en el checkpoint.
- Razonamiento en multiples pasos gracias al bucle interno de 3 pasadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para ejecutarse en Macs con chip Apple (probado en M3 Max de 128 GB) mediante oMLX 0.8.1, ocupando entre 19.18 y 23.22 GiB de memoria segun el contexto, lo que permite disponer de un modelo de 26B en un portatil o sobremesa de consumo.
- Asistente multimodal de escritorio: al aceptar entrada de imagen y texto, puede usarse como asistente local que responde preguntas sobre capturas de pantalla, documentos escaneados o fotografias sin enviar datos a la nube.
- Generacion de texto conversacional de baja latencia: con 24.6 tok/s en decodificacion a contexto 1024 y 27.0 tok/s a 4096 (con DSpark MTP activado), es adecuado para chat interactivo local en un unico flujo.
- Evaluacion comparativa de cuantizaciones: la distribucion de bits documentada por capa y tipo de tensor permite a investigadores medir el impacto de la cuantizacion mixta frente al modelo base en tareas de razonamiento (ARC-C, GSM8K, MMLU-Pro).
- Prototipado de pipelines de vision-lenguaje: util para desarrolladores que quieran probar arquitecturas looped MoE multimodales en local antes de desplegar en infraestructura mayor.
- Investigacion sobre decodificacion especulativa: el borrador DSpark incluido permite estudiar el efecto de MTP en throughput y latencia en hardware Apple.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con licencia Apache 2.0, encaja en escenarios donde no se permite enviar datos a servicios externos.

## Benchmarks y rendimiento

Evaluacion realizada en Apple M3 Max de 128 GB con oMLX 0.8.1 y DSpark MTP activado:

| Metrica | Resultado |
|---|---|
| Suite de inteligencia de 210 preguntas (ARC-C, CMMLU, GSM8K, MMLU-Pro, TruthfulQA) | 168/210 (80.00%) |
| Memoria pico a contexto 1K | 19.18 GiB |
| Memoria pico a contexto 16K | 23.22 GiB |
| Decodificacion en un flujo, pp1024 | 24.6 tok/s |
| Decodificacion en un flujo, pp4096 | 27.0 tok/s |

No se han publicado resultados desglosados por benchmark ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: 19.18 GiB de pico con contexto de 1K y 23.22 GiB con contexto de 16K, medidos en Apple M3 Max de 128 GB.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (para contexto corto) y 48 GB o mas para contextos largos; probado en M3 Max de 128 GB.
- Compatibilidad con GPU de consumo: si, en chips Apple Silicon con memoria unificada suficiente; no hay datos sobre GPUs NVIDIA o AMD en la informacion disponible.
- Opciones de despliegue: exclusivamente oMLX 0.8.1 o superior (formato MLX). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24.6 tok/s (pp1024) y 27.0 tok/s (pp4096) en decodificacion de un solo flujo con DSpark MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ6e-mtp (esta ficha) | 26.4B totales / 3.4B activos (5.4B efectivos) | No disponible | 168/210 (80.00%) en suite propia | Apache 2.0 | Hugging Face, formato MLX |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26.4B totales / 3.4B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otras alternativas MoE multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de oMLX: el checkpoint requiere oMLX 0.8.1 o superior y no es compatible con otros runtimes (vLLM, llama.cpp, Ollama) en su formato actual.
- Restriccion de plataforma: el formato MLX esta orientado a Apple Silicon, por lo que no puede desplegarse en GPUs NVIDIA o AMD sin reconversion.
- Cuantizacion agresiva: el promedio de 5.352 bits/peso implica perdida de precision respecto al modelo base; no se han publicado comparativas directas de rendimiento entre ambos.
- Riesgo de alucinacion: no se dispone de datos especificos sobre tasas de alucinacion, aunque la evaluacion incluye TruthfulQA dentro de la suite agregada.
- Idiomas: no se especifica que idiomas soporta el modelo.
- Contexto: no se documenta la longitud maxima de contexto; las pruebas solo cubren hasta 16K.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base.
- Recuento de parametros: el autor advierte que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Uso en produccion: el checkpoint tiene un uso muy limitado (322 descargas, 1 like) y no cuenta con validacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-oQ6e-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- X (Twitter) del autor: https://x.com/vanchYe
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
