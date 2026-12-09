# yaryar78/dreambooth-lora-sd15-ray-dog

## Resumen

`yaryar78/dreambooth-lora-sd15-ray-dog` es un adaptador LoRA de tipo DreamBooth entrenado sobre Stable Diffusion 1.5 para la personalizacion de un unico sujeto: el perro del autor, identificado mediante el token `sks`. No es un modelo de lenguaje ni un modelo fundacional, sino un conjunto de pesos de bajo rango (rango 16) inyectados en las capas de atencion del U-Net de SD 1.5, que permiten generar imagenes del sujeto concreto en contextos nuevos a partir de texto.

El adaptador lo publica el usuario `yaryar78` como artefacto de demostracion del repositorio `vision-generative-models-survey`, una herramienta para entrenar y evaluar modelos generativos de vision. El entrenamiento se realizo en una unica NVIDIA RTX 4090 durante aproximadamente 0,24 horas (unos 14,5 minutos), con 2000 pasos, batch de 4 y resolucion 512x512, sobre el dataset `yaryar78/Ray_dog`.

Su relevancia es practica y metodologica: sirve como ejemplo reproducible de un pipeline DreamBooth + LoRA completo (config, logs de TensorBoard, metricas de perdida y codigo asociado a un commit concreto), y como caso de uso de personalizacion de difusion con requisitos de hardware muy modestos. El repositorio ocupa 0,0 GB y acumula 37 descargas, lo que lo situa en el terreno de los experimentos personales mas que en el de artefactos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (low-rank adapters) sobre U-Net de Stable Diffusion 1.5 (difusion latente, text-to-image) |
| Parametros totales | 3,19 M entrenables (LoRA); U-Net congelado de 859,52 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; sin ventana de contexto textual propia) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en precision de entrenamiento; la cuantizacion depende del pipeline base) |
| Idiomas soportados | no disponibles (el prompt de instancia y el prior estan en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | pesos de difusores compatibles con `diffusers` (`load_lora_weights`); no se especifica safetensors en la informacion disponible |

## Arquitectura y entrenamiento

El adaptador aplica DreamBooth mediante LoRA sobre las capas de atencion del U-Net de Stable Diffusion 1.5. El U-Net permanece congelado (859,52 M de parametros) y solo se entrenan 3,19 M de parametros de bajo rango con rango 16. El entrenamiento usa el prompt de instancia `a photo of sks dog` y preservacion de prior con `a photo of a dog`, a 512x512, durante 2000 pasos con batch de 4, lo que da un total de 8000 imagenes procesadas.

El dataset es `yaryar78/Ray_dog`, un conjunto de fotos del perro del autor. Las metricas finales registradas son `final_loss_instance` = 0,16488, `final_loss_prior` = 0,13861 y `final_loss` = 0,30349. El entrenamiento se ejecuto en una RTX 4090 en 0,241 horas. La configuracion exacta esta en `train_config.yaml` y los logs en `runs/`; el codigo corresponde al commit `6d08430d96` del repositorio `vision-generative-models-survey`. No se documentan innovaciones tecnicas adicionales (ni decodificacion especulativa, ni atencion lineal, ni tecnicas de destilacion).

## Capacidades

- Generacion text-to-image de un sujeto concreto (el perro Ray) mediante el token identificador `sks` en el prompt.
- Composicion del sujeto en escenas y estilos nuevos descritos en texto (por ejemplo, "on the beach, golden hour").
- Control de la intensidad del adaptador mediante `cross_attention_kwargs={"scale": ...}` para evitar copiar demasiado las fotos de entrenamiento.
- Personalizacion ligera: solo 3,19 M de parametros, lo que permite cargar y descargar el adaptador sobre el pipeline base sin reentrenar el U-Net.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking: es exclusivamente un adaptador de generacion de imagenes.
- Capacidades multilingues no documentadas; los prompts de entrenamiento estan en ingles y el modelo base SD 1.5 tiene un tokenizador CLIP entrenado mayoritariamente en ingles.

## Casos de uso

- Personalizacion de mascotas para ilustracion: cargar el adaptador sobre SD 1.5 y generar al perro en escenas ficticias (playa, estudio, nieve) usando el token `sks`, aprovechando que el LoRA solo anade 3,19 M de parametros al pipeline.
- Prueba de concepto de DreamBooth + LoRA: usar el repositorio como referencia reproducible (config, logs de TensorBoard, metricas de perdida y commit de codigo) para validar un pipeline de personalizacion antes de escalar a otros sujetos.
- Generacion de material promocional para mascotas: crear imagenes del animal en contextos de marca (juguetes, accesorios) con un coste de entrenamiento de unos 15 minutos en una RTX 4090.
- Docencia y talleres de difusion: demostrar el efecto del rango LoRA, la preservacion de prior y la escala del adaptador sobre la fidelidad al sujeto, con metricas concretas de perdida.
- Integracion en flujos `diffusers`: cargar el adaptador con `pipe.load_lora_weights` en scripts de Python o servicios de generacion de imagenes bajo demanda, dado su tamano reducido.
- Experimentacion con control de similitud: ajustar `scale` entre 0,5 y 0,9 para equilibrar fidelidad al sujeto y creatividad en la composicion, un caso util para estudiar el sobreajuste en LoRAs de sujeto unico.
- Prototipado de avatares o mascotas virtuales: generar variaciones del sujeto para videojuegos o contenido en redes, siempre que la licencia CreativeML OpenRAIL-M lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| final_loss_instance | 0,16488 |
| final_loss_prior | 0,13861 |
| final_loss | 0,30349 |
| Pasos de entrenamiento | 2000 |
| Batch size | 4 |
| Resolucion | 512x512 |
| Tiempo de entrenamiento | 0,241 h (RTX 4090) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade solo 3,19 M de parametros; el coste dominante es el pipeline SD 1.5 en fp16, aproximadamente 4-6 GB de VRAM en funcion de la resolucion y del uso de attention slicing.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); el entrenamiento se realizo en una RTX 4090 en 0,241 h.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM; tambien es viable en CPU con latencias mucho mayores.
- Opciones de despliegue: `diffusers` con `StableDiffusionPipeline` y `load_lora_weights`; tambien es compatible con entornos que carguen LoRAs de SD 1.5 (por ejemplo, interfaces de difusion que acepten adaptadores). No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dreambooth-lora-sd15-ray-dog | LoRA DreamBooth sobre SD 1.5 | 3,19 M entrenables (U-Net 859,52 M congelado) | no aplica | creativeml-openrail-m | Hugging Face, 37 descargas |
| stable-diffusion-v1-5 | Modelo base de difusion | ~860 M (U-Net) | no aplica | creativeml-openrail-m | Hugging Face |
| Otros LoRAs DreamBooth de sujeto unico sobre SD 1.5 | Adaptadores LoRA | del orden de millones de parametros | no aplica | variable (habitualmente creativeml-openrail-m) | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo de este adaptador con alternativas concretas; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador de un unico sujeto: no generaliza a otros perros ni a otras categorias; el token `sks` esta sobreajustado al perro Ray.
- Riesgo de sobreajuste y copia de las fotos de entrenamiento; la propia model card recomienda bajar la escala del LoRA (`scale` 0,7) si las salidas se parecen demasiado al dataset.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias, texturas o composiciones incoherentes, especialmente en prompts complejos o fuera de distribucion.
- Sesgos conocidos: hereda los sesgos del modelo base SD 1.5 y del dataset de fotos del autor (pocas imagenes, un solo individuo, iluminacion y encuadres limitados).
- Limitaciones de idioma: los prompts de entrenamiento estan en ingles; el rendimiento con prompts en castellano no esta documentado y probablemente sea inferior.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos y obligacion de propagar la licencia a derivados); conviene revisar los terminos antes de un uso comercial.
- Caveat para produccion: el repositorio no incluye evaluacion cuantitativa de calidad de imagen (FID, CLIP score, similitud al sujeto) ni pruebas de robustez; las 37 descargas y la ausencia de likes indican que no ha sido validado por la comunidad.
- El tamano del repositorio figura como 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el redondeo oculta el tamano real; verificar antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaryar78/dreambooth-lora-sd15-ray-dog
- Dataset: https://huggingface.co/datasets/yaryar78/Ray_dog
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorio de codigo: https://github.com/yar78/vision-generative-models-survey
- Commit de entrenamiento: https://github.com/yar78/vision-generative-models-survey/commit/6d08430d968b0178d6c27d9e3a0ebca8a3556788
