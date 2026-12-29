# Rupert-Griffin12/Naidan-Fixed-Camera-Suspense

## Resumen

Naidan-Fixed-Camera-Suspense es una colección de dos LoRA (Low-Rank Adaptation) para modelos de difusion de texto a imagen, publicada por Rupert-Griffin12 dentro de su proyecto artistico Naidan. Cada adaptador esta entrenado para un checkpoint concreto (Krea 2 y MOSS Image) y aplica un estilo visual muy especifico: la estetica de los juegos de supervivencia y suspense de camara fija de finales de los anos 90, inspirada en titulos como Resident Evil o Silent Hill. La consigna visual es una camara fija situada en una esquina alta que observa desde arriba a un personaje de cuerpo entero pequeno, con enfasis en el haz de una linterna en entornos oscuros como salas de calderas, mansiones, pasillos, laboratorios y patios.

No es un modelo generativo autonomo sino adaptadores que se superponen al checkpoint base y se activan mediante la palabra clave `fixedcamsuspense`. La version para Krea 2 pesa 234,7 MB y la de MOSS Image 148,7 MB; el repositorio completo ocupa unos 0,4 GB. Se distribuyen como archivos safetensors de un solo fichero, pensados para ComfyUI y para la libreria `diffusion-single-file`. Ambas versiones incluyen ejemplos de prompts, ajustes de muestreo (pasos, CFG, sampler y scheduler) y enlaces a las galerias de Civitai donde se publicaron.

Su relevancia es acotada pero clara para quien trabaja en direccion de arte, previsualizacion de videojuegos o consistencia estilistica: permite reproducir de forma controlada una estetica de camara fija concreta sin reentrenar el modelo base. La informacion publicada por el autor es escasa en cuanto a datos de entrenamiento, parametros del LoRA (rango, alpha) o licencia, por lo que varias especificaciones quedan sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de texto a imagen; checkpoints base Krea 2 y MOSS Image |
| Parametros totales | No disponible (los archivos pesan 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no disponible la resolucion de entrenamiento) |
| Tipos de cuantizacion | No disponible; los muestreos de referencia usan checkpoint base en fp8 (Krea 2) y bf16 (MOSS Image) |
| Idiomas soportados | chino y ingles (etiquetas de prompt) |
| Licencia | No disponible |
| Formato de pesos | safetensors, archivo unico para ComfyUI (libreria `diffusion-single-file`) |
| Tamano del repositorio | 0,4 GB |
| Palabra clave de activacion | `fixedcamsuspense` |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA, es decir, matrices de bajo rango que se inyectan en las capas de un modelo de difusion preentrenado para modificar su comportamiento sin reentrenarlo por completo. El repositorio incluye dos variantes entrenadas contra checkpoints distintos: una para Krea 2 (archivo `fixedcamsuspense--v3410452.safetensors`) y otra para MOSS Image (archivo `fixedcamsuspense_moss--v3498629.safetensors`). Esta separacion es habitual cuando los modelos base difieren en su arquitectura de backbone o en su espacio latente, de modo que el mismo concepto visual debe entrenarse por separado.

El autor no publica datos sobre el numero de imagenes del dataset, el rango o el alpha del LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o entrenamiento incremental. Tampoco se documenta ningun mecanismo de refuerzo tipo RLHF/DPO, algo coherente con un modelo de generacion de imagen. Los ajustes de muestreo documentados en los ejemplos publicos son: para Krea 2, 8 pasos, CFG 1, sampler Euler con scheduler simple y fuerza LoRA 0,85 (con otros LoRA adicionales cargados en algunos ejemplos); para MOSS Image, 35 pasos, CFG 3, sampler er_sde con scheduler simple y fuerza LoRA 1, con un rango recomendado de 0,8 a 1,0. El prompt de referencia para MOSS Image sigue la plantilla `fixedcamsuspense, A late-1990s fixed-camera survival-mystery game screenshot shows`, seguida del lugar, la camara bloqueada y la descripcion del personaje y lo que sostiene.

## Capacidades

- Generacion de imagenes de texto a imagen en estilo de captura de juego de supervivencia con camara fija de finales de los 90.
- Control de encuadre: camara estatica en esquina alta, plano cenital inclinado, personaje de cuerpo entero de tamano reducido en el encuadre.
- Iluminacion atmosferica especifica: haz de linterna, apliques de pared, tuberias oxidadas y volantes de valvula.
- Escenarios tipicos: salas de calderas oscuras, mansiones antiguas, pasillos, laboratorios y patios.
- Adaptacion a dos backbones distintos mediante archivos separados, con palabras clave de activacion compartidas.
- Integracion con ComfyUI y con la libreria `diffusion-single-file`; compatible con apilado de otros LoRA (algunos ejemplos publicados cargan LoRA adicionales).
- Prompts en chino e ingles.
- No dispone de capacidades de tool calling, razonamiento agentico, vision ni audio, por ser un modelo de generacion de imagen.

## Casos de uso

- Previsualizacion de escenarios para videojuegos de terror: generar capturas conceptuales de salas de calderas, pasillos o laboratorios con la estetica de camara fija, utiles para presentar direccion de arte antes de producir assets reales.
- Moodboards de direccion artistica: crear series coherentes de imagenes con encuadre y paleta consistentes para un pitch de proyecto, aprovechando la palabra clave `fixedcamsuspense` y los mismos ajustes de muestreo.
- Prototipado de camaras para juegos de supervivencia: iterar rapidamente sobre angulos de camara en esquina alta y tamano de figura para decidir encuadres antes de implementarlos en un motor como Unity o Godot.
- Ilustracion de ficcion de suspense: generar portadas o ilustraciones interiores para relatos y articulos sobre terror clasico, con iluminacion basada en linterna y ambiente deprimente.
- Contenido para redes o communities retro: producir imagenes con estetica PS1/90s para articulos, videos o posts dedicados a juegos de supervivencia clasicos.
- Apoyo en diseño de iluminacion: explorar visualmente combinaciones de linterna, apliques y tuberias en entornos oscuros como referencia para iluminadores o disenadores de niveles.
- Variaciones estilisticas dentro de una misma serie: al ser LoRA, puede combinarse con otros adaptadores (como muestran los ejemplos con Krea 2) para crear variantes sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es un modelo autonomo: los requisitos de VRAM dependen del checkpoint base (Krea 2 o MOSS Image) sobre el que se aplique el LoRA, no del adaptador en si.
- Los archivos LoRA ocupan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), por lo que su carga adicional en memoria es reducida.
- Los ejemplos publicados usan checkpoint base en fp8 (Krea 2) y bf16 (MOSS Image); el uso de fp8 reduce la VRAM necesaria frente a bf16.
- GPU recomendadas y VRAM estimada: no disponibles en la informacion publicada; dependen del backbone.
- Compatibilidad con GPU de consumo: probable si el checkpoint base cabe en la VRAM disponible, pero no confirmado por el autor.
- Opciones de despliegue: ComfyUI (principal, segun las etiquetas) y cualquier entorno compatible con `diffusion-single-file`; latencia y throughput no disponibles.
- Ajustes de muestreo documentados: Krea 2 con 8 pasos y CFG 1; MOSS Image con 35 pasos y CFG 3.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Naidan Fixed Camera Suspense (Krea 2) | LoRA sobre Krea 2 | 234,7 MB | No disponible | Hugging Face y Civitai | Estilo camara fija suspense |
| Naidan Fixed Camera Suspense (MOSS Image) | LoRA sobre MOSS Image | 148,7 MB | No disponible | Hugging Face y Civitai | Mismo concepto, otro backbone |
| Cartoon Two-Player Co-op Rescue | LoRA relacionado del mismo autor | No disponible | No disponible | Hugging Face | Tema de cooperativo cartoon |
| Co-op Split-Screen Puzzle | LoRA relacionado del mismo autor | No disponible | No disponible | Hugging Face | Tema de puzle a pantalla dividida |

No se dispone de datos de benchmarks ni de comparativas con LoRA de terceros para esta categoria concreta.

## Limitaciones y advertencias

- La licencia no esta disponible: no puede confirmarse si se permite el uso comercial. El autor remite a las condiciones de uso publicadas en Civitai, que habria que revisar antes de usarlo en produccion.
- No se documentan datos de entrenamiento, por lo que se desconocen sesgos del dataset, posibles sobreajustes o el comportamiento fuera del estilo entrenado.
- El LoRA esta acoplado a checkpoints concretos (Krea 2 y MOSS Image); aplicarlo sobre otros modelos base puede degradar la calidad o no producir el efecto esperado.
- Las fuerzas recomendadas son especificas (0,85 en Krea 2; 0,8 a 1,0 en MOSS Image); valores superiores pueden saturar el estilo.
- La palabra clave `fixedcamsuspense` es necesaria para activar el efecto; los prompts sin ella pueden no reproducir el encuadre.
- Los ejemplos usan checkpoints de terceros con nombres no convencionales (por ejemplo `darkbeast5c_fp8` y `pornmasterMoss_mix_v2_bf16`), por lo que la reproducibilidad exacta depende de disponer de esos checkpoints.
- El autor advierte que algunos ejemplos de Krea 2 incluyen otros LoRA cargados simultaneamente, de modo que los resultados no son atribuibles al 100% a este adaptador.
- La documentacion del repositorio esta mayoritariamente en chino e ingles; no hay version oficial en castellano.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de juegos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3410452
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498629
- Civitai (modelo): https://civitai.com/models/3005883
- Civitai (Krea 2, v3410452): https://civitai.com/models/3005883?modelVersionId=3410452
- Civitai (MOSS Image, v3498629): https://civitai.com/models/3005883?modelVersionId=3498629
- Coleccion Krea2-MOSS-LoRA-Collection: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection
- LoRA relacionado (co-op cartoon): https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/2994348.md
- LoRA relacionado (split-screen puzzle): https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/2999875.md
- LoRA relacionado (visitor check): https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/2989539.md
- Serie games en la coleccion: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/series/games.md
- Serie co-op, puzzles y suspense: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/series/games-coop.md
