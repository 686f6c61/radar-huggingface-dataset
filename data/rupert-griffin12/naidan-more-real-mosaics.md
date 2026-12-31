# Rupert-Griffin12/Naidan-More-Real-Mosaics

## Resumen

Naidan-More-Real-Mosaics es una colección de adaptadores LoRA para generación de imágenes de texto (text-to-image) orientados a sintetizar fotografías realistas con ediciones de privacidad superpuestas: parches de mosaico pixelado o barras negras opacas aplicadas sobre objetivos concretos de la escena. El autor es Rupert-Griffin12 (conocido en el ecosistema como Naidan), y los adaptadores están pensados para checkpoints de la familia Krea 2 y MOSS Image, con integración en ComfyUI mediante archivos LoRA de un solo fichero en formato safetensors.

Cada versión se distribuye por separado (234,7 MB para Krea 2 y 148,7 MB para MOSS Image) y se activa con la palabra clave `censoredconcept`, seguida de una descripción completa de la fotografía y de una frase adicional que especifica exactamente qué zona debe cubrir el mosaico. La relevancia actual es práctica: los generadores de imagen tienen dificultades para producir censuras plausibles y localizadas (mosaicos coherentes con la iluminación, bordes de la región, estilo de edición rápida en móvil), y estos LoRA cubren ese hueco con un condicionamiento textual explícito.

El repositorio es pequeño (0,4 GB), con 20 descargas y 1 like, y se publica bajo una licencia propia MITNC-1.0 que excluye a Anthropic y a las partes relacionadas que define su sección 2. No hay información sobre arquitectura interna, datos de entrenamiento ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión text-to-image; arquitectura base no disponible |
| Parametros totales | no disponible (tamaño de fichero: 234,7 MB en la versión Krea 2; 148,7 MB en la versión MOSS Image) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en precisión de entrenamiento del adaptador) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (licencia propia, "other" en Hugging Face) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del adaptador ni del modelo base más allá de su naturaleza LoRA. Los ficheros se cargan como LoRA sobre checkpoints de difusión: la versión Krea 2 se publica con el sufijo `v3498617` y la versión MOSS Image con `v3425878`, ambas dentro del pipeline `text-to-image` y con la etiqueta `diffusion-single-file` para su uso en ComfyUI.

No se han publicado datos de entrenamiento: ni número de imágenes, ni composición del dataset, ni si hubo ajuste por preferencias (RLHF/DPO) o destilación de pasos. Los ajustes de referencia registrados en la model card son 8 pasos, CFG 1, sampler Euler con schedule simple para Krea 2, y 50 pasos, CFG 3, Euler con schedule `sgm_uniform` para MOSS Image, lo que sugiere un adaptador compatible con modelos de pocos pasos en el caso de Krea 2.

## Capacidades

- Generación de imágenes fotorrealistas de estilo "foto casual de móvil", con horizonte ligeramente inclinado, luz natural y personas corrientes.
- Inserción controlada de un parche de mosaico pixelado grueso sobre un objetivo concreto de la escena (por ejemplo, un anillo de boda en una mano).
- Inserción controlada de una barra negra opaca sólida sobre la región indicada.
- Condicionamiento por dos frases: descripción completa de la foto primero, y región exacta a cubrir después.
- Palabra clave de activación: `censoredconcept`.
- Instrucciones en chino y en inglés; los ejemplos de la model card están redactados en ambos idiomas.
- Combinable con otros LoRA (el propio autor indica un LoRA adicional de 0,3 de intensidad en sus pruebas de Krea 2).
- No dispone de capacidades de visión, audio, tool calling ni agentes: es un adaptador de difusión, no un modelo de lenguaje.

## Casos de uso

- Edición de privacidad simulada en material editorial o didáctico: se pide una foto cotidiana y se indica que el mosaico cubra una zona concreta (matrícula, documento, rostro), útil para ilustrar normativas de protección de datos sin manipular imágenes reales de terceros.
- Prototipado de campañas sobre anonimización: equipos de producto pueden generar lotes de ejemplos consistentes con "edición rápida antes de publicar" para validar guías visuales antes de aplicarlas a fotografía real.
- Diseño de interfaces de edición: estudios de UX que necesitan pares de imágenes con y sin censura para evaluar cómo percibe el usuario un mosaico aplicado en el móvil.
- Producción de contenido recreativo con estética de instantánea: escenas costumbristas con un elemento tapado por barra negra, sin dependencias de aplicaciones ni marcas visibles.
- Creación de datasets sintéticos para detectores de mosaicos y barras negras: el LoRA permite generar positivos controlados donde se conoce la región exacta cubierta, útil para entrenar modelos de detección de censura automática.
- Flujos de trabajo en ComfyUI dentro de pipelines de imagen: al ser `diffusion-single-file`, se integra en grafos existentes como nodo LoRA con intensidad ajustable, combinable con controladores de composición del mismo autor.
- Exploración artística y de estilo: el autor lo enmarca en una serie de control ("构图与动作控制") junto a adaptadores de profundidad y oclusión, por lo que puede usarse para experimentar con coherencia entre texto, objeto y superposición gráfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el consumo vendrá determinado por el checkpoint base (Krea 2 o MOSS Image), cuyos requisitos no se detallan en la información proporcionada.
- Los ficheros del adaptador pesan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), por lo que el espacio en disco de los LoRA es reducido.
- GPU recomendadas: no disponible. En las pruebas registradas se emplean checkpoints `darkbeast5C_K2T_bf16` y `pornmasterMoss_v1`, en precisión bf16, lo que apunta a GPUs con capacidad para modelos de difusión en 16 bits, sin cifras publicadas.
- Cabe en GPU de consumo: la información no permite confirmarlo; depende del checkpoint base.
- Opciones de despliegue: ComfyUI (etiqueta explícita `comfyui`), carga como LoRA en el nodo correspondiente; también compatibles con otros frontends de difusión que lean safetensors, aunque no se documentan.
- Latencia y throughput: no disponible. Los parámetros de muestreo de ejemplo (8 pasos con Euler/simple en Krea 2; 50 pasos con Euler/sgm_uniform en MOSS Image) son el único dato que permite estimar coste relativo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-More-Real-Mosaics (Krea 2) | LoRA sobre Krea 2, 234,7 MB | no disponible | sin benchmarks publicados | mitnc-1.0 | Hugging Face y Civitai |
| Naidan-More-Real-Mosaics (MOSS Image) | LoRA sobre MOSS Image, 148,7 MB | no disponible | sin benchmarks publicados | mitnc-1.0 | Hugging Face y Civitai |
| Naidan-Layered-Scene-Control | LoRA de control de escena del mismo autor | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| Otros LoRA de censura o mosaico en Civitai | no disponible | no disponible | no disponible | no disponible | Civitai |

## Limitaciones y advertencias

- No hay benchmarks, métricas de fidelidad ni comparativas cuantitativas publicadas; cualquier evaluación debe hacerse con muestras propias.
- La información sobre el modelo base (Krea 2 y MOSS Image) no está incluida en el repositorio: rendimiento, sesgos y límites de contexto de imagen dependen de dichos checkpoints.
- La licencia MITNC-1.0 es una licencia propia con una cláusula (sección 2) que excluye a Anthropic y a las partes relacionadas que define. Debe leerse el texto completo antes de cualquier uso comercial; los derechos de terceros y las licencias upstream permanecen vigentes.
- El autor advierte de que su material original se rige por MITNC-1.0, pero que los derechos de terceros y las condiciones upstream no cambian.
- Idiomas de prompt limitados a chino e inglés; el rendimiento con prompts en castellano no está documentado.
- El contenido generado en los ejemplos de la model card emplea checkpoints de estética y temática para adultos (por ejemplo, `pornmasterMoss_v1`); el autor no ofrece filtros ni directrices de uso responsable más allá de los términos de la licencia.
- Los ajustes de muestreo (pasos, CFG, sampler) varían por versión y están documentados solo para un ejemplo por versión; con otros valores el comportamiento puede degradarse.
- La palabra clave `censoredconcept` es obligatoria según la model card: sin ella el adaptador probablemente no active el patrón de mosaico o barra.
- Riesgo de artefactos en la delimitación del parche (bordes, continuidad de textura, coherencia con la luz) no cuantificado en la información disponible.
- Repositorio con pocas descargas (20) y un único "like": no hay evidencia de comunidad ni de mantenimiento a largo plazo, más allá de la actualización del 31 de diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-More-Real-Mosaics
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-More-Real-Mosaics/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-More-Real-Mosaics/blob/main/SHA256SUMS.txt
- Descarga versión Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-More-Real-Mosaics/resolve/main/censoredconcept_krea2--v3498617.safetensors
- Descarga versión MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-More-Real-Mosaics/resolve/main/censoredconcept--v3425878.safetensors
- Portafolio y guía del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3017679
- Listado original en Civitai: https://civitai.com/models/3017679
- Versión Krea 2 en Civitai: https://civitai.com/models/3017679?modelVersionId=3498617
- Versión MOSS Image en Civitai: https://civitai.com/models/3017679?modelVersionId=3425878
- Imagen de ejemplo (Civitai): https://civitai.com/images/150894880
- Colección HF del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-01-control-6b339c729519529e9c0f7685
- Trabajo relacionado (Layered Scene Control): https://huggingface.co/Rupert-Griffin12/Naidan-Layered-Scene-Control
- Página de profundidad y oclusión de la serie: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control/control-depth
