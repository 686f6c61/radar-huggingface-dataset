# Sapiensinteticos/Aria-Maiven-Z-Image-LoRA

## Resumen

Aria Maiven es un LoRA de personaje original para el modelo de generacion de imagen Z-Image Turbo de Tongyi-MAI, publicado por Sapiensinteticos (Sint.fyi) bajo su licencia propia. El adaptador fija la apariencia de un personaje femenino de estetica anime con pelo rojo a rosa degradado, pecas, gargantilla negra con anillo, pulseras y mangas de tatuajes, y permite invocarlo con una unica palabra clave.

El LoRA se publica como un unico archivo safetensors de 162 MB que se aplica sobre Z-Image Turbo en ComfyUI o via diffusers, con un peso de adaptador recomendado de 1.0. El modelo base es un modelo de difusion-estilo transformador text-to-image; el LoRA anade el conocimiento especifico del personaje sin reentrenar el modelo completo.

Su relevancia practica es que permite generar renderes consistentes de un personaje original de forma reproducible y ligera (162 MB frente al peso del modelo base), con control de expresiones, vestuario y encuadres. La model card documenta tanto los ajustes de inferencia probados (8 pasos, CFG 1, res_multistep, shift 3, 1024x1280) como sus limitaciones conocidas, lo que facilita su integracion en pipelines de generacion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Z-Image Turbo, modelo de difusion text-to-image |
| Parametros totales | No disponible (el LoRA pesa 162 MB en safetensors; el modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (prompts en ingles en los ejemplos) |
| Licencia | Sint.fyi Model License (licencia "other", con terminos adicionales del modelo base) |
| Formato de pesos | safetensors (adapte LoRA), fichero `aria-maiven-z-image_v1.safetensors` |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre el modelo base Tongyi-MAI/Z-Image-Turbo, un modelo de generacion text-to-image basado en difusion. El LoRA se activa con las palabras clave `ariamaiven` y `ariamaiven outfit` y se recomienda aplicar con un peso de 1.0 en ComfyUI o mediante la libreria diffusers.

La model card indica que fue entrenado sobre Z-Image Turbo y que se probo en inferencia con los siguientes parametros: 8 pasos, CFG 1, sampler `res_multistep`, scheduler `simple`, shift 3 y resolucion 1024x1280. No se proporcionan datos sobre el numero de imagenes de entrenamiento, la composicion del dataset, el uso de regularizacion o tecnicas de RLHF/DPO (no aplicables en difusion), ni sobre innovaciones tecnicas del entrenamiento.

## Capacidades

- Generacion de imagenes de un personaje original consistente a partir de texto (text-to-image) sobre Z-Image Turbo.
- Invocacion del personaje con las palabras clave `ariamaiven` y `ariamaiven outfit` (vestuario completo: camiseta azul pizarra caida del hombro, malla ciclista negra y ligueros).
- Captura automatica de rasgos del personaje con el trigger: pelo rojo a rosa, ojos ambar, pecas, gargantilla negra y las dos mangas de tatuaje.
- Control de expresiones (risa, gruñido, bostezo, sobresalto, ojos cerrados) y de vestuario mediante el prompt.
- Elementos opcionales bajo peticion explicita: collar con tijeras y peine, tatuaje de calavera en el hombro izquierdo.
- Compatible con flujos de ComfyUI (carpeta `models/loras`) y con la libreria diffusers.
- Generacion de imagenes en distintos encuadres y escenas (primeros planos, planos medios, fondos de estudio, exteriores).
- No se documenta soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso (no aplica a un modelo de generacion de imagen).

## Casos de uso

- Generacion de ilustraciones de personaje para proyectos narrativos: se invoca `ariamaiven` con una descripcion de escena y expresion, y el LoRA mantiene pelo, pecas, gargantilla y tatuajes consistentes entre ilustraciones.
- Diseno de vestuario y variaciones del personaje: el trigger `ariamaiven outfit` reproduce el conjunto establecido y permite generar variantes por prompt sin perder la identidad del personaje.
- Creacion de material para redes sociales y promocion: la model card incluye ejemplos de primeros planos (cafe, nieve, estacion de tren, estudio) generados con el LoRA, utiles como plantillas de prompts.
- Integracion en pipelines de ComfyUI para produccion de imagenes por lotes: el archivo de 162 MB se carga sobre Z-Image Turbo y se ejecuta con configuracion ligera (8 pasos, CFG 1), lo que reduce el coste frente a un modelo completo reentrenado.
- Prototipado de personajes originales para video: la model card indica que los fotogramas generados con el LoRA se animaron posteriormente en MiniMax H3 Max, por lo que el LoRA sirve como generador de stills de partida.
- Uso editorial y de caracterizacion visual con licencia controlada: el modelo permite generar imagenes de un personaje bajo una licencia que exige atribucion y limita reuploads y hosting de pago, adecuada para proyectos con requisitos de credito y control de redistribucion.
- Experimentacion investigadora con adaptadores LoRA sobre Z-Image Turbo: al ser un unico fichero ligero con ajustes de inferencia documentados, sirve como caso base para evaluar el efecto de un LoRA de personaje sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluacion humana) ni comparaciones medidas con otros LoRA o modelos base. Unicamente documenta la configuracion de inferencia probada (8 pasos, CFG 1, `res_multistep`, `simple`, shift 3, 1024x1280).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 162 MB; los requisitos dependen en su totalidad de la VRAM necesaria para ejecutar Z-Image Turbo, que no se detalla en la model card.
- GPU recomendadas: no disponible.
- Superacion en GPU consumer: no disponible. El tamano del LoRA (0.2 GB el repositorio completo) sugiere que el coste anadido del adaptador es minimo, pero la viabilidad final depende del modelo base.
- Opciones de despliegue: ComfyUI (copiar el fichero en `models/loras` y cargarlo sobre Z-Image Turbo) y la libreria diffusers. Tambien es posible generarlo online en la pagina de Civitai indicada en la model card, sin instalacion local.
- Latencia y throughput: no disponibles. Se conoce la configuracion de 8 pasos, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aria Maiven (este LoRA) | LoRA de personaje | Z-Image Turbo | 162 MB safetensors | Sint.fyi Model License | Hugging Face y Civitai |
| Aria Maiven en Illustrious | LoRA de personaje | Illustrious | No disponible | no disponible | Civitai |
| Z-Image Turbo (modelo base) | Modelo text-to-image completo | No aplica | No disponible | Licencia del base (aplicable segun NOTICE) | Hugging Face (Tongyi-MAI) |

No se dispone de datos de rendimiento ni de parámetros suficientes para comparar con otros LoRA de personaje alternativos; la comparativa se limita a la informacion disponible en la model card y el repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenar sobre el modelo base y un personaje concreto, se heredan los sesgos del base no detallados en la model card.
- Riesgo de alucinacion: en generacion de imagen se manifiesta como rasgos incorrectos; la model card advierte de que en escenas con multitud el pelo del personaje puede contagiar a personas del fondo, que las camisetas con texto generan letras inventadas, y que de perfil o de espaldas los ojos pueden volverse verdes y puede desaparecer la calavera del hombro.
- Restricciones de licencia: la Sint.fyi Model License exige atribucion, mantiene los mismos terminos en merges y prohibe reuploads o hosting de pago sin permiso; el entrenamiento de otros modelos con sus salidas requiere permiso previo. La licencia del modelo base tambien aplica (ver NOTICE).
- Uso comercial: requiere contacto con el autor para obtener licencia comercial.
- Dependencia del modelo base: el LoRA no funciona de forma autonoma; todos los requisitos de VRAM, latencia y calidad dependen de Z-Image Turbo.
- Idiomas: no se documenta soporte multilingue; los ejemplos de la model card usan prompts en ingles.
- Configuracion de inferencia: los resultados documentados se obtuvieron con una configuracion concreta (8 pasos, CFG 1, `res_multistep`, `simple`, shift 3, 1024x1280); desviarse de ella puede degradar la coherencia del personaje.
- Contenido generado: todas las imagenes y videos de muestra de la model card son IA-generados; los ejemplos de animacion usaron MiniMax H3 Max, no el LoRA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sapiensinteticos/Aria-Maiven-Z-Image-LoRA
- Pagina en Civitai (version Z-Image Turbo): https://civitai.com/models/3032343
- Pagina en Civitai (version Illustrious): https://civitai.com/models/3022255
- Sitio del autor: https://www.sapiensinteticos.com/
- Contacto comercial: https://www.sapiensinteticos.com/en/contact
- Video de presentacion: https://www.youtube.com/watch?v=pSz_ppg02wA
- WhatsApp: https://whatsapp.com/channel/0029VbDyMReICVfherV0PP1D
- Bluesky: ariamaiven.bsky.social
- Telegram: https://t.me/ariamaiven
- AItag: https://www.aitag.app
- Helen Ailith: https://helenai.wtf
- Instagram: https://www.instagram.com/sapiensinteticos/
- Modelo base Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
