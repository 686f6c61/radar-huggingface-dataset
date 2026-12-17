# unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x

## Resumen

`unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x` es una cuantizacion en formato SiOQ (7,6 bits por peso, variante NVFP4) del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario unigilby. Se trata de un repositorio de artefactos de pesos preparados para ejecucion de bajo nivel sobre hardware Blackwell (sm_12x), con un tamano de repo de 34,1 GB y licencia Apache 2.0. No es un modelo entrenado desde cero, sino una distribucion derivada y optimizada del modelo original de Qwen.

El modelo base es un Mixture of Experts (MoE) de 35B parametros totales con 3B activos por token, segun se deduce de la nomenclatura `35B-A3B` del identificador. Esta ficha cubre la variante cuantizada SiOQ, que conserva la arquitectura del modelo original pero modifica el formato de almacenamiento y el runtime de ejecucion.

La model card indica explicitamente que el repositorio ha sido movido a `OpenSiOQ/Qwen4-35B-A3B` (subcarpeta `7.6bpw-NVFP4/`), donde se consolidan todas las releases SiOQ bajo contenedores canonicos universales (`SIOQ_ABI_CANONICAL = 16`). El runtime asociado es `gilby/TensorFold` en la rama `sioq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (segun nomenclatura del modelo base) |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador `A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ 7,6 bpw (variante NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ (contenedor canonico `SIOQ_ABI_CANONICAL = 16`), libreria `tensorfold` |
| Tamano del repositorio | 34,1 GB |
| Hardware objetivo | Blackwell sm_12x (tambien compatible con Volta sm_70 en el repo consolidado) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `Qwen/Qwen4-35B-A3B`, un modelo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El identificador del pipeline (`image-text-to-text`) sugiere capacidades multimodales de entrada imagen y salida texto, aunque la model card de esta variante cuantizada no detalla la arquitectura interna ni los datos de entrenamiento del modelo base.

La informacion disponible sobre el proceso de cuantizacion es limitada: se trata de una conversion a formato SiOQ de 7,6 bits por peso, con contenedores canonicos universales que permiten ejecucion zero-copy en arquitecturas Blackwell sm_12x y Volta sm_70. No se proporcionan datos sobre el dataset de calibracion, el procedimiento de cuantizacion (GPTQ, AWQ, cuantizacion post-entrenamiento propia de SiOQ), ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documenta ninguna innovacion de decodificacion especulativa ni atencion lineal en esta variante.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan capacidades especificas en la model card de la cuantizacion.
- Capacidades multimodales: el pipeline `image-text-to-text` indica soporte de entrada de imagen con salida de texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece vacio).
- Capacidades especiales (modo thinking, audio, vision): el pipeline sugiere vision; no se confirma modo thinking ni audio.
- Ejecucion optimizada en hardware Blackwell sm_12x mediante runtime TensorFold (rama `sioq`).

## Casos de uso

- Inferencia multimodal en produccion sobre GPUs Blackwell: el formato SiOQ 7,6 bpw con ejecucion zero-copy en sm_12x permite servir el modelo Qwen4-35B-A3B con menor huella de memoria que la version en precision completa, adecuado para pipelines de vision-lenguaje donde se requiere reduccion de VRAM.
- Despliegue en entornos con memoria restringida: al comprimir 35B parametros a 7,6 bpw (aproximadamente 34 GB de pesos), el modelo puede cargarse en GPUs de 40-48 GB como A100 40GB o L40S, donde la version bf16 no cabria.
- Integracion en pipelines de investigacion sobre cuantizacion: util para estudiar el impacto del formato SiOQ en calidad de salida frente a otras cuantizaciones (GGUF Q4/Q5, AWQ, GPTQ) del mismo modelo base.
- Evaluacion comparativa de runtimes: el uso de TensorFold con contenedores canonicos universales permite comparar rendimiento entre Blackwell sm_12x y Volta sm_70 sin duplicar artefactos.
- Prototipado de aplicaciones MoE eficientes: con 3B parametros activos por token, el modelo ofrece throughput elevado en tareas de generacion de texto y vision-lenguaje, adecuado para prototipos que priorizan velocidad de inferencia sobre maxima calidad.
- Referencia para migracion de repositorios: este repo documenta el patron de consolidacion hacia `OpenSiOQ`, util para equipos que gestionan multiples cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 34 GB para los pesos en formato SiOQ 7,6 bpw (tamano del repo 34,1 GB), mas overhead de contexto y activaciones; no se especifica el overhead exacto.
- GPU recomendadas: hardware Blackwell sm_12x (serie RTX 50, B100/B200). El repo consolidado en OpenSiOQ indica compatibilidad adicional con Volta sm_70 (V100).
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090, RTX 3090) sin offloading, dado que los pesos ocupan ~34 GB. Si cabria en GPUs de 40-48 GB (A100 40GB, L40S, RTX A6000 48GB).
- Opciones de despliegue: runtime `gilby/TensorFold` (rama `sioq`) mediante la libreria `tensorfold`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (movido a OpenSiOQ) |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| OpenSiOQ/Qwen4-35B-A3B (consolidado) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al propio modelo base y al repositorio consolidado, ya que no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros fabricantes. La diferencia principal entre las tres variantes es el formato de pesos y la ubicacion del repositorio, no la arquitectura.

## Limitaciones y advertencias

- Repositorio movido: la model card indica que este repo ha sido trasladado a `OpenSiOQ/Qwen4-35B-A3B`; descargar desde el repo original puede quedar obsoleto.
- Dependencia de runtime propietario: el formato SiOQ requiere la libreria `tensorfold` y la rama `sioq` de `gilby/TensorFold`; no es compatible con runtimes estandar como vLLM, llama.cpp u Ollama segun la informacion disponible.
- Restriccion de hardware: la ejecucion zero-copy esta optimizada para Blackwell sm_12x; en otras arquitecturas el rendimiento puede degradarse.
- Sin datos de calidad: no hay benchmarks publicados que cuantifiquen la perdida de calidad por la cuantizacion a 7,6 bpw frente al modelo base.
- Idiomas no documentados: el campo de idiomas aparece vacio en la informacion de Hugging Face.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se documenta mitigacion especifica.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia del modelo base.
- Contexto no documentado: no se conoce la longitud maxima de contexto soportada.

## Enlaces

- Repositorio original: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x
- Repositorio consolidado: https://huggingface.co/OpenSiOQ/Qwen4-35B-A3B
- Organizacion OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
