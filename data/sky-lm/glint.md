# Sky-LM/Glint

## Resumen

SkyLM Glint es un modelo de difusion texto-a-imagen compacto desarrollado por Sky-LM, distribuido en formato GGUF cuantizado con un peso en disco de 1,15 GB. No es un modelo base nuevo, sino una version cuantizada del merge PrimeFusion, que combina los checkpoints CyberRealistic Final de Cyberdelia y epiCRealism Natural Sin RC1 VAE de epinikion.

El modelo esta disenado para inferencia local en hardware de consumo, con especial enfasis en imagenes fotorrealistas de fauna, paisajes y arquitectura. Con 1.066.235.307 parametros, resuelve el problema de generar imagenes de calidad aceptable en equipos con VRAM limitada, algo relevante ahora porque permite ejecutar generacion texto-a-imagen en GPUs de portatil sin depender de servicios en la nube.

Su propuesta practica se centra en resoluciones cuadradas y rectangulares (512x512, 768x768, 512x768 y 768x512) mediante stable-diffusion.cpp con backend Vulkan, con tiempos de render de entre 6 y 12 segundos por imagen en una RTX 3060 Laptop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (base derivada del merge PrimeFusion de CyberRealistic Final y epiCRealism Natural Sin RC1 VAE) |
| Parametros totales | 1.066.235.307 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen, sin ventana de contexto de texto) |
| Tipos de cuantizacion | GGUF cuantizado con precision mixta (mixed-precision) |
| Idiomas soportados | No disponible |
| Licencia | creativeml-openrail-m-with-addenda (CreativeML Open RAIL-M con addenda de los modelos upstream) |
| Formato de pesos | GGUF (archivo SkyLM-Glint.gguf, 1,15 GB en disco) |

## Arquitectura y entrenamiento

Glint es un modelo de difusion para generacion texto-a-imagen. Segun la model card, se trata de la release cuantizada en GGUF del merge PrimeFusion, no de un modelo base entrenado desde cero. Los checkpoints originales no se incluyen en el repositorio. Los modelos de origen son CyberRealistic Final (modelVersionId 2681234) de Cyberdelia y epiCRealism Natural Sin RC1 VAE (modelVersionId 143906) de epinikion.

No se dispone de informacion sobre el numero de tokens o pares imagen-texto empleados en el entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning preferencial. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. El unico detalle tecnico de inferencia documentado es el uso de stable-diffusion.cpp con Vulkan, sampler Euler, 12 pasos y CFG 7, sin upscaling, configuracion con la que se obtuvieron los resultados de rendimiento publicados.

## Capacidades

- Generacion texto-a-imagen en resoluciones 512x512, 768x768, 512x768 y 768x512.
- Enfoque declarado en imagenes fotorrealistas de fauna, paisajes y arquitectura.
- Inferencia local en GPU de consumo mediante stable-diffusion.cpp con Vulkan.
- Soporte de prompts negativos (por ejemplo, "low quality, blurry, watermark, text" en los ejemplos publicados).
- Generacion de imagenes individuales con control de semilla (seeds documentados en los ejemplos: 21432, 21433, 21502, 21503).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.
- No se documenta modo de razonamiento (thinking), vision, audio ni otras modalidades adicionales.

## Casos de uso

- Generacion rapida de imagenes de fauna para prototipado: los ejemplos publicados (zorro en nieve, martin pescador) muestran que el modelo produce sujetos coherentes en 512x512 y 512x768 en torno a 6 a 12 segundos, util para iterar prompts en local sin coste por API.
- Paisajismo y fondos para prototipos de producto: con resoluciones 768x512 el modelo genera escenas de lagos alpinos y montanas con reflejos, adecuado para mockups y presentaciones donde no se requiere resolucion de produccion.
- Arquitectura y visualizacion de interiores: el ejemplo del invernadero victoriano simetrico a 768x768 (11,20 s) indica capacidad para composiciones simetricas con iluminacion natural, util en bocetos conceptuales.
- Inferencia en portatiles con GPU limitada: con unos 1,64 GiB de VRAM observados a 512x512 en una RTX 3060 Laptop de 6 GB, encaja en flujos de trabajo de desarrolladores que trabajan en equipos modestos y necesitan generacion offline.
- Generacion de assets para entornos de pruebas y datasets sinteticos: al ser un modelo pequeno y determinista por semilla, puede usarse para producir lotes controlados de imagenes de prueba en pipelines de vision por computador.
- Educacion y demostraciones de difusion local: su tamano de 1,15 GB y su ejecucion via stable-diffusion.cpp con Vulkan lo hacen adecuado para talleres y pruebas de concepto sobre generacion de imagenes en local sin infraestructura cloud.
- Creacion de contenido gratuito con restricciones RAIL-M: al ser una release gratuita bajo CreativeML Open RAIL-M con addenda, puede emplearse en proyectos personales o comunitarios respetando las restricciones de uso del modelo upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval u otros) en la informacion disponible. La model card incluye unicamente mediciones locales de rendimiento en una RTX 3060 Laptop GPU (6 GB VRAM):

| Metrica | Resultado |
|---|---|
| VRAM a 512x512 | Aproximadamente 1,64 GiB (1.677 MiB) |
| Tiempo mediano de render a 512x512 | Aproximadamente 6,6 s (20 prompts, extremo a extremo) |
| Tamano del archivo en disco | 1,15 GB (1,07 GiB), solo pesos |
| Runtime | stable-diffusion.cpp con Vulkan en Windows |
| Configuracion | Una imagen a la vez, Euler, 12 pasos, CFG 7, sin upscaling |
| Ejemplo zorro en nieve (512x768, seed 21433) | 12,24 s |
| Ejemplo martin pescador (512x512, seed 21502) | 6,15 s |
| Ejemplo lago alpino (768x512, seed 21503) | 7,40 s |
| Ejemplo invernadero (768x768, seed 21432) | 11,20 s |

La evaluacion local se realizo con 10 imagenes candidatas en una sola GPU, con prompts y semillas variadas. El autor indica que no se ejecuto una evaluacion estandarizada de calidad en esta preview y que los tiempos son ejecuciones individuales en un portatil, no promedios de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,64 GiB observados a 512x512 en una RTX 3060 Laptop GPU (6 GB VRAM). No se han publicado mediciones a otras resoluciones.
- GPU recomendadas: el autor solo ha probado con una NVIDIA GeForce RTX 3060 Laptop GPU (6 GB VRAM) bajo Windows con Vulkan. No hay datos para A100, H100, RTX 4090 ni otras GPUs.
- Cabe en GPU de consumo: si, segun la medicion del autor en una RTX 3060 Laptop de 6 GB. No hay confirmacion para GPUs con menos VRAM.
- Opciones de despliegue: stable-diffusion.cpp con backend Vulkan (probado). La carga estandar de checkpoints en ComfyUI no ha sido verificada por el autor.
- Latencia y throughput estimados: mediana de aproximadamente 6,6 s por imagen a 512x512 con 20 prompts, una imagen a la vez, Euler, 12 pasos, CFG 7 y sin upscaling. Los ejemplos individuales varian entre 6,15 s (512x512) y 12,24 s (512x768).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El autor no publica comparativas con otros modelos de difusion cuantizados. Como referencia estructural, el propio modelo deriva de dos checkpoints de Civitai (CyberRealistic Final y epiCRealism Natural Sin RC1 VAE), pero no se dispone de sus parametros, contexto ni rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Alucinacion y seguimiento de prompt: el autor reconoce que los detalles del prompt no siempre se respetan. En los ejemplos publicados, el zorro aparece sentado aunque el prompt pedia que estuviera de pie, y un candidato de bodegon produjo una segunda tetera en lugar de la pera solicitada.
- Ausencia de evaluacion estandarizada: no se ha ejecutado una evaluacion de calidad estandarizada en esta preview, por lo que la calidad media y la tasa de exito por prompt no estan cuantificadas.
- Sesgos conocidos: no disponibles. No se documenta analisis de sesgos en la model card.
- Limitaciones de resolucion: solo se han probado 512x512, 768x768, 512x768 y 768x512. No hay datos sobre resoluciones superiores ni sobre upscaling.
- Limitaciones de idioma: no disponible. No se especifica que idiomas admiten los prompts.
- Restricciones de licencia: CreativeML Open RAIL-M con addenda de los modelos upstream. El addendum de epiCRealism prohibe vender o licenciar el merge a cambio de una tarifa o de cualquier contraprestacion de valor. Aplican las restricciones de uso RAIL-M.
- Caveat de produccion: la carga estandar de checkpoints en ComfyUI no esta verificada; el unico flujo confirmado es stable-diffusion.cpp con Vulkan en Windows. Los tiempos publicados corresponden a una unica GPU de portatil y no deben extrapolarse a otros equipos.
- Modelo derivado: Glint es una cuantizacion GGUF del merge PrimeFusion, no un modelo base nuevo, y los checkpoints originales no se incluyen en el repositorio.
- Uso comercial: el autor indica que es una release gratuita y que las restricciones RAIL-M y los addenda upstream aplican, por lo que conviene revisar NOTICE.md y las copias de licencia antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Sky-LM/Glint
- Archivo GGUF: https://huggingface.co/Sky-LM/Glint/resolve/main/SkyLM-Glint.gguf
- Licencia del modelo: https://civitai.com/models/license/143906
- CyberRealistic Final (Cyberdelia): https://civitai.com/models/15003?modelVersionId=2681234
- epiCRealism Natural Sin RC1 VAE (epinikion): https://civitai.com/models/25694?modelVersionId=143906
- Perfil de epinikion: https://civitai.com/user/epinikion
- Aviso legal del repositorio: https://huggingface.co/Sky-LM/Glint/blob/main/NOTICE.md
