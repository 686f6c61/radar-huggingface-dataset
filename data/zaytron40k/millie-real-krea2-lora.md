# Zaytron40k/millie-real-krea2-lora

## Resumen

millie-real-krea2-lora es un LoRA de personaje (character LoRA) para el modelo de generacion de imagenes Krea 2, desarrollado por el usuario Zaytron40k. Se entrena sobre el modelo base krea/Krea-2-Raw, un modelo DiT (Diffusion Transformer) de 12.000 millones de parametros, y esta pensado para su uso en inferencia sobre Krea 2 Turbo. Su funcion es fijar la identidad visual de un personaje concreto (Millie) mediante la frase disparadora `m7llie woman`, de modo que el modelo base genere representaciones coherentes de ese personaje en distintos contextos.

El adaptador se entreno con Musubi Tuner usando el modulo `networks.lora_krea2`, con rango/dimension 24 y alpha 24. El conjunto de datos consistio en 50 fotogramas seleccionados aleatoriamente de conjuntos de revision de renders de MillieRealistic (renders de dos pasadas con seedream-v5.5 usando referencias de cara y cuerpo), a 1 megapixel, con descripciones en prosa natural. El entrenamiento completo consta de 12 epocas (1200 pasos) con guardado cada 2 epocas.

Es relevante porque muestra un flujo de trabajo reproducible de ajuste fino ligero (LoRA) sobre un modelo de difusion de gran tamano, con detalle de hiperparametros, perdidas por checkpoint y recomendaciones de inferencia. El repositorio ocupa 2,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (Diffusion Transformer) de 12B; modulo `networks.lora_krea2` |
| Parametros totales | No disponible para el adaptador; modelo base de 12B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-image) |
| Tipos de cuantizacion | No disponible (entrenado en bf16) |
| Idiomas soportados | No disponibles (prompts en texto, sin listado de idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio de 2,1 GB) |
| Rango/dimension LoRA | 24 (alpha 24) |
| Frase disparadora | `m7llie woman` |
| Modelo base | krea/Krea-2-Raw (`raw.safetensors`, 12B DiT) |
| Entrenador | Musubi Tuner |
| Optimizador | adamw8bit, lr 1e-4 |
| Precision de entrenamiento | bf16, SDPA |
| Muestreo de timesteps | krea2_shift, weighting_scheme none |
| Epocas / pasos | 12 epocas = 1200 pasos, guardado cada 2 epocas, seed 42 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 y alpha 24 aplicado sobre un modelo base de difusion con arquitectura DiT de 12.000 millones de parametros (krea/Krea-2-Raw). El entrenamiento se realizo con Musubi Tuner, usando el optimizador adamw8bit con tasa de aprendizaje 1e-4 en precision bf16 y atencion SDPA. El muestreo de timesteps emplea el esquema krea2_shift con weighting_scheme none.

El dataset v1 consta de 50 fotogramas elegidos al azar entre los fotogramas aprobados de todos los conjuntos de revision de MillieRealistic (renders de dos pasadas con seedream-v5.5 a partir de referencias de cara y cuerpo), a 1 megapixel. Las descripciones se redactaron en prosa natural: la emocion se tomaba del prompt del render y el resto de la imagen; se describian prendas y joyeria, excepto pendientes y gafas, que estan integrados en el personaje. Se uso batch 1, buckets de 1024 y num_repeats 2. El entrenamiento se ejecuto sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

Las perdidas medias por checkpoint fueron: epoca 2 (0,0603), epoca 4 (0,0599), epoca 6 (0,0549), epoca 8 (0,051), epoca 10 (0,0566) y final en epoca 12 (0,0534). La model card advierte de que `avr_loss` es una media movil casi plana para flow-matching, por lo que la eleccion del checkpoint debe hacerse visualmente.

## Capacidades

- Generacion de imagenes de texto a imagen (pipeline text-to-image) mediante el modelo base Krea 2.
- Fijacion de identidad de personaje: el LoRA condiciona la generacion para reproducir a Millie al anteponer la frase `m7llie woman`.
- Control de atributos del personaje: emocion, prendas y joyeria descritas en los captions de entrenamiento; pendientes y gafas estan integrados en el personaje.
- Compatibilidad con apilamiento de LoRAs: la model card recomienda apilarlo sobre el LoRA de estilo de la casa (house style LoRA).
- Inferencia prevista sobre Krea 2 Turbo, aunque se entreno sobre Krea 2 Raw.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, por tratarse de un adaptador de generacion de imagenes.

## Casos de uso

- Generacion de retratos consistentes de personaje: anteponiendo `m7llie woman` al prompt, se obtienen imagenes de Millie con identidad estable para ilustracion, comics o storyboards, aprovechando que el LoRA fija rasgos faciales y corporales.
- Produccion de material de marca personal: creacion de avatares y piezas visuales coherentes para redes o web, con control de vestuario y joyeria mediante los captions aprendidos.
- Iteracion de estilo sobre el modelo base: al apilarse sobre el LoRA de estilo de la casa, permite combinar la identidad del personaje con un estilo visual global en una misma generacion.
- Prototipado rapido de escenas: generacion de variaciones de emocion y vestuario para explorar direcciones creativas antes de un render final de mayor calidad.
- Flujos de trabajo con Musubi Tuner: el adaptador sirve como referencia reproducible para entrenar otros LoRAs de personaje sobre Krea 2, reutilizando hiperparametros y esquema de captions documentados.
- Evaluacion comparativa de checkpoints: los checkpoints intermedios (epocas 2 a 12) permiten comparar visualmente el efecto del sobreentrenamiento y elegir el punto optimo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es un DiT de 12B en bf16, lo que implica requisitos elevados (del orden de decenas de GB en precision completa, segun el modelo base).
- GPU recomendadas: no disponibles; la model card no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo); el entrenamiento se realizo con Musubi Tuner y la inferencia se plantea sobre Krea 2 Turbo.
- Latencia y throughput: no disponibles.
- Nota de entrenamiento: se ejecuto sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, lo que sugiere un entrenamiento con memoria de GPU amplia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| millie-real-krea2-lora | LoRA de personaje sobre DiT 12B | Adaptador rango 24; base 12B | No aplica | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| krea/Krea-2-Raw | Modelo base DiT text-to-image | 12B | No aplica | No disponible | No disponible | Hugging Face |
| Krea 2 Turbo | Modelo base para inferencia | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de licencias de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo, tamano y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un LoRA de personaje entrenado con 50 imagenes de un unico sujeto, la diversidad de poses, iluminacion y contextos puede ser limitada.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si existe riesgo de deriva de identidad si se usa con prompts muy alejados de los datos de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; los captions de entrenamiento estan en prosa natural, presumiblemente en ingles, aunque no se confirma.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de produccion.
- Caveat de seleccion de checkpoint: la model card indica que `avr_loss` es casi plana y que el checkpoint debe elegirse visualmente, no por la perdida.
- Caveat de inferencia: el LoRA se entreno sobre Krea 2 Raw pero esta pensado para Krea 2 Turbo; el comportamiento en otros modelos base no esta garantizado.
- Caveat de apilamiento: se recomienda apilarlo sobre el LoRA de estilo de la casa; el efecto sin ese apilamiento no esta documentado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Zaytron40k/millie-real-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
