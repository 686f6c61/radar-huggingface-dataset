# OpenBlock-Team/Nyvex-PixelMaker-1.2

## Resumen

Nyvex PixelMaker 1.2 es un modelo de generacion texto-a-imagen desarrollado por OpenBlock-Team, especializado en la generacion de texturas pixeradas de estilo Minecraft de 16x16 pixeles en formato RGBA. Se trata de un modelo muy compacto (38,6 millones de parametros) basado en una arquitectura DiT (Diffusion Transformer) con entrenamiento por flow matching, entrenado desde cero sobre dos conjuntos de datos de texturas de Minecraft con modificaciones (mods).

El modelo resuelve un nicho muy concreto: crear texturas de items y bloques compatibles con el estilo visual de Minecraft a partir de una descripcion textual, algo que los generadores de imagenes generalistas no consiguen con la fidelidad pixelada y la paleta limitada que exige este tipo de arte. Su relevancia radica en que un modelo de menos de 40M de parametros puede ejecutarse en hardware muy modesto, e incluso en CPU, lo que lo hace accesible para herramientas de modding, generacion procedural de contenido y pipelines de creacion de recursos.

La versión 1.2 corresponde a un checkpoint final entrenado hasta el paso 131.700, con pesos EMA y compatibilidad directa con el sampler del Space Nyvex PixelMaker (50 pasos, classifier-free guidance de 3.0 y embeddings de texto de MiniLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con flow matching |
| Parametros totales | 38,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; usa embeddings de MiniLM como condicionamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en precision completa en `.pt`; cuantizacion no documentada) |
| Idiomas soportados | en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`final.pt`, diccionario con `config`, `model` y `step`) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 38,6 millones de parametros con dimension oculta de 512, profundidad de 12 bloques y 8 cabezas de atencion. Utiliza formulacion de flow matching en lugar de difusion clasica, y el condicionamiento textual se realiza mediante embeddings de MiniLM, lo que permite prompts en ingles con un codificador de texto ligero y facil de desplegar junto al modelo. Los pesos publicados son pesos EMA (media movil exponencial) del entrenamiento.

El entrenamiento se realizo desde cero sobre la union de dos datasets: `NathMen12/16xModdedMinecraft-TextToImage-v2` y `NathMen12/16xModdedMinecraft-TextToImage`. Tras aplicar filtrado de calidad y un limite por caption, el conjunto final contiene 1.348.629 texturas RGBA unicas, deduplicadas por pixeles decodificados. El checkpoint recomendado, `final.pt`, procede de `pixelmaker-1.2-epoch25.pt` en el paso 131.700. Se ofrecen ademas checkpoints intermedios de las epocas 15, 20 y 23 en el mismo formato y compatibles con el mismo sampler.

## Capacidades

- Generacion de texturas de 16x16 pixeles con canal alfa (RGBA) a partir de un prompt en ingles.
- Especializacion en items y bloques de estilo Minecraft, incluyendo contenido de mods.
- Salida directamente en formato de textura pixelada con paleta reducida, adecuada para su uso en el juego sin reescalado.
- Condicionamiento textual mediante embeddings de MiniLM, integrable con el sampler del Space de Nyvex PixelMaker.
- Generacion por flow matching con classifier-free guidance configurable (valor recomendado 3.0) y 50 pasos de muestreo.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modos de razonamiento extendido.
- Multilingue limitado: solo ingles.

## Casos de uso

- Generacion de recursos para mods de Minecraft: un modder puede describir en un prompt el item o bloque deseado y obtener una textura 16x16 RGBA usable directamente en el pack de recursos, ahorrando trabajo de pixel art manual.
- Creacion procedural de packs de texturas tematicos: generar lotes de texturas variando el prompt (por ejemplo, distintas variantes de minerales o herramientas) para construir packs completos de forma asistida.
- Herramientas de prototipado rapido en estudios indie: obtener texturas de estilo Minecraft en segundos para validar direcciones artisticas antes de encargar arte final.
- Integracion en interfaces web o Spaces de generacion de contenido para comunidades de jugadores: el tamano reducido (repo de 0,6 GB) permite desplegar el modelo con costes de inferencia minimos.
- Generacion de conjuntos de datos sinteticos de pixel art 16x16: usar el modelo para aumentar datasets de entrenamiento de clasificadores o detectores de texturas por tipo de item.
- Educacion y divulgacion sobre modelos generativos: un DiT de 38,6M ejecutable en GPU de consumo o incluso CPU sirve como ejemplo didactico completo de flow matching y condicionamiento textual.
- Aumento de la biblioteca de texturas de servidores personalizados: generar variantes de bloques para servidores de Minecraft con contenido propio sin depender de artistas externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 38,6M de parametros, los pesos ocupan muy pocos cientos de MB en precision completa; con el codificador MiniLM y los tensores intermedios de muestreo de 50 pasos, la inferencia cabe con holgura en menos de 2 GB de VRAM en precision completa y en torno a 1 GB o menos si se cuantiza, aunque no se documentan formatos de cuantizacion oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, desde GTX 1050 Ti o RTX 3050 hasta A100, H100 o RTX 4090; no requiere hardware de gama alta.
- Cabe en GPU de consumo: si, con amplio margen, en practicamente cualquier GPU consumer de los ultimos anos; por el tamano, es probable que funcione en CPU con latencias aceptables, aunque no se han publicado medidas.
- Opciones de despliegue: el checkpoint es un `.pt` compatible con el sampler del Space Nyvex PixelMaker; no hay pesos GGUF, ONNX ni safetensors publicados, por lo que llama.cpp, Ollama, vLLM o TGI no son aplicables sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyvex PixelMaker 1.2 | 38,6 M | embeddings MiniLM | texturas 16x16 Minecraft RGBA | CC-BY-4.0 | Hugging Face (`.pt`) |
| Generadores texto-a-imagen generalistas (p. ej. SDXL, FLUX) | miles de millones | prompts largos | imagenes generales, no pixel art fiable | variables | amplia |
| Pixel-art LoRA / fine-tunes sobre modelos difusion generalistas | segun base | prompts | pixel art generico, no especifico de Minecraft | variables | Hugging Face, Civitai |

No se han encontrado en la informacion proporcionada modelos comparables de tamano y nicho equivalentes; los generadores generalistas y sus fine-tunes de pixel art son las alternativas mas cercanas, pero difieren en tamano (ordenes de magnitud mayor), especializacion y facilidad de despliegue.

## Limitaciones y advertencias

- Solo soporta prompts en ingles; no se documenta comportamiento con otros idiomas.
- La salida es una textura 16x16 RGBA; no genera archivos de pack de recursos completos ni UVs para modelos 3D.
- Riesgo de alucinacion visual: al ser generativo, puede producir texturas con detalles o patrones inconsistentes o fuera del estilo esperado.
- Licencia del modelo CC-BY-4.0, pero las licencias de los datasets de entrenamiento son mixtas y varian segun el mod de origen; la model card advierte explicitamente de que no se relicencian los datos de entrenamiento, lo que puede afectar al uso comercial de texturas muy similares a las del dataset.
- Uso comercial: la licencia CC-BY-4.0 exige atribucion; conviene revisar tambien las restricciones de los datos de origen.
- No hay documentacion de sesgos especificos ni de evaluaciones de calidad o seguridad.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; proyecto muy reciente (publicado el 30 de diciembre de 2026), sin validacion externa publicada.
- Formato de pesos propietario de PyTorch (`.pt`) con diccionario personalizado; requiere el codigo del sampler del Space para cargarlo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenBlock-Team/Nyvex-PixelMaker-1.2
- Dataset `NathMen12/16xModdedMinecraft-TextToImage-v2`: https://huggingface.co/datasets/NathMen12/16xModdedMinecraft-TextToImage-v2
- Dataset `NathMen12/16xModdedMinecraft-TextToImage`: https://huggingface.co/datasets/NathMen12/16xModdedMinecraft-TextToImage
