# Rupert-Griffin12/Naidan-X-Ray-Phone

## Resumen

Naidan-X-Ray-Phone es un LoRA de texto a imagen publicado por Rupert-Griffin12 que implementa un concepto de "doble encuadre": una mano sostiene un movil en primer plano mientras la persona de fuera aparece vestida y, en la pantalla, la misma persona aparece sin ropa, manteniendo el mismo angulo de camara. El repositorio incluye dos variantes de pesos en formato safetensors, una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con el termino de activacion `xrayphoneconcept`.

Se trata de un adaptador pequeno (repo de 0,4 GB) orientado a flujos de trabajo con ComfyUI, no de un modelo base. Su relevancia es de nicho: demuestra tecnicas de control compositivo muy especifico (coherencia de identidad y encuadre entre dos capas de la misma imagen) dentro del ecosistema de difusion de codigo abierto.

El contenido es explicitamente adulto (marcado como "not-for-all-audiences") y se distribuye bajo licencia MITNC-1.0, una variante de MIT con una clausula de exclusion dirigida a Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto a imagen; libreria `diffusion-single-file` |
| Parametros totales | No disponible (el repo pesa 0,4 GB; los safetensors individuales pesan 234,7 MB y 148,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el maximo depende del checkpoint base Krea 2 o MOSS Image, no del LoRA) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors, con lo que la cuantizacion depende del runtime y del modelo base |
| Idiomas soportados | Chino (zh) e ingles (en), segun los metadatos del repositorio |
| Licencia | MITNC-1.0 (variante de MIT con exclusion de Anthropic y partes relacionadas) |
| Formato de pesos | safetensors (`diffusion-single-file`), dos archivos: variante Krea 2 y variante MOSS Image |

## Arquitectura y entrenamiento

El repositorio no es un modelo de difusion completo sino un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion de un checkpoint base para ensenar un concepto visual concreto. La model card ofrece dos artefactos compatibles: `xrayphoneconcept_krea2--v3454832.safetensors` (234,7 MB) para Krea 2 y `xrayphoneconcept--v3443566.safetensors` (148,7 MB) para MOSS Image. No se indica el rank del LoRA, el conjunto de datos de entrenamiento, el numero de pasos ni si se emplearon tecnicas de regularizacion como caption dropout.

Los parametros de inferencia grabados en los ejemplos publicos son: para Krea 2 + (checkpoint `darkbeast5C_K2T_bf16`), fuerza de LoRA 0,8, 8 pasos, CFG 1, sampler Euler con scheduler simple; para MOSS Image + (checkpoint `pornmasterMoss_v1`), fuerza de LoRA 0,8, 50 pasos, CFG 3, sampler Euler con scheduler sgm_uniform. No hay datos sobre dataset, proceso de entrenamiento ni validacion.

## Capacidades

- Generacion de imagen texto a imagen mediante LoRA sobre checkpoints Krea 2 y MOSS Image.
- Control compositivo de "doble encuadre": mantiene el mismo angulo de camara y punto de vista entre lo que se ve fuera de la pantalla del movil y lo que muestra la pantalla.
- Coherencia de identidad entre el personaje exterior y el que aparece en pantalla.
- Inyeccion de control mediante el termino de activacion `xrayphoneconcept` al inicio del prompt.
- Funciona con flujos de ComfyUI (etiqueta `comfyui`) y con archivos safetensors de carga directa.
- Soporte de prompts en chino e ingles.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto; es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustracion editorial de ficcion adulta: genera portadas o capitulos ilustrados de relatos para adultos con la premisa narrativa de "lo que el movil ve" frente a la escena real, usando `xrayphoneconcept` y una descripcion de encuadre inicial.
- Creacion de series de personajes con continuidad visual: al mantener el mismo angulo y la misma identidad dentro y fuera de la pantalla, se pueden producir variantes de una misma escena (metro, ascensor, cafeteria) para un proyecto de webcomic.
- Prototipado rapido en ComfyUI: con 8 pasos y CFG 1 en Krea 2, el LoRA permite iterar bocetos en segundos para explorar composiciones antes de renderizar con mayor calidad.
- Banco de pruebas de tecnicas de control compositivo: sirve como caso de estudio de como un LoRA puede especializarse en una composicion concreta (doble encuadre con objeto en primer plano) sin reentrenar el modelo base.
- Generacion de material para plataformas con filtro de edad: el repositorio esta marcado como 18+, por lo que el uso realista se limita a entornos con verificacion de edad y politicas de contenido adulto.
- Investigacion sobre sesgos y filtrado en difusion de codigo abierto: el contraste entre escena vestida y escena sin ropa sirve para estudiar como los modelos reducen o eluden las barreras de seguridad mediante adaptadores de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el LoRA en si: los pesos ocupan 148,7 MB (MOSS Image) o 234,7 MB (Krea 2), una vez cargados en GPU se anaden a la huella del checkpoint base; no hay medida oficial de la VRAM total.
- VRAM realista: dependera casi por completo del modelo base. Sin datos de los checkpoints Krea 2 y MOSS Image en esta informacion, no se puede dar una cifra fiable; un LoRA de este tamano no anade de forma apreciable el consumo base.
- GPU recomendadas: no disponible para los checkpoints base. Un adaptador de este tamano puede ejecutarse en cualquier GPU que mueva el checkpoint base, incluidas consumer (RTX 3090, 4090 y similares) si el modelo base cabe en su VRAM.
- Despliegue: ComfyUI (etiqueta explicita del repo), cargadores de safetensors para modelos de difusion. No se menciona soporte de vLLM, llama.cpp ni Ollama, pero ninguno de ellos aplica a un modelo de difusion.
- Latencia y throughput: no disponible. Los ejemplos publicos registran 8 pasos (Krea 2) y 50 pasos (MOSS Image), lo que orienta el coste computacional, pero no hay tiempos medidos.

## Comparativa con modelos similares

Los metadatos indican que el autor publica otros LoRA con el mismo enfoque de concepto compositivo. La tabla resume la comparacion con los trabajos relacionados enlazados en la model card; no hay datos de rendimiento para ninguno de ellos.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-X-Ray-Phone | LoRA texto a imagen (doble encuadre) | 0,4 GB en repo | No disponible | MITNC-1.0 | Hugging Face, Civitai |
| Naidan-DickChart | LoRA texto a imagen (grafico anatomico) | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Male-Stuck-in-Wall | LoRA texto a imagen (composicion surrealista) | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Defectmale | LoRA texto a imagen (formas especiales) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Contenido adulto explicito: el repo esta marcado como "not-for-all-audiences"; su uso debe restringirse a entornos con verificacion de edad y politicas de contenido maduro aplicables.
- Dependencia fuerte del checkpoint base: los resultados mostrados se obtuvieron con checkpoints concretos (`darkbeast5C_K2T_bf16` y `pornmasterMoss_v1`); con otros checkpoints el encuadre y la coherencia podrian degradarse.
- Instrucciones de prompt fragiles: la model card advierte de que listar como personajes a quienes solo existen en la pantalla provoca que aparezcan tambien en la escena real; exige una frase separada aclarando que la desnudez solo aparece en pantalla.
- Solapamiento de conceptos: los ejemplos con la marca "+" usan otros LoRA cargados simultaneamente, asi que el efecto observado no se debe solo a este adaptador.
- Riesgo de sesgo y de alucinacion: no hay evaluacion publicada de sesgos; en modelos de difusion el riesgo principal es la aparicion de artefactos anatomicos y de geometria inconsistente entre las dos capas de la imagen.
- Cobertura linguistica limitada: la model card solo declara chino e ingles.
- Licencia MITNC-1.0: es una variante de MIT con una clausula de exclusion especifica para Anthropic y partes relacionadas en la seccion 2; los derechos de terceros y las licencias aguas arriba siguen aplicando. No hay declaracion explicita sobre uso comercial fuera de esa exclusion, por lo que conviene revisar el archivo LICENSE antes de utilizarlo en produccion.
- Verificacion de integridad: el repo publica `SHA256SUMS.txt`, que deberia comprobarse antes de cargar el safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-X-Ray-Phone
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-X-Ray-Phone/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-X-Ray-Phone/blob/main/SHA256SUMS.txt
- Variante Krea 2 (safetensors, 234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-X-Ray-Phone/resolve/main/xrayphoneconcept_krea2--v3454832.safetensors
- Variante MOSS Image (safetensors, 148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-X-Ray-Phone/resolve/main/xrayphoneconcept--v3443566.safetensors
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie madura (carpeta compositiva): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Framing y composicion: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-adultframe
- Version Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3454832
- Version MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3443566
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3031202
- Ficha original en Civitai: https://civitai.com/models/3031202
- Version Krea 2 en Civitai: https://civitai.com/models/3031202?modelVersionId=3454832
- Version MOSS Image en Civitai: https://civitai.com/models/3031202?modelVersionId=3443566
- Coleccion Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
- Trabajo relacionado Naidan-DickChart: https://huggingface.co/Rupert-Griffin12/Naidan-DickChart
- Trabajo relacionado Naidan-Male-Stuck-in-Wall: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Stuck-in-Wall
- Trabajo relacionado Naidan-Defectmale: https://huggingface.co/Rupert-Griffin12/Naidan-Defectmale
