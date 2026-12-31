# Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color

## Resumen

Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color es un LoRA de estilo visual para generación de imágenes (text-to-image) que reproduce el aspecto del Technicolor de tres tiras clásico de Hollywood: color muy saturado, luz cálida de estudio con luz de contorno, fondos pintados, grano fino y bordes negros laterales. Lo publica el usuario Rupert-Griffin12 dentro de su colección de estilos "Naidan", y se distribuye como archivos safetensors individuales (diffusion-single-file) listos para cargar en ComfyUI.

El recurso incluye dos variantes del mismo estilo adaptadas a checkpoints distintos: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con el mismo token de disparo `technicolorglamour`. El repositorio ocupa 0,4 GB en total y no contiene pesos de un modelo base, sino únicamente los adaptadores LoRA, por lo que requiere descargar aparte el checkpoint correspondiente.

Su relevancia es acotada pero concreta: permite obtener de forma reproducible una estética cinematográfica muy específica (dressing rooms, escenarios, bailes, alfombras rojas, descapotables, vestidos de gala y números musicales) sin necesidad de entrenar un modelo completo, y con parámetros de muestreo documentados por el propio autor. El recurso es de publicación reciente (creado el 29 de diciembre de 2026) y tiene un uso muy limitado por el momento (19 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; no es un modelo base |
| Parametros totales | no disponible (pesos del adaptador: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un LoRA de difusion) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (segun la model card, los checkpoints de prueba se usan en bf16) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (diffusion-single-file), compatible con ComfyUI |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del adaptador ni sobre el proceso de entrenamiento (numero de imagenes, pasos, learning rate, resolucion o composicion del dataset). Lo que la model card documenta es el uso: se trata de un LoRA de estilo pensado para cargarse sobre checkpoints concretos, con fuerza recomendada de 1.0. Se proporcionan dos variantes entrenadas o ajustadas para dos bases distintas:

- Krea 2: fichero `technicolorglamour_krea2--v3483981.safetensors` (234,7 MB), probado con el checkpoint `darkbeast5C_K2T_bf16`, 8 pasos, CFG 1, sampler Euler con schedule simple.
- MOSS Image: fichero `technicolorglamour_moss--v3482397.safetensors` (148,7 MB), probado con el checkpoint `pornmasterMoss_mix_v2_bf16`, 35 pasos, CFG 3, sampler er_sde con schedule simple.

El autor indica que algunas imagenes de ejemplo se generaron con otros LoRA adicionales cargados, y que en la columna de fuerza solo se refleja el valor de este fichero. La estructura de prompt recomendada es: el token `technicolorglamour,`, seguido del numero de personas y la descripcion de cada una (etnia, edad exacta entre 21 y 24 anos, pelo, ropa), despues la accion y el escenario, y finalmente la frase de efecto usada en el entrenamiento: "Saturated three-strip color, warm studio light, warm rim light, a painted backdrop, fine three-strip grain and black side borders give it a classic film look."

## Capacidades

- Generacion de imagenes text-to-image con estetica Technicolor de tres tiras: alta saturacion, luz calida de estudio, luz de contorno, fondos pintados, grano fino y bordes negros laterales.
- Control de la composicion cromatica: el autor describe el objetivo como separar colores de vestuario, decorado e iluminacion en zonas distintas.
- Activacion mediante token de disparo `technicolorglamour`, con dos variantes segun el checkpoint base (Krea 2 o MOSS Image).
- Compatibilidad con ComfyUI y con el flujo de trabajo de LoRA estandar (carga de adaptador sobre un checkpoint de difusion).
- Soporte de prompts en chino e ingles (idiomas declarados en la model card).
- Escenarios para los que el autor declara mejores resultados: camerinos, escenarios, salones de baile, alfombras rojas, descapotables, vestidos de gala, esmóquines y numeros musicales.
- No es un modelo de lenguaje: no dispone de tool calling, razonamiento multi-paso, agentes ni capacidades de audio o video.

## Casos de uso

- Produccion de key art y carteles con estetica de cine clasico: cargando el LoRA sobre Krea 2 en ComfyUI con 8 pasos y CFG 1 se obtienen imagenes de forma rapida y reproducible para bocetos de carteleria o pruebas de direccion de arte.
- Storyboards y previsualizacion de vestuario: la estructura de prompt recomendada (numero de personas, edad, pelo y ropa) permite generar fichas visuales de personajes con paletas de color separadas por vestuario, decorado e iluminacion.
- Direccion de arte para fotografia de moda o editorial: el estilo de luz calida de estudio con luz de contorno y fondo pintado sirve como referencia coherente para sesiones inspiradas en el Hollywood de los anos 40 y 50.
- Exploracion de color grading para proyectos audiovisuales: las imagenes generadas pueden usarse como lookbook de referencia para etalonaje (saturacion alta, dominantes calidas, grano fino).
- Generacion de imagenes para ambientacion de epoca en videojuegos o producciones teatrales: escenarios como salones de baile, camerinos y alfombras rojas son los casos en los que el autor declara mejor comportamiento.
- Prototipado rapido en pipelines de generacion por lotes: al ser un adaptador pequeno (0,4 GB de repositorio) se puede versionar y distribuir facilmente entre equipos, fijando los parametros de muestreo documentados para obtener resultados consistentes.
- Experimentacion comparativa de estilos: permite contrastar la misma escena con y sin el LoRA para evaluar el efecto de la estetica Technicolor sobre distintas bases (Krea 2 frente a MOSS Image).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta ajustes de muestreo de las imagenes de ejemplo (pasos, CFG, sampler y schedule), no metricas cuantitativas como FID, CLIP score o evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el LoRA. El requisito real lo determina el checkpoint base sobre el que se carga (Krea 2 o MOSS Image), no el adaptador; los pesos de prueba se indican en bf16.
- GPU recomendadas: no disponible en la informacion proporcionada; depende del checkpoint base. En la practica el LoRA no aade requisitos de memoria apreciables frente al modelo base.
- Tamano en disco del adaptador: 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); repositorio completo de 0,4 GB.
- Capacidad de ejecucion en GPU de consumo: no disponible de forma explicita; al ser un LoRA de difusion, la viabilidad viene marcada por el checkpoint base.
- Opciones de despliegue: ComfyUI (etiqueta declarada), con ficheros safetensors de carga individual (diffusion-single-file). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Los pasos de muestreo documentados son 8 (Krea 2) y 35 (MOSS Image), lo que implica costes de inferencia distintos en cada variante.

## Comparativa con modelos similares

No se dispone de datos cuantitativos para comparar. Dentro del mismo autor existen otros LoRA de estilo de la misma coleccion, que comparten formato y flujo de uso:

| Modelo | Tipo | Base | Contexto/estilo | Licencia | Descargas | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color | LoRA de estilo | Krea 2 y MOSS Image | Technicolor de tres tiras clasico | MITNC-1.0 | 19 | Hugging Face + Civitai |
| Naidan-90s-Hong-Kong-Film-Still | LoRA de estilo | no disponible | Fotograma de cine de Hong Kong de los 90 | no disponible | no disponible | Hugging Face |
| Naidan-Olive-Cinema-Grade | LoRA de estilo | no disponible | Etalonaje cinematografico verde oliva | no disponible | no disponible | Hugging Face |
| Naidan-Chinese-Cinema-1960s70s | LoRA de estilo | no disponible | Cine chino de los anos 60 y 70 | no disponible | no disponible | Hugging Face |

No se han encontrado en la informacion proporcionada LoRA comparables de otros autores con parametros, contexto o metricas que permitan una comparacion numerica.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada. La model card recomienda describir etnia, edad exacta (21-24 anos), pelo y ropa, lo que sugiere una fuerte dependencia de prompts muy estructurados y puede producir resultados estereotipados.
- Riesgo de alucinacion: no aplica en el sentido de un modelo de lenguaje; en generacion de imagenes el riesgo es de artefactos visuales y de que el estilo no se aplique correctamente si el checkpoint base no coincide con el previsto.
- Limitacion de idioma: la model card solo declara chino e ingles; los prompts en otros idiomas no estan garantizados.
- Dependencia del checkpoint base: hay dos variantes distintas y cada una se probo con un checkpoint concreto (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`); usar otras bases puede degradar el resultado.
- Parametros de muestreo muy distintos entre variantes (8 pasos y CFG 1 frente a 35 pasos y CFG 3), lo que complica reutilizar el mismo flujo de trabajo.
- Restricciones de licencia: la licencia es MITNC-1.0, distinta de MIT y con nombre de licencia propio; hay que leer la clausula completa del fichero LICENSE antes de cualquier uso comercial. El aviso de licencia de la model card esta cortado en la informacion disponible ("第 2" y siguientes), por lo que el alcance exacto no se puede verificar.
- El autor no especifica en la informacion disponible el contenido completo de los terminos: no se puede confirmar si se permite uso comercial, redistribucion de imagenes generadas o reentrenamiento.
- El uso de checkpoints de prueba con nombres que sugieren contenido para adultos y mezclas de terceros es un caveat relevante para entornos de produccion.
- Licencia y datos: no hay informacion sobre la procedencia de las imagenes de entrenamiento ni sobre consentimiento de las personas representadas.
- Adopcion muy baja (19 descargas, 1 like) y publicacion de hace dos dias: no hay validacion externa ni garantias de estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de estilos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Cine y etalonaje: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-cinema
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3060119
- Publicacion original en Civitai: https://civitai.com/models/3060119
- Version Krea 2 en Civitai: https://civitai.com/models/3060119?modelVersionId=3483981
- Version MOSS Image en Civitai: https://civitai.com/models/3060119?modelVersionId=3482397
- Peso Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color/resolve/main/technicolorglamour_krea2--v3483981.safetensors
- Peso MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color/resolve/main/technicolorglamour_moss--v3482397.safetensors
- Coleccion Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still, https://huggingface.co/Rupert-Griffin12/Naidan-Olive-Cinema-Grade, https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s, https://huggingface.co/Rupert-Griffin12/Naidan-Ancient-Cinema
- Ejemplos en Civitai: https://civitai.com/images/149854041, https://civitai.com/images/149854043, https://civitai.com/images/149854055, https://civitai.com/images/149737011, https://civitai.com/images/149737014
- Imagenes de ejemplo: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149854041.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149854043.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149854055.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149737011.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149737014.jpg
