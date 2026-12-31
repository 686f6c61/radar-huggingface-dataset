# Rupert-Griffin12/Naidan-Olive-Cinema-Grade

## Resumen

Naidan Olive Cinema Grade (橄榄绿电影色) es un LoRA de estilo visual y etalonaje de color distribuido en formato `diffusion-single-file` para generación de imagen texto-a-imagen. Lo publica el autor Rupert-Griffin12 dentro de su colección artística «Naidan» y está pensado para su uso en ComfyUI sobre los checkpoints Krea 2 y MOSS Image. Resuelve un problema muy concreto de dirección de arte y postproducción: imponer un grado de color de cine con dominantes verde oliva y gris, luces prácticas cálidas (sodio, fluorescentes), sombras casi negras y grano suave en planos de formato cinematográfico ancho.

El recurso es un adaptador de bajo rango, no un modelo base: el repositorio ocupa 0,4 GB y contiene dos variantes en safetensors, una de 234,7 MB para Krea 2 y otra de 148,7 MB para MOSS Image. Se activa mediante la palabra de disparo `olivecinemastyle`, y el autor documenta pesos de LoRA de 0,5 y 1 según el caso, con ajustes de muestreo muy específicos (8 pasos con CFG 1 en Krea 2; 25 pasos con `res_multistep` en MOSS Image).

Su relevancia ahora es acotada pero real: es un ejemplo de adaptador de estilo de autor publicado bajo una licencia propia (MITNC-1.0) con exclusiones explícitas de uso para Anthropic y partes relacionadas, lo que obliga a revisar términos antes de integrarlo en un pipeline comercial. El modelo tiene 19 descargas y 1 me gusta, por lo que se trata de un artefacto de nicho, recién creado (29 de diciembre de 2026) y de escasa validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión texto-a-imagen; no se especifica la arquitectura del modelo base |
| Parametros totales | No disponible (se distribuye como pesos de LoRA; el rango y el número de parámetros del adaptador no se declaran) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; se publican pesos en safetensors (precisión no declarada) |
| Idiomas soportados | Chino (zh) e inglés (en) en las indicaciones de texto (prompts) |
| Licencia | MITNC-1.0 (licencia propia, «other» en Hugging Face), con exclusión explícita de Anthropic y partes relacionadas en la sección 2 |
| Formato de pesos | Safetensors en archivo único (`diffusion-single-file`): `olivecinemastyle_krea2--v3479066.safetensors` (234,7 MB) y `olivecinemastyle--v3448264.safetensors` (148,7 MB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de estilo: un conjunto de matrices de bajo rango que se inyectan en las capas de atención de un modelo de difusión base concreto. El repositorio no documenta el rango, el número de módulos objetivo ni la arquitectura exacta del backbone, por lo que no se dispone de esos datos. Se ofrecen dos adaptadores independientes, uno alineado con Krea 2 (versión 3479066 en Civitai) y otro con MOSS Image (versión 3448264), lo que confirma que el estilo se ha ajustado por separado para cada checkpoint y no es transferible sin más entre ellos.

Tampoco se publican datos de entrenamiento: no se indica el número de imágenes del conjunto, su procedencia, ni si hubo anotación de color o extracción de paletas. La model card sí describe con precisión la receta de inferencia observada en las imágenes de muestra: para Krea 2, 8 pasos, CFG 1 y muestreador Euler con planificador `simple`, con una fuerza de LoRA de 1 y otros LoRA superpuestos; para MOSS Image, 25 pasos, `res_multistep` con planificador `simple`, fuerza de 0,5 y otros LoRA superpuestos. No hay innovaciones técnicas documentadas (sin decodificación especulativa ni atención lineal; no aplica a este tipo de modelo).

## Capacidades

- Generación de imagen texto-a-imagen con estética cinematográfica de color verde oliva y gris en sombras.
- Aplicación de gradación fílmica: dominantes oliva, luces de sodio y fluorescentes pálidas, negros profundos y grano suave.
- Control de encuadre cinematográfico ancho y composición de planos nocturnos urbanos.
- Activación mediante la palabra de disparo `olivecinemastyle`.
- Compatible con ComfyUI y con el cargador de LoRA de otros backends que acepten safetensors de difusión.
- Combinable con otros LoRA (los ejemplos publicados los superponen), con intensidades documentadas de 0,5 y 1.
- Redacción de indicaciones en chino e inglés.

## Casos de uso

- Dirección de arte para cortometraje o videoclip: usar `olivecinemastyle` con fuerza 0,5 y nombrar una única luz práctica (lámpara de sodio, aplique de pared, luz de frigorífico) para generar fotogramas de referencia o storyboards con un grado de color coherente antes del rodaje.
- Exploración de paleta en preproducción: generar variantes de una misma escena con distintos puntos de luz prácticos para decidir la iluminación y la corrección de color final sin rodar pruebas.
- Moodboards para publicidad de temporada: crear series de planos nocturnos urbanos con dominante oliva para propuestas de campaña, ajustando fuerza del LoRA entre 0,5 y 1 según el grado deseado.
- Fondos y key art para editoriales o portadas musicales: aprovechar el grano suave y el formato ancho para piezas gráficas que imiten fotografía de cine sin licenciar material con derechos.
- Texturizado de escenas para previsualización en producción audiovisual (previs 3D): tomar renders de bloqueo y aplicar el estilo como capa de referencia para discutir la lookdev del proyecto.
- Generación de material para datasets de investigación en imagen: crear conjuntos de imágenes etiquetadas con un grado de color consistente para estudiar loRA, control estilístico o evaluación de atributos de color, en entornos no restringidos por la licencia.
- Prototipado de interfaz en ComfyUI: integrar el LoRA en flujos de trabajo con otros adaptadores (los ejemplos publicados combinan varios) para pipelines de generación por lotes con estética fija de marca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP Score, comparativas automáticas) ni evaluaciones humanas más allá de los ejemplos visuales publicados en Civitai y en el portafolio del autor.

## Requisitos de hardware

- VRAM para el adaptador: el LoRA pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); la VRAM real la determina el checkpoint base sobre el que se aplique, no el adaptador.
- VRAM para el modelo base: no disponible; no se declaran dimensiones ni cuantizaciones de Krea 2 ni de MOSS Image en este repositorio.
- GPU recomendadas: no disponible. Los ejemplos publicados usan checkpoints `bf16` (`darkbeast5C_K2T_bf16` y `fineviewMOSS_moss3DEEPSICK_bf16`), lo que sugiere inferencia en GPU con precisión de 16 bits; no se especifica el hardware empleado.
- Compatibilidad con GPU de consumo: no confirmada. Los nombres de checkpoint en bf16 indican requisitos propios de modelos de difusión de gran tamaño, habituales en GPU de 16-24 GB o superiores, pero no hay datos verificables en la información disponible.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` y librería `diffusion-single-file`); cualquier backend que cargue LoRA en safetensors sobre Krea 2 o MOSS Image.
- Latencia y throughput: no disponibles. Los ajustes de pasos documentados (8 pasos en Krea 2 y 25 en MOSS Image) son el único indicador de coste relativo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan Olive Cinema Grade | LoRA de estilo, verde oliva | 234,7 MB / 148,7 MB | zh, en | MITNC-1.0 (excluye Anthropic) | Hugging Face y Civitai |
| Naidan 90s Hong Kong Film Still | LoRA de estilo, cine hongkonés | No disponible | No disponible | No disponible | Hugging Face |
| Naidan Hollywood Technicolor Glamour Three-Strip Color | LoRA de estilo, Technicolor | No disponible | No disponible | No disponible | Hugging Face |
| Naidan Chinese Cinema 1960s–70s | LoRA de estilo, cine chino | No disponible | No disponible | No disponible | Hugging Face |

Los tres comparables pertenecen al mismo autor y a la misma colección de estilos cinematográficos, por lo que se diferencian por el grado de color y la estética objetivo más que por capacidades técnicas. No se dispone de datos de parámetros ni de rendimiento de los cuatro más allá de los tamaños de archivo de este repositorio.

## Limitaciones y advertencias

- Sesgo estilístico fuerte: el LoRA impone una paleta concreta; aplicado con fuerza alta puede desplazar el color de todo el plano y reducir el realismo de la iluminación. El autor recomienda partir de 0,5.
- Riesgo de alucinación tipográfica: la model card advierte explícitamente de que, si se pide texto dentro de la imagen, el modelo puede escribirlo mal o incluso deletrear la palabra de disparo. Conviene evitar rótulos en la escena.
- Indicaciones en inglés y chino: no se documenta el comportamiento con otros idiomas ni con instrucciones en castellano.
- Dependencia del checkpoint base: los dos adaptadores están ajustados por separado para Krea 2 y MOSS Image; usarlos con otros modelos base puede degradar el resultado.
- Licencia no estándar: MITNC-1.0 no es una licencia permisiva al uso; la sección 2 excluye a Anthropic y a otras partes que la propia licencia define. Debe revisarse el texto completo antes de cualquier uso comercial o en productos de terceros, y los derechos de terceros sobre el material subyacente no quedan cubiertos.
- Ausencia de documentación de entrenamiento: no se declara el dataset, lo que impide evaluar sesgos de origen o posibles problemas de derechos sobre las imágenes de referencia.
- Identificador de modelo de autor particular: el repositorio no procede de un laboratorio establecido, tiene 19 descargas y 1 me gusta, y puede desaparecer o cambiar sin aviso. Conviene archivar copia de los safetensors y verificar los hashes publicados en `SHA256SUMS.txt`.
- Sin garantías de producción: no hay métricas de calidad ni pruebas de estabilidad publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Olive-Cinema-Grade
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Olive-Cinema-Grade/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Olive-Cinema-Grade/blob/main/SHA256SUMS.txt
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Olive-Cinema-Grade/resolve/main/olivecinemastyle_krea2--v3479066.safetensors
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Olive-Cinema-Grade/resolve/main/olivecinemastyle--v3448264.safetensors
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3034837
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Cine y etalonaje: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-cinema
- Versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3479066
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3448264
- Ficha original en Civitai: https://civitai.com/models/3034837
- Ejemplos en Civitai: https://civitai.com/images/149491102 , https://civitai.com/images/149491100 , https://civitai.com/images/149491098 , https://civitai.com/images/147785779 , https://civitai.com/images/147785775
- Colección Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still , https://huggingface.co/Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color , https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s , https://huggingface.co/Rupert-Griffin12/Naidan-Ancient-Cinema
