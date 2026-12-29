# Rupert-Griffin12/Naidan-Cartoon-Two-Player-Co-op-Rescue

## Resumen

Naidan-Cartoon-Two-Player-Co-op-Rescue es un LoRA de generacion de imagenes orientado a text-to-image, publicado en Hugging Face por el usuario Rupert-Griffin12 dentro de su coleccion Naidan. No es un modelo fundacional con pesos completos, sino un adaptador de bajo rango diseñado para inyectar un estilo visual concreto (estetica de plataformas cooperativo en 2D) sobre checkpoints base compatibles con Krea 2 y MOSS Image, dos familias de modelos de difusion de imagen. El repositorio ocupa aproximadamente 0,4 GB, con dos ficheros de pesos en formato safetensors: una variante Krea 2 de 234,7 MB y una variante MOSS Image de 148,7 MB.

La propuesta tematica del LoRA se centra en pares de personajes adultos masculinos cooperando en pantallas de juego de plataformas y puzles por capas, con mecanismos como placas de presion, palancas, engranajes, ascensores de cadena y fosas de lava o agua, todo en vista lateral fija. El adaptador esta pensado para ser cargado en ComfyUI y expone un unico token de activacion, `youngcooprescue`, que aparece en la primera linea del prompt. Su relevancia actual es acotada: es un LoRA comunitario de un autor con cero descargas y cero likes en el momento de la consulta, con soporte declarado para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image |
| Parametros totales | No disponible (no se publican recuentos de parametros; ficheros de 234,7 MB y 148,7 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (aplica la del modelo base de difusion, no se especifica) |
| Tipos de cuantizacion | El repositorio aloja pesos sin cuantizar (safetensors); la cuantizacion depende del checkpoint base con el que se combine |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (single-file, libreria `diffusion-single-file`) |
| Checkpoints base compatibles | Krea 2 y MOSS Image |
| Token de activacion | `youngcooprescue` |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion y proyeccion de un modelo de difusion base para redirigir su distribucion de salida sin reentrenarlo. La model card no especifica el rango interno del adaptador, el conjunto de datos de entrenamiento, el numero de pasos de entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas como captions jerarquicos o regularizacion. Tampoco se indica si hubo entrenamiento con datos anotados en chino e ingles o si el dataset procede de ilustraciones propias del autor.

La unica informacion tecnica operativa disponible son las configuraciones de muestreo registradas en los ejemplos publicados: para la variante Krea 2 se usa una fuerza de LoRA de 0,85 sobre el checkpoint `darkbeast3_krea2_fp8`, con 30 pasos, CFG 1,35 y muestreador Euler con programacion simple; para la variante MOSS Image se usa fuerza 1 sobre `pornmasterMoss_mix_v2_bf16`, con 35 pasos, CFG 3 y muestreador `er_sde` con programacion simple. La variante MOSS requiere una plantilla de prompt con `youngcooprescue` en la primera linea, linea en blanco y un bloque `Caption:` que empiece por "A wide side-view cartoon cooperative platform game screen shows ..." y cierre con la indicacion de contornos marcados y sombreado suave. La horquilla recomendada de fuerza del LoRA es de 0,8 a 1,0.

## Capacidades

- Generacion de imagenes text-to-image con estetica de juego de plataformas cooperativo en 2D, vista lateral fija y composicion de pantalla de juego.
- Representacion de dos personajes adultos masculinos diferenciados por plataformas y acciones complementarias (empujar cajas, tirar palancas, sujetar cuerdas, subir en ascensores de cadena).
- Generacion de atrezzo de nivel: placas de presion, engranajes, cadenas, puertas con pinchos, charcos de lava o agua, lineas de conexion coloreadas entre mecanismos.
- Escenarios tematicos variados: templos de piedra, fortalezas forestales, ruinas deserticas, cuevas marinas, islas flotantes, ciudades de vapor, puertos nocturnos, cuevas de setas, invernaderos en ruinas y minas de hielo.
- Integracion de HUD de juego con barra negra superior, contadores de gemas, llaves y temporizador, e iconos de fuego y escarcha.
- Inserccion de enemigos y PNJ como slimes verdes y guardias orcos dentro de la misma escena.
- Soporte de prompts en ingles y chino.
- Compatibilidad declarada con ComfyUI y con las familias de checkpoint Krea 2 y MOSS Image.
- No dispone de tool calling, modo de razonamiento, capacidades de agente ni procesamiento de audio o video.

## Casos de uso

- Arte conceptual de niveles: generar pantallas de nivel completas en vista lateral para documentar la disposicion de plataformas y mecanismos antes de modelar el nivel en un motor 2D.
- Key art cooperativo: producir ilustraciones promocionales donde dos personajes aparecen en plataformas distintas con acciones coordinadas, usando el token `youngcooprescue` para fijar el estilo.
- Documentacion de mecanicas de puzle: crear imagenes que muestren la relacion causa-efecto entre placas, palancas y puertas mediante las lineas coloreadas que el LoRA introduce en la composicion.
- Prototipado rapido de UI de juego: generar capturas estilizadas con el HUD superior, contadores de gemas y llaves y temporizador, utiles como referencia para el diseño de interfaz.
- Mood boards de ambientacion: producir variantes del mismo esquema de escena en diez entornos distintos (templo, cueva, mina de hielo, isla flotante) para decidir la ambientacion de un capitulo.
- Storyboards de escenas de rescate: ilustrar momentos narrativos entre dos jugadores en plataformas separadas, con la camara fija que exige el LoRA.
- Generacion de assets para fichas de juego de mesa o material impreso: el estilo de contorno marcado y sombreado suave se mantiene legible a tamaños pequeños.
- Experimentacion en ComfyUI: encadenar el LoRA con otros adaptadores del mismo autor para series tematicas coherentes, como indica la propia model card al marcar con "+" los ejemplos que combinan varios LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa, porque el LoRA no incluye el modelo base. Los ficheros de adaptador ocupan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), una carga marginal sobre la VRAM que consuma el checkpoint.
- El requisito real de VRAM lo determina el checkpoint base: los ejemplos citan `darkbeast3_krea2_fp8` (cuantizado a FP8) y `pornmasterMoss_mix_v2_bf16` (precision BF16). Un checkpoint de difusion en BF16 con resolucion de imagen estandar suele requerir del orden de 12 a 24 GB de VRAM, aunque no se publica la cifra exacta en la informacion disponible.
- GPU recomendadas: no disponible. Por el formato FP8 del checkpoint de ejemplo, cabria esperar compatibilidad con GPU de gama alta de consumo y con GPU profesionales, pero el autor no lo documenta.
- Opciones de despliegue: ComfyUI es el flujo documentado de forma explicita. Otros entornos compatibles con safetensors y LoRA (por ejemplo, AUTOMATIC1111 o Forge) no se mencionan en la model card.
- Latencia y throughput: no disponibles. Los ajustes de muestreo documentados son 30 pasos con CFG 1,35 para Krea 2 y 35 pasos con CFG 3 para MOSS Image.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Cartoon-Two-Player-Co-op-Rescue | LoRA text-to-image | 234,7 MB (Krea 2) / 148,7 MB (MOSS Image) | Krea 2, MOSS Image | No disponible | No disponible | Hugging Face, Civitai |
| Naidan-Co-op-Split-Screen-Puzzle | LoRA text-to-image del mismo autor | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Fixed-Camera-Suspense | LoRA text-to-image del mismo autor | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Visitor-Check-Male | LoRA text-to-image del mismo autor | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores con la misma tematica en la informacion proporcionada. Los tres modelos de la tabla son variantes del mismo autor y coleccion, enlazados desde la propia model card como "relacionados".

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia en los metadatos, lo que impide confirmar si se permite uso comercial. La model card enlaza a los terminos de uso de Civitai como referencia, pero no los detalla.
- El autor prohibe explicitamente contenido NSFW y advierte de que el LoRA "se comporta extremadamente mal" con material NSFW. Cualquier uso en esa direccion produce degradacion de la calidad.
- Es un LoRA, no un modelo autonomo: sin un checkpoint base compatible (Krea 2 o MOSS Image) no se puede ejecutar. La calidad final depende en gran medida del checkpoint combinado y de otros LoRA cargados simultaneamente.
- El prompt no es libre: la variante MOSS exige una plantilla concreta con `youngcooprescue` en primera linea, linea en blanco y un bloque `Caption:` con una frase de apertura muy especifica. Ignorar la plantilla degrada el resultado.
- El estilo esta fuertemente sesgado: vista lateral fija, dos personajes masculinos, estetica de dibujo animado con contorno marcado y sombreado suave. Es poco adecuado para otros angulos de camara o para escenas con mas de dos personajes principales.
- Riesgo de alucinacion en detalles finos: los mecanismos, contadores del HUD e iconos pueden aparecer incoherentes o con texto ilegible, algo habitual en modelos de difusion de imagen.
- Idiomas soportados limitados a chino e ingles en las etiquetas del repositorio; el renderizado de texto en la imagen (HUD, rotulos) no esta garantizado en ningun idioma.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin historial de mantenimiento ni soporte comunitario documentado.
- Los archivos de ejemplo citan checkpoints concretos de terceros (`darkbeast3_krea2_fp8`, `pornmasterMoss_mix_v2_bf16`); el usuario debe verificar por su cuenta la licencia y disponibilidad de esos checkpoints.
- No se documentan sesgos demograficos conocidos, numero de datos de entrenamiento ni procedencia del dataset, por lo que no es posible evaluar riesgos de sesgo con rigor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Cartoon-Two-Player-Co-op-Rescue
- Fichero Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Cartoon-Two-Player-Co-op-Rescue/resolve/main/youngcooprescue--v3395814.safetensors?download=true
- Fichero MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Cartoon-Two-Player-Co-op-Rescue/resolve/main/youngcooprescue_moss--v3510346.safetensors?download=true
- Imagen de muestra: https://huggingface.co/Rupert-Griffin12/Naidan-Cartoon-Two-Player-Co-op-Rescue/resolve/main/preview/sample-151711738.jpg
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Games del portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2994348
- Version Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3395814
- Version MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510346
- Coleccion HF Naidan Games: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Modelo en Civitai: https://civitai.com/models/2994348
- Version Krea 2 en Civitai: https://civitai.com/models/2994348?modelVersionId=3395814
- Version MOSS Image en Civitai: https://civitai.com/models/2994348?modelVersionId=3510346
- Imagen de muestra en Civitai: https://civitai.com/images/151711738
- Terminos de uso en Civitai: https://civitai.com/models/2994348
- Relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle
- Relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense
- Relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Visitor-Check-Male
