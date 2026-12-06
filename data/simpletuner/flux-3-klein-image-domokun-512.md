# SimpleTuner/flux-3-klein-image-domokun-512

## Resumen

SimpleTuner/flux-3-klein-image-domokun-512 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base black-forest-labs/flux-3-image-klein-base, un modelo de difusion texto-a-imagen de la familia FLUX 3 de Black Forest Labs. El adaptador ha sido producido por SimpleTuner, la herramienta de entrenamiento de difusion del mismo nombre, y su proposito es inyectar un concepto visual concreto (identificado en la model card como "domokun", representado por el glifo cuadrado marron en los prompts de ejemplo) en el modelo base sin necesidad de reentrenar los pesos completos.

El modelo resuelve el problema clasico de personalizacion de generadores de imagen: adaptar un modelo fundacional a un sujeto, estilo o identidad especifica con un coste computacional bajo. Con un rango LoRA de 32 y solo 10.000 pasos de entrenamiento sobre un dataset de 27 imagenes a 512 px, el adaptador es un ejemplo de ajuste fino de bajo rango sobre un modelo de difusion moderno con prediccion flow matching.

Es relevante ahora porque demuestra el flujo de trabajo estandar de SimpleTuner sobre la arquitectura FLUX 3 (pipeline `flux3_image-diffusers`), e incluye la receta completa de entrenamiento y validacion, lo que lo convierte en una referencia practica para quien quiera replicar el proceso o evaluar la calidad de un LoRA de concepto. El repositorio ocupa 1,9 GB, coherente con un adaptador de rango 32 sobre un transformer de difusion de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusion FLUX 3 (flow matching) |
| Parametros totales | no disponible (el adaptador LoRA tiene rango 32; el modelo base no reporta conteo en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | bf16 nativo; el ejemplo de inferencia menciona cuantizacion int8 opcional via optimum.quanto |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | other (heredada del modelo base; consultar terminos de FLUX 3) |
| Formato de pesos | safetensors / diffusers (adaptador LoRA cargable con `load_lora_weights`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre black-forest-labs/flux-3-image-klein-base, un modelo de difusion texto-a-imagen de la familia FLUX 3 que utiliza prediccion de flow matching (tipo `flow_matching[]` en la configuracion de entrenamiento) y el scheduler FlowMatchEulerDiscreteScheduler en inferencia. El LoRA es de modo estandar, rango 32, alpha 32,0, dropout 0,0 e inicializacion por defecto, entrenado con precision BF16 pura sobre los pesos del transformer; el text encoder no fue entrenado y puede reutilizarse el del modelo base.

El entrenamiento se realizo con SimpleTuner durante 370 epocas y 10.000 pasos, con learning rate 1e-4 y schedule constant_with_warmup (25 pasos de warmup), max grad norm 1,0, batch efectivo de 1 (micro-batch 1, sin acumulacion), gradient checkpointing activado, optimizador adamw_bf16 y probabilidad de caption dropout del 0 %. El dataset "domokun-512" consta de solo 27 imagenes a 512 px, recortadas de forma aleatoria a proporcion cuadrada, con un unico bucket de aspecto y sin datos de regularizacion. No se uso prompt de validacion durante el entrenamiento; la validacion posterior empleo CFG 3,5, CFG rescale 0,0, 50 pasos, semilla 42 y resoluciones de 512x512 y 1024x1024.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el concepto aprendido (domokun), sobre el pipeline FLUX 3.
- Image-to-image, segun las etiquetas del repositorio (`text-to-image`, `image-to-image`).
- Personalizacion de concepto: inyeccion de un sujeto concreto mediante el token o glifo asociado en el prompt.
- Composicion de escenas: los ejemplos muestran al sujeto en playa, parque nevado y otros contextos, manteniendo coherencia con el concepto.
- Estilos mixtos: los prompts de ejemplo incluyen fotografia realista (retrato de estudio) e ilustracion (zorro antropomorfo), lo que sugiere que el LoRA no restringe el estilo global del modelo base.
- Compatibilidad con el ecosistema diffusers y con cuantizacion int8 opcional del transformer via optimum.quanto.
- No entrena el text encoder, por lo que hereda las capacidades de comprension de prompts del modelo base.

## Casos de uso

- Prototipado de personajes de marca: usar el LoRA para generar variaciones consistentes de una mascota o personaje (domokun) en distintos escenarios y poses, acelerando la exploracion creativa frente a generar cada imagen desde cero.
- Generacion de material para redes sociales: producir ilustraciones del concepto en contextos estacionales (playa, nieve) con prompts cortos, aprovechando que el adaptador ya codifica la identidad del sujeto.
- Pruebas de concepto en videojuegos o animacion: generar hojas de personaje y escenas de referencia con el sujeto personalizado para iterar sobre diseno antes de la produccion final.
- Evaluacion de pipelines de ajuste fino: servir como caso de referencia reproducible (receta completa de SimpleTuner, 27 imagenes, rango 32) para comparar hiperparametros y calidad de LoRA sobre FLUX 3.
- Integracion en herramientas de diseno asistido: cargar el adaptador sobre el pipeline base en diffusers y exponerlo como funcion de generacion de imagenes tematicas para equipos creativos.
- Investigacion sobre personalizacion con pocos datos: estudiar como un dataset de 27 imagenes y 10.000 pasos afecta a la fidelidad del concepto y al olvido catastrofico del modelo base, midiendo la degradacion en prompts genericos.
- Generacion de imagenes para merchandising o contenido editorial: crear ilustraciones del personaje en distintos entornos con resolucion de hasta 1024x1024, segun la validacion reportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base FLUX 3 en bf16. El ejemplo oficial recomienda cargar en bf16 y ofrece cuantizacion int8 opcional del transformer para reducir VRAM.
- GPU recomendadas: no disponible en la informacion. Por el tamano del pipeline FLUX 3, se requiere una GPU con suficiente VRAM para el transformer en bf16; la cuantizacion int8 via optimum.quanto es la via indicada para reducir requisitos.
- Cabe en consumer GPU: no confirmado en la informacion; el ejemplo contempla `cuda`, `mps` (Apple Silicon) y `cpu` como dispositivos, lo que sugiere viabilidad en hardware de consumo con la cuantizacion adecuada, aunque sin cifras verificadas.
- Opciones de despliegue: diffusers (pipeline `Flux3ImagePipeline` de SimpleTuner), con carga del adaptador mediante `load_lora_weights`; cuantizacion opcional con optimum.quanto. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion o no estan documentados).
- Latencia y throughput: no disponible. La configuracion de validacion usa 50 pasos de inferencia con CFG 3,5 y FlowMatchEulerDiscreteScheduler, semilla 42.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/flux-3-klein-image-domokun-512 | LoRA sobre FLUX 3 | rango 32 (adaptador); base no disponible | no aplica | other | Hugging Face, 83 descargas |
| black-forest-labs/flux-3-image-klein-base | Modelo base de difusion | no disponible | no aplica | other | Hugging Face (referenciado) |
| Otros LoRA de concepto sobre FLUX 3 | Adaptadores PEFT | variable | no aplica | segun autor | no disponible en la informacion |

No se dispone de datos de benchmarks ni de comparativas de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (27 imagenes) y ausencia de datos de regularizacion: riesgo alto de sobreajuste al concepto y de degradacion de la diversidad en prompts genericos.
- Sin prompt de validacion durante el entrenamiento: la calidad del adaptador no fue monitorizada con criterios objetivos durante el proceso.
- Licencia "other" heredada del modelo base: es imprescindible revisar los terminos de FLUX 3 de Black Forest Labs antes de cualquier uso comercial; la informacion no detalla restricciones concretas.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias, textos o detalles inconsistentes, especialmente en composiciones complejas o resoluciones altas.
- El adaptador esta especializado en un unico concepto; su uso fuera de ese sujeto puede introducir sesgos o artefactos no deseados.
- Idiomas soportados no documentados: los ejemplos usan ingles; el comportamiento con prompts en castellano no esta verificado.
- El text encoder no fue entrenado, por lo que la comprension de prompts depende enteramente del modelo base.
- El glifo usado en los prompts de ejemplo (cuadrado marron) es un marcador del concepto; su comportamiento exacto en produccion debe validarse.
- Sin datos publicados de benchmarks, latencia ni VRAM: la evaluacion de idoneidad para produccion requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/flux-3-klein-image-domokun-512
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- SimpleTuner (herramienta de entrenamiento): https://github.com/bghira/SimpleTuner
- diffusers (libreria de inferencia): https://github.com/huggingface/diffusers
