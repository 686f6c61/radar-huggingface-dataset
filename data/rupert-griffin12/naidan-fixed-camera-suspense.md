# Rupert-Griffin12/Naidan-Fixed-Camera-Suspense

## Resumen

Naidan-Fixed-Camera-Suspense es un LoRA de generación de imagen texto-a-imagen publicado por el usuario Rupert-Griffin12 (Naidan) bajo el identificador `fixedcamsuspense`. Está diseñado para inducir un estilo visual muy concreto: la estética de los juegos de supervivencia y misterio de cámara fija de finales de los años noventa (referencias declaradas a los primeros Resident Evil y Silent Hill), con cámara elevada en una esquina, figura humana de cuerpo entero pequeña en el encuadre y énfasis en haces de linterna, lámparas de pared, tuberías oxidadas y volantes de válvula.

El repositorio distribuye dos variantes del LoRA en formato de archivo único (`diffusion-single-file`): una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas en safetensors y compatibles con ComfyUI. El modelo es relevante para creadores de arte de videojuegos, ilustración de terror y contenidos de misterio cooperativo que necesiten reproducir de forma consistente un lenguaje de cámara y una atmósfera de época sin reentrenar un checkpoint completo.

El repositorio ocupa 0,4 GB, cuenta con 34 descargas y 1 like en el momento de la consulta, y se publicó el 29 de diciembre de 2026 con actualización el 31 de diciembre de 2026. La licencia es MITNC-1.0, una variante de MIT que excluye a Anthropic y a las partes relacionadas definidas en su sección 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión texto-a-imagen; no se especifica la arquitectura base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en safetensors para checkpoints fp8 y bf16 |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (variante de MIT con exclusiones de la sección 2) |
| Formato de pesos | safetensors (archivo único, `diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se acoplan a las capas de atención de un modelo de difusión base preentrenado. El autor no documenta la arquitectura del modelo base, el rango del adaptador, el número de pasos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste adicionales. La única información técnica explícita es el pipeline (`text-to-image`), la librería (`diffusion-single-file`) y las dos variantes compatibles con checkpoints concretos: Krea 2 y MOSS Image.

La model card documenta ajustes de inferencia observados en las imágenes de ejemplo, no hiperparámetros de entrenamiento. Para MOSS Image se recomienda un peso de LoRA entre 0,8 y 1,0, 35 pasos, CFG 3 y muestreador `er_sde` con programación `simple`, sobre el checkpoint `pornmasterMoss_mix_v2_bf16`. Para Krea 2 el ejemplo registra peso 0,85, 8 pasos, CFG 1, `Euler` y programación `simple`, con la advertencia de que esa muestra concreta carga otros LoRA adicionales y el peso indicado corresponde solo a este archivo. La frase de disparo es `fixedcamsuspense`, y la apertura de prompt sugerida para MOSS Image es `fixedcamsuspense, A late-1990s fixed-camera survival-mystery game screenshot shows`, seguida del lugar, la cámara fija y el personaje con el objeto que sostiene.

## Capacidades

- Generación de imagen texto-a-imagen con control de estilo: induce encuadre de cámara elevada y fija en una esquina, escala reducida de la figura humana y composición de plano general.
- Reproducción de ambientación de época (finales de los años noventa) en escenarios de interior oscuro: salas de calderas, mansiones antiguas, pasillos, laboratorios y patios.
- Énfasis en fuentes de luz puntuales y volumétricas: haces de linterna, lámparas de pared, contraste entre zonas iluminadas y penumbra.
- Detalle de props característicos del género: tuberías oxidadas, volantes de válvula y mobiliario industrial.
- Compatible con ComfyUI y con el ecosistema de archivos únicos de difusión.
- Soporte de prompts en chino y en inglés.
- Compatible con apilado de otros LoRA, según se documenta en la muestra de Krea 2 que carga adaptadores adicionales.
- No soporta tool calling, razonamiento multi-paso, agentes, visión, audio ni generación de texto.

## Casos de uso

- Arte conceptual para videojuegos de supervivencia: generación rápida de capturas falsas de juego con encuadre de cámara fija para presentar una dirección artística de terror de los noventa antes de producir assets reales.
- Ilustración de terror y misterio: creación de escenas de interior oscuro con haces de linterna para portadas, páginas de manual o material promocional de productos de suspense.
- Diseño de niveles y moodboards: producción de series coherentes de salas (calderas, pasillos, laboratorios) que mantienen un lenguaje de cámara común gracias al LoRA y a la frase de disparo `fixedcamsuspense`.
- Contenido para juegos cooperativos de misterio: generación de imágenes de escenarios para fichas de misión, tráilers estáticos o documentación de diseño, alineadas con la serie de trabajos relacionados del autor (cooperativo a dos jugadores, pantalla dividida y listas de verificación de visitantes).
- Narrativa visual y proyectos transmedia: ilustración de escenas de suspense por capítulos, manteniendo la estética de cámara fija a lo largo de toda la serie.
- Prototipado de assets en pipelines de ComfyUI: integración del LoRA en un flujo de trabajo automatizado que genere variantes de una misma escena cambiando solo el prompt de lugar y personaje, con pesos de LoRA entre 0,8 y 1,0.
- Referencia de estilo para dirección de arte: uso de las imágenes de ejemplo publicadas en Civitai como guía de encuadre y paleta para un equipo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; depende íntegramente del modelo base sobre el que se aplique el LoRA (Krea 2 o MOSS Image), no del adaptador en sí, que pesa 234,7 MB y 148,7 MB respectivamente.
- GPU recomendadas: no disponible; se requiere la GPU que exija el checkpoint base elegido. Las muestras del autor se ejecutaron con checkpoints en fp8 (`darkbeast5c_fp8`) y bf16 (`pornmasterMoss_mix_v2_bf16`).
- Cabe en GPU de consumo: no disponible; depende del checkpoint base.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` en el repositorio), y cualquier entorno de difusión que cargue safetensors de archivo único; compatibilidad con vLLM, llama.cpp, Ollama o TGI no aplica por ser un modelo de difusión.
- Latencia y throughput estimados: no disponible.
- Ajustes de inferencia documentados: MOSS Image con 35 pasos, CFG 3, `er_sde` y programación `simple`; Krea 2 con 8 pasos, CFG 1, `Euler` y programación `simple`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Fixed-Camera-Suspense | LoRA de estilo para Krea 2 y MOSS Image | no disponible | no aplica | sin benchmarks disponibles | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Cartoon-Two-Player-Co-op-Rescue | LoRA de estilo del mismo autor | no disponible | no aplica | sin benchmarks disponibles | no disponible | Hugging Face (repo enlazado en la model card) |
| Naidan-Co-op-Split-Screen-Puzzle | LoRA de estilo del mismo autor | no disponible | no aplica | sin benchmarks disponibles | no disponible | Hugging Face (repo enlazado en la model card) |
| Naidan-Visitor-Check-Male | LoRA de estilo del mismo autor | no disponible | no aplica | sin benchmarks disponibles | no disponible | Hugging Face (repo enlazado en la model card) |

No se dispone de datos de rendimiento ni de especificaciones comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de sesgo del modelo base y de los datos de entrenamiento del LoRA, que no se documentan; la estética emula un género y una época concretos y puede reproducir estereotipos visuales de los juegos de terror de los noventa.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de artefactos visuales propios de la difusión: anatomía de figuras pequeñas poco definida y geometría inconsistente en tuberías y estructuras.
- El peso de LoRA recomendado (0,8-1,0) puede saturar la estética y anular otros estilos apilados; con valores bajos el efecto de cámara fija se diluye.
- Los valores de inferencia documentados corresponden a checkpoints concretos y no son extrapolables a otros modelos base.
- La licencia MITNC-1.0 excluye explícitamente a Anthropic y a las partes relacionadas definidas en la sección 2; conviene revisar el texto completo antes de uso comercial. Los derechos de terceros y las licencias ascendentes aplicables se mantienen.
- Los prompts de ejemplo publicados corresponden a escenarios de suspense y terror con iluminación tenue, no a escenas diurnas o de exterior luminoso.
- El repositorio es de autor independiente, con 34 descargas y 1 like, por lo que no cuenta con validación de la comunidad ni soporte garantizado.
- La etiqueta de idioma solo cubre chino e inglés; no hay garantía de buen rendimiento con prompts en castellano.
- El tamaño reducido de las figuras puede degradar detalles faciales y producir manos deformes a resoluciones bajas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense
- Archivo Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense/resolve/main/fixedcamsuspense--v3410452.safetensors?download=true
- Archivo MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense/resolve/main/fixedcamsuspense_moss--v3498629.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense/blob/main/LICENSE
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3005883
- Serie de juegos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Serie cooperativa y suspense: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games/games-coop
- Versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3410452
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498629
- Listado original en Civitai: https://civitai.com/models/3005883
- Listado en Civitai, versión Krea 2: https://civitai.com/models/3005883?modelVersionId=3410452
- Listado en Civitai, versión MOSS Image: https://civitai.com/models/3005883?modelVersionId=3498629
- Muestra 01: https://civitai.com/images/150895398
- Muestra 02: https://civitai.com/images/145904838
- Muestra 03: https://civitai.com/images/150895402
- Muestra 04: https://civitai.com/images/145904847
- Muestra 05: https://civitai.com/images/150895407
- Colección Naidan Games: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Trabajo relacionado, cooperativo a dos jugadores: https://huggingface.co/Rupert-Griffin12/Naidan-Cartoon-Two-Player-Co-op-Rescue
- Trabajo relacionado, puzle a pantalla dividida: https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle
- Trabajo relacionado, lista de verificación: https://huggingface.co/Rupert-Griffin12/Naidan-Visitor-Check-Male
