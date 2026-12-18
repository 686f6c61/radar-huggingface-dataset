# Zaytron40k/liv-real-v2-krea2-lora

## Resumen

liv-real-v2-krea2-lora es un LoRA de personaje (character LoRA) para el modelo de generacion de imagenes Krea 2, desarrollado por el usuario Zaytron40k. Se trata de un adaptador de bajo rango entrenado sobre el modelo base `krea/Krea-2-Raw` (un DiT de 12.000 millones de parametros) mediante Musubi Tuner, y esta pensado para su uso en inferencia sobre Krea 2 Turbo. Su funcion es fijar la identidad visual de un personaje concreto, activado mediante la frase disparadora `l1v woman`, de modo que el modelo base genere representaciones coherentes de ese personaje en distintas poses, emociones y vestimentas.

El LoRA emplea rango y alpha de 24, se entreno en precision bf16 con 1200 pasos repartidos en 12 epocas sobre un dataset de 50 imagenes a 1 MP con captions en prosa natural, y el repositorio ocupa 2,1 GB. Es relevante ahora porque demuestra el flujo tipico de personalizacion de modelos de difusion de ultima generacion: adaptadores pequenos que se apilan sobre checkpoints grandes para especializar la generacion sin reentrenar el modelo completo.

La informacion disponible es limitada: no se publican benchmarks, licencia ni idiomas soportados, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (Diffusion Transformer) de 12B, base `krea/Krea-2-Raw` |
| Parametros totales | No disponible (LoRA de rango 24, alpha 24; el modelo base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; depende del encoder de texto del modelo base) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; cuantizaciones dependen del runtime del modelo base) |
| Idiomas soportados | No disponible (los captions de entrenamiento estan en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA; el repo pesa 2,1 GB) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Krea 2 Raw, un Diffusion Transformer de 12.000 millones de parametros (`raw.safetensors`), usando Musubi Tuner con el modulo `networks.lora_krea2`. La configuracion del LoRA es rango/dim 24 y alpha 24, optimizador adamw8bit con tasa de aprendizaje 1e-4, precision bf16 y atencion SDPA. El muestreo de timesteps usa `krea2_shift` con `weighting_scheme none`.

El dataset de la version 1 consta de 50 fotogramas seleccionados aleatoriamente de los conjuntos de revision de LivRealistic (renders de dos pasadas con seedream-v5.5 usando referencias de cara y cuerpo del personaje), a 1 MP. Los captions estan en prosa natural: la emocion se toma del prompt del render y el resto de la imagen, con descripcion de ropa y joyeria (excepto pendientes y gafas, que estan "baked"). El entrenamiento uso batch 1, buckets de 1024, `num_repeats` 2, y un schedule de 12 epocas (1200 pasos) con guardado cada 2 epocas y semilla 42. Se ejecuto sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. La perdida media por checkpoint oscila entre 0,0507 y 0,0599, con valor final 0,0541; el autor advierte que en flow-matching la perdida es casi plana y que el checkpoint debe elegirse visualmente.

## Capacidades

- Generacion de imagenes de un personaje concreto (text-to-image) condicionada por la frase disparadora `l1v woman`.
- Personalizacion de identidad: reproduce cara y cuerpo del personaje a partir de las referencias usadas en el dataset.
- Control de emociones mediante captions en prosa natural (la emocion se deriva del prompt del render).
- Descripcion de vestimenta y joyeria en los captions, lo que permite variar ropa en la generacion.
- Apilamiento con otros LoRA: el autor recomienda combinarlo sobre el LoRA de estilo ("house style LoRA").
- Disenado para inferencia sobre Krea 2 Turbo, aunque se entrena sobre Krea 2 Raw.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingues (es un modelo de generacion de imagenes).

## Casos de uso

- Generacion consistente de un personaje para proyectos creativos: el LoRA fija la identidad de `l1v woman` y permite generar la misma persona en distintas escenas y poses sin reentrenar el modelo base.
- Creacion de ilustraciones y arte conceptual: al apilarse sobre el LoRA de estilo recomendado, se obtiene un personaje coherente con una estetica concreta, util para storyboards o concept art.
- Produccion de variaciones de vestuario: como los captions describen ropa y joyeria, el modelo puede generar al personaje con atuendos distintos manteniendo su identidad.
- Retratos y avatares personalizados: la especializacion en cara y cuerpo permite generar retratos del personaje en distintos estados emocionales.
- Prototipado rapido de contenido para redes o marketing: el LoRA reduce el coste de mantener consistencia visual de un personaje en multiples piezas graficas.
- Experimentacion en investigacion sobre personalizacion de modelos de difusion: sirve como caso de estudio de entrenamiento de LoRA de rango 24 sobre un DiT de 12B con Musubi Tuner.
- Integracion en pipelines de generacion de imagenes: al ser un adaptador safetensors, puede cargarse en runtimes compatibles con Krea 2 para flujos automatizados de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida media por checkpoint del entrenamiento (avr_loss entre 0,0507 y 0,0599), que no constituye una evaluacion de calidad generativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 2,1 GB, pero la inferencia requiere cargar el modelo base Krea 2 (12B parametros), por lo que la VRAM dominante es la del checkpoint base, no la del LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base (12B DiT), se requiere una GPU de gama alta con suficiente VRAM para el checkpoint completo.
- Cabe en consumer GPU: no disponible; depende del modelo base y de la cuantizacion empleada, no documentada.
- Opciones de despliegue: Musubi Tuner (entrenamiento), y runtimes compatibles con Krea 2 para inferencia; no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de personaje para Krea 2 ni de modelos comparables con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican condiciones de uso, incluido el uso comercial, por lo que debe consultarse con el autor antes de un despliegue productivo.
- Dataset muy pequeno (50 imagenes a 1 MP): el LoRA puede sobreajustarse al personaje y mostrar poca diversidad en poses, iluminacion o fondos.
- Entrenado sobre Krea 2 Raw pero recomendado para inferencia sobre Krea 2 Turbo: la transferencia entre variantes puede afectar a la fidelidad del personaje.
- La perdida de flow-matching es casi plana, por lo que el checkpoint final no es necesariamente el mejor; el autor recomienda seleccion visual.
- Riesgo de sesgos y de alucinacion visual no documentado; al ser un LoRA de personaje, puede reproducir sesgos presentes en el dataset de renders de origen.
- Idiomas no disponibles: los captions estan en ingles, lo que puede limitar la calidad de prompts en otros idiomas.
- Dependencia de la frase disparadora `l1v woman`: sin ella, la identidad del personaje no se activa de forma fiable.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.
- El autor menciona elementos "baked" (pendientes y gafas) que no se describen en los captions, lo que puede limitar el control sobre esos accesorios.

## Enlaces

- Hugging Face: https://huggingface.co/Zaytron40k/liv-real-v2-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Musubi Tuner (herramienta de entrenamiento citada): no se proporciona enlace en la informacion disponible.
