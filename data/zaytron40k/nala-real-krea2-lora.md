# Zaytron40k/nala-real-krea2-lora

## Resumen

Nala-real-krea2-lora es un LoRA de personaje (character LoRA) para el modelo de generacion de imagenes Krea 2, desarrollado por el usuario Zaytron40k. Se trata de un adaptador de bajo rango entrenado sobre el checkpoint RAW de Krea 2 (krea/Krea-2-Raw), un transformer de difusion (DiT) de 12.000 millones de parametros, y esta pensado para su uso en inferencia sobre la variante Turbo del mismo modelo base. El adaptador codifica la identidad visual de un personaje concreto, activado mediante la frase disparadora "n7la woman", y se distribuye como pesos LoRA de rango 24.

El modelo resuelve el problema de la consistencia de personaje en generacion texto-a-imagen: en lugar de describir repetidamente rasgos faciales y corporales en cada prompt, el LoRA los inyecta de forma implicita. Es relevante para flujos de trabajo de creacion de personajes recurrentes (ilustracion, narrativa visual, contenido editorial) que necesiten reproducir una misma identidad a lo largo de multiples imagenes. El repositorio ocupa 2,1 GB e incluye checkpoints intermedios guardados cada dos epocas.

La informacion publicada es escasa en cuanto a licencia, idiomas y evaluacion cuantitativa: la model card se centra en la receta de entrenamiento (Musubi Tuner, optimizador adamw8bit, learning rate 1e-4, precision bf16) y en las curvas de perdida por checkpoint, sin datos de benchmarks ni de rendimiento comparado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (DiT) Krea 2; adaptador de bajo rango |
| Parametros totales | No disponible para el LoRA; modelo base de 12B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto-a-imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | No disponible (entrenado en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (modelo base `raw.safetensors`; LoRA en formato Musubi Tuner) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre krea/Krea-2-Raw, un transformer de difusion de 12.000 millones de parametros. El LoRA emplea rango y dimension (dim) de 24 con alpha 24, y se entrena con la implementacion `networks.lora_krea2` del trainer Musubi Tuner. La optimizacion usa adamw8bit con learning rate 1e-4, precision bf16 y atencion SDPA. El muestreo de timesteps utiliza el esquema `krea2_shift` con `weighting_scheme none`.

El dataset de la version 1 consta de 50 fotogramas seleccionados aleatoriamente entre los fotogramas aprobados de los conjuntos de revision del personaje (renders de dos pasadas con referencias de cara y cuerpo), a 1 megapixel. Las leyendas son en prosa natural: la emocion se toma del prompt del render y el resto de la imagen; la ropa y las joyas se describen (salvo pendientes y gafas, que quedan integrados). El entrenamiento usa batch 1, buckets de 1024 y num_repeats 2, con un total de 12 epocas (1200 pasos), guardado cada 2 epocas y semilla 42. Se ejecuto sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

## Capacidades

- Generacion de imagenes de un personaje concreto a partir de texto, activado con la frase disparadora "n7la woman".
- Mantenimiento de la consistencia de identidad (cara y cuerpo) entre generaciones.
- Control de emocion mediante el prompt en prosa natural.
- Descripcion de ropa y joyas en las leyendas, lo que permite variar vestuario manteniendo la identidad.
- Compatibilidad con apilado (stacking) sobre un LoRA de estilo ("house style LoRA") segun recomienda el autor.
- Inferencia prevista sobre Krea 2 Turbo (entrenado sobre Krea 2 RAW).
- No se documentan capacidades de tool calling, agentes, vision ni audio (no aplica a un modelo texto-a-imagen).

## Casos de uso

- Creacion de personajes recurrentes para narrativa visual: el LoRA permite generar paneles de comic o storyboards donde el personaje mantiene su identidad entre escenas, variando solo la emocion y el vestuario mediante el prompt.
- Ilustracion editorial seriada: para articulos o portadas que requieran el mismo personaje en contextos distintos, se activa con "n7la woman" y se ajusta la escena en el prompt.
- Prototipado de personajes para videojuegos: generacion de hojas de personaje (turnarounds, expresiones) con coherencia facial antes de pasar a modelado 3D.
- Contenido para redes sociales: produccion rapida de imagenes coherentes de un personaje virtual o influencer digital a partir de prompts de escena.
- Pruebas de vestuario conceptual: al estar la ropa descrita en las leyendas, se puede pedir al modelo el mismo personaje con distintos conjuntos sin perder los rasgos.
- Iteracion creativa con estilo propio: combinado con un LoRA de estilo (stacking), permite fijar identidad y estetica a la vez para una linea grafica homogenea.
- Generacion de referencias para artistas: obtener variaciones de un personaje como punto de partida para ilustracion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye la perdida media movil por checkpoint, que el autor advierte que es casi plana por tratarse de flow-matching y que debe interpretarse visualmente:

| Checkpoint | Epoca | avr_loss |
|---|---|---|
| -000002 | 2 | 0.0652 |
| -000004 | 4 | 0.0662 |
| -000006 | 6 | 0.06 |
| -000008 | 8 | 0.0562 |
| -000010 | 10 | 0.0619 |
| final | 12 | 0.0591 |

## Requisitos de hardware

- El LoRA en si ocupa parte de los 2,1 GB del repositorio, pero la inferencia requiere cargar el modelo base Krea 2 (12B parametros), que es el verdadero consumidor de VRAM.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; por el tamano (12B) previsiblemente requiere GPU de gama alta o cuantizacion agresiva.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en tarjetas consumer.
- Opciones de despliegue: el adaptador esta en formato Musubi Tuner; no se documentan otros runners (vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros LoRA de personaje para Krea 2 ni metricas que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre renders sinteticos de un personaje concreto, puede heredar sesgos esteticos del dataset de origen.
- Riesgo de sobreajuste: con solo 50 imagenes y 12 epocas, el LoRA puede reproducir poses o encuadres del dataset y reducir la variedad.
- La perdida es casi plana y no sirve para elegir checkpoint; el autor recomienda seleccion por inspeccion visual, lo que anade subjetividad.
- Dependencia de la frase disparadora: sin "n7la woman" el personaje no se activa de forma fiable.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base; verificar la licencia de krea/Krea-2-Raw antes de produccion.
- Idiomas no disponibles: las leyendas estan en prosa natural (idioma no especificado), lo que puede afectar al comportamiento con prompts en otros idiomas.
- El entrenamiento se hizo sobre Krea 2 RAW pero la inferencia recomendada es sobre Krea 2 Turbo; mezclar versiones puede alterar el resultado.
- Sin descargas ni valoraciones en el momento de la consulta: no hay validacion de la comunidad.
- Formato de pesos ligado a Musubi Tuner: puede requerir conversion para otros runners.

## Enlaces

- Hugging Face: https://huggingface.co/Zaytron40k/nala-real-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Musubi Tuner (trainer utilizado): no disponible en la informacion proporcionada.
