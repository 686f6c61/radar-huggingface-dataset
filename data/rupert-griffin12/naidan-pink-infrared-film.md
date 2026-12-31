# Rupert-Griffin12/Naidan-Pink-Infrared-Film

## Resumen

Naidan Pink Infrared Film es un LoRA de estilo fotografico para generacion de imagen texto-a-imagen, disenado para reproducir el falso color caracteristico del cine infrarrojo de color: vegetacion en tonos magenta o rosados, cielos y agua en azul profundo y tonos de piel proximos al aspecto natural. Lo publica el usuario Rupert-Griffin12 dentro de su coleccion de estilos "Naidan", orientada a emular emulsiones y revelados de pelicula clasica.

El adaptador esta pensado para la familia de checkpoints MOSS Image y se distribuye como un unico archivo safetensors de 148,7 MB, cargable en ComfyUI y en flujos basados en la libreria `diffusion-single-file`. Su utilidad practica es acotada pero muy especifica: aplicar una paleta de falso color consistente a escenas de exterior con vegetacion, un efecto dificil de obtener de forma fiable solo con prompting en checkpoints genericos.

La relevancia del repositorio es limitada a nivel tecnico (11 descargas y 1 like en el momento de la consulta), pero resulta un ejemplo claro de las licencias personalizadas que proliferan en Hugging Face: el autor aplica MITNC-1.0, una variante de MIT con una clausula que excluye a Anthropic y a las partes relacionadas que define.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un backbone de difusion texto-a-imagen de la familia MOSS Image; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el adaptador pesa 148,7 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye como safetensors en precision del archivo original (no se especifica el tipo de dato) |
| Idiomas soportados | zh, en (etiquetas de la model card; los prompts de ejemplo estan en ingles) |
| Licencia | MITNC-1.0 (variante de MIT con exclusion de Anthropic y partes relacionadas; derechos de terceros y licencias upstream se mantienen) |
| Formato de pesos | safetensors (archivo unico: `pinkinfraredfilm--v3455021.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo de difusion base para modificar su comportamiento estilistico sin reentrenar los pesos completos. El modelo base declarado en los ejemplos es un checkpoint derivado de MOSS Image (`fineviewMOSS_moss3DEEPSICK_bf16`), por lo que el adaptador solo es plenamente compatible con esa familia. No se especifica en la informacion disponible la arquitectura interna del backbone (UNet o DiT), el numero de capas adaptadas, el rango de las matrices ni el tipo de dato.

Tampoco se publican datos sobre el entrenamiento: ni el numero de imagenes del dataset, ni su composicion, ni si hubo etapas de regularizacion o uso de tecnicas como LoCon o DoRA. La unica informacion de uso es el disparador `pinkinfraredfilm,` y un conjunto de ajustes de ejemplo para las muestras publicadas: checkpoint `fineviewMOSS_moss3DEEPSICK_bf16`, fuerza de LoRA 0,6, 25 pasos, sampler `res_multistep` con schedule `simple` y CFG no registrado. Las muestras marcadas con un signo mas combinan otros LoRA ademas de este.

## Capacidades

- Generacion de imagen texto-a-imagen con un estilo fotografico concreto: falso color de cine infrarrojo de color, con vegetacion magenta o rosada, cielo y agua en azul profundo y piel proxima al tono natural.
- Aplicacion de un preset de estilo reutilizable mediante el disparador `pinkinfraredfilm,`, sin necesidad de describir la paleta en cada prompt.
- Composicion con otros LoRA: los ejemplos publicados demuestran que el adaptador funciona junto a otros adaptadores cargados simultaneamente en el mismo flujo.
- Compatibilidad con ComfyUI y con cargadores de archivo unico (`diffusion-single-file`).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, vision, audio ni modo de reflexion: es exclusivamente un adaptador de difusion de imagen.

## Casos de uso

- Ilustracion editorial con estetica infrarroja: el LoRA permite generar paisajes con vegetacion magenta y cielos azul intenso listos para portadas o reportajes, aplicando el disparador al inicio del prompt sobre un checkpoint MOSS Image.
- Series fotograficas artisticas coherentes: al fijar la fuerza en torno a 0,6 y reutilizar los mismos parametros de muestreo, se obtiene una paleta consistente a lo largo de decenas de imagenes de una misma serie.
- Concept art para mundos alienigenas o escenarios de ciencia ficcion: el falso color infrarrojo separa primer plano y fondo cromaticamente, lo que ayuda a generar variantes visuales de un mismo entorno con identidad cromatica reconocible.
- Fondos para videojuegos y escenarios 2D: produce fondos de exterior con una paleta distintiva sin trabajo de posproduccion, util para prototipado de niveles o interfaces.
- Pruebas de estilo en pipelines de generacion aumentada: sirve como adaptador de referencia para comparar tecnicas de LoRA, fuerzas de adaptador y samplers sobre un mismo checkpoint.
- Archivado y catalogacion de estilos fotograficos: forma parte de una coleccion de emulsiones (Golden Fujifilm, Faded Cool Film, Cross Process Film, Boomtown Film, Direct Flash Film) que permite experimentar con paletas historicas de pelicula desde una interfaz como ComfyUI.
- Maquetas de material grafico para cine o musica: genera portadas y carteles con una estetica analogica concreta partiendo de prompts breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del checkpoint base (MOSS Image en bf16) y de la resolucion de salida; el propio adaptador apenas anade 148,7 MB de pesos, por lo que el consumo lo determina el modelo base y el pipeline de difusion.
- GPU recomendadas: no disponibles. La model card no menciona hardware de referencia ni tiempos de generacion.
- Cabe en GPU de consumo: no se confirma en la informacion disponible. Los ejemplos se generaron con un checkpoint en bf16, lo que sugiere tarjetas con al menos 16-24 GB de VRAM, pero es una inferencia y no un dato publicado.
- Opciones de despliegue: ComfyUI es el flujo documentado (etiqueta `comfyui` y libreria `diffusion-single-file`). No se documentan otros backends como Automatic1111, Forge, Diffusers, vLLM o similar; al ser un LoRA de difusion, no aplica llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Los unicos parametros conocidos son 25 pasos con `res_multistep` y schedule `simple`, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Naidan Pink Infrared Film | LoRA de estilo para MOSS Image | 148,7 MB (safetensors) | zh, en | MITNC-1.0 | Hugging Face y Civitai | Falso color infrarrojo; 11 descargas, 1 like |
| Naidan Golden Fujifilm | LoRA de estilo del mismo autor | no disponible | no disponible | no disponible en la informacion | Hugging Face | Emulacion de negativo Fujifilm dorado |
| Naidan Faded Cool Film | LoRA de estilo del mismo autor | no disponible | no disponible | no disponible en la informacion | Hugging Face | Paleta fria desvaida |
| Naidan Cross Process Film | LoRA de estilo del mismo autor | no disponible | no disponible | no disponible en la informacion | Hugging Face | Efecto de revelado cruzado |

No se dispone de datos de benchmarks ni de comparativas frente a LoRA equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere escenas de exterior con plantas para que el efecto resulte creible: segun las notas de publicacion, la paleta de falso color solo tiene sentido con vegetacion, y la piel se mantiene proxima al tono normal.
- Dependencia del checkpoint base: los ajustes documentados (fuerza 0,6, 25 pasos, `res_multistep` y `simple`) se midieron sobre `fineviewMOSS_moss3DEEPSICK_bf16`; en otros checkpoints el comportamiento puede variar y no hay datos al respecto.
- Sin datos de entrenamiento ni de evaluacion: no se conoce el dataset, el numero de imagenes ni metricas objetivas de calidad o fidelidad al estilo, por lo que el ajuste fino de fuerza y prompt es empirico.
- Sesgos: no disponible. No se documenta analisis de sesgos demograficos ni de representacion de escenas o personas.
- Riesgo de alucinacion: aplicable a la generacion de imagen en el sentido de artefactos o incoherencias espaciales del modelo base; no hay evaluaciones especificas para este adaptador.
- Licencia restrictiva respecto al MIT estandar: MITNC-1.0 incluye una clausula que excluye a Anthropic y a las partes relacionadas que define, por lo que el uso comercial o la integracion en productos debe revisarse contra el texto de la licencia.
- Licencia del modelo base: la model card advierte de que los derechos de terceros y las condiciones upstream aplicables al checkpoint subyacente siguen vigentes; el LoRA no las sustituye.
- Advertencia de uso de contenido: al ser un estilo artistico, no se documenta ninguna restriccion adicional sobre el tipo de imagenes generadas mas alla de la licencia.
- Repositorio con muy baja adopcion (11 descargas), lo que reduce la probabilidad de que existan reportes de la comunidad sobre problemas de compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Pink-Infrared-Film
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Pink-Infrared-Film/resolve/main/pinkinfraredfilm--v3455021.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Pink-Infrared-Film/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Pink-Infrared-Film/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de estilos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Emulsiones y revelado: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-emulsion
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3455021
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3039903
- Listado original en Civitai: https://civitai.com/models/3039903
- Muestras en Civitai: https://civitai.com/images/148188564 , https://civitai.com/images/148188557 , https://civitai.com/images/148188551 , https://civitai.com/images/148188567 , https://civitai.com/images/148188555
- Coleccion Naidan: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm , https://huggingface.co/Rupert-Griffin12/Naidan-Faded-Cool-Film , https://huggingface.co/Rupert-Griffin12/Naidan-Cross-Process-Film , https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative , https://huggingface.co/Rupert-Griffin12/Naidan-Direct-Flash-Film
