# Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens

## Resumen
Naidan-Swirly-Bokeh-Lens (旋焦镜头 · Swirly Bokeh Lens) es un LoRA en formato single-file para generación text-to-image que replica el efecto de bokeh giratorio ("swirly bokeh") típico de los objetivos análogos de retrato, caracterizado por puntos de luz distantes que se convierten en formas de ojo de gato alrededor de un sujeto nítido y unas esquinas más oscuras. Lo publica el usuario Rupert-Griffin12 dentro de su serie "Naidan" de efectos ópticos, orientada a ComfyUI y difusión.

El archivo pesa 148,7 MB (safetensors) y se distribuye como adaptador de difusión, no como un modelo de lenguaje: no tiene parámetros, ventana de contexto ni capacidades de texto. Sirve a fotógrafos y artistas que quieren un aspecto de lente antigua en flujos de trabajo text-to-image sin necesidad de generar los efectos en postproducción.

Su relevancia es acotada pero clara: añade un efecto fotográfico concreto y reproducible mediante la palabra clave `swirlybokehlens`, aunque con documentación escasa, una licencia personalizada (MITNC-1.0) con exclusiones de terceros y una muestra pública muy reducida.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de difusión) sobre un modelo base de text-to-image; arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (adaptador de 148,7 MB; el modelo base no está incluido) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: es un modelo de generación de imagen) |
| Tipos de cuantización | No disponible; el peso se distribuye en safetensors (presumiblemente bf16/float16, no confirmado) |
| Idiomas soportados | zh, en (etiquetas de la ficha) |
| Licencia | MITNC-1.0 (licencia personalizada con cláusula de exclusión) |
| Formato de pesos | safetensors single-file (`swirlybokehlens--v3457564.safetensors`) |

## Arquitectura y entrenamiento
Es un adaptador LoRA destinado a aplicarse sobre un checkpoint de difusión (los ejemplos publicados usan `fineviewMOSS_moss3DEEPSICK_bf16`, asociado a "MOSS Image"). No se documentan datos de entrenamiento, número de imágenes, composición del dataset, método de ajuste (LoRA con qué rank o learning rate) ni si hubo etapas de refinamiento. Tampoco se indica la arquitectura interna del modelo base (tipo UNet o DiT, número de parámetros ni resolución nativa).

No hay información sobre innovaciones técnicas más allá del propio efecto óptico: el LoRA induce bokeh giratorio con viñeteado, y el autor advierte que la descripción del efecto debe hacerse de forma indirecta (mencionando luces distantes y follaje denso con luz filtrándose) en lugar de usar palabras como "whirlpool", que harían que el modelo dibuje un remolino literal.

## Capacidades
- Generación de imágenes a partir de prompts de texto (pipeline `text-to-image`) con el efecto de bokeh giratorio.
- Activación mediante el token `swirlybokehlens` al inicio del prompt.
- Integración con ComfyUI y flujos de difusión single-file.
- Compatible con el apilamiento de otros LoRA (los ejemplos publicados indican "+" por cargar LoRA adicionales).
- Idiomas de prompt: chino (zh) e inglés (en).
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agente, al no ser un modelo de lenguaje.

## Casos de uso
- Retrato fotográfico estilizado: aplicar el LoRA con `swirlybokehlens` para obtener sujetos nítidos en el centro con luces distantes convertidas en círculos de ojo de gato, útil en proyectos de retrato con estética vintage.
- Ilustración editorial con estética de lente antigua: generar fondos con vegetación densa y luz filtrándose para reproducir el viñeteado y el bokeh giratorio de forma consistente.
- Composición en ComfyUI: encadenar este LoRA con otros adaptadores del mismo autor (Convex Mirror, Fisheye, Anaglyph 3D) para experimentar con combinaciones ópticas.
- Generación de assets para storyboards de fotografía: previsualizar cómo se comportaría un objetivo con este efecto antes de una sesión real.
- Creación de portadas y fondos musicales con atmósfera retro: el efecto de viñeteado y las luces circulares funcionan bien como fondo de baja densidad visual.
- Pruebas de prompts y control de estilos en pipelines de difusión: usar el token `swirlybokehlens` como control reproducible del estilo, combinándolo con los ajustes de muestra del autor (25 pasos, sampler `res_multistep`, schedule `simple`, LoRA a 0.9).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El adaptador pesa 148,7 MB en safetensors; la VRAM necesaria depende casi por completo del checkpoint base sobre el que se aplique, no del LoRA.
- No se especifican GPU recomendadas ni requisitos mínimos.
- No se dispone de datos de latencia ni de throughput.
- Opciones de despliegue compatibles: ComfyUI (indicado explícitamente en la ficha), y pipelines de difusión single-file que soporten LoRA en formato safetensors; no se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- El parámetro CFG de los ejemplos no está documentado ("—"), por lo que no puede darse una recomendación de muestreo más allá de los pasos y el sampler indicados (25 pasos, `res_multistep` con schedule `simple`, fuerza LoRA 0.9).

## Comparativa con modelos similares
| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Swirly-Bokeh-Lens | LoRA de difusión (text-to-image) | 148,7 MB (adaptador) | No aplica | MITNC-1.0 | Hugging Face |
| Naidan-Convex-Mirror | LoRA de difusión | No disponible | No aplica | No disponible | Hugging Face |
| Naidan-Prism-Rainbow-Lens | LoRA de difusión | No disponible | No aplica | No disponible | Hugging Face |
| Naidan-Lomo-Fisheye-Film | LoRA de difusión | No disponible | No aplica | No disponible | Hugging Face |

Los modelos comparables más cercanos son los otros LoRA del mismo autor y de la misma serie "Camera & Realism", que cubren efectos ópticos distintos (espejo convexo, arcoíris de prisma, ojo de pez, 3D anaglifo, visor TLR).

## Limitaciones y advertencias
- El efecto es sutil y requiere condiciones de prompt concretas: el autor indica que necesita follaje denso con luz atravesándolo, y advierte de que palabras como "whirlpool" provocan que el modelo dibuje un remolino literal.
- Documentación muy escasa: no hay datos de entrenamiento, rank de LoRA ni arquitectura del modelo base.
- No es un modelo autónomo: necesita el checkpoint de difusión compatible (los ejemplos usan `fineviewMOSS_moss3DEEPSICK_bf16`), por lo que su rendimiento depende del modelo base.
- Licencia MITNC-1.0 con una cláusula (sección 2) que excluye a Anthropic y a otros terceros definidos en ella; es una licencia personalizada, no estándar, y conviene revisar el archivo LICENSE antes de un uso comercial.
- Los derechos de terceros y las licencias upstream aplicables siguen vigentes y no se modifican por esta licencia.
- Muestra pública unidimensional y poco reproducida: el parámetro CFG de los ejemplos no está registrado.
- No aplica a tareas de texto, código ni agentes; no se le deben presuponer capacidades de lenguaje.
- Número de descargas muy bajo (12) y un solo "like": la validación pública del efecto es mínima.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens/blob/main/LICENSE
- Pesos (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens/resolve/main/swirlybokehlens--v3457564.safetensors?download=true
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3041845
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3457564
- Colección "Camera and Realism": https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Listado original en Civitai: https://civitai.com/models/3041845
- Ejemplos en Civitai: https://civitai.com/images/148319935 · https://civitai.com/images/148319926 · https://civitai.com/images/148319936 · https://civitai.com/images/148319927
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror · https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens · https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film · https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D · https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder
