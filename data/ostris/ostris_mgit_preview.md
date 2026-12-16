# ostris/ostris_mgit_preview

## Resumen

Ostris MGIT (preview) es un modelo de generacion de imagenes texto-a-imagen desarrollado por ostris que **no es un modelo de difusion**. Pertenece a la familia MaskGIT: representa la imagen como una rejilla de codigos discretos, parte de todos los codigos enmascarados y, en unos 30 pasos, va rellenando la rejilla (unos pocos codigos al principio y la mayoria al final). No hay ruido, ni timestep, ni scheduler.

El transformer tiene 36 bloques Qwen3 con anchura 4096 y 7,77 B de parametros, inicializado desde HiDream-ai/HiDream-O1-Image. La representacion visual usa el tokenizer Ostris Tokenizer DI16 v1 (8 codigos FSQ por posicion de 16x16 px, con 64.000 valores posibles), lo que da 32.768 codigos para una imagen de 1024x1024 y 1.024 tokens de imagen. El checkpoint incluye ademas una vision tower de 576 M de parametros para prompt de imagen opcional.

Es relevante ahora porque es una **preview de arquitectura**: el autor sigue entrenando el modelo y lo publica para que la comunidad experimente con la arquitectura y el sampler. La propuesta tecnica es interesante: los controles de muestreo son los de un modelo de lenguaje (temperatura, top-k, top-p), el modelo no esta condicionado a un numero de paso y las decisiones sobre cada codigo son definitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked generative image transformer (MaskGIT), 36 bloques Qwen3, anchura 4096 |
| Parametros totales | 7,77 B (transformer) + 576 M (vision tower) + 129 M (image tokenizer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico archivo all-in-one de 17 GB en bf16) |

## Arquitectura y entrenamiento

El modelo tiene tres partes empaquetadas en un solo checkpoint: un transformer de 7,77 B de parametros (claves `model.language_model.*` y `model.code_*`) que predice los codigos enmascarados; un image tokenizer DI16 v1 de 129 M (claves `tokenizer_di.*`) que convierte imagenes a codigos y viceversa; y una vision tower de 576 M (claves `model.visual.*`) que lee un prompt de imagen opcional.

El tokenizer DI16 v1 opera sobre el latente de taef2 (autoencoder de 8x de downscale y 32 canales), agrupa 2x2 pixeles latentes en una posicion de 16x16 px y cuantiza cada posicion en 8 codigos mediante finite scalar quantization (FSQ) con digitos de niveles 8, 8, 8, 5, 5 y 5, lo que da 64.000 codigos posibles sin codebook aprendido. El encoder es el de taef2 seguido de 4 bloques transformer (anchura 512) y FSQ; el decoder usa un embedding aprendido por valor de digito, 16 bloques transformer (anchura 768) con atencion global y el decoder de taef2. El tokenizer permanece congelado durante el entrenamiento del transformer.

A diferencia de difusion o flow matching, el entrenamiento usa perdida de clasificacion (entropia cruzada) sobre los codigos enmascarados en lugar de regresion MSE. La aleatoriedad proviene de muestrear cada codigo de sus probabilidades predichas, no de un ruido inicial. El texto se computa una sola vez (sus claves y valores se cachean por prompt) y cada paso solo ejecuta los tokens de imagen. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de imagenes texto-a-imagen en resolucion 1024x1024.
- Muestreo por decodificacion enmascarada con unos 30 pasos por defecto y guidance sobre los logits.
- Controles de muestreo propios de un modelo de lenguaje: temperatura, top-k, top-p, orden y calendario de bloqueo de codigos.
- Prompt de imagen opcional mediante la vision tower incluida.
- Segunda pasada opcional que redibuja todos los codigos una vez con el resto a la vista.
- No es un modelo de lenguaje: no se documentan capacidades de texto, codigo, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Exploracion de arquitecturas no difusivas**: investigadores que quieran comparar el muestreo MaskGIT con difusion o flow matching en igualdad de condiciones, usando un checkpoint de 7,77 B ya entrenado parcialmente.
- **Generacion de imagenes con control fino de aleatoriedad**: al muestrear cada codigo de una distribucion categorica, se puede ajustar temperatura y top-k para obtener variaciones controladas sin tocar un scheduler.
- **Prototipado de pipelines de imagen en `diffusers`**: el modelo se carga con la libreria `diffusers` (pipeline `text-to-image`), lo que facilita integrarlo en entornos existentes de generacion de imagenes.
- **Investigacion sobre orden de bloqueo de codigos**: el modelo no esta condicionado a un numero de paso, por lo que permite estudiar como el orden de bloqueo afecta la calidad final de la imagen.
- **Edicion iterativa con segunda pasada**: la pasada opcional que redibuja todos los codigos con el resto a la vista sirve para refinar imagenes generadas sin reiniciar el muestreo.
- **Generacion condicionada por imagen de referencia**: la vision tower de 576 M permite usar un prompt de imagen adicional en flujos de generacion guiada por ejemplo visual.
- **Benchmarking de tokenizers discretos**: al usar FSQ con 8 codigos por posicion, sirve para evaluar el impacto de representaciones discretas de alta capacidad en modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de inferencia: aproximadamente 9 segundos para una imagen de 1024x1024 a 30 pasos con guidance, en una RTX 5090 en bf16, con un consumo de unos 18 GB de VRAM (15 GB de ellos pesos).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 18 GB a 1024x1024 en bf16 (15 GB corresponden a los pesos).
- GPU recomendadas: RTX 5090 (dato medido por el autor, ~9 s por imagen a 30 pasos con guidance); GPUs con al menos 18 GB de VRAM para bf16.
- Cabe en GPU consumer de gama alta (RTX 5090); no se documenta comportamiento en GPUs con menos VRAM.
- Opciones de despliegue: `diffusers` (libreria declarada en el modelo); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~9 s por imagen de 1024x1024 a 30 pasos con guidance en RTX 5090 en bf16; no se proporciona throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ostris MGIT (preview) | 7,77 B transformer + 576 M vision + 129 M tokenizer | no disponible | MaskGIT (codigos discretos) | apache-2.0 | Hugging Face, `diffusers` |
| HiDream-O1-Image (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de difusion texto-a-imagen | no disponible | no disponible | difusion / flow matching | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto y rendimiento con alternativas concretas de la misma categoria. El unico modelo comparable identificado es HiDream-O1-Image, del que solo se sabe que es el punto de partida del transformer y que el modelo es un finetune suyo.

## Limitaciones y advertencias

- Es una **preview de arquitectura**: el autor sigue entrenando el modelo, espera fallos y advierte de que los pesos cambiaran.
- Las decisiones sobre cada codigo son definitivas: un muestreo temprano pobre no se puede reparar en pasos posteriores, por lo que el orden de bloqueo importa y los primeros pasos bloquean muy pocos codigos.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma (los idiomas figuran como no disponibles).
- No se documentan datos de entrenamiento (tokens, composicion del dataset, si hubo RLHF/DPO), lo que limita la evaluacion de riesgos.
- La licencia apache-2.0 permite uso comercial, pero al ser un modelo en entrenamiento no hay garantias de calidad ni de estabilidad de los pesos.
- No se documentan tipos de cuantizacion ni opciones de despliegue fuera de `diffusers`.
- El modelo no es un modelo de lenguaje: no debe usarse para tareas de texto, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ostris/ostris_mgit_preview
- Modelo base: https://huggingface.co/HiDream-ai/HiDream-O1-Image
- Tokenizer DI16 v1: https://huggingface.co/ostris/ostris_tokenizer_di16_v1
- taef2 (autoencoder): https://github.com/madebyollin/taesd
- Paper MaskGIT (arxiv:2202.04200): https://arxiv.org/abs/2202.04200
- Paper referenciado (arxiv:2503.17076): https://arxiv.org/abs/2503.17076
