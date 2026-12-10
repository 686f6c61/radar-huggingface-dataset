# tensorkelechi/qwen-image-2.1-styleref-lora

## Resumen

Chameleon v5 es un adaptador LoRA de transferencia de estilo para el modelo de difusion Qwen-Image 2.1, desarrollado por el usuario independiente tensorkelechi. Su funcion es permitir que una unica imagen de referencia defina el estilo visual de una generacion nueva: el adaptador inyecta las caracteristicas estilisticas (paleta, textura, trazo) de la referencia mientras el prompt de texto describe unicamente el contenido a dibujar. El adaptador se entrena sobre el modelo base sin destilar Qwen/Qwen-Image-2.1 y opera a 20 pasos de muestreo Euler sin classifier-free guidance.

El adaptador tiene 84,4 millones de parametros entrenables (rango 32, alpha 32) y pesa 169 MB en bf16. Se distribuye como un fichero safetensors con claves `transformer.<module>.lora_A.weight` y `lora_B.weight`, aplicable sobre las capas lineales de los 32 bloques del DiT mas dos capas lineales de entrada de texto. El repositorio ocupa 0,4 GB en total, incluyendo assets de demostracion.

Es relevante porque resuelve un problema concreto de los pipelines de generacion de imagen: separar el control de estilo del control de contenido. En lugar de describir el estilo con palabras (poco preciso y con vocabulario limitado), el usuario aporta una imagen y el modelo extrae el estilo de forma nativa a traves de la ruta de referencia de imagen del propio Qwen-Image 2.1, codificada por Qwen3-VL-8B y por los latentes del VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (diffusion transformer) de Qwen-Image 2.1; ruta de referencia via Qwen3-VL-8B + latentes VAE |
| Parametros totales | 84,4 M (adaptador LoRA); modelo base no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | bf16 (pesos del adaptador); cuantizaciones del base no especificadas |
| Idiomas soportados | no disponibles (prompts en texto; el base soporta multiples idiomas, no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero `qwen_image21_style_lora_v5_step800.safetensors`, 169 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre las capas lineales de los 32 bloques del diffusion transformer de Qwen-Image 2.1, mas dos capas lineales de entrada de texto. La referencia de estilo entra por dos vias simultaneas: codificacion semantica con Qwen3-VL-8B y paso como latentes del VAE de Qwen-Image. El entrenamiento usa la perdida estandar de flow matching, sin la perdida de color latent AdaIN que empleaba la version v4. La referencia se recorta a 512x512 px y se escala aleatoriamente entre 0,85 y 1,0 con padding y volteo horizontal; los objetivos se agrupan por relacion de aspecto nativa hasta unos 768 px.

El entrenamiento duro 800 pasos con batch efectivo de 8, optimizador AdamW con schedule coseno de 1e-4 a 1e-5, 40 pasos de warmup, weight decay 0,01 y grad clip 1,0. El coste fue de 3,1 s/paso y 54 GiB de VRAM pico en una H100 (unos 40 minutos en total). Una innovacion destacable es el desplazamiento del muestreo de timesteps: el nivel de ruido `t` se muestrea de una logit-normal con media +0,15 y luego se desplaza por el schedule de resolucion del base, de modo que el 55% de las muestras caen en el rango de alto ruido (frente al 49% anterior), dando mas senal de entrenamiento a formas y proporciones en lugar de a color superficial. El dataset consta de unos 786 pares (referencia de estilo, objetivo) repartidos en 407 estilos, con captions generadas por Qwen3-VL-8B en las que se eliminan palabras de estilo, color, medio o iluminacion para forzar al modelo a tomar el estilo de la imagen de referencia.

## Capacidades

- Transferencia de estilo desde una unica imagen de referencia a una generacion nueva de texto a imagen.
- Generacion de imagen a 768x768 por defecto, con la referencia recortada a 512x512.
- Restilizado de una imagen existente conservando sujeto, pose y composicion (funcion `restyle`).
- Muestreo a 20 pasos Euler sin classifier-free guidance (CFG off).
- Prefijo de prompt fijo `qwen_styleref_transfer, Use image 1 as the exact style reference.` que el adaptador espera recibir.
- Uso de la ruta nativa de referencia de imagen del modelo base (Qwen3-VL-8B + latentes VAE), sin modulo externo de estilo.
- Control de semilla para reproducibilidad (`seed` en la API de Python).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion editorial con estilo de marca: dado un moodboard o una imagen corporativa de referencia, el adaptador genera ilustraciones nuevas (por ejemplo, "a wolf howling on a snowy ridge") manteniendo la paleta y textura de la marca, sin necesidad de describir el estilo con palabras.
- Creacion de paneles de comic o manga: el autor aporta una pagina de referencia y el adaptador restiliza paneles existentes conservando sujeto, pose y composicion, lo que permite mantener coherencia visual entre paginas de una misma serie.
- Prototipado de direccion de arte: un estudio genera variantes de una escena bajo distintos estilos de referencia (acuarela, tinta, grabado antiguo) para comparar opciones antes de producir el asset final.
- Restilizado por lotes de assets existentes: usando `restyle`, se puede aplicar un estilo unificado a un conjunto de imagenes ya producidas (por ejemplo, capturas o renders) conservando su composicion original.
- Generacion de fondos y texturas con estilo controlado: se aporta una referencia de textura o patron y se piden escenas de contenido especifico, util para videojuegos o motion graphics donde el estilo debe ser consistente entre assets.
- Experimentacion en investigacion de transferencia de estilo: el codigo de inferencia, entrenamiento, construccion de dataset y evaluacion esta publicado en GitHub, lo que permite reproducir el pipeline y adaptar el adaptador a otros dominios estilisticos.
- Exploracion de estilo a partir de referencias de dominio publico (WikiArt, oldbookillustrations, comic panels) para generar material didactico o divulgativo con una estetica concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud de estilo) en la informacion disponible. La model card incluye unicamente comparaciones visuales cualitativas: hojas de muestra con referencias no vistas en entrenamiento (ids `H`), referencias vistas en entrenamiento (ids `K`), un panel de manga restilizado con cada referencia y una comparacion del mismo panel con y sin el LoRA. Los resultados de texto a imagen se presentan como "el mejor de dos semillas aleatorias por prompt, elegido a ojo", lo que no constituye una evaluacion objetiva.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 32 GB. El transformer de difusion base y el codificador de texto suman unos 32 GB juntos en bf16, y el cargador mantiene ambos en memoria de GPU.
- GPU recomendadas: H100 (unica probada hasta la fecha segun la model card). Para usuarios de RTX 50-series con unos 32 GB de VRAM, el autor remite a su proyecto magpie.
- Cabe en consumer GPU: no de forma directa con el pipeline completo; solo en GPUs de gama alta con ~32 GB (por ejemplo, RTX 5090) y con las herramientas alternativas indicadas.
- Opciones de despliegue: el codigo oficial es el paquete `chameleon` (Python, `python -m chameleon.v5.infer` o API `chameleon.v5.infer.load/generate/restyle`) con `PYTHONPATH=src`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este adaptador de difusion).
- Latencia y throughput: no disponibles. Solo se conoce el coste de entrenamiento (3,1 s/paso, 54 GiB pico en H100).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chameleon v5 (este) | LoRA de estilo sobre Qwen-Image 2.1 | 84,4 M (adaptador) | no aplica | Apache 2.0 | Hugging Face + GitHub |
| Qwen-Image 2.1 (base) | DiT de generacion de imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face (Qwen/Qwen-Image-2.1) |
| Chameleon v4 | LoRA de estilo (version previa) | no disponible | no aplica | no disponible en la informacion | Mencionado en la model card, sin enlace |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La unica comparacion documentada es cualitativa: el mismo panel de manga editado con y sin el LoRA v5.

## Limitaciones y advertencias

- No evaluado completamente sobre Qwen-Image 2.1 Turbo; el comportamiento con esa variante del base no esta garantizado.
- El prompt debe describir solo contenido, sin palabras de estilo, medio, iluminacion o calidad; incluir terminos estilisticos puede degradar el resultado.
- El adaptador espera el prefijo de prompt `qwen_styleref_transfer, Use image 1 as the exact style reference.`; omitirlo puede alterar el comportamiento.
- La funcion de restilizado conserva sujeto, pose y composicion, pero la model card remite a "ver limitaciones" sin detallarlas en el texto disponible.
- Dataset de entrenamiento pequeno (786 pares, 407 estilos) y parcialmente curado a mano (moodboards de Midjourney y Krea, 222 pares), lo que puede limitar la generalizacion a estilos muy distintos de los vistos.
- Parte de las imagenes de referencia de entrenamiento son generaciones de Krea 2 y moodboards de Midjourney; conviene revisar las condiciones de uso de esas fuentes si se reutiliza el adaptador comercialmente.
- Las muestras de la model card se seleccionan "a ojo" entre dos semillas, lo que puede sobreestimar la calidad media.
- Riesgo de sesgos y alucinacion visual: no documentado en la informacion disponible; como todo modelo generativo de imagen, puede producir contenido inexacto o estereotipado.
- Requiere ~32 GB de VRAM y solo se ha probado en H100; el soporte en otras GPUs es incierto.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Qwen-Image 2.1, no confirmada en la informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorkelechi/qwen-image-2.1-styleref-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codigo (inferencia, entrenamiento, dataset, evaluacion): https://github.com/kelechi-c/chameleon
- Proyecto magpie para RTX 50-series: https://github.com/kelechi-c/magpie
- Dataset krea2-style-refs-k1: https://huggingface.co/datasets/tensorkelechi/krea2-style-refs-k1
- Dataset CoMix pages and comic panels: https://huggingface.co/datasets/emanuelevivoli/comix-v0_1-pages-tiny
- Dataset WikiArt: https://huggingface.co/datasets/huggan/wikiart
- Dataset oldbookillustrations: https://huggingface.co/datasets/gigant/oldbookillustrations
