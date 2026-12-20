# Xylolabs/Hy4-GGUF

## Resumen

Hy4-GGUF es la distribucion cuantizada en formato GGUF de Hy4, un modelo multimodal de tipo image-text-to-text desarrollado por Tencent y empaquetado por Xylolabs. El modelo base emplea una arquitectura Mixture of Experts (MoE) con aproximadamente 770.000 millones de parametros totales, lo que lo situa en la categoria de modelos frontera de gran escala, y esta orientado a tareas conversacionales con entrada de imagen y texto.

La relevancia de esta publicacion reside en que permite ejecutar un modelo MoE multimodal de gran tamano en llama.cpp, fuera de infraestructura propietaria, mediante cuantizaciones que reducen el peso desde cientos de gigabytes hasta rangos mas manejables. Xylolabs publica 13 particiones por cuantizacion, junto con proyectores de vision (`mmproj`) y una matriz de importancia para cuantizacion, ademas de metricas de fidelidad (divergencia KL y acuerdo top-1) frente al modelo BF16 de referencia.

El soporte en llama.cpp llega a traves de un pull request aun no fusionado en el momento de la publicacion, por lo que el despliegue requiere compilar una rama especifica. La licencia es la Tencent Hy License 1.0, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, image-text-to-text |
| Parametros totales | 769.907.408.797 (~770B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`) |
| Formato de pesos | GGUF (13 particiones por cuantizacion) + proyectores `mmproj` BF16/Q8_0 + imatrix |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4, es un transformer MoE multimodal con unos 770.000 millones de parametros totales. La distribucion GGUF conserva la estructura MoE del modelo original y anade un proyector de vision separado (`mmproj-Hy4-BF16.gguf` de 2,7 GB y `mmproj-Hy4-Q8_0.gguf` de 1,6 GB) que permite la inferencia image-text-to-text en llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion: Xylolabs proporciona una matriz de importancia (`Hy4.imatrix.gguf`, 2,4 GB) y cuantizaciones calibradas, acompanadas de mediciones de fidelidad frente al BF16 en WikiText-2, chat y texto held-out. La implementacion requiere el pull request #32517 de llama.cpp, con la restriccion de mantener `--ubatch-size` en 8192 o inferior para evitar salidas incorrectas en esa build.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla Jinja (`--jinja`).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante los proyectores de vision.
- Razonamiento y generacion de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Modo thinking o capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en produccion con llama.cpp: el modelo puede recibir imagenes junto con prompts de texto mediante `mmproj-Hy4-Q8_0.gguf`, adecuado para pipelines on-premise donde no se quiere depender de APIs externas.
- Atencion al cliente automatizada en ingles o chino: las cuantizaciones Q4_K_M y superiores mantienen un acuerdo top-1 por encima del 90% en WikiText-2, lo que las hace viables para conversaciones multi-turno con plantilla Jinja.
- Procesamiento documental con imagenes: extraccion y descripcion de contenido visual en flujos de digitalizacion, aprovechando la naturaleza multimodal del modelo.
- Despliegue en servidor con `llama-server`: el modelo expone un endpoint compatible con la API de llama.cpp, lo que permite integrarlo en aplicaciones existentes sin reescribir el cliente.
- Investigacion sobre cuantizacion y fidelidad: el repositorio publica metricas KL y top-1 por cuantizacion, util para estudiar el compromiso entre tamano y calidad en modelos MoE de gran escala.
- Evaluacion comparativa de MoE multimodal: permite medir el rendimiento de un MoE de ~770B en hardware propio frente a alternativas propietarias, siempre que se cumpla la licencia.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente al modelo BF16 (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 818,5 GB | 0,0373 | 94,6% | 0,1187 | 93,3% | 0,0173 | 96,0% |
| Xylolabs Q6_K | 638,3 GB | 0,0431 | 93,8% | 0,1235 † | 92,8% | 0,0188 | 95,5% |
| Xylolabs Q4_K_M | 464,1 GB | 0,0920 | 90,8% | 0,1590 † | 91,3% | 0,0408 | 93,8% |
| Xylolabs IQ3_S | 328,0 GB | 0,3237 | 82,8% | 0,2851 † | 87,3% | 0,1535 | 88,1% |
| Xylolabs IQ2_XXS | 219,4 GB | 0,8881 | 70,1% | 0,5610 † | 80,7% | 0,4522 | 80,3% |

† La calibracion solapa con el texto de prueba de chat; comparar con WikiText-2 y held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~219 GB para IQ2_XXS hasta ~818 GB para Q8_0 (tamano de los pesos en disco; en inferencia hay que sumar overhead de contexto y proyectores).
- GPU recomendadas: no disponible de forma explicita; por el volumen de pesos se requiere infraestructura multi-GPU de centro de datos (clase H100/A100 en configuraciones multiples).
- Cabe en consumer GPU: no, ni siquiera la cuantizacion mas agresiva (IQ2_XXS, 219,4 GB) entra en una RTX 4090 (24 GB).
- Opciones de despliegue: llama.cpp (build con el PR #32517), `llama-cli` y `llama-server`; por tamanos, el uso de `-ngl 99` descarga todas las capas a GPU.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El ejemplo de ejecucion usa `-c 8192` y recomienda `--ubatch-size` <= 8192.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Las alternativas naturales serian otros MoE multimodales de gran escala (por ejemplo, familias de modelos abiertos de ~100B-400B activos), pero no hay cifras de parametros, contexto ni rendimiento en el material disponible para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino (en, zh); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos MoE de gran escala tienden a alucinar en tareas abiertas, pero no hay datos concretos.
- Sesgos conocidos: no disponible.
- Licencia: Tencent Hy License 1.0, con restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Requiere un pull request no fusionado de llama.cpp (#32517); la build puede cambiar y la estabilidad no esta garantizada.
- `--ubatch-size` debe mantenerse en 8192 o inferior; valores superiores pueden producir salidas incorrectas.
- Las metricas de chat de Q6_K, Q4_K_M, IQ3_S e IQ2_XXS estan marcadas con † por solapamiento de calibracion con el texto de prueba; no son comparables directamente con WikiText-2 o held-out.
- El repo ocupa 2474,9 GB en total; la descarga y el almacenamiento requieren planificacion de infraestructura.
- El contexto maximo no esta documentado; el ejemplo usa 8192 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte Hy4: https://github.com/ggml-org/llama.cpp/pull/32517
- Licencia: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/LICENSE
- Benchmarks: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/BENCHMARKS.md
