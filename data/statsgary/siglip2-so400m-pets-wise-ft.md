# StatsGary/siglip2-so400m-pets-wise-ft

## Resumen
siglip2-so400m-pets-wise-ft es un modelo de clasificacion de imagenes en modo zero-shot desarrollado por StatsGary, construido a partir de google/siglip2-so400m-patch14-384. Se trata de un ajuste fino sobre las 21 razas de mascotas del dataset Oxford-IIIT Pet que despues se interpola con los pesos originales mediante WiSE-FT (alpha = 0,2), con el objetivo de mejorar la precision en razas vistas sin destruir la capacidad de reconocer razas que el modelo no ha visto nunca durante el entrenamiento.

El modelo resuelve un problema concreto: adaptar un encoder vision-lenguaje grande a un dominio estrecho (fotos de perros y gatos) sin perder la generalizacion zero-shot que hace utiles a los modelos SigLIP. La interpolacion WiSE-FT evita el colapso de generalizacion que provoca un ajuste fino completo, que cae hasta un 0,829 de precision en razas no vistas frente al 0,974 del modelo interpolado.

Es relevante ahora porque muestra, con intervalos de confianza bootstrap y una particion estricta de razas entre entrenamiento, validacion y test, como se puede especializar un modelo multimodal de 1.136 millones de parametros en menos de 20 minutos de GPU (18 minutos en una NVIDIA L4) manteniendo una precision cercana al 0,98 en clasificacion de razas. Forma parte de la serie de tutoriales hug-and-tune, cuaderno 18.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision encoder so400m, patch 14, resolucion 384 px) |
| Parametros totales | 1.136.008.498 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de google/siglip2-so400m-patch14-384, un encoder vision-lenguaje SigLIP 2 con parches de 14x14 píxeles y entrada a 384 píxeles de resolucion. El ajuste fino se aplico unicamente al encoder de imagen, manteniendo congelado el encoder de texto y activando gradient checkpointing. La perdida empleada fue sigmoid loss frente a las 21 frases de razas vistas, durante 5 epocas, con batch de 16, optimizador AdamW (learning rate 5e-06, weight decay 0,1, schedule coseno con 10 % de warm-up), precision fp16 y aumentos de datos de random resized crops y volteos horizontales.

Tras el ajuste fino se aplico WiSE-FT (Wortsman et al., CVPR 2022): los pesos finales son la combinacion (1 - alpha) x original + alpha x ajustado, con alpha = 0,2 seleccionado por la media armonica de la precision en validacion de razas vistas y en validacion de razas novel. La particion de razas se fijo antes de ejecutar ningun modelo: 21 razas vistas para el ajuste, 6 razas de validacion novel para elegir alpha y 10 razas de test novel (birman, egyptian mau, german shorthaired, havanese, japanese chin, keeshond, miniature pinscher, newfoundland, persian y yorkshire terrier). El entrenamiento completo llevo 18 minutos en una NVIDIA L4.

## Capacidades
- Clasificacion de imagenes zero-shot mediante etiquetas de texto arbitrarias escritas por el usuario.
- Reconocimiento de razas de perro y gato, incluidas razas no presentes en el conjunto de ajuste.
- Capacidad de generalizacion zero-shot preservada gracias a la interpolacion WiSE-FT.
- Clasificacion abierta ("10-way" novel) con precision de 0,999 entre las 10 razas novel de test.
- Uso directo con la libreria transformers mediante el pipeline zero-shot-image-classification.
- No dispone de generacion de texto, tool calling, capacidades de agente, audio ni modo de razonamiento.

## Casos de uso
- Clasificacion de fotos de mascotas en una aplicacion de adopcion: el modelo permite etiquetar automaticamente cada foto con la raza candidata escribiendo las etiquetas en tiempo de inferencia, sin reentrenar cuando se anaden razas nuevas.
- Moderacion y etiquetado de contenido en plataformas de fotos de animales: con un coste de inferencia bajo permite filtrar y organizar miles de imagenes por raza y especie.
- Busqueda semantica en un archivo de fotos: las etiquetas de texto se pueden construir dinamicamente a partir de un catalogo de razas, de modo que el modelo actua como clasificador abierto sin necesidad de un cabezal supervisado por clase.
- Prototipado de lineas base en investigacion: la particion vista/novel documentada y los intervalos de confianza bootstrap sirven como referencia reproducible para experimentos de adaptacion de dominio y de WiSE-FT.
- Evaluacion comparativa de modelos vision-lenguaje: al incluir resultados de CLIP ViT-L/14, SigLIP 2 base y large en la misma tarea, el modelo puede usarse como punto de comparacion en pruebas de clasificacion fina.
- Tareas de demostracion educativa: el modelo es el resultado del cuaderno 18 de la serie hug-and-tune y sirve para ensenar el flujo completo de ajuste fino con congelacion de encoder y mezcla de pesos.
- Nombre de razas en instalaciones con recursos limitados: con 1.136 millones de parametros y 18 minutos de entrenamiento en una L4, se puede adaptar de nuevo a otro dominio estrecho sin infraestructura de gran escala.

## Benchmarks y rendimiento
Resultados sobre el conjunto de test oficial de Oxford-IIIT Pet (37 razas). La plantilla de frase es identica para todos los modelos: "a photo of a {}, a type of pet.". Los intervalos de confianza del 95 % se obtuvieron mediante bootstrap sobre las imagenes; H es la media armonica de las precisiones en razas vistas y novel.

| Sistema | Novel (10 razas, entre 37) | IC 95 % | Vistas (21, entre 37) | Todas (37) | H | Novel, 10-way |
|---|---|---|---|---|---|---|
| Azar | 0,027 | — | 0,027 | 0,027 | 0,027 | 0,100 |
| SigLIP 2 so400m zero-shot (punto de partida) | 0,982 | 0,974 a 0,990 | 0,979 | 0,966 | 0,980 | 0,999 |
| Oráculo supervisado (37 razas etiquetadas) | 0,972 | 0,961 a 0,982 | 0,970 | 0,965 | 0,971 | 0,996 |
| SigLIP 2 base (224 px) zero-shot | 0,951 | 0,937 a 0,964 | 0,960 | 0,947 | 0,955 | 0,998 |
| SigLIP 2 large (256 px) zero-shot | 0,968 | 0,957 a 0,979 | 0,972 | 0,963 | 0,970 | 0,998 |
| CLIP ViT-L/14 zero-shot | 0,927 | 0,911 a 0,943 | 0,949 | 0,935 | 0,938 | 0,997 |
| SigLIP 2 so400m ajustado (alpha 1) | 0,829 | 0,806 a 0,854 | 0,984 | 0,909 | 0,900 | 0,999 |
| SigLIP 2 so400m WiSE-FT (alpha 0,2) | 0,974 | 0,964 a 0,983 | 0,987 | 0,966 | 0,980 | 0,999 |

Diferencias relevantes frente al propio punto de partida (SigLIP 2 so400m zero-shot): razas novel -0,008 (IC 95 % -0,015 a -0,001); razas vistas +0,008 (IC 95 % +0,004 a +0,012). Frente al ajuste completo (alpha 1): razas novel +0,145 (IC 95 % +0,122 a +0,167); razas vistas sin diferencia clara (+0,002, IC 95 % -0,003 a +0,007).

## Requisitos de hardware
- Inferencia en precision completa (fp16): un repositorio de 4,6 GB con 1.136 millones de parametros exige del orden de 3 a 5 GB de VRAM, incluyendo activaciones para la clasificacion de una imagen.
- GPU recomendadas para ajuste fino: NVIDIA L4 (el autor documenta 18 minutos para 5 epocas con batch 16 en fp16); tambien caben en A100, H100 o RTX 4090 con gradient checkpointing.
- GPU consumer: el modelo cabe en GPUs con 8 GB o mas, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, ya que solo se confirma la precision fp16 y el ajuste fue viable en una L4.
- Opciones de despliegue: transformers (libreria declarada en el Hub) y, de forma indirecta, cualquier servidor que cargue el pipeline zero-shot-image-classification; no se documentan conversiones a GGUF, ONNX u otros formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato operativo publicado es el tiempo de entrenamiento de 18 minutos en una L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Novel (10 razas) | Vistas (21 razas) | Todas (37) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SigLIP 2 so400m WiSE-FT (este modelo) | 1.136.008.498 | 384 px | 0,974 | 0,987 | 0,966 | cc-by-sa-4.0 | Hugging Face (StatsGary) |
| google/siglip2-so400m-patch14-384 | 1.136.008.498 (base) | 384 px | 0,982 | 0,979 | 0,966 | Apache 2.0 (modelo base) | Hugging Face |
| SigLIP 2 base | no disponible | 224 px | 0,951 | 0,960 | 0,947 | Apache 2.0 | Hugging Face |
| SigLIP 2 large | no disponible | 256 px | 0,968 | 0,972 | 0,963 | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | no disponible | no disponible | 0,927 | 0,949 | 0,935 | no disponible | no disponible |

La ventaja de este modelo frente a los modelos zero-shot no adaptados es que acierta mas en las razas vistas (+0,008 frente a so400m zero-shot, +0,027 frente a base, +0,015 frente a large y +0,038 frente a CLIP ViT-L/14), a costa de una caida pequena en razas novel (-0,008 frente a so400m zero-shot). Frente al ajuste fino completo es donde la interpolacion marca la diferencia: +0,145 en razas novel.

## Limitaciones y advertencias
- Dominio restringido: el modelo esta ajustado para fotos de perros y gatos; en otras imagenes se comporta como SigLIP 2 so400m original o incluso peor.
- Plantilla de frase fija: las puntuaciones dependen de la frase utilizada; los resultados publicados usan la misma plantilla ("a photo of a {}, a type of pet.") para todos los modelos.
- El test de razas novel cubre solo 10 razas, por lo que las diferencias dentro de los intervalos de confianza no son significativas.
- El oraculo supervisado incluido en la tabla no es zero-shot y se ofrece solo como referencia de escala.
- El conjunto de datos Oxford-IIIT Pet impone la licencia CC BY-SA 4.0, que este modelo hereda; cualquier uso derivado debe respetar las condiciones de atribucion y comparticion igual.
- El modelo base SigLIP 2 de Google tiene licencia Apache 2.0, pero los pesos publicados aqui estan bajo CC BY-SA 4.0.
- Riesgo de alucinacion: al ser clasificacion zero-shot, el modelo asignara siempre alguna etiqueta entre las ofrecidas, por lo que no debe interpretarse la puntuacion como deteccion de ausencia de mascota en la imagen.
- No se publican datos sobre sesgos de genero, raza, edad u otras atribuciones; la evaluacion se limita a precision de razas.
- No hay datos publicados de latencia, throughput ni conversiones de formato para despliegue fuera de transformers.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/StatsGary/siglip2-so400m-pets-wise-ft
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Serie de tutoriales hug-and-tune (cuaderno 18): https://github.com/StatsGary/hug-and-tune
- Dataset Oxford-IIIT Pet (referencia en el Hub): https://huggingface.co/datasets/timm/oxford-iiit-pet
