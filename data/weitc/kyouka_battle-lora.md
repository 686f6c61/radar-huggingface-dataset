# WeiTC/kyouka_battle-lora

## Resumen

kyouka_battle-lora es un adaptador LoRA de tipo personaje para el modelo de generacion de imagenes Anima 2B, publicado por el usuario WeiTC en Hugging Face. Su proposito es incorporar el aspecto de un personaje concreto (identificado por la etiqueta de activacion `kyouka_battle`) en las generaciones del modelo base, sin necesidad de reentrenar ni sustituir los pesos completos de este. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

El LoRA se entrena sobre Anima 2B, un modelo de difusion con backbone de 2 mil millones de parametros y un codificador de texto basado en Qwen3, segun indica la model card. El entrenamiento declara una resolucion de 1024x1024 y un scheduler de flow-matching con `discrete_flow_shift` de 3.0, ademas de una configuracion de red `networks.lora_anima` con dimension 32 y alpha 16. La licencia es CreativeML OpenRAIL-M, la habitual en el ecosistema de difusion abierta.

La relevancia de esta ficha es limitada: se trata de un adaptador de personaje con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni datos de rendimiento. Resulta util, eso si, como ejemplo de flujo de trabajo LoRA sobre Anima 2B y para quien busque un adaptador concreto de personaje con disparador documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion Anima 2B; red `networks.lora_anima` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base declara 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de la model card estan en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (el modelo base se distribuye como `anima-base-v1.0.safetensors`; el formato del adaptador no se explicita) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA sobre Anima 2B, un modelo de difusion cuyo codificador de texto es Qwen3 segun la model card. La configuracion de red indicada es `networks.lora_anima` con dimension 32 y alpha 16, lo que da un escalado alpha/dim de 0,5. El entrenamiento se realizo a 1024x1024 píxeles con un scheduler de flow-matching y `discrete_flow_shift` de 3.0, un ajuste que desplaza la distribucion de ruido hacia pasos de mayor senal y suele usarse para estabilizar el entrenamiento en resoluciones altas.

No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos, la tasa de aprendizaje ni si hubo regularizacion o captioning automatico. Tampoco se detalla si el adaptador afecta solo a los bloques de atencion cruzada, a los de autoatencion o a ambos. El unico parametro de uso documentado es la intensidad recomendada del LoRA, entre 0,8 y 1,0, junto con la palabra de activacion `kyouka_battle`.

## Capacidades

- Generacion de imagenes de personaje condicionada por el disparador `kyouka_battle`, con composicion libre mediante prompt (la model card muestra el ejemplo `kyouka_battle, 1girl, solo, full body, ...`).
- Control de intensidad del efecto mediante el peso del LoRA, con rango recomendado de 0,8 a 1,0.
- Compatibilidad con el ecosistema de Anima 2B y su codificador de texto Qwen3, lo que permite prompts descriptivos relativamente largos y matizados.
- Capacidad de combinarse con otros LoRA siempre que el runtime lo permita (no verificado en la informacion disponible).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no aplica, es un modelo de generacion de imagenes.
- Capacidades multilingues: no documentadas; los ejemplos de prompt estan en ingles.

## Casos de uso

- Ilustracion de personaje para proyectos personales: el adaptador permite generar al personaje con el disparador `kyouka_battle` y describir pose, encuadre y vestuario en el prompt, con intensidad 0,8-1,0 para mantener el parecido.
- Creacion de hojas de personaje y referencias visuales: variar el prompt manteniendo el disparador permite obtener vistas coherentes del mismo personaje para documentacion o guiones.
- Prototipado rapido de arte conceptual: al ser un adaptador de 0,1 GB sobre un base de 2B, se puede cargar y descargar rapidamente en un flujo de iteracion de ideas.
- Integracion en pipelines de generacion por lotes: un script que recorra una lista de prompts con el disparador fijo permite producir catalogos de imagenes de forma automatizada.
- Experimentacion con tecnicas LoRA sobre Anima 2B: sirve como referencia de configuracion (`networks.lora_anima`, dim 32, alpha 16, flow-matching con shift 3.0) para quien entrene sus propios adaptadores.
- Uso educativo en demostraciones de difusion condicionada: el par disparador + peso del LoRA ilustra de forma directa como se controla un concepto aprendido en un modelo de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de difusion de 2B en precision fp16 requiere del orden de 4-6 GB solo para los pesos, mas el codificador de texto Qwen3 y los buffers de atencion a 1024x1024, que elevan el consumo por encima de eso.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, una GPU consumer de gama alta (RTX 3090, RTX 4090) o una A100/H100 son opciones razonables, pero no esta verificado por el autor.
- Cabe en GPU consumer: probablemente si en tarjetas con 12-16 GB o mas, aunque no confirmado; el adaptador en si ocupa unos 0,1 GB.
- Opciones de despliegue: no documentadas. Al tratarse de un LoRA sobre un base concreto, el runtime debe ser compatible con Anima 2B y con el formato de red `networks.lora_anima`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, y no tiene pipeline declarado: no hay evidencia de uso ni validacion por parte de la comunidad.
- No se documentan sesgos del dataset de entrenamiento; al ser un adaptador de personaje, puede reproducir sesgos esteticos o de representacion del material con el que se entreno.
- Riesgo de sobreajuste al personaje: con intensidades altas el LoRA puede degradar la composicion o forzar el estilo del dataset; el autor recomienda no pasar de 1,0.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos y obligacion de propagar las restricciones a los derivados); conviene revisar el texto completo antes de un uso comercial.
- Dependencia estricta del modelo base Anima 2B y de su codificador Qwen3: no es util con otras arquitecturas.
- Informacion de entrenamiento muy escasa (sin dataset, pasos ni metrica de validacion), lo que dificulta evaluar su calidad de forma objetiva.
- No hay garantia de que el formato del adaptador sea compatible con todas las herramientas de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/WeiTC/kyouka_battle-lora
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
