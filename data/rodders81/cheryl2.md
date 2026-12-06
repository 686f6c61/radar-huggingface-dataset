# rodders81/cheryl2

## Resumen

cheryl2 es un adaptador LoRA de tipo DreamBooth para el modelo de difusion de texto a imagen Krea 2, desarrollado por el usuario rodders81 y publicado en Hugging Face bajo licencia Apache 2.0. El adaptador se entrena sobre los pesos de Krea-2-Raw (la variante base del modelo) y se muestra funcionando sobre Krea-2-Turbo, la variante destilada para inferencia rapida. Su funcion consiste en inyectar un concepto concreto, invocado mediante el token `cheryl2`, en el espacio latente del modelo base para que este lo reproduzca de forma consistente en las generaciones.

El repositorio tiene un tamano de 1,0 GB, lo que es coherente con un conjunto de pesos LoRA de rango moderado sobre un modelo de difusion grande. La model card incluye tres ejemplos generados con 8 pasos de inferencia y `guidance_scale=0.0`, lo que confirma que el adaptador esta pensado para usarse con el pipeline rapido de Turbo y no con el muestreo completo de Raw.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay datos de benchmarks, no se especifican los hiperparametros de entrenamiento ni el dataset utilizado, y el modelo no registra descargas ni likes en el momento de la consulta. Aun asi, se documenta su estructura tecnica y su uso previsto, que es el de personalizacion de un modelo text-to-image mediante LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre un modelo de difusion text-to-image Krea 2; no se especifica si el backbone es UNet o DiT |
| Parametros totales | no disponible (el adaptador ocupa 1,0 GB en el repositorio) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; la longitud de prompt depende del tokenizador del modelo base) |
| Tipos de cuantizacion | no disponible; los pesos del adaptador se cargan en bfloat16 segun el ejemplo de la model card |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de diffusers para LoRA); el repositorio incluye ademas imagenes de muestra en PNG |
| Modelo base | krea/Krea-2-Raw (adaptador compatible con Krea-2-Turbo) |
| Token de activacion | `cheryl2` |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Pasos de inferencia de referencia | 8 (con guidance_scale 0.0, sobre Krea-2-Turbo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo DreamBooth aplicado sobre Krea 2. DreamBooth es una tecnica de ajuste fino que asocia un token raro (en este caso `cheryl2`) a un concepto visual concreto a partir de un conjunto reducido de imagenes de referencia, de modo que el modelo base aprenda a reproducir ese concepto cuando el token aparece en el prompt. Al ser LoRA, el entrenamiento no modifica los pesos del modelo base, sino que anade matrices de bajo rango en determinadas capas, lo que reduce drasticamente el coste de almacenamiento y permite cargar y descargar el adaptador de forma independiente.

La model card no detalla el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni la composicion del dataset. Tampoco indica si se aplicaron tecnicas adicionales como regularizacion por clase, aumento de datos o entrenamiento con texto previo. El unico dato tecnico verificable es que el adaptador se entrena sobre Krea-2-Raw y se evalua sobre Krea-2-Turbo con 8 pasos y escala de guia 0.0, lo que sugiere que el autor prioriza la inferencia rapida sobre la fidelidad maxima del muestreo completo.

## Capacidades

- Generacion de imagenes de texto a imagen condicionada por el token `cheryl2`, que activa el concepto aprendido.
- Personalizacion de un concepto visual concreto (persona u objeto, segun los ejemplos de la model card) dentro del modelo base Krea 2.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers y con la carga de pesos LoRA mediante `load_lora_weights`.
- Inferencia rapida sobre Krea-2-Turbo con 8 pasos y `guidance_scale=0.0`.
- Composicion de escenas: los ejemplos muestran el concepto en interiores (mesa de madera), exteriores (cesped) y primer plano sobre fondo liso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio, ya que es un modelo exclusivamente de generacion de imagen.
- No se documentan capacidades multilingues; el prompt de referencia esta en ingles.

## Casos de uso

- Personalizacion de marca o producto: entrenar un LoRA con imagenes de un producto concreto y generar variaciones en distintos entornos (interior, exterior, fondo neutro) para catalogos y campanas, aprovechando la coherencia del token de activacion.
- Retratos y avatares consistentes: usar el adaptador para mantener la identidad visual de una persona en multiples escenas y angulos, con la ventaja de que el LoRA se puede cargar y descargar sin tocar el modelo base.
- Generacion rapida de material grafico para prototipos: al funcionar sobre Krea-2-Turbo con 8 pasos, permite iterar sobre bocetos visuales en segundos en lugar de minutos.
- Pruebas de concepto en investigacion de difusion: sirve como ejemplo reproducible de DreamBooth-LoRA sobre Krea 2 para estudiar como se comporta el adaptador con distintos prompts y escalas de guia.
- Integracion en pipelines de diseno automatizado: el adaptador se puede cargar en un servicio basado en diffusers que genere imagenes bajo demanda con un concepto fijo de marca.
- Educacion y demostraciones: util para mostrar el flujo completo de entrenamiento y uso de un LoRA en diffusers, incluida la carga de pesos y la generacion con un token especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este adaptador; depende del modelo base Krea 2, que no se detalla en la informacion proporcionada. El adaptador en si ocupa 1,0 GB en disco y se carga en bfloat16.
- GPU recomendadas: no disponibles. Al ejecutarse sobre Krea-2-Turbo con 8 pasos, se espera que el modelo base pueda correr en GPUs de gama alta, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos del modelo base Krea 2, que no se documentan aqui.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights` (unica opcion documentada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. El unico dato es que los ejemplos se generaron con 8 pasos de inferencia, lo que reduce el coste frente al muestreo completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rodders81/cheryl2 | LoRA DreamBooth sobre Krea 2 | no disponible (repo de 1,0 GB) | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Krea-2-Raw (modelo base) | Modelo de difusion text-to-image | no disponible | no aplica | no disponible en esta ficha | Hugging Face (krea/Krea-2-Raw) |
| Krea-2-Turbo (modelo base destilado) | Modelo de difusion text-to-image rapido | no disponible | no aplica | no disponible en esta ficha | Hugging Face (krea/Krea-2-Turbo) |

No se dispone de datos de benchmarks ni de especificaciones de parametros de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del adaptador ni del modelo base; al ser un LoRA entrenado sobre un concepto concreto, puede reproducir sesgos presentes en las imagenes de entrenamiento, que no se documentan.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles incoherentes o inexactos, especialmente con prompts alejados del dominio de entrenamiento.
- El adaptador solo se ha validado con prompts en ingles y con el token `cheryl2`; no hay evidencia de que funcione con otros idiomas ni con el token fuera de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Krea 2 puede tener sus propias condiciones que no se detallan en esta ficha; conviene revisar la licencia del modelo base antes de usarlo en produccion.
- El repositorio no registra descargas ni likes, y la model card no incluye hiperparametros de entrenamiento, lo que dificulta reproducir el adaptador o evaluar su calidad de forma objetiva.
- No hay informacion sobre el numero de imagenes de entrenamiento ni sobre posibles problemas de sobreajuste; los ejemplos de la model card son solo tres y no constituyen una evaluacion sistematica.
- El uso con `guidance_scale=0.0` sobre Krea-2-Turbo limita el control sobre el prompt; para mayor fidelidad podria requerirse el modelo Raw, cuyos requisitos no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodders81/cheryl2
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo Krea-2-Turbo (usado en los ejemplos): https://huggingface.co/krea/Krea-2-Turbo
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
