# nvidia/Cosmos3-Super-Image2Video-4Step

## Resumen

Cosmos3-Super-Image2Video-4Step es un modelo de generacion de video a partir de imagen (image-to-video) desarrollado por NVIDIA dentro de la familia Cosmos3, una coleccion de modelos fundacionales "omnimodales" orientados a Physical AI (robotica, conduccion autonoma y entornos industriales). El modelo recibe una o varias imagenes de entrada y un prompt de texto opcional, y produce una secuencia de video temporalmente coherente en formato MP4. Es una variante destilada del modelo base Cosmos3-Super-Image2Video, comprimida a un esquema de muestreo fijo de 4 pasos.

Tecnicamente se apoya en una arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: un transformer autorregresivo para generacion de tokens discretos y un transformer de difusion para generacion multimodal continua. El checkpoint liberado cuenta con 63.997.928.640 parametros (aproximadamente 64B), lo que lo situa en la gama alta de modelos generativos de video y exige hardware de multiples GPU para su inferencia.

Su relevancia actual radica en la eficiencia: la destilacion mediante Improved Distribution Matching Distillation (DMD2) reduce las evaluaciones del modelo de difusion de 100 (50 pasos con classifier-free guidance) a solo 4, lo que supone hasta 25 veces menos evaluaciones por video. Segun la model card, ocupa el primer puesto entre modelos de codigo abierto en el leaderboard Image-to-Video de Artificial Analysis (a fecha de 2026/07/17).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusion |
| Parametros totales | 63.997.928.640 (aprox. 64B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal texto/imagen/video/accion; idiomas no especificados) |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (libreria cosmos / diffusers; repo de 195 GB) |

## Arquitectura y entrenamiento

Cosmos3 emplea una arquitectura Mixture-of-Transformers (MoT) compuesta por dos torres: una autorregresiva que genera tokens discretos mediante decodificacion next-token estandar (empleada para texto) y una torre de difusion que sintetiza modalidades continuas (imagen, video, audio y acciones) mediante denoising iterativo. Esta separacion permite modelar modalidades heterogeneas dentro de un unico marco preservando el mecanismo de generacion mas adecuado para cada una.

Este checkpoint concreto es una version destilada del modelo base Cosmos3-Super-Image2Video. La destilacion se realizo con Improved Distribution Matching Distillation (DMD2, arXiv:2405.14867), que fija un calendario de muestreo de 4 pasos y elimina la necesidad de classifier-free guidance. Frente a la configuracion recomendada del modelo base (50 pasos con CFG, equivalente a 100 evaluaciones), esta variante realiza solo 4 evaluaciones por video. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque el modelo se enmarca en la plataforma Cosmos Framework de NVIDIA.

## Capacidades

- Generacion de video a partir de una o varias imagenes de entrada, con prompt de texto opcional.
- Generacion de video temporalmente coherente y consistente con el contenido visual de entrada.
- Salida en MP4 a resolucion recomendada de 480p (832x480, 16:9) con 189 fotogramas por defecto.
- Acepta entradas multimodales: texto (string), imagen (jpg, png, jpeg, webp), video con o sin audio (mp4) y trayectorias de accion (json, lista 1D).
- Acepta videos de entrada a varias resoluciones (720p, 480p, 256p).
- Generacion en 4 pasos sin classifier-free guidance (hasta 25 veces menos evaluaciones de difusion que el modelo base).
- Integracion con vLLM-omni para inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Simulacion para robotica: generar videos de escenarios fisicos a partir de imagenes capturadas por sensores, permitiendo a los equipos de robotica entrenar y validar politicas de control en entornos simulados visualmente realistas.
- Conduccion autonoma: sintetizar secuencias de video de escenas de trafico a partir de fotogramas de camara, utiles para aumentar datasets de entrenamiento de percepcion con condiciones variadas.
- Prototipado de video en produccion creativa: convertir storyboards o imagenes fijas en clips de video de 189 fotogramas a 480p, gracias al muestreo de 4 pasos que reduce la latencia frente al modelo base.
- Entornos industriales y "smart spaces": generar visualizaciones de procesos de fabrica o espacios fisicos para planificacion y analisis de flujos de trabajo.
- Investigacion en world models: servir como bloque fundacional para estudiar comprension y generacion del mundo fisico, con soporte de entradas de accion y video.
- Generacion de video condicionada por imagen para contenidos de marketing o previsualizacion: dado un fotograma clave y una descripcion textual, producir un clip coherente sin infraestructura de 50 pasos.
- Aumento de datos multimodales: crear videos sinteticos a partir de imagenes etiquetadas para ampliar datasets de vision por computador.

## Benchmarks y rendimiento

La model card indica que el modelo ocupa el puesto numero 1 entre modelos de codigo abierto en el leaderboard Image-to-Video de Artificial Analysis (a fecha de 2026/07/17). Sin embargo, no se proporcionan en la informacion disponible las puntuaciones numericas concretas de dicho leaderboard ni resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros). Tampoco se detallan cifras de latencia o throughput mas alla de la reduccion de evaluaciones de difusion (de 100 a 4).

No se han publicado resultados de benchmarks numericos detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo de 64B en safetensors ocupa un repo de 195 GB, por lo que la inferencia requiere agregacion de memoria en multiples GPU.
- El modelo "no cabe en una sola GPU menor": segun la model card, necesita un nodo multi-GPU H100/H200 (4-8 GPU) o una unica B200.
- GPU recomendadas: NVIDIA H100, H200 (nodos de 4 a 8 unidades) o B200 individual.
- No cabe en GPU de consumo (RTX 4090 u otras) segun la informacion disponible.
- Opciones de despliegue: vLLM-omni (recomendado en la model card); libreria cosmos / diffusers.
- Latencia y throughput: no disponibles como cifras concretas; se indica que el muestreo de 4 pasos reduce hasta 25 veces las evaluaciones de difusion frente a los 50 pasos con CFG del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Super-Image2Video-4Step | 64B | no disponible | Image-to-video destilado a 4 pasos | OpenMDW 1.1 | Hugging Face (nvidia) |
| Cosmos3-Super-Image2Video (base) | 64B (misma familia) | no disponible | Image-to-video, 50 pasos + CFG | OpenMDW 1.1 | Hugging Face (nvidia) |
| Otros modelos image-to-video de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base de la misma familia, del que este checkpoint es una destilacion. No se dispone de datos de otros modelos image-to-video comparables (parametros, contexto, rendimiento o licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de gran tamano (64B): no es viable en GPU de consumo; requiere nodos multi-GPU H100/H200 o B200, lo que limita su despliegue a infraestructura de centro de datos.
- Al ser un modelo destilado a 4 pasos, puede presentar una calidad inferior a la del modelo base con 50 pasos + CFG en escenarios complejos, aunque la model card no cuantifica esta diferencia.
- Riesgo de alucinacion visual: como modelo generativo, puede producir contenido fisicamente inconsistente o no fiel a la imagen de entrada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no especificados; el comportamiento multilingue del prompt de texto no esta documentado.
- Restricciones de licencia: se distribuye bajo OpenMDW 1.1; la model card indica que es apta para uso comercial y no comercial, pero conviene revisar los terminos completos de la licencia OpenMDW 1.1 para obligaciones concretas.
- Resolucion de salida recomendada limitada a 480p (832x480) y 189 fotogramas por defecto; para otras configuraciones no se documentan garantias de calidad.
- La fecha de creacion del repositorio (2026-07-07) y la de publicacion indicada (2026/07/20) deben tomarse como referencia de version; verificar el checkpoint actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Super-Image2Video-4Step
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Super-Image2Video
- Coleccion Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Codigo: https://github.com/nvidia/cosmos
- White paper / technical report: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Web oficial Cosmos3: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper DMD2 (Improved Distribution Matching Distillation): https://arxiv.org/abs/2405.14867
