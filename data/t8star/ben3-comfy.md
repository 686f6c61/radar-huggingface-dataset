# t8star/BEN3-Comfy

## Resumen

BEN3-Comfy es una conversión a formato `safetensors` del generador de máscaras de primer plano BEN3 desarrollado por PramaLLC, publicada por el usuario t8star. No se trata de un modelo de lenguaje ni de un modelo generativo de imagen completo, sino de un modelo de segmentación de imagen especializado en la eliminación de fondos (background removal), empaquetado específicamente para su uso dentro de ComfyUI. El repositorio contiene un único archivo de pesos (`ben3.safetensors`) de aproximadamente 0,5 GB.

La relevancia de esta ficha es acotada: el modelo resuelve una tarea concreta de visión por computador (generar máscaras de primer plano de alta calidad) y su interés radica en la integración con el ecosistema ComfyUI mediante un nodo dedicado (`ben3-t8`), lo que permite incorporar eliminación de fondos en flujos de trabajo de generación de imagen y vídeo. La conversión se declara como sin pérdida (lossless), con los 371 tensores verificados frente al checkpoint original y preservando dtypes y valores.

No se dispone de información sobre la arquitectura interna, el número de parámetros, la longitud de contexto (no aplica) ni los datos de entrenamiento en la información proporcionada. La model card se limita a documentar el proceso de conversión, la procedencia de los pesos y las instrucciones de uso en ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible (repo de 0,5 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (pesos en safetensors con dtypes originales preservados) |
| Idiomas soportados | no disponible (no aplica; tarea de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (conversión sin pérdida desde `ben3.pth`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo BEN3 original en la documentación proporcionada. La model card de esta conversión no describe la topología de red, el número de parámetros ni la naturaleza del codificador/decodificador empleado. Se sabe únicamente que el checkpoint original consta de 371 tensores y que la tarea declarada es la generación de máscaras de primer plano (`image-segmentation`, `background-removal`).

Tampoco se documentan los datos de entrenamiento, el número de tokens o imágenes, ni si se emplearon técnicas de ajuste fino supervisado o preferencias. La única información técnica verificable es el proceso de conversión: se partió del checkpoint `ben3.pth` del repositorio `PramaLLC/BEN3` (commit `7b3e49e`) y se generó `ben3.safetensors` preservando dtypes y valores, con verificación de los 371 tensores y un hash SHA-256 publicado para comprobar la integridad del archivo.

## Capacidades

- Generación de máscaras de primer plano (foreground masks) a partir de imágenes, orientada a la eliminación de fondos.
- Segmentación de imagen con salida de máscara utilizable para composición y recorte.
- Integración nativa con ComfyUI mediante el nodo `ben3-t8`, con nodos `Load BEN3 Model (T8)`, `Remove Background` y `Save BEN3 Transparent Video (T8)`.
- Soporte de procesamiento de vídeo con salida WebM transparente a través del nodo de guardado específico.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo (no aplican a esta tarea).
- No se documentan modos especiales como thinking mode, visión general o audio.

## Casos de uso

- Eliminación de fondos en lote para catálogos de producto: el modelo genera máscaras de primer plano que se pueden aplicar sobre imágenes de e-commerce para obtener recortes con fondo transparente, integrándose en un flujo de ComfyUI automatizado.
- Postproducción de vídeo con transparencia: mediante `Save BEN3 Transparent Video (T8)` se pueden generar WebM con canal alfa para composición en editores o pipelines de streaming.
- Preprocesado para generación de imagen: usar la máscara de primer plano como entrada para inpainting o composición en flujos de Stable Diffusion dentro de ComfyUI, aislando el sujeto antes de regenerar el fondo.
- Creación de avatares y retratos: recorte automático de sujetos para su uso en plantillas, thumbnails o materiales de marketing sin intervención manual.
- Automatización de flujos de diseño gráfico: integración del nodo en grafos de ComfyUI que procesen lotes de imágenes y apliquen recortes consistentes antes de otras etapas (upscaling, estilización).
- Prototipado rápido de herramientas de recorte: al estar bajo licencia MIT y disponible como safetensors, permite incorporar la segmentación en prototipos y demos internas sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el tamaño del repo (0,5 GB) sugiere un modelo relativamente ligero, pero no se confirma el consumo en VRAM.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint es plausible que funcione en GPU de consumo, pero no se aporta confirmación.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el despliegue documentado es vía ComfyUI, que típicamente admite GPU consumer.
- Opciones de despliegue: ComfyUI (versión 0.47.0 o superior) con el nodo `ben3-t8` instalado desde ComfyUI Manager o el registro de Comfy. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras soluciones de eliminación de fondos (por ejemplo, REMBG, BiRefNet u otros segmentadores), ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- La información técnica es muy escasa: no se documentan arquitectura, parámetros, datos de entrenamiento ni métricas de calidad, lo que dificulta evaluar su idoneidad frente a alternativas.
- Al ser una conversión de pesos y no un modelo entrenado por el publicador, cualquier limitación del BEN3 original se hereda; conviene consultar la model card upstream para términos de terceros.
- Riesgo de errores en bordes finos, pelo, transparencias y objetos semitransparentes: no se documenta el comportamiento en estos casos, por lo que debe validarse empíricamente antes de usarlo en producción.
- No se documentan sesgos; al tratarse de segmentación, los posibles sesgos dependerían de la distribución del dataset de entrenamiento original, no descrito.
- Licencia MIT: permite uso comercial, pero la model card remite a los términos de terceros del modelo upstream, que deben revisarse.
- Dependencia del ecosistema ComfyUI: el uso documentado está ligado a la versión 0.47.0 o superior y al nodo `ben3-t8`; fuera de ese entorno no se detalla el procedimiento de carga.
- Verificar la integridad del archivo mediante el SHA-256 publicado antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t8star/BEN3-Comfy
- Modelo base (BEN3): https://huggingface.co/PramaLLC/BEN3
- Checkpoint original: https://huggingface.co/PramaLLC/BEN3/blob/7b3e49e2b12e5ea3fc18ca52a410dc9fe3e9f538/ben3.pth
- Registro del nodo en Comfy: https://registry.comfy.org/publishers/t8star/nodes/ben3-t8
- Repositorio GitHub y workflows: https://github.com/T8mars/Comfyui-BEN3-T8
- Bilibili del autor: https://space.bilibili.com/385085361
- YouTube del autor: https://www.youtube.com/@T8star-Aix/
- Civitai del autor: https://civitai.com/user/T8star
