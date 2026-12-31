# Rupert-Griffin12/Naidan-Cramped-Private-Space

## Resumen

Naidan-Cramped-Private-Space es un LoRA de generacion de imagen texto-a-imagen (text-to-image) publicado por Rupert-Griffin12, orientado a escenas de interior en espacios privados muy reducidos: habitaciones estrechas, probadores, trasteros, salas de personal, salones de te, ascensores y armarios. El modelo no es una red neuronal completa, sino un adaptador de bajo rango (LoRA) disenado para acompanar a dos checkpoints compatibles distintos: Krea 2 y MOSS Image. Resuelve un problema concreto de composicion visual, el encuadre de sujetos en habitaciones diminutas con paredes y techos visibles, que los modelos base suelen resolver mal, tendiendo a expandir el espacio o a recortar el encuadre.

Tecnicamente se distribuye como safetensors en la libreria diffusion-single-file, con dos variantes de peso: una de 234,7 MB para Krea 2 y otra de 148,7 MB para MOSS Image. La activacion se realiza mediante la palabra clave `crampedprivatespace` y una plantilla de prompt fija heredada del conjunto de entrenamiento. El idioma de la documentacion y de los prompts de referencia es chino e ingles (zh, en). La relevancia actual reside en que es un ejemplo de especializacion de bajo coste: un archivo de menos de 250 MB que introduce un patron de composicion muy especifico sin reentrenar el modelo base, siempre que el usuario adjunte la descripcion completa de los personajes, ya que el dataset de entrenamiento no describe apariencia fisica.

La ficha describe unicamente lo documentado en la model card y los metadatos de Hugging Face; los datos de arquitectura interna, entrenamiento y benchmarks no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen Krea 2 y MOSS Image |
| Parametros totales | no disponible (pesos en disco: 234,7 MB para la version Krea 2; 148,7 MB para la version MOSS Image) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; los checkpoint de prueba son bf16) |
| Idiomas soportados | zh, en (idiomas de la documentacion y de los prompts de referencia) |
| Licencia | other / mitnc-1.0 (enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (diffusion-single-file) |

Datos adicionales del repositorio: ID `Rupert-Griffin12/Naidan-Cramped-Private-Space`, tamano del repositorio 0,4 GB, 21 descargas y 1 like en el momento de la consulta, creado el 2026-12-29 y actualizado el 2026-12-31.

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion y proyeccion de un modelo de difusion congelado. La model card no detalla el rango, los modulos objetivo (`q`, `k`, `v`, `out`, proyecciones de feed-forward), el rank ni el alpha del adaptador. Existen dos artefactos diferenciados, uno entrenado para la familia Krea 2 y otro para MOSS Image, con tamanos de archivo distintos, lo que sugiere arquitecturas base con dimensiones de atenccion diferentes; no se publica informacion sobre el proceso.

El entrenamiento se describe por el patron de datos mas que por hiperparametros. El conjunto de capturas corresponde a lo que el autor llama "patron de entrenamiento" para la sala: un prompt de la forma "Two adults speak quietly in &lt;small room&gt;, close to each other in a confined private interior" (o "One adult" para retratos individuales), seguido de la descripcion de cada persona y la accion, y cerrado con la frase de encuadre "Full-length framing shows the narrow room and its boundaries in soft low light". Esta plantilla de tres partes, y la instruccion de que la descripcion de la habitacion preceda a la de los sujetos, indican que el LoRA fue entrenado con captiones estrictamente estructurados y, previsiblemente, con una distribucion dominante de encuadre plano medio de cuerpo entero, luz suave y baja, y paredes laterales y techo dentro del campo de vision. No se indica tamano del dataset, numero de imagenes, pasos de entrenamiento, tasa de aprendizaje ni uso de tecnicas de regularizacion.

El dataset no describe la apariencia de los personajes, por lo que el LoRA solo controla composicion, iluminacion y espacio, y deja el aspecto de las personas a discrecion del prompt, potencialmente reforzado por otros LoRA cargados simultaneamente.

## Capacidades

- Generacion texto-a-imagen de escenas interiores, con especializacion en espacios privados muy pequenos: probadores, trasteros, salas de personal, salones de te, ascensores y armarios.
- Composicion de encuadre: mantiene las dos paredes laterales y el techo dentro del plano, con encuadre de cuerpo entero y plano medio.
- Control de relaciones espaciales: el modelo esta disenado para responder a distancias explicitas entre sujeto y paredes, puertas y estanterias.
- Iluminacion: sesga hacia luz suave y baja, segun el patron de captions del dataset.
- Escenas de uno o dos adultos en conversacion, con el formato "One adult" o "Two adults" como prefijo de la plantilla.
- Compatibilidad con Arquitectura de prompts multi-sujeto: la plantilla separa descripcion de sala, descripcion de cada persona con su accion y linea de encuadre final.
- Ada artado por idioma: la documentacion y los prompts de ejemplo aparecen en chino e ingles; no se documenta soporte multilingue adicional.
- Integracion en ComfyUI (etiqueta `comfyui` declarada por el autor).
- No soporta tool calling, razonamiento, generacion de codigo, matematicas, agentes ni modalidades de vision/audio: no es un modelo de lenguaje.

## Casos de uso

- Ilustracion de interiores domésticos pequenos: generacion de escenas de trasteros, vestidores y armarios para proyectos editoriales o juegos, usando la plantilla de captions para forzar la inclusion de paredes y techo en el plano.
- Direccion de arte para produccion audiovisual:_previsualizacion de planos de cuerpo entero en espacios reducidos (ascensores, salas de personal) para validar si la composicion cabe antes de rodar.
- Diseno de espacios comerciales: probadores de tienda de ropa y salones de te, donde el publico objetivo necesita ver la sensacion de estrechez y luz tenue.
- Entorno de fondo consistentes para ficcion: generacion de escenas de sala de descanso de oficina o sala de profesores en un comic o novela visual, combinando el LoRA con descriptores de personaje propios para mantener coherencia.
- Produccion de imagenes para tarjetas de personaje en fisico, con poses fijas en interiores pequenos; el encuadre de cuerpo entero es util para recortes de cuerpo completo.
- Base de un flujo de trabajo en ComfyUI con otros LoRA: los ejemplos publicados marcan con "＋" las imagenes que anaden otros adaptadores, lo que demuestra que el autor lo utiliza como una capa de composicion sobre un LoRA de personaje o de estilo.
- Generacion de variaciones de iluminacion tenue: la frase de cierre del prompt controla la luz suave y baja, util para escenas nocturnas o interiores de ambiente intimo sin luz directa.
- Prototipado rapido de prompts en chino e ingles: la documentacion bilingue sirve para equipos con publico en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta los parametros de inferencia usados para las imagenes de ejemplo, no metricas objetivas:

| Version | Checkpoint de prueba | LoRA | Steps | CFG | Sampler / Schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler / simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1 | 35 | 3 | er_sde / simple |

Distribucion de referencia: la version Krea 2 se probo con 8 pasos y CFG 1, y la version MOSS Image con 35 pasos y CFG 3. Las imagenes de ejemplo publicadas en Civitai se identifican como generadas con MOSS Image (01, 03) y Krea 2 (02, 04, 05).

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA aislado. El consumo real lo determina el checkpoint base sobre el que se aplica (Krea 2 o MOSS Image), cuyos requisitos no se documentan. Los pesos del adaptador, 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), son lo suficientemente pequenos como para suponer un incremento marginal de memoria frente al modelo base en bf16.
- GPU recomendadas: no disponible. No hay datos de fabricante; los de ejemplo son un flujo de 8 pasos en Krea 2 y de 35 pasos en MOSS Image, ambos con bf16.
- Capacidad en GPU de consumo: no comprobable con la informacion disponible, dado que las imagenes de ejemplo usan checkpoints de base cuyos requisitos no se publican.
- Opciones de despliegue: ComfyUI (etiqueta oficial), carga directa de safetensors, y cualquier runtime que admita adaptadores LoRA de difusion sobre los checkpoints base compatibles.
- Latencia y throughput: no disponibles. Solo cabe decir que la version Krea 2 se ejecuta en 8 pasos y la MOSS Image en 35, lo que hace prever una latencia mucho menor en el primer caso.
- Integridad: el repositorio incluye un archivo `SHA256SUMS.txt` con sumas de verificacion de los pesos.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como alternativas de la misma categoria dentro del autor, la model card enlaza otros LoRA del mismo perfil:

| Modelo | Tipo | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Cramped-Private-Space | LoRA para Krea 2 / MOSS Image | Espacios privados muy reducidos | mitnc-1.0 | Hugging Face (repo publico, 0,4 GB) |
| Naidan-University-Classroom | LoRA del mismo autor | Aulas universitarias | no disponible | Hugging Face |
| Naidan-Chinese-Dorm | LoRA del mismo autor | Dormitorio universitario chino | no disponible | Hugging Face |
| Naidan-American-Dorm | LoRA del mismo autor | Dormitorio universitario estadounidense | no disponible | Hugging Face |

Caracteristicas cualitativas de los comparables: el mismo autor publica series de escenas y espacios ("Scenes" / "Campus & living spaces"), de modo que estos cuatro adaptadores se distinguen por el tipo de interior, no por tamano ni contexto, que no aplican a un LoRA. No hay constancia de diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: el patron de captions entrenado impone encuadre de cuerpo entero y pareja "One adult" o "Two adults", de modo que pedir primeros planos, grupos grandes o angulos contrapicados puede desviar el resultado del estilo aprendido.
- El dataset no describe la apariencia de los personajes: si no se describe en el prompt (sexo, pelo, ropa, edad), el resultado dependera enteramente del checkpoint base y de otros LoRA cargados.
- Riesgo de alucinacion: como todo modelo de difusion, puede inventar objetos o geometrias imposibles en habitaciones pequenas; el autor documenta tanto positivos (escenas con pared, puerta, estantes) como situaciones en las que hay que fijar las distancias explicitamente.
- Dependencia del checkpoint base: las dos variantes no son intercambiables; cada una espera su modelo base y los parametros de muestreo documentados. Usar otra combinacion invalida las imagenes de referencia.
- DFG bajo en la version Krea 2: los ejemplos se producen con CFG 1 (sin guia negativa), y subirlo puede alterar radicalmente la composicion y la correspondencia con entrenamiento.
- Restriccion de licencia: la licencia se declara como "other" con nombre `mitnc-1.0` y remite a un archivo LICENSE del propio repositorio; no se documenta en la ficha su compatibilidad con uso comercial, por lo que hay que leer el texto enlazado antes de integrarlo en un producto.
- Contenido de los ejemplos: los checkpoints de prueba referenciados pertenecen a la comunidad de modelos de difusion orientados a contenido para adultos; los enlaces a Civitai y la tematica de algunos espacios (probadores, salas privadas) implican regimen de moderacion y filtros propios en produccion.
- Cobertura de idiomas: apenas zh y en; otros idiomas de prompt podrian no reproducir el patron de entrenamiento, que esta redactado en ingles y chino.
- Vigencia del repositorio: subido el 2026-12-29 y actualizado dos dias despues, con 21 descargas; hay poca evidencia publica de uso extenso y el autor no publica versionado semantico del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space
- Licencia (archivo LICENSE): https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space/blob/main/LICENSE
- Sumas de verificacion SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space/blob/main/SHA256SUMS.txt
- Pesos Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space/resolve/main/crampedprivatespace_krea2--v3486628.safetensors?download=true
- Pesos MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space/resolve/main/crampedprivatespace_moss--v3486677.safetensors?download=true
- Portafolio y serie Scenes: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Serie Campus & living spaces: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-campus
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063010
- Ficha en Civitai (modelo 3063010): https://civitai.com/models/3063010
- Version Krea 2 en Civitai: https://civitai.com/models/3063010?modelVersionId=3486628
- Version MOSS Image en Civitai: https://civitai.com/models/3063010?modelVersionId=3486677
- Imagenes de ejemplo en Civitai: https://civitai.com/images/150035008, https://civitai.com/images/150035023, https://civitai.com/images/150031705, https://civitai.com/images/150031710, https://civitai.com/images/150031719
- Pagina de version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486628
- Pagina de version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486677
- Modelo relacionado, University Classroom: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom
- Modelo relacionado, Chinese Dorm: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm
