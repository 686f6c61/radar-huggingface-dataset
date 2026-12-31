# Rupert-Griffin12/Naidan-Cross-Process-Film

## Resumen

Naidan-Cross-Process-Film es un LoRA de estilo visual para generacion de imagenes por difusion, publicado por el usuario Rupert-Griffin12 dentro de su coleccion artistico "Naidan". No es un modelo base: es un adaptador que se carga sobre checkpoints de imagen como Krea 2 o MOSS Image para replicar el aspecto del revelado cruzado (cross-process) de pelicula de los anos 90, con altas luces y tonos de piel amarillo-verdosos, sombras cian y grano grueso.

El adaptador se distribuye en formato diffusion-single-file (.safetensors), con dos versiones especificas segun el checkpoint destino: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con la palabra clave `crossprocessfilm`. El repositorio ocupa 0,4 GB en total e incluye sumas SHA-256 y enlaces a las fichas originales en Civitai.

Su relevancia es acotada pero concreta: permite a creadores y estudios incorporar un grading fotografico coherente y reutilizable a pipelines de ComfyUI o a generadores basados en difusion, con licencia MITNC-1.0 (variante de MIT que excluye a Anthropic y partes relacionadas en su seccion 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (checkpoints Krea 2 y MOSS Image) |
| Parametros totales | no disponible (adaptador; tamano de fichero 234,7 MB en Krea 2 y 148,7 MB en MOSS Image) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se aplica sobre checkpoints bf16) |
| Idiomas soportados | zh, en (prompts) |
| Licencia | MITNC-1.0 (variante de MIT con exclusion de Anthropic en la seccion 2) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) aplicado sobre modelos de difusion de imagen en el espacio latente, en concreto sobre dos checkpoints: `darkbeast5C_K2T_bf16` (familia Krea 2) y `fineviewMOSS_moss3DEEPSICK_bf16` (familia MOSS Image). El adaptador modifica el comportamiento cromatico y de textura de la generacion para imponer un grading de revelado cruzado: luces y piel desplazadas hacia amarillo-verde, sombras hacia cian, grano grueso y contraste propio de revista de los anos 90.

Los datos de entrenamiento (conjunto de imagenes, numero de pasos, hiperparametros) no estan publicados en la model card. La unica informacion disponible sobre el entrenamiento se deriva de las recetas de inferencia registradas en los ejemplos: con Krea 2 se sugiere LoRA en peso 1, 8 pasos, CFG 1 y sampler Euler con schedule simple; con MOSS Image se usa peso 0,6, 25 pasos y sampler `res_multistep` con schedule simple. En ambos casos los ejemplos publicados llevan ademas otros LoRA cargados.

## Capacidades

- Aplicacion de un grading de revelado cruzado de pelicula a imagenes generadas por difusion: altas luces y piel amarillo-verdo­sas, sombras cian, grano grueso.
- Compatible con prompts en chino e ingles.
- Integracion directa en ComfyUI y en pipelines que carguen LoRA en formato single-file.
- Dos compilaciones especificas por checkpoint (Krea 2 y MOSS Image), con pesos y recetas de inferencia distintos.
- Se activa mediante la palabra clave `crossprocessfilm`.
- No incorpora capacidades de texto, razonamiento, codice ni multimodalidad: es un adaptador estilistico de imagen.

## Casos de uso

- Produccion editorial de fotografia de moda o reportaje: aplicar `crossprocessfilm` sobre generaciones base para obtener un look de revista de los anos 90 coherente en toda una serie, con luces amarillo-verdosas y sombras cian.
- Prototipado de direccion de arte en publicidad: generar variantes de una campana escenificada en piscinas, playas o carreteras (escenarios que la ficha del autor destaca como los que mejor funcionan) y comparar grading sin reentrenar.
- Diseno de portadas de album y carteleria musical: usar el LoRA con Krea 2 y 8 pasos para iterar rapidamente una estetica de pelicula caducada.
- Integracion en ComfyUI para estudios pequenos: cargar el LoRA sobre un checkpoint comun y automatizar galerias tematicas con prompts mixtos zh/en.
- Generacion de imagenes de fondo para videojuegos o producciones audiovisuales ambientadas en los 90: incorporar el grano y la deriva de color del revelado cruzado directamente en la generacion en lugar de en postproduccion.
- Presets estilisticos para plataformas de generacion de imagenes: empaquetar el LoRA como opcion de "film stock" seleccionable por el usuario final, con ajuste de peso (0,6–1) segun el checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa entre 148,7 MB y 234,7 MB, pero la VRAM real la determina el checkpoint base elegido (Krea 2 o MOSS Image), no el LoRA.
- VRAM estimada para inferencia: no disponible; depende del checkpoint de difusion sobre el que se cargue y de la resolucion de salida.
- GPU recomendadas: no disponible en la informacion proporcionada; por el rango propio de los modelos de difusion de imagen en bf16, encajan en GPUs de gama alta tipo RTX 4090 o superiores, pero actualmente es una estimacion sin respaldo en la ficha.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (mencionado explicitamente), y cualquier runtime que soporte LoRA en safetensors (por ejemplo, la familia de herramientas que usa single-file). vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La receta Krea 2 usa 8 pasos con Euler y CFG 1, lo que apunta a inferencia rapida; la de MOSS Image usa 25 pasos con `res_multistep`.

## Comparativa con modelos similares

| Modelo | Tipo | Checkpoint destino | Peso del fichero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Cross-Process-Film | LoRA de estilo | Krea 2 / MOSS Image | 234,7 MB / 148,7 MB | MITNC-1.0 | HF y Civitai |
| Naidan-Golden-Fujifilm | LoRA de estilo | no disponible | no disponible | MITNC-1.0 (presumiblemente, misma serie) | HF |
| Naidan-Faded-Cool-Film | LoRA de estilo | no disponible | no disponible | MITNC-1.0 (presumiblemente, misma serie) | HF |
| Naidan-Pink-Infrared-Film | LoRA de estilo | no disponible | no disponible | MITNC-1.0 (presumiblemente, misma serie) | HF |

Los comparables mas directos son los otros LoRA de la serie Naidan del mismo autor, que cubren otras emulsiones y temperaturas de color (Fujifilm dorado, pelicula fria desaturada, infrarrojo rosa, negativo de finales de los 80, flash directo). No hay datos publicos de rendimiento comparado entre ellos en la informacion disponible.

## Limitaciones y advertencias

- Al ser un LoRA, su calidad y comportamientos dependen criticamente del checkpoint base; esta publicado para Krea 2 y MOSS Image, y no hay datos de uso con otros modelos.
- La model card advierte solo de forma cualitativa: afecta al grading de toda la imagen, asi que cualquier sujeto vale, pero piscinas, playas y carreteras funcionan mejor. Es un sesgo estetico del autor, no medido.
- Riesgo de artefactos y de conflicto con otros LoRA: los ejemplos publicados combinan este adaptador con otros LoRA y ajustan el peso (1 en Krea 2, 0,6 en MOSS Image); usar pesos altos sobre checkpoints no probados puede degradar la imagen.
- Licencia MITNC-1.0: es una variante de MIT pero su seccion 2 excluye a Anthropic y a las partes relacionadas que define; si el uso comercial involucra a esas entidades, revisar la licencia completa antes de desplegar.
- Los derechos de terceros y las condiciones de los modelos base (Krea 2, MOSS Image) siguen vigentes; el LoRA no los relicencia.
- La palabra clave y el uso de puntuacion deben seguir la receta del ejemplo (`crossprocessfilm,`).
- Repositorio de autor individual con muy poca traccion (18 descargas, 1 like): no hay garantia de mantenimiento, y la documentacion tecnica de entrenamiento no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Cross-Process-Film
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Cross-Process-Film/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Cross-Process-Film/blob/main/SHA256SUMS.txt
- Ficha original en Civitai: https://civitai.com/models/3039380
- Version Krea 2 en Civitai: https://civitai.com/models/3039380?modelVersionId=3465872
- Version MOSS Image en Civitai: https://civitai.com/models/3039380?modelVersionId=3454251
- Portfolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3039380
- Coleccion HF de la serie: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Relacionados: Naidan-Golden-Fujifilm (https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm), Naidan-Faded-Cool-Film (https://huggingface.co/Rupert-Griffin12/Naidan-Faded-Cool-Film), Naidan-Pink-Infrared-Film (https://huggingface.co/Rupert-Griffin12/Naidan-Pink-Infrared-Film), Naidan-Boomtown-Film-Late-80s-Color-Negative (https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative), Naidan-Direct-Flash-Film (https://huggingface.co/Rupert-Griffin12/Naidan-Direct-Flash-Film)
