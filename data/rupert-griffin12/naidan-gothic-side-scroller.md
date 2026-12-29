# Rupert-Griffin12/Naidan-Gothic-Side-Scroller

## Resumen

Naidan-Gothic-Side-Scroller es un LoRA de generacion de imagenes por difusion, publicado por Rupert-Griffin12 dentro de su coleccion "Naidan" de arte para videojuegos. El adaptador especializa modelos de difusion de texto a imagen en la produccion de ilustraciones 2D con estetica de videojuego gótico de desplazamiento lateral: camara fija de perfil, caminos horizontales transitables y personajes de cuerpo entero en poses de accion (caminar, correr, saltar, agacharse, portar un farol). El autor lo describe como un acabado micro-pixel sutil sobre materiales realistas (piedra, madera, tela, cuero, agua, nieve).

Se publica en dos variantes de pesos safetensors: una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas con el disparador `gothicsideview`. El repositorio ocupa 0,4 GB e incluye una muestra de 150 imagenes generadas sinteticamente agrupadas en 25 categorias de escenario, con sus prompts de generacion. Es relevante para estudios pequenos o desarrolladores individuales que necesitan activos de concepto coherentes para juegos de plataformas sin reentrenar un modelo base: la licencia no esta declarada en la informacion disponible, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion de texto a imagen (adaptador de bajo rango) |
| Parametros totales | no disponible (tamano de pesos: 234,7 MB variante Krea 2; 148,7 MB variante MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (prompts) |
| Licencia | no disponible |
| Formato de pesos | safetensors (single file para ComfyUI) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de difusion de un solo archivo (libreria `diffusion-single-file`), pensado para cargarse sobre checkpoints base concretos: Krea 2 (`darkbeast3_krea2_fp8` en los ejemplos) y MOSS Image (`pornmasterMoss_mix_v2_bf16`). No se documenta rangos, dimensiones, tasa de aprendizaje, numero de pasos ni composicion del dataset de entrenamiento. La muestra de 150 imagenes sinteticas descrita por el autor corresponde al conjunto de evaluacion publicado, no al corpus de entrenamiento, y esta organizada en 25 categorias de entorno que cubren interior y exterior, luz de dia, lluvia, crepusculo, velas y noche.

Los ajustes de inferencia registrados en los ejemplos son 30 pasos, CFG 1,35, sampler Euler con schedule simple y fuerza 0,85 para Krea 2 (con dos LoRA adicionales superpuestos en algunas muestras), y 35 pasos, CFG 3, sampler er_sde con schedule simple y fuerza 1,0 para MOSS Image. No se documentan innovaciones tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de imagenes de texto a imagen especializada en escenarios de plataformas 2D con camara lateral fija.
- Control de composicion mediante prompt: direccion del personaje, tipo de accion, altura de la plataforma y hueco horizontal transitable.
- Coherencia de personaje: protagonistas masculinos de 18-24 anos, con ropa y acciones recurrentes (caminar, correr, saltar, agacharse, llevar farol, observar).
- Variedad de escenarios y condiciones de luz: galerias de monasterio, talleres con hogar, nieve, cementerios, canalizaciones, capillas con vidrieras, tejados lluviosos, puentes rotos, cuevas y pasarelas forestales.
- Acabado estilistico ilustrado con micro-pixel sutil y materiales realistas.
- No se documentan capacidades de vision, audio, razonamiento, codigo, tool calling ni agentes; el modelo es unicamente generativo de imagen.
- Idiomas de prompt: chino (zh) e ingles (en).

## Casos de uso

- Concept art para videojuego de plataformas: generar fondos y poses de personaje con `gothicsideview` y un prompt que indique direccion de movimiento y altura de plataforma, para reunir referencias coherentes antes de modelar niveles.
- Produccion de placeholders jugables: obtener paneles de fondo 2D con caminos horizontales despejados que sirvan como capas provisionales en un motor de desplazamiento lateral.
- Bibliotecas de atrezo por tematica: iterar sobre las 25 categorias de escenario del autor (cementerio, capilla, cueva) para construir un set de entornos de un mismo bioma.
- Ilustracion para fichas de juego de mesa o digital: retratos de cuerpo entero de exploradores con iluminacion de hogar o velas para portadas y cartas de personaje.
- Marketing y previsualizaciones en tiendas: capturas estilizadas de mazmorras y pasarelas para tiendas de aplicaciones o campanas de financiacion, con una direccion visual unica.
- Prototipado rapido de diseno de niveles: generar variantes de composicion cambiando la posicion del personaje y la altura de la plataforma para comparar legibilidad espacial en un tablero de discusion.
- Documentacion y tutoriales: produccion de imagenes de ejemplo para guias tecnicas sobre arte de videojuegos gótico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El LoRA pesa 148,7-234,7 MB y se suma a la huella del checkpoint base; la VRAM depende del checkpoint Krea 2 o MOSS Image y de la precision usada (las muestras usan fp8 y bf16 respectivamente).
- GPU recomendadas: no disponibles. Las referencias de checkpoint en los ejemplos (`darkbeast3_krea2_fp8`, `pornmasterMoss_mix_v2_bf16`) apuntan a inferencia en GPU con precision reducida; se recomienda una GPU con al menos 12-16 GB de VRAM para los checkpoints modernos de difusion, aunque no hay datos publicados en la informacion disponible.
- Cabe en GPU de consumo: no se documenta, pero el tamano del adaptador (0,4 GB en total) es compatible con GPUs consumer contemporaneas si el checkpoint base cabe en memoria.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` y formato `diffusion-single-file`); el archivo safetensors se carga directamente desde el nodo de LoRA. No hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a difusion.
- Latencia y throughput estimados: no disponibles. La configuracion documentada usa 30-35 pasos con samplers Euler y er_sde, lo que tipicamente implica decenas de segundos por imagen en GPU consumer, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/prompts | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Gothic-Side-Scroller | LoRA de difusion, tematica gótica lateral | zh, en | no disponible | Hugging Face y Civitai |
| Naidan-Run-and-Gun-Platform (mismo autor) | LoRA de difusion, tematica de shoot'em up lateral | no disponible | no disponible | Hugging Face |
| Naidan-Side-View-Arcade-Fighters (mismo autor) | LoRA de difusion, tematica de lucha lateral | no disponible | no disponible | Hugging Face |
| Naidan-3D-Fighting-Game (mismo autor) | LoRA de difusion, tematica de lucha 3D | no disponible | no disponible | Hugging Face |

No se dispone de datos publicados de rendimiento para comparar entre estos modelos. Los tres citados pertenecen a la misma coleccion del autor y comparten formato de publicacion (LoRA en safetensors para ComfyUI).

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible: no se puede asumir uso comercial sin consultar al autor.
- El modelo esta sesgado hacia un arquetipo de protagonista muy concreto: hombres ficticios de 18-24 anos; el sesgo demografico del set de entrenamiento no esta documentado.
- Riesgo de alucinacion aplicado a la generacion: puede producir geometria de plataformas inconsistente, caminos interrumpidos o detalles de arquitectura gótica incorrectos; se requiere revision manual de cada pieza.
- La direccion de la camara y la transitabilidad horizontal dependen de instrucciones explicitas en el prompt; el autor advierte que hay que especificar direccion, movimiento y altura de plataforma y dejar un hueco transitable.
- Los prompts de ejemplo estan mayoritariamente en chino; el soporte de ingles existe pero los mejores resultados documentados usan plantillas en chino o una frase guia larga en ingles.
- Los ajustes de inferencia publicados estan ligados a checkpoints concretos; usarlo con otros checkpoints puede degradar el estilo.
- Las imagenes de muestra son sinteticas y su sistema de verificacion se limita a revision de archivos y consistencia visual, no a auditoria de contenido.
- No hay datos publicados sobre latencia, throughput ni huella de memoria, por lo que la planificacion de infraestructura debe hacerse mediante pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller
- Repositorio y variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller/resolve/main/gothicsideview--v3391524.safetensors
- Repositorio y variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller/resolve/main/gothicsideview_moss--v3498644.safetensors
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Games del portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Coleccion Naidan Games: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3391524
- MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498644
- Civitai, modelo: https://civitai.com/models/2990894
- Civitai, version Krea 2: https://civitai.com/models/2990894?modelVersionId=3391524
- Civitai, version MOSS Image: https://civitai.com/models/2990894?modelVersionId=3498644
- Imagen de muestra Krea 2 en Civitai: https://civitai.com/images/145020609
- Imagen de muestra MOSS Image en Civitai: https://civitai.com/images/150896005
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Run-and-Gun-Platform
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-3D-Fighting-Game
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Arcade-People-Reveal
