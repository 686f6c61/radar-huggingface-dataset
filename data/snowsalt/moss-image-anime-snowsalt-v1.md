# Snowsalt/MOSS-Image-Anime-SnowSalt-V1

## Resumen
MOSS-Image-Anime-SnowSalt-V1 es un fine-tune en fase de vista previa (Preview, "V1 Preview") del modelo de difusion texto-a-imagen OpenMOSS-Team/MOSS-Image-Base, desarrollado por el usuario Snowsalt. Su objetivo es la generacion de ilustracion anime contemporanea en chino e ingles sin necesidad de etiquetas de estilo: con descripciones en lenguaje natural se obtiene directamente estetica anime, en lugar de requerir "anime, masterpiece, 2d illustration" en el prompt.

El modelo se publica bajo licencia Apache 2.0, con arquitectura DiT (diffusion transformer) y un codificador de texto Qwen3.5 y VAE Flux2 heredados del modelo base. El repositorio ocupa 10,2 GB e incluye pesos en BF16, FP8 (E4M3FN con escalado), INT8, NVFP4 experimental y GGUF en Q8_0, Q5_1, Q4_1 y Q4_0, lo que permite desplegarlo en tarjetas de 4 GB a 24 GB+ de VRAM.

La relevancia radica en la combinacion de tres factores: activacion "zero-tag" en dos idiomas, preservacion de texto fisico chino legible en escenas (rotulos y senales) y un ecosistema de cuantizaciones orientado a ComfyUI sin plugins externos y a Diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) tipo MOSS-Image, con codificador de texto Qwen3.5 y VAE Flux2 |
| Parametros totales | 9,47 GiB en BF16 para el transformador principal; recuento exacto de parametros no disponible |
| Parametros activos | No aplicable (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 E4M3FN con escalado (comfy_quant), INT8 tensorwise (comfy_quant), NVFP4 (experimental), GGUF Q8_0 / Q5_1 / Q4_1 / Q4_0 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, FP8, INT8) y GGUF (Q8_0, Q5_1, Q4_1, Q4_0) |

Parametros de inferencia recomendados por el autor: CFG 3.0 (rango 2.5-3.0), entre 32 y 50 pasos (36 recomendado, 28 para vista rapida), `uncond_skip_layers = (22,)` y prompt negativo vacio. Resoluciones nativas del orden de 1 MP: 832x1216, 896x1152, 1024x1024, 1152x896 y 1216x832.

## Arquitectura y entrenamiento
El modelo es un fine-tune del transformador de difusion OpenMOSS-Team/MOSS-Image-Base. La variante publicada como V1 Preview corresponde a la configuracion de fusion por bloques denominada `S3_orig30_hier`: las capas tempranas fijan los priors de geometria del modelo base y de la iteracion `v4.5`, las capas medias y tardias anaden iluminacion y pincelada de anime moderno, y el puente de texto (`text_embedder`, basado en el codificador Qwen3.5) conserva la activacion bilingue sin etiquetas de estilo.

Sobre el proceso de entrenamiento, el autor indica que una destilacion auto-supervisada pura provocaba deriva geometrica en cuerpos y objetos, por lo que la version Preview combina pesos parciales mediante fusion por bloques para estabilizar la estructura. Los datos de entrenamiento se basan en ilustraciones reales (se menciona un conjunto de validacion real de Pixiv), pero el numero exacto de imagenes o tokens, la composicion del conjunto y el uso de RLHF/DPO no se detallan en la informacion disponible. El autor reporta un `val_mse` de 0,510043 en ese conjunto de validacion, ademas de una tasa de ventaja SigLIP del 60,0 % en una prueba manual de 60 imagenes y 12 dominios con prompts en chino sin etiquetas de estilo, sin contaminacion vectorial (0/60). La version final prevista (V1 Final / v5.1) queda anunciada para mas adelante.

## Capacidades
- Generacion de texto a imagen con estetica anime contemporanea activada por defecto a partir de prompts en lenguaje natural, sin etiquetas de estilo.
- Prompts bilingues en chino y en ingles, con la recomendacion de usar frases descriptivas completas en lugar de listas de etiquetas de estilo tipo Danbooru.
- Escritura de texto fisico en chino dentro de la imagen: rotulos, senales de trafico y carteles legibles (el autor muestra como ejemplo el rotulo "Qinghai Lu" sin errores).
- Composicion de escenas limpias en paisajes y primeros planos, con supresion de texto espurio tipo portada.
- Control fino de encuadre, iluminacion, plano y descripcion de vestuario mediante instrucciones en el prompt.
- Compatible con ComfyUI (incluyendo las cuantizaciones FP8 e INT8 sin plugins exteriores) y con Diffusers.
- No se documentan capacidades de imagen a imagen, inpainting, control mediante ControlNet, tool calling, agentes ni modos de razonamiento; la informacion disponible solo cubre texto a imagen.

## Casos de uso
- Ilustracion editorial y de portada para medios digitales: con prompts descriptivos en chino o ingles y resoluciones de 896x1152 o 1024x1024 se generan piezas de estetica anime coherente sin ingenieria de prompt basada en etiquetas.
- Creacion de arte de personaje para videojuegos y manga independiente: el modelo admite describir vestuario, expresion, encuadre y luz en lenguaje natural, lo que acelera la iteracion de conceptos.
- Rotulacion fisica en escenas urbanas: la capacidad de escribir caracteres chinos reales en senales y carteles lo hace util para fondos de novela visual o ambientacion en ciudades chinas.
- Produccion en ComfyUI con tarjetas de gama media: las variantes FP8 E4M3FN con escalado y GGUF Q8_0 permiten renderizar en GPU de 8 GB sin plugins externos, integrando el modelo en flujos de trabajo nodales existentes.
- Generacion masiva de fondos para aplicaciones moviles o web: los pesos GGUF Q5_1/Q4_1 y las resoluciones de baja VRAM (4-6 GB) reducen el coste por imagen en entornos con limitaciones de memoria.
- Prototipado de experiencias interactivas bilingues: la misma ficha puede recibir instrucciones en chino o ingles, util para demostraciones o chatbots con salida visual.
- Estudio comparativo de destilacion y fusion de pesos: el modelo documenta cifras de `val_mse` y de PSNR entre cuantizaciones, lo que lo convierte en referencia para experimentos de cuantizacion de DiT en investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta unicamente metricas propias de entrenamiento y cuantizacion:

| Metrica | Valor |
|---|---|
| Error cuadratico medio de validacion (conjunto real de Pixiv) | 0,510043 |
| Ventaja SigLIP en prompts en chino sin etiquetas (60 imagenes, 12 dominios) | 60,0 % (0/60 con contaminacion vectorial) |

| Cuantizacion | Tamano del transformador | PSNR frente a BF16 (muestras 01 / 02) |
|---|---|---|
| BF16 | 9,47 GiB | Referencia |
| FP8 E4M3FN con escalado | 5,04 GiB | 19,6 / 25,7 dB |
| INT8 tensorwise | 5,04 GiB | 19,8 / 18,7 dB |
| GGUF Q8_0 | 5,31 GiB | 27,5 / 33,9 dB |

El autor advierte de que las cuantizaciones bajas pueden alterar la trayectoria de muestreo y la composicion (en la muestra 01, Q5_1 cambia la orientacion izquierda/derecha), por lo que un PSNR menor no implica necesariamente una perdida perceptual equivalente.

## Requisitos de hardware
- VRAM estimada: entre 4 GB y mas de 24 GB segun cuantizacion. El transformador BF16 ocupa 9,47 GiB; FP8 E4M3FN escalado e INT8, 5,04 GiB; GGUF Q8_0, 5,31 GiB; y hay variantes GGUF Q5_1, Q4_1 y Q4_0 para perfiles inferiores, sin cifras de tamano publicadas en la informacion disponible.
- GPU recomendadas: tarjetas de 12-24 GB para BF16; tarjetas de 8 GB para FP8 E4M3FN escalado o GGUF Q8_0; tarjetas RTX 20/30 (sin FP8 nativo) para INT8 tensorwise; perfiles de 6 GB y 4 GB con GGUF de menor bit.
- Uso en GPU de consumo: si, con las variantes cuantizadas; el autor indica que las cuantizaciones FP8 e INT8 se cargan en ComfyUI sin plugins externos.
- Opciones de despliegue: ComfyUI y Diffusers. No se documentan vLLM, Ollama ni TGI, que no aplican a este tipo de modelo de difusion.
- Latencia y throughput: no disponible.
- Nota de precision: los scripts de cuantizacion del autor conservan completos en BF16/F16 el `text_embedder` y los modulos `video_embedder`, `final_linear_video`, `time_embedding`, `modulation` y todos los Norm/Bias, lo que es relevante para el consumo de memoria en las variantes cuantizadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| MOSS-Image-Anime-SnowSalt-V1 (este modelo) | Fine-tune de difusion texto a imagen (DiT) | zh, en | safetensors (BF16/FP8/INT8/NVFP4), GGUF | Apache 2.0 | Activacion anime zero-tag; pesos cuantizados para 4-24 GB+ |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base de difusion texto a imagen | no disponible en la informacion | safetensors | Apache 2.0 (segun la model card del fine-tune) | Sin estetica anime por defecto; requiere prompts o etiquetas de estilo |
| Otros fine-tunes anime del ecosistema | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparacion con otras alternativas de la misma categoria (modelos de difusion texto a imagen orientados a anime) no esta disponible con datos verificables en esta informacion.

## Limitaciones y advertencias
- Version Preview: el propio autor advierte de que hay deriva geometrica residual en cuerpos y objetos, y que la variante V1 Final / v5.1 con entrenamiento completo esta pendiente.
- Riesgo de alucinacion visual y errores en tareas de texto: aunque conserva la escritura de texto fisico, la precision no esta garantizada en rotulos largos o controlados con precisar; debera verificarse en cada caso.
- Sesgos: no se documentan analisis de sesgos, por lo que se heredaran los del modelo base y de las ilustraciones de entrenamiento; se recomienda validacion propia.
- Idiomas: solo se declaran chino e ingles; el comportamiento en castellano no esta documentado.
- Complejidad del prompt: el autor aconseja evitar listas de etiquetas negativas y no saturar la descripcion con multiples objetos y acciones, pues aumenta el riesgo de errores anatomicos y de disposicion de props.
- Cuantizaciones: las variantes FP8, INT8, NVFP4 y GGUF pueden modificar la composicion y el encuadre (cambio de orientacion en Q5_1 en la muestra 01), por lo que no son equivalentes perceptuales al BF16.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias; la licencia del modelo base y de los componentes Qwen3.5 y Flux2 VAE debe revisarse por separado antes de produccion.
- Despliegue: no hay soporte documentado para servidores de inferencia de LLM; el uso esta orientado a ComfyUI y Diffusers.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Snowsalt/MOSS-Image-Anime-SnowSalt-V1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Licencia: archivo LICENSE dentro del repositorio del modelo
- Arellas y otros recursos: no disponible
