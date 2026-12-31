# Rupert-Griffin12/Naidan-Police-Lineup

## Resumen

Naidan-Police-Lineup es un LoRA de generación de imagen texto-a-imagen publicado por el usuario Rupert-Griffin12 dentro de su serie de escenas "Naidan". El adaptador está entrenado para reproducir una escena muy concreta: una sala de reconocimiento policial vista desde detrás de un cristal unidireccional, con una fila de personas sosteniendo carteles numerados frente a una pared con marcas de altura y un testigo en primer plano. Se distribuye en dos variantes de pesos en formato `safetensors`, una para el checkpoint Krea 2 y otra para MOSS Image, ambas con la palabra de activación `policelineup`.

El modelo resuelve un problema de nicho en pipelines de generación de imagen: conseguir composiciones coherentes de una escena forense con múltiples personajes, numeración legible y parámetros de iluminación fría sin tener que describir toda la puesta en escena en cada prompt. Es relevante precisamente por su especialización: los LoRA de escena reducen la deriva composicional de los modelos base y permiten fijar encuadre, atrezo y estilo con un único token de activación. El repositorio ocupa 0,4 GB y el adaptador individual pesa entre 148,7 MB y 234,7 MB.

Se trata de un adaptador de bajo rango, no de un modelo completo: hereda arquitectura, ventana de contexto y capacidades del checkpoint base sobre el que se aplica. La información disponible no detalla el rango, el número de pasos de entrenamiento ni el dataset utilizado, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen; arquitectura base no disponible |
| Parametros totales | No disponible (adaptador de 148,7 MB en la variante MOSS Image y 234,7 MB en la variante Krea 2, en safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors y se aplican sobre checkpoints en bf16 (los ejemplos usan `_bf16`) |
| Idiomas soportados | zh, en (idiomas de los prompts) |
| Licencia | MITNC-1.0 (etiquetada como `other`; la seccion 2 excluye a Anthropic y a las partes que define) |
| Formato de pesos | safetensors (single-file, libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atención y proyección de un modelo de difusión preentrenado. El repositorio incluye dos variantes independientes según el modelo base: `policelineup_krea2--v3483607.safetensors` (234,7 MB) para Krea 2 y `policelineup--v3451942.safetensors` (148,7 MB) para MOSS Image. Ambas se activan con la misma palabra clave, `policelineup`, y se usan en herramientas compatibles con LoRA, como ComfyUI.

No se han publicado en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, el rango del adaptador, la tasa de aprendizaje ni si hubo etapas de refinamiento. La model card documenta las configuraciones de inferencia de las muestras publicadas: para Krea 2, 8 pasos, CFG 1, sampler Euler con schedule simple y fuerza de LoRA 1; para MOSS Image, 25 pasos, sampler `res_multistep` con schedule simple y fuerza de LoRA 0,6. En ambos casos las muestras llevan otros LoRA superpuestos.

## Capacidades

- Generación de imagen texto-a-imagen de una escena concreta: sala de reconocimiento con cristal unidireccional, pared con líneas de altura, fila de personas con carteles numerados y testigo en primer plano.
- Composición multitudinaria controlada: la model card recomienda entre cuatro y cinco personas, cada una descrita con etnia, corte de pelo y un detalle distintivo.
- Renderizado de texto en imagen limitado: números de posición grandes en negro sobre la pared y repetidos en los carteles blancos, con instrucción explícita para suprimir cualquier otro texto.
- Control de iluminación y atrezo mediante prompt: luz fluorescente azul grisácea, cristal unidireccional y marcas de medición.
- Compatible con ComfyUI y con flujos que apilan varios LoRA (la fuerza del adaptador se ajusta por separado).
- Interfaz en chino e inglés en la documentación y en los prompts de ejemplo.
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades de audio o vídeo: es un adaptador de difusión estática.

## Casos de uso

- Ilustración editorial y documental: generar imágenes de recurso para artículos sobre procedimientos policiales, identificación de testigos o sistemas judiciales, con una puesta en escena coherente y reproducible mediante el token `policelineup`.
- Storyboard y previsualización audiovisual: fijar el plano de una secuencia de reconocimiento con encuadre desde detrás del cristal y un número de personajes determinado, antes de rodar o de generar los frames finales.
- Producción de novela gráfica y cómic: crear viñetas de una escena de comisaría manteniendo la continuidad de la pared con marcas de altura y la disposición de los sospechosos entre paneles, variando solo los rasgos de cada personaje en el prompt.
- Videojuegos narrativos e investigaciones interactivas: generar fondos y assets de una sala de reconocimiento para una escena jugable, aprovechando que el adaptador fija atrezo e iluminación y libera al artista de describirlos.
- Prototipado rápido de conceptos de escena: explorar variantes de vestuario, etnia y número de sospechosos con 8 pasos en Krea 2 (CFG 1), lo que permite iterar decenas de propuestas antes de refinar una en producción.
- Demostraciones y material formativo sobre sesgos en identificación policial: producir pares de imágenes que ilustren cómo se construye una rueda de reconocimiento, útil en docencia de criminología o derecho procesal.
- Integración en pipelines de generación por lotes en ComfyUI: encadenar el LoRA con otros adaptadores de la misma serie (Crime Scene, Interrogation Room, Prison) para mantener un estilo visual homogéneo en un conjunto de ilustraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de escena, no existen métricas estándar como MMLU o HumanEval; la model card solo aporta muestras visuales y los parámetros de inferencia con los que se generaron.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al ser un LoRA, el requisito real lo marca el checkpoint base (Krea 2 o MOSS Image) más el adaptador, que añade entre 148,7 MB y 234,7 MB de pesos; el checkpoint de ejemplo se ejecuta en bf16.
- GPU recomendadas: no disponible. Los modelos base de difusión de imagen de esta categoría suelen requerir GPU con al menos 16 GB de VRAM para inferencia en bf16, pero no hay datos confirmados para estos checkpoints en la información disponible.
- Cabe en GPU de consumo: no disponible; depende del checkpoint base, no del adaptador.
- Opciones de despliegue: ComfyUI (soportado explícitamente, según las etiquetas y la model card); el formato safetensors de archivo único es compatible con el cargador de LoRA de ComfyUI y con otros runners que acepten `diffusion-single-file`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Los únicos datos de inferencia publicados son los pasos y samplers: 8 pasos con Euler y schedule simple para la variante Krea 2, y 25 pasos con `res_multistep` para la variante MOSS Image.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del archivo | Contexto / base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Police-Lineup (Krea 2) | LoRA de escena | 234,7 MB | Checkpoint `darkbeast5C_K2T_bf16` | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Police-Lineup (MOSS Image) | LoRA de escena | 148,7 MB | Checkpoint `fineviewMOSS_moss3DEEPSICK_bf16` | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Crime-Scene | LoRA de escena, misma serie | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Interrogation-Room | LoRA de escena, misma serie | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Prison | LoRA de escena, misma serie | No disponible | No disponible | No disponible | Hugging Face |

Los modelos comparables más cercanos son los otros adaptadores de escena del mismo autor, todos ellos centrados en entornos policiales y judiciales. No se dispone de datos de rendimiento ni de parámetros de terceros en la información proporcionada para establecer una comparativa cuantitativa con LoRA equivalentes de otros autores.

## Limitaciones y advertencias

- Sesgo de escena: el adaptador está entrenado para un único tipo de composición; fuera de ese encuadre previsiblemente degradará la coherencia de la imagen.
- Texto en imagen: solo se contempla numeración grande en pared y carteles. Cualquier otro texto que aparezca probablemente será ilegible o incorrecto; la model card recomienda instruir explícitamente su supresión.
- Número de personajes: la documentación indica que funcionan mejor cuatro o cinco; con más figuras la fidelidad de rasgos y numeración puede degradarse.
- Riesgo de estereotipia: al describir etnia y rasgos en el prompt, el adaptador puede reproducir sesgos presentes en el checkpoint base y en el dataset original, algo especialmente sensible en una escena de identificación policial.
- Dependencia del modelo base: los pesos de cada variante solo son válidos para su checkpoint de referencia; aplicarlos sobre otro modelo base produce artefactos.
- Requiere apilamiento de LoRA en los ejemplos publicados: las muestras que documenta el autor llevan otros adaptadores cargados, por lo que la calidad observada no se reproduce con este archivo en solitario.
- Licencia MITNC-1.0: permite el uso del material original del autor, pero la sección 2 excluye a Anthropic y a las partes que la norma define; conviene revisar el texto completo antes de un uso comercial o corporativo.
- Derechos de terceros: el propio aviso indica que los derechos de terceros y las condiciones de los modelos base subyacentes siguen vigentes y no quedan cubiertos por esta licencia.
- Sin métricas objetivas: no hay evaluación cuantitativa de fidelidad, ni de sesgo, ni de calidad perceptual publicada.
- Comunidad reducida: 20 descargas y 1 like en el momento de la consulta; el soporte y la evolución del adaptador son inciertos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup/blob/main/SHA256SUMS.txt
- Variante Krea 2 (pesos): https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup/resolve/main/policelineup_krea2--v3483607.safetensors
- Variante MOSS Image (pesos): https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup/resolve/main/policelineup--v3451942.safetensors
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3037651
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Escenas de investigación: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-evidence
- Página original en Civitai: https://civitai.com/models/3037651
- Versión Krea 2 en Civitai: https://civitai.com/models/3037651?modelVersionId=3483607
- Versión MOSS Image en Civitai: https://civitai.com/models/3037651?modelVersionId=3451942
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Crime-Scene, https://huggingface.co/Rupert-Griffin12/Naidan-Interrogation-Room, https://huggingface.co/Rupert-Griffin12/Naidan-Prison
