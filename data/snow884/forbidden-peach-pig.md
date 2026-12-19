# snow884/forbidden-peach-pig

## Resumen

`forbidden-peach-pig` es un LoRA de personaje publicado por el usuario snow884 en Hugging Face, entrenado sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video (T2V). El LoRA se ha entrenado con material de la plataforma Forbidden Peach y esta orientado a reproducir un personaje concreto, identificado con la palabra de activacion `fpchr1pig`, dentro de generaciones de video.

El repositorio incluye los ficheros de adaptador para los dos expertos de Wan 2.2 (low-noise y high-noise), lo que indica que el LoRA se aplica sobre la arquitectura de mezcla de expertos del modelo base. El tamano del repositorio es de 0,6 GB, coherente con un adaptador LoRA y no con un modelo completo.

Su relevancia es acotada: no es un modelo generalista, sino un adaptador de estilo/personaje para un caso muy especifico de generacion de video. No hay informacion publicada sobre datos de entrenamiento, hiperparametros, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan-AI/Wan2.2-T2V-A14B (modelo base de texto a video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar; consultar terminos del repositorio) |
| Formato de pesos | no disponible (el repo contiene ficheros de adaptador LoRA; tamano total 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre Wan-AI/Wan2.2-T2V-A14B. La model card indica que incluye ficheros para los dos expertos de Wan 2.2, denominados low-noise y high-noise, lo que sugiere que el LoRA se integra en el esquema de mezcla de expertos del modelo base. No se especifica el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni el volumen del dataset de entrenamiento.

El entrenamiento se ha realizado con material de la plataforma Forbidden Peach, vinculado a un video concreto ("Rufus joins the pigs"). La unica palabra de activacion documentada es `fpchr1pig`. No hay informacion sobre si se uso regularizacion, tecnicas de destilacion, RLHF/DPO ni sobre la composicion del dataset.

## Capacidades

- Generacion de video texto-a-video cuando se combina con el modelo base Wan2.2-T2V-A14B.
- Reproduccion de un personaje especifico (un cerdo, segun la model card) mediante la palabra de activacion `fpchr1pig`.
- Aplicacion sobre los dos expertos del modelo base (low-noise y high-noise).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingue.
- No se documenta ningun modo de razonamiento ni etiquetas think.

## Casos de uso

- Generacion de clips de video con un personaje concreto: el LoRA permite mantener la identidad visual del personaje del video de origen en nuevas generaciones de texto a video, usando la palabra de activacion `fpchr1pig` junto con el modelo base Wan2.2-T2V-A14B.
- Prototipado de contenido narrativo corto: util para creadores que quieran generar escenas consistentes con el personaje en flujos de trabajo de video generativo.
- Pruebas de investigacion sobre adaptadores LoRA en modelos de video: sirve como ejemplo practico de adaptacion de un modelo T2V de gran tamano a un personaje especifico.
- Integracion en pipelines de generacion de video con Wan 2.2: el adaptador puede cargarse sobre el modelo base en entornos que soporten LoRA para Wan (por ejemplo, ComfyUI o frameworks compatibles), aplicando los expertos low-noise y high-noise segun corresponda.
- Experimentos de consistencia de personaje entre tomas: permite evaluar hasta que punto un LoRA de personaje mantiene coherencia visual en secuencias generadas.
- Uso educativo o de demostracion: el repositorio incluye un retrato y el video de origen, lo que facilita comparar el resultado del LoRA con la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base Wan-AI/Wan2.2-T2V-A14B, cuyos requisitos de VRAM no estan disponibles en la informacion proporcionada.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090, etc.) para este adaptador ni para el modelo base en esta ficha.
- No se dispone de informacion sobre si el modelo base cabe en GPU de consumo.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al tratarse de un LoRA para Wan 2.2, requerira un entorno compatible con LoRA para dicho modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de personaje para Wan 2.2 ni de modelos comparables que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un adaptador de personaje muy especifico: no es un modelo generalista y su utilidad fuera del personaje entrenado es limitada.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos ni riesgos de memorizacion del material de origen.
- Riesgo de alucinacion y de artefactos visuales propio de los modelos de generacion de video; no hay evaluaciones publicadas.
- La licencia es "other" y no se detallan los terminos; es imprescindible revisar las condiciones del repositorio y las del modelo base Wan-AI/Wan2.2-T2V-A14B antes de cualquier uso comercial.
- No se documentan idiomas soportados ni limitaciones de contexto.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por la comunidad.
- La fecha de creacion indicada (2026-12-19) es posterior a la fecha actual; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snow884/forbidden-peach-pig
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
- Video de origen: https://forbiddenpeach.adamland.net/browse/v/71ee3a3b-7a5f-4e65-b4df-9c07e2e9e30e
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/bfd07254-3382-40bb-a73d-6e1beaf2e12f
