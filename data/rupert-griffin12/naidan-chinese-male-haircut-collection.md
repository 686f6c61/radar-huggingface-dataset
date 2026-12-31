# Rupert-Griffin12/Naidan-Chinese-Male-Haircut-Collection

## Resumen

Naidan Chinese Male Haircut Collection es un LoRA de control de peinado para generacion de imagen texto-a-imagen, desarrollado por el usuario Rupert-Griffin12 y distribuido en Hugging Face como archivo unico de difusion en formato safetensors. No es un modelo de lenguaje, sino un adaptador de bajo rango (LoRA) pensado para modelos base de la familia Krea 2, orientado a representar cortes de pelo cortos masculinos en hombres jovenes chinos de entre 18 y 25 anos con un estilo limpio, natural, deportivo y masculino.

El adaptador se entrena sobre un conjunto de aproximadamente 260 retratos sinteticos repartidos en 13 estilos de peinado (unas 20 imagenes por estilo), con vistas de frente, tres cuartos, perfil y parte posterior. El objetivo declarado es aprender la silueta del peinado, la forma del flequillo, la raya, la textura de la parte superior y el degradado lateral, en lugar de memorizar una identidad facial concreta; por eso el autor recomienda combinarlo con otros LoRA de rostro y mantener fijo el rostro y la semilla al cambiar de estilo.

Su relevancia actual es acotada pero practica: cubre un nicho muy especifico (peinados cortos chinos) con etiquetas de estilo cerradas y un disparador unico (`chinesemalehair`), lo que permite generar variaciones controladas de peinado sin reentrenar. El repositorio ocupa 0,2 GB y el archivo principal pesa 228,6 MB. Es un modelo de bajo uso (12 descargas, 1 like) y marcado por el propio autor como version temprana, con sensibilidad al modelo base elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen; archivo unico de difusion (`diffusion-single-file`) |
| Parametros totales | no disponible (adaptador LoRA; no se publica rango ni dimension) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de 228,6 MB; el autor cita un checkpoint base `darkbeast3_krea2_fp8` en sus ejemplos, no cuantizaciones del LoRA) |
| Idiomas soportados | zh, en (etiquetas de idioma del repositorio; afecta a los prompts) |
| Licencia | `mitnc-1.0` (identificador `license: other` en los metadatos de Hugging Face) |
| Formato de pesos | safetensors (archivo `HairV1--v3214818.safetensors`, 228,6 MB) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion y proyeccion de un modelo de difusion preentrenado. El modelo base previsto es Krea 2, y en los ejemplos publicados se uso el checkpoint `darkbeast3_krea2_fp8` con el LoRA a una intensidad de 0,88. No se detalla el rango del adaptador, el numero de modulos objetivo ni la arquitectura interna del modelo base en la informacion disponible.

El entrenamiento se realizo sobre unas 260 imagenes sinteticas de retratos, repartidas en 13 estilos de peinado con unas 20 imagenes cada uno. Las vistas cubren frente, tres cuartos, perfil izquierdo y derecho y parte posterior, de modo que el adaptador aprende la geometria del peinado desde varios angulos. Durante el etiquetado se anotaron por separado ojos, nariz, labios, orejas y "aire general", con la intencion explicita de desacoplar el peinado de un rostro fijo. No se informa del numero de pasos de entrenamiento, del optimizador, del learning rate ni de si hubo etapas de refinado; tampoco hay datos sobre composicion del dataset mas alla de que las imagenes son sinteticas.

El uso previsto se documenta con un disparador base (`chinesemalehair`) mas una etiqueta de peinado, con una intensidad recomendada de 0,7 a 0,9. Los 13 estilos etiquetados son: `buzz_fade`, `crew_cut`, `short_textured_hair`, `short_crop`, `front_spike_hair`, `subtle_part_spike`, `short_three_seven`, `short_side_swept`, `short_weifen_suigai`, `short_textured_fringe`, `low_taper_textured_crop`, `short_six_four_part` y `straight_short_front_lift`. El propio autor comparte que combinar varias etiquetas de peinado puede producir estructuras inestables.

## Capacidades

- Generacion de imagen texto-a-imagen con control de peinado masculino corto en sujetos chinos jovenes, mediante prompts en chino o en ingles.
- Aplicacion selectiva de 13 estilos de peinado distintos a traves de etiquetas discretas, combinables con un disparador base unico.
- Control de rasgos del peinado: silueta, forma y longitud del flequillo, raya, textura de la parte superior y degradado lateral.
- Robustez angular: el adaptador se entreno con vistas frontales, tres cuartos, perfiles y parte posterior, por lo que se le presupone cierta consistencia al cambiar el angulo de la camara.
- Integracion con flujos de trabajo de ComfyUI (etiqueta `comfyui`) como archivo unico de LoRA.
- Compatibilidad con LoRA adicionales de rostro cargados en paralelo, segun el propio autor recomienda.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No se declaran capacidades de edicion de imagen por mascara, inpainting nativo, audio, video ni modo de pensamiento.

## Casos de uso

- Prototipado de peluqueria y barberia: generar una rejilla de 13 estilos sobre el mismo rostro y la misma semilla para que un cliente vea como le quedaria cada corte antes de cortarse el pelo; el etiquetado por vistas angulares del entrenamiento favorece la consistencia entre tomas.
- Catalogo de producto para marcas de cuidado capilar: producir imagenes de cabecera homogeneas con 18-25 anos, estetica limpia y peinado corto, usando el disparador `chinesemalehair` junto a una etiqueta de estilo por variante de catalogo.
- Desarrollo de personajes para videojuego o animacion: fijar una identidad facial con un LoRA de rostro y recambiar el peinado del personaje cambiando solo la etiqueta, sin tocar el resto del prompt ni la semilla.
- Generacion de avatares para plataformas sociales o aplicaciones de citas: el autor documenta el uso con `headshot portrait`, encaje directo para avatares de busto con iluminacion natural.
- Fichas de estilo para agencias de publicidad: crear tableros de referencia de peinados cortos con vistas de perfil y parte posterior, utiles cuando se necesita mostrar la nuca y el degradado lateral, angulos raramente cubiertos por generadores genericos.
- Evaluacion interna de adaptadores LoRA por parte de equipos de investigacion: el repositorio incluye sumas SHA-256 y una tabla con los ajustes reales de las imagenes de ejemplo (checkpoint, intensidad 0,88, 22 pasos, CFG 1,5, sampler Euler con schedule simple), lo que facilita reproducir resultados y comparar sensibilidad al modelo base.
- Ilustracion de articulos sobre moda masculina o tendencias de barberia en medios en chino o ingles, donde el vocabulario de peinados locales (`short_weifen_suigai`) es dificil de describir con modelos genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no aporta metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas con otros LoRA). La unica informacion empirica disponible son las imagenes de ejemplo publicadas tanto en el espacio del autor como en Civitai, y los ajustes empleados en su generacion: checkpoint `darkbeast3_krea2_fp8`, intensidad de LoRA 0,88, 22 pasos, CFG 1,5, sampler Euler y schedule simple. Se advierte de que varias de esas muestras se generaron con otros LoRA cargados ademas de este, por lo que la intensidad anotada corresponde unicamente a este archivo.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma directa. El adaptador pesa 228,6 MB, pero la VRAM real la marca el modelo base de difusion Krea 2 sobre el que se aplique, no el LoRA en si. El autor cita un checkpoint en `fp8` (`darkbeast3_krea2_fp8`) en sus ejemplos.
- GPU recomendadas: no disponible en la informacion proporcionada; no se dan detalles de arquitectura ni de minimos de memoria del modelo base.
- Cabe en GPU de consumo: no disponible. Dependera del modelo base elegido y de su cuantizacion; el LoRA por si solo no restringe el requisito.
- Opciones de despliegue: ComfyUI (etiqueta oficial `comfyui`), cualquier runtime de difusion que cargue LoRA en safetensors como `diffusion-single-file`, y el ecosistema asociado a Civitai. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput: no disponible. Las unicas referencias de generacion son 22 pasos con sampler Euler y CFG 1,5, sin tiempos por imagen.
- Integridad de archivos: el repositorio publica un archivo `SHA256SUMS.txt` para verificar la descarga.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible alternativas comparables concretas (otros LoRA de peinado masculino chino o de detalle capilar para Krea 2), ni datos de rendimiento que permitan una comparacion objetiva. Se incluye una tabla con los unicos puntos de referencia presentes en el propio repositorio.

| Elemento | Naidan Chinese Male Haircut Collection (Krea 2) | Otros LoRA de rostro citados por el autor | Checkpoint base citado en los ejemplos |
|---|---|---|---|
| Tipo | LoRA de peinado | LoRA de identidad facial | Modelo base de difusion |
| Tamano publicado | 228,6 MB | no disponible | no disponible |
| Etiquetas de control | 13 estilos + disparador `chinesemalehair` | no disponible | no aplica |
| Recomendacion de uso | Combinar con LoRA de rostro, intensidad 0,7-0,9 | no disponible | Intensidad de ejemplo 0,88 |
| Licencia | mitnc-1.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face y Civitai (modelo 2847198) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de alcance: el conjunto de datos se limita a hombres chinos de 18 a 25 anos con estetica limpia, natural y deportiva. No se cubren pelo largo, rizados exagerados ni estilos de otro tipo de creador de contenido, y la traslacion a otras etnias o edades no esta documentada.
- Riesgo de inestabilidad: el autor advierte explicitamente de que combinar varias etiquetas de peinado puede degradar la estructura del cabello, y de que distintos modelos base responden de forma distinta a las etiquetas de estilo.
- Acoplamiento con el rostro: aunque el entrenamiento intento desacoplar los rasgos faciales mediante anotacion separada, el autor recomienda usar LoRA de rostro adicionales y bajar la intensidad si la identidad cambia demasiado.
- Version temprana: la model card califica el modelo como primera version y solicita retroalimentacion, lo que implica posibles cambios de comportamiento entre actualizaciones.
- Tamano del conjunto: unas 260 imagenes sinteticas son una base reducida; los 13 estilos quedan con aproximadamente 20 imagenes cada uno, lo que puede limitar la variabilidad dentro de cada estilo.
- Licencia: se declara `mitnc-1.0` con la etiqueta `license: other` en Hugging Face. No se detallan en la informacion disponible las condiciones concretas de la licencia para uso comercial ni las obligaciones de atribucion; hay que revisar el archivo LICENSE del repositorio antes de produccion.
- Riesgo de alucinacion visual: como cualquier generador difusivo, puede producir inconsistencias anatomicas, asi como artefactos en el cabello cuando la intensidad del LoRA es alta o hay varios adaptadores cargados.
- Ausencia de metricas: no hay benchmarks, evaluaciones humanas ni datos de latencia, de modo que la calidad solo puede juzgarse por las imagenes de ejemplo publicadas.
- Bajo uso: 12 descargas y 1 like en el momento de redactar la ficha; no hay evidencia publica de validacion por terceros.
- Idiomas: los prompts estan documentados en chino y en ingles; no hay evidencia de respuesta a etiquetas traducidas a otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Male-Haircut-Collection
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Male-Haircut-Collection/resolve/main/HairV1--v3214818.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Male-Haircut-Collection/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Male-Haircut-Collection/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2847198
- Serie "Details & Materials": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details
- Serie "Faces & hairstyles": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details/details-hair
- Pagina de version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3214818
- Civitai (modelo): https://civitai.com/models/2847198?modelVersionId=3214818
- Ejemplo 01: https://civitai.com/images/139764736
- Ejemplo 02: https://civitai.com/images/139764946
- Ejemplo 03: https://civitai.com/images/139764737
- Ejemplo 04: https://civitai.com/images/139284719
- Ejemplo 05: https://civitai.com/images/139284718
