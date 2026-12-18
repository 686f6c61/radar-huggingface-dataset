# nivhypyr/Contour-C1-95B-A7B-GGUF

## Resumen

Contour C1-95B-A7B es una recuantizacion GGUF no oficial de precisión mixta del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, desarrollada por Nived Rajendran (@nivhypyr) como proyecto de investigacion independiente. El objetivo es comprimir los expertos enrutados del modelo a aproximadamente 2,7 bits por peso mediante una tecnica de cuantizacion guiada por sensibilidad informada por activaciones, reduciendo el peso total a 37,5 GB para que el modelo pueda residir completamente en memoria en un Mac Apple Silicon de 64 GB sin streaming desde SSD ni crecimiento de swap.

El modelo almacena 98,49 mil millones de parametros con 6,76 mil millones activos por token, lo que lo sitúa en la categoria de modelos MoE de gran escala pero con coste de inferencia de un modelo mucho menor. En un Apple M5 Max de 40 nucleos GPU y 64 GB de memoria unificada alcanza 66,3 tokens/s de generacion y alrededor de 1.200 tokens/s de procesamiento de prompt con llama.cpp en Metal. Es un modelo de razonamiento que piensa antes de responder y que expone un parametro `reasoning_effort` en su plantilla de chat.

La relevancia actual reside en que demuestra que es posible ejecutar localmente un MoE de casi 100.000 millones de parametros en hardware de consumo de gama alta (Mac de 64 GB) manteniendo una divergencia KL de solo 0,0075 frente a la fuente en posiciones retenidas, algo que hasta hace poco requeria GPUs de centro de datos. Se trata de una version preliminar de investigacion (v0.1) con evaluacion limitada a un unico equipo y conjuntos de prueba pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y capa MTP (multi-token prediction); 28 capas MoE |
| Parametros totales | 98.492.739.295 (98,49B) |
| Parametros activos | 6,76B |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo; KV cache de ~10 KiB por token (~1,25 GiB a 128k) |
| Tipos de cuantizacion | Q2_K (expertos enrutados), MXFP4 (down-projections de expertos en capas 10, 12, 13, 14 en numeracion llama.cpp), Q8_0 / F32 (atencion, atencion lineal, expertos compartidos, FFN densos, routers, embeddings, cabeza de salida); media global 3,05 bits/peso, expertos enrutados 2,74 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (dos variantes: llama.cpp y ds4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 28 capas MoE, atencion lineal ademas de atencion estandar, expertos compartidos, FFN densos y una capa MTP (multi-token prediction). Los expertos enrutados representan la mayor parte de los 98,49B parametros almacenados, pero solo 6,76B se activan por token. El modelo base fue desarrollado y entrenado por Mistral AI; esta ficha solo describe la recuantizacion, no el entrenamiento original, del que no se dispone informacion en la documentacion proporcionada.

La innovacion de Contour es la cuantizacion mixta guiada por sensibilidad: la precision se reparte de forma desigual, comprimiendo agresivamente los pesos de los expertos enrutados a Q2_K usando informacion de importancia medida sobre las activaciones reales del propio modelo, mientras que los componentes mas sensibles (atencion, atencion lineal, expertos compartidos, routers, embeddings y cabeza de salida) conservan Q8_0 o F32 sin cambios respecto a la fuente. Las down-projections de expertos en cuatro capas concretas se mantienen en MXFP4, el formato nativo de expertos del modelo original. El informe tecnico con la metodologia detallada esta en preparacion y no publicado, por lo que la recuantizacion no se declara totalmente reproducible. Los dos ficheros GGUF (llama.cpp y ds4) contienen los mismos bloques de pesos cuantizados byte a byte; solo difieren nombres, numeracion de capas y algunos parametros float32, con una divergencia KL entre ambos de 0,0075 (wiki) y 0,0026 (codigo) y coincidencia en la prediccion top-1 del 98,7% y 99,7%.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento: el modelo piensa antes de responder y el esfuerzo de razonamiento se controla mediante `reasoning_effort` en la plantilla de chat (`"high"` por defecto).
- Razonamiento multi-paso para problemas complejos; el autor recomienda reservar 8k o mas tokens nuevos en problemas dificiles (las respuestas de sus pruebas consumieron entre 0,8k y 3,5k tokens).
- Generacion de codigo: la evaluacion incluye un conjunto de codigo y la divergencia KL se midio tambien sobre codigo.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible; el pipeline es text-generation.
- Plantilla de chat oficial embebida en el fichero GGUF, aplicada por defecto por llama-server.
- Compatible con endpoints del Hub (`endpoints_compatible`).

## Casos de uso

- Inferencia local en Mac Apple Silicon de 64 GB: el modelo reside completo en memoria (34,92 GiB de pesos, sin swap) y genera a 66,3 tokens/s, lo que permite usarlo como asistente personal o de desarrollo sin conexion a la nube ni coste por token.
- Razonamiento y resolucion de problemas complejos en local: con el modo de razonamiento activado y hasta 32k de contexto, es adecuado para tareas de analisis que requieren cadenas de pensamiento largas (0,8k-3,5k tokens de respuesta) sin enviar datos sensibles a terceros.
- Asistencia de programacion offline: la evaluacion sobre codigo y la ventana de 32k permiten usarlo para revisar, explicar y generar codigo en entornos con requisitos de privacidad, siempre que se acepte la licencia de Mistral.
- Servidor de inferencia local con llama-server: el comando documentado (`llama-server -m ... -c 32768 -ngl 999 --port 8080`) expone una API HTTP compatible con endpoints, util para integrar el modelo en herramientas internas o pipelines de desarrollo.
- Experimentacion en investigacion sobre compresion de modelos: el proyecto sirve como caso de estudio reproducible de cuantizacion mixta guiada por sensibilidad en MoE, con ficheros y hashes SHA-256 publicados para verificar la integridad de los pesos.
- Evaluacion comparativa de motores de inferencia: al ofrecer el mismo modelo en formato llama.cpp y ds4, permite medir diferencias de rendimiento entre motores (ds4 resulto aproximadamente 2x mas lento en generacion y 5x mas lento en procesamiento de prompt que llama.cpp en este modelo).
- Procesamiento de documentos largos: con 32k de contexto y un KV cache de solo ~0,3 GiB a 32k, puede analizar documentos extensos en local con un consumo de memoria adicional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que la evaluacion es preliminar, con conjuntos pequenos y en una sola maquina, y remite a la seccion "Evaluation status" de la model card antes de fiarse de cualquier cifra.

Las unicas metricas publicadas son de rendimiento de inferencia y de fidelidad de la cuantizacion, medidas en un Apple M5 Max (GPU de 40 nucleos, 64 GB de memoria unificada, macOS 27.0.1, llama.cpp `3ea58b1` con Metal y todas las capas en GPU):

| Medicion | Resultado | Estado |
|---|---|---|
| Pesos residentes en memoria | 34,92 GiB | Medido |
| RSS pico del proceso, `llama-server -c 32768` | 34,11 GiB (excluye algunas asignaciones de Metal) | Medido |
| Crecimiento de swap durante las ejecuciones | ninguno | Medido |
| Procesamiento de prompt, 512 / 4.096 tokens (llama-bench) | 1.198 / 1.210 tok/s | Medido |
| Generacion (llama-bench tg128) | 66,3 tok/s | Medido |
| Procesamiento / generacion con 8k-13,6k tokens de contexto (llama-server) | 1.126-1.158 / 60,6-64,1 tok/s | Medido |
| KV cache | ~10 KiB por token: ~0,3 GiB a 32k, 1,25 GiB a 128k | Calculado de la arquitectura, no medido |
| Divergencia KL entre los ficheros llama.cpp y ds4 (1.024 posiciones retenidas) | 0,0075 (wiki) y 0,0026 (codigo) | Medido |
| Coincidencia top-1 entre ambos ficheros | 98,7% y 99,7% | Medido |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,92 GiB de pesos residentes; con contexto de 32k el proceso pico ronda 34,11 GiB de RSS mas asignaciones Metal no contabilizadas. El autor indica que funciona completamente residente en un Mac de 64 GB sin streaming ni swap.
- GPU recomendadas: Apple M5 Max de 40 nucleos GPU con 64 GB de memoria unificada es el unico hardware con mediciones publicadas. No hay datos para GPUs NVIDIA o AMD.
- Compatibilidad con Mac de 48 GB: la model card comienza a discutir el caso de los Mac de 48 GB pero el texto disponible se corta ("48 GB Macs: Not..."), por lo que no se puede confirmar si cabe en esa configuracion.
- Cabe en GPU de consumo: si, en Mac Apple Silicon de 64 GB segun las mediciones; no hay datos sobre RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: llama.cpp (recomendado; requiere un build con soporte NemoChonk, PR #35028 fusionado el 2026-12-17 o posterior, probado en el commit `3ea58b1`) y ds4 (DwarfStar), con el comando `./ds4-server --metal -m ... --ctx 32768 --port 8000`.
- Latencia y throughput: 66,3 tok/s de generacion y ~1.200 tok/s de procesamiento de prompt en M5 Max con llama.cpp; con contexto de 8k-13,6k tokens, 60,6-64,1 tok/s de generacion y 1.126-1.158 tok/s de prompt. ds4 es aproximadamente 2x mas lento en generacion y 5x mas lento en procesamiento de prompt en este modelo.
- Ajustes de muestreo recomendados por Mistral: `--temp 1.0 --top-p 1.0 --min-p 0.005`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de sus alternativas en la informacion proporcionada. La siguiente tabla compara solo los datos estructurales conocidos de este modelo con su fuente directa; para otras alternativas de la misma categoria los datos no estan disponibles.

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contour C1-95B-A7B (esta ficha) | 98,49B / 6,76B | 32k en ejemplos (KV ~10 KiB/token) | GGUF mixto, 37,5 GB, 3,05 bits/peso | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | no disponible en la informacion | no disponible | no disponible (formato nativo con expertos MXFP4) | no disponible | Hugging Face (revision `9cd610c3`) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Version preliminar de investigacion (v0.1): el autor advierte que los resultados son preliminares, provienen de conjuntos de evaluacion pequenos y de una sola maquina, y recomienda leer la seccion "Evaluation status" antes de fiarse de cualquier cifra.
- Metodologia no publicada: el informe tecnico esta en preparacion, por lo que la recuantizacion no se declara totalmente reproducible.
- Proyecto no oficial: no esta afiliado ni respaldado por Mistral AI; es una recuantizacion no oficial del modelo base.
- Riesgo de degradacion por cuantizacion: los expertos enrutados se comprimen a ~2,7 bits por peso (Q2_K), lo que puede degradar tareas sensibles a la precision; la divergencia KL frente a la fuente no se reporta en la informacion disponible.
- Licencia: mistral-5-ecosystem-open-weight-license; es necesario revisar `LICENSE.md` para conocer las restricciones de uso comercial, que no se detallan en la informacion proporcionada.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue.
- Tool calling, agentes, vision y audio: no disponibles en la documentacion; no asumir su soporte en produccion.
- Requisito de version de llama.cpp: necesita un build con soporte NemoChonk (PR #35028 o posterior); versiones anteriores no cargaran el modelo.
- Modo de razonamiento: consume muchos tokens nuevos (0,8k-3,5k en las pruebas del autor, con recomendacion de reservar 8k o mas en problemas dificiles), lo que afecta a la latencia percibida y al coste de contexto.
- Rendimiento de ds4: aproximadamente 2x mas lento en generacion y 5x mas lento en prompt que llama.cpp en este modelo.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible; al ser un modelo de razonamiento recuantizado, conviene validar sus salidas en aplicaciones criticas.
- Compatibilidad con Mac de 48 GB: la model card se corta en ese punto, por lo que no se puede confirmar el soporte.
- Cero adopcion publicada: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nivhypyr/Contour-C1-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/nivhypyr
- Motor ds4 (DwarfStar): https://github.com/devteapot/ds4
- Repositorio de llama.cpp (PR #35028 con soporte NemoChonk): no se proporciona URL directa en la informacion disponible
- Informe tecnico de la metodologia: en preparacion, no publicado
