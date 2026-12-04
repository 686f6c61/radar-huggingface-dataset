# Sentovara/Sentinel-Image-Turbo

## Resumen

Sentinel-Image-Turbo es un modelo de generacion de imagenes texto-a-imagen desarrollado por Sentovara, liderado por Jonathan Harriss. Se trata de un fine-tune de stabilityai/sd-turbo (Stable Diffusion Turbo) al que se ha fusionado una LoRA entrenada especificamente para mejorar la fidelidad compositiva: conteo de objetos y posicionamiento espacial. El modelo mantiene la capacidad de generar imagenes de 512x512 en un solo paso de inferencia, con la misma velocidad y tamano que SD-Turbo.

La relevancia del modelo radica en su enfoque de entrenamiento: en lugar de reentrenar desde cero, el autor genero multiples intentos por prompt con SD-Turbo, filtro automaticamente los correctos mediante un checker (detector OWLv2 + CLIP ViT-L/14) y entreno con esos pares ruido-imagen correcta. Esto permite mejorar tareas especificas sin sacrificar la velocidad de un solo paso.

El modelo tiene 865.910.724 parametros, un repositorio de 2,6 GB en formato safetensors y se distribuye bajo la licencia Stability AI Community License. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigadores que necesiten explorar mejoras compositivas sobre la base de SD-Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet (difusion latente, basada en Stable Diffusion Turbo) |
| Parametros totales | 865.910.724 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, sin contexto de texto extenso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, tipicamente fp16) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Stability AI Community License (research y no comercial gratis; comercial requiere registro) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de SD-Turbo, que a su vez es un modelo de difusion latente con arquitectura UNet y un text encoder (CLIP). La innovacion principal no esta en la arquitectura, sino en el metodo de entrenamiento: se generaron hasta 8 intentos por prompt de entrenamiento (enfocados en conteo, atribucion de color y posicion), y un checker automatico conservo el primer intento correcto, acumulando 5.000 imagenes validas. Como el ruido inicial de cada intento es conocido, el entrenamiento pudo usar pares ruido-imagen correcta, incluyendo el ruido de intentos fallidos.

El proceso paso por varias iteraciones: un primer entrenamiento multi-paso produjo imagenes borrosas en un paso; entrenar directamente en un paso corrigio la mayor parte pero dejo las imagenes suaves. Finalmente se anadio una red juez (features congeladas de DINOv2-small con cabezas entrenables) que distingue imagenes reales conservadas de las generadas por el modelo, manteniendo la nitidez. La ejecucion final uso un peso de 4,0 para la leccion de matching de imagen frente a 0,5 del juez, durante 2 pasadas sobre 17.006 pares, con una LoRA de rango 16 en las capas de atencion, fusionada posteriormente en la UNet. El coste total de los cuatro entrenamientos en AWS mas la fusion fue de aproximadamente 33 USD.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en un solo paso de inferencia.
- Generacion con 4 pasos para mayor detalle (mejor promedio global segun la model card).
- Mejora en conteo de objetos (+2,8 puntos a 1 paso frente a SD-Turbo).
- Mejora en posicionamiento espacial de objetos (+1,8 puntos a 1 paso; +3,0 a 4 pasos).
- Atribucion de color y escenas con dos objetos: ligeramente inferior a SD-Turbo a 1 paso, superior a 4 pasos en atribucion de color.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues: no documentadas; los ejemplos usan prompts en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion rapida de bocetos e iteracion de diseno: con un solo paso y 512x512, permite generar variaciones de un prompt en milisegundos, ideal para exploracion creativa donde la latencia importa mas que el detalle fino.
- Prototipado de pipelines de difusion en investigacion: al ser un fine-tune de SD-Turbo con licencia de investigacion gratuita, sirve para experimentar con tecnicas de un solo paso y comparar metodos de entrenamiento.
- Pruebas de fidelidad compositiva: util para evaluar si un prompt con conteo ("tres pizzas") o posicion ("un gato a la izquierda") se respeta mejor que con SD-Turbo base, usando el propio modelo como referencia en estudios comparativos.
- Generacion de imagenes para datasets sinteticos: permite crear imagenes controladas por prompt para aumentar datasets de vision por computador, con la ventaja de la velocidad de un paso.
- Demos y aplicaciones interactivas de bajo coste: al requerir un solo paso y caber en GPUs de consumo, es adecuado para demos web o prototipos donde el coste por imagen debe ser minimo.
- Educacion y divulgacion: como ejemplo documentado de fine-tune con LoRA fusionada y entrenamiento con ruido conocido, sirve para explicar tecnicas de difusion en cursos y talleres.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan 553 prompts GenEval (4 imagenes cada uno) y un checker propio (OWLv2 + CLIP ViT-L/14), no el detector oficial de GenEval. Por tanto, solo son comparables entre si, no con puntuaciones GenEval publicadas.

| Tarea | SD-Turbo 1 paso | Sentinel 1 paso | SD-Turbo 4 pasos | Sentinel 4 pasos |
|---|---|---|---|---|
| Objeto unico | 100,0 | 99,7 | 98,1 | 99,1 |
| Dos objetos | 63,6 | 59,8 | 54,5 | 60,9 |
| Conteo | 31,9 | 34,7 | 33,8 | 33,1 |
| Colores | 89,1 | 87,2 | 85,1 | 86,2 |
| Posicion | 7,2 | 9,0 | 7,5 | 10,5 |
| Atribucion de color | 10,5 | 8,5 | 9,2 | 11,2 |
| Promedio | 50,4 | 49,8 | 48,0 | 50,2 |

En la prueba ciega con 20 pares aleatorizados (mismo prompt y semilla), se eligio SD-Turbo 10 veces, Sentinel 7 y "no se distingue" 3; la diferencia esta dentro del azar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en fp16 para el pipeline completo (UNet de 865 M de parametros mas text encoder y VAE).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: diffusers (AutoPipelineForText2Image), compatible con endpoints; tambien puede ejecutarse con otros runners de difusion que acepten safetensors.
- Latencia y throughput: no se publican cifras concretas; al usar un solo paso, la latencia es significativamente menor que en modelos multi-paso, pero no hay datos medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-Image-Turbo | 865,9 M | 512x512 | 1 (o 4) | Stability AI Community | Hugging Face (0 descargas) |
| stabilityai/sd-turbo | 865,9 M | 512x512 | 1 (o 4) | Stability AI Community | Hugging Face (ampliamente usado) |
| stabilityai/sdxl-turbo | no disponible en la informacion | 512x512 | 1 (o 4) | Stability AI Community | Hugging Face |
| Otros fine-tunes de SD-Turbo | variable | 512x512 | 1 (o 4) | variable | Hugging Face |

Sentinel-Image-Turbo se posiciona como una variante de SD-Turbo con mejoras marginales en conteo y posicion a 1 paso, pero con ligeras perdidas en atribucion de color y escenas de dos objetos. No hay datos de benchmarks publicados comparables con SDXL-Turbo en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento compositivo limitado: incluso con las mejoras, la puntuacion media a 1 paso (49,8) es ligeramente inferior a SD-Turbo (50,4); las mejoras son especificas de tarea.
- Alucinacion visual: como todo modelo de difusion, puede generar objetos inexistentes, deformaciones anatomicas o texto ilegible, especialmente con prompts complejos.
- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento de Stable Diffusion; no se documentan mitigaciones especificas.
- Limitacion de idioma: los ejemplos y el checker estan en ingles; el rendimiento con prompts en castellano no esta documentado.
- Resolucion fija: 512x512; no se documenta soporte para otras resoluciones.
- Licencia restrictiva para uso comercial: requiere registro con Stability AI; organizaciones con mas de 1.000.000 USD de ingresos anuales necesitan licencia separada. Uso sujeto a la Acceptable Use Policy de Stability AI.
- Modelo sin traccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Sin benchmarks oficiales: las puntuaciones usan un checker propio, no el oficial de GenEval, por lo que no son comparables con resultados publicados de otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Sentinel-Image-Turbo
- Modelo base: https://huggingface.co/stabilityai/sd-turbo
- Licencia Stability AI Community: https://stability.ai/community-license-agreement
- Acceptable Use Policy de Stability AI: https://stability.ai/use-policy
- Paper de SD-Turbo (SDXL-Turbo, Adversarial Diffusion Distillation): https://arxiv.org/abs/2311.17042
- Repositorio diffusers: https://github.com/huggingface/diffusers
- GenEval (referencia del benchmark): https://github.com/djghosh13/geneval
