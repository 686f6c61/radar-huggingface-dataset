# Poij134/Qwen-Image-2.1-Consistency-LoRA

## Resumen

Qwen-Image-2.1-Consistency-LoRA es un adaptador LoRA de rango 32 desarrollado por el usuario Poij134 (conocido como AusBoss) para el modelo de edicion de imagen Qwen/Qwen-Image-2.1. Resuelve un problema concreto y medible de la edicion de imagenes con difusion: la deriva geometrica. Cuando se pide a Qwen Image 2.1 que reestilice una foto (acuarela, comic, anime), el resultado vuelve entre un 3 % y un 9 % mas alto y desplazado lateralmente, de forma distinta en cada semilla, lo que rompe la alineacion con la imagen original. Este LoRA fuerza a que la edicion se realice sobre el marco de la imagen de origen.

El adaptador no introduce palabras de activacion ni requiere cambios en el prompt: se carga con fuerza 1.0 y se escribe la instruccion de edicion como siempre. Segun las mediciones del autor, reduce el desvio del peor vertice en reestilizaciones de 24,3 px a 1,6 px (checkpoint de paso 1500) o 0,9 px (paso 2000), y baja el porcentaje de pixeles repintados fuera del objeto editado del 12,8 % al 7,5 %. El repositorio ocupa 0,3 GB e incluye dos checkpoints y flujos de trabajo de ComfyUI.

Es relevante para flujos de postproduccion y edicion por capas donde la fidelidad estructural importa: retoques localizados, cambios de color, sustitucion de objetos y restilizaciones que deben conservar el encuadre. El autor advierte de que el dataset puede haber sobreajustado el adaptador a ciertos tipos de edicion, ignorando movimientos como cambios de pose o giros de cabeza, y ha anunciado una version 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el transformer de difusion de Qwen-Image-2.1 |
| Parametros totales | no disponible (adaptador; 384 tensores, rango 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a difusion de imagen) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base se uso en INT8 (Comfy-Org) en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | qwen-research-license (etiquetada como "other") |
| Formato de pesos | safetensors, formato de claves ComfyUI (`diffusion_model.transformer_blocks.*`) |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Rango del LoRA | 32 |
| Tamano del repositorio | 0,3 GB |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 entrenado con ai-toolkit sobre el transformer de difusion de Qwen-Image-2.1. El adaptador cubre los 384 tensores del transformer y emplea el formato de claves de ComfyUI, de modo que se carga directamente sobre los pesos oficiales de Comfy-Org sin conversion. El entrenamiento se realizo sobre pares de edicion orientados a reforzar la consistencia de pixeles: el autor indica que uso "un monton de pares de edicion" sin especificar el numero exacto de muestras ni de pasos de entrenamiento totales, aunque publica dos checkpoints (paso 1500 y paso 2000).

La innovacion tecnica no esta en la arquitectura sino en el objetivo de entrenamiento: penalizar la deriva geometrica y el repintado no solicitado que introduce el modelo base. El autor documenta que la causa de la deriva es el muestreo sobre un latente de tamano distinto al de la imagen de entrada, lo que provoca que Qwen amplie la imagen por la relacion de tamanos; el flujo de trabajo correcto exige muestrear sobre el latente de salida del codificador con `resolution` a 0. El LoRA no puede corregir ese error de procedimiento, solo la deriva residual del modelo. No se documentan datos de RLHF ni DPO, algo esperable en un adaptador de difusion.

## Capacidades

- Edicion de imagen por instruccion de texto (image-to-image) sobre el marco de la imagen original, sin desplazamiento geometrico perceptible.
- Restilizacion (acuarela, comic, anime, tinta, gouache) conservando la alineacion de rasgos: cintura, horizonte, vertices de objetos.
- Edicion localizada (recolorear, eliminar objetos como mochilas, sombreros, tablas de surf o chaquetas) con menor repintado del entorno.
- Correccion de color y cambios de vestuario sin alterar cabello, rotulos ni textura de fondo.
- Compatible con ComfyUI mediante LoraLoaderModelOnly y con el nodo Text Encode Qwen Image 2.1.
- Sin palabra de activacion: se usa el mismo prompt de edicion que con el modelo base.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen.
- Capacidades multilingues: no documentadas; dependen del codificador de texto del modelo base.

## Casos de uso

- Postproduccion fotografica por capas: aplicar un reestilizado o un cambio de color a una foto de producto manteniendo el encuadre exacto, de modo que la capa editada se pueda componer sobre la original sin recortes ni realineaciones manuales.
- Retoque de catalogo de e-commerce: cambiar el color de una prenda (chaqueta, mochila) sobre fotos de modelos sin repintar el resto de la escena; las mediciones del autor muestran un 7,5 % de pixeles alterados fuera del objeto frente al 12,8 % sin LoRA.
- Ilustracion editorial con encuadre fijo: convertir una foto en version comic o acuarela conservando la linea del horizonte y la posicion de los elementos, algo critico cuando la ilustracion debe maquetarse sobre un diseno ya cerrado.
- Edicion de fotogramas en animacion o storyboard: reestilizar un frame manteniendo la posicion de personajes y objetos entre tomas, reduciendo el salto visual entre frames consecutivos.
- Conservacion de rotulos y texto en imagen: editar una escena urbana sin que el modelo repinte los carteles de las tiendas ni los semaforos, gracias a la menor tasa de repintado fuera del objeto editado.
- Flujos de trabajo en ComfyUI con el checkpoint de paso 1500 como opcion por defecto y el de paso 2000 para casos que exijan alineacion mas estricta (a costa de palidecer las acuarelas y reducir el color en tinta y gouache).
- Eliminacion de objetos no deseados: quitar un accesorio de una foto de persona limitando los cambios al area del objeto y preservando el resto de la imagen con un PSNR de 31,6 dB frente a 27,7 dB sin adaptador.

## Benchmarks y rendimiento

Datos publicados por el autor sobre ediciones no vistas durante el entrenamiento. Las cifras de "peor vertice desviado" miden el desplazamiento geometrico maximo; las de repintado comparan cada render con el original tras alinearlos.

| Metrica (ediciones held-out) | Sin LoRA | Paso 1500 | Paso 2000 |
|---|---|---|---|
| Reestilizaciones (36): peor vertice desviado, mediana | 24,3 px | 1,6 px | 0,9 px |
| Reestilizaciones: peor vertice desviado, peor caso | 61,1 px | 12,9 px | 3,5 px |
| Reestilizaciones con menos de 3 px de desvio | 3 % | 75 % | 97 % |
| Reestilizaciones (15): distancia de color frente a Qwen base (menor = mismo aspecto) | 7,0 | 6,3 | 10,9 |
| Reiluminados y ediciones locales (12): peor vertice desviado, mediana | 0,7 px | 0,1 px | 0,1 px |
| Pixeles alterados fuera del objeto editado (dE > 5) | 12,8 % | 7,5 % | 7,5 % |
| PSNR frente al original | 27,7 dB | 31,6 dB | 31,7 dB |

El autor senala que dos semillas del Qwen base difieren entre si en 7,0 de distancia de color, por lo que el checkpoint de paso 1500 conserva el aspecto del modelo original, mientras que el de paso 2000 se aleja del estilo (papel mas blanco, menos color en tinta y gouache). El suelo practico de repintado lo marca el propio VAE de Qwen 2.1: codificar y decodificar una imagen sin editar altera ya un 2 % de los pixeles (37 dB). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el LoRA; el adaptador anade una sobrecarga minima sobre el modelo base Qwen-Image-2.1, que es el que determina el consumo. El autor ejecuto las pruebas con el modelo Comfy-Org INT8.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dependen del modelo base; el LoRA en si no impone requisitos adicionales.
- GPU de consumo: no confirmado en la informacion disponible; la viabilidad depende del modelo base cuantizado.
- Despliegue: ComfyUI (flujo principal, con LoraLoaderModelOnly y nodos de Qwen Image 2.1). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Parametros de muestreo documentados: 25 pasos, CFG 1, sampler euler, scheduler simple, denoise 1, fuerza del LoRA 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Consistencia geometrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-Consistency-LoRA (este) | LoRA sobre Qwen Image 2.1 | rango 32, 384 tensores | no aplica | Desvio mediano de 1,6 px en reestilizaciones | qwen-research-license | Hugging Face, Civitai |
| Qwen/Qwen-Image-2.1 (base) | Difusion de imagen | no disponible | no aplica | Desvio mediano de 24,3 px | qwen-research-license | Hugging Face |
| FLUX 3 Klein | Difusion de imagen | no disponible | no aplica | no disponible | no disponible | no disponible |
| FIBO 2 | Difusion de imagen | no disponible | no aplica | no disponible | no disponible | no disponible |

El autor menciona FLUX 3 Klein y FIBO 2 como alternativas evaluadas en su video comparativo, pero no publica cifras de consistencia para ellos en la model card, por lo que no se pueden comparar numericamente. No se dispone de datos de benchmarks estandar para ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- Sobreajuste documentado por el propio autor: el adaptador puede ignorar instrucciones que impliquen movimiento, como un cambio de pose o un giro de cabeza. Para esos casos recomienda el flujo `qwen-image-2.1-edit-realign.json`, que desactiva el LoRA y realinea la edicion con la imagen original mediante un nodo Realign to Source.
- El checkpoint de paso 2000 alinea mejor pero altera el estilo: papel mas blanco y menos color en tinta y gouache. Para conservar el aspecto del modelo base debe usarse el de paso 1500.
- El LoRA no corrige errores de procedimiento: si se muestrea sobre un latente de tamano distinto al de la imagen de entrada, Qwen amplia la imagen por la relacion de tamanos y ningun LoRA lo revierte.
- Licencia qwen-research-license: restricciones para uso comercial heredadas del modelo base; conviene revisar los terminos antes de desplegar en produccion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede inventar detalles coherentes pero falsos en las zonas editadas; las metricas de repintado no eliminan este riesgo.
- Idiomas soportados no documentados; el rendimiento multilingue depende del codificador de texto del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de las cifras publicadas por el autor.
- Requiere ComfyUI y, segun el autor, sus nodos AusBoss 2.3.0 o superior para los flujos incluidos, aunque pueden sustituirse por otros nodos.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Poij134/Qwen-Image-2.1-Consistency-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Civitai: https://civitai.com/models/2969143/qwen-image-21-consistency-lora-edits-that-dont-move
- Repositorio de nodos del autor: https://github.com/ausboss/ComfyUI-AusBoss
- Flujo de edicion con LoRA: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA/resolve/main/workflows/qwen-image-2.1-edit-consistency.json?download=true
- Flujo de realineacion sin LoRA: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA/resolve/main/workflows/qwen-image-2.1-edit-realign.json?download=true
- Video demo (Turbo): https://youtu.be/ZX7RrPFGL_4?t=178
- Video comparativo con FLUX 3 Klein y FIBO 2: https://youtu.be/GociGWQQDSs
