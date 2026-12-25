# riWa/rMix

## Resumen

rMix es un repositorio de compilación de pruebas mantenido por el usuario riWa en Hugging Face, que agrupa checkpoints de modelos de difusión para generación de imágenes, fusiones (merges) y variantes cuantizadas de distintas familias de modelos open-weight. No se trata de un modelo único con una arquitectura propia, sino de un contenedor que reúne derivados de varios modelos upstream: Krea 2, MOSS-Image y la línea rRealisMAX (asociada a MiniMax-H3 y adaptadores de realismo de la comunidad).

El problema que resuelve es la distribución y validación de variantes experimentales (merges, builds `int8` e `int8_convrot`) para flujos de generación de imágenes, orientado a pruebas de cuantización y calidad. Su relevancia es limitada y de carácter experimental: el repositorio no publica detalles de arquitectura, parámetros ni contexto, y su licencia `other` refleja términos mixtos heredados de cada modelo upstream, no una autorización global.

El tamaño del repositorio es de 286,1 GB, coherente con la acumulación de múltiples checkpoints de difusión en formato safetensors, algunos de ellos cuantizados. No hay información sobre parámetros totales, longitud de contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion para generacion de imagenes (no se detalla la arquitectura interna de cada checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int8_convrot (segun la model card); tambien pesos safetensors sin cuantizar |
| Idiomas soportados | no disponible (modelo de generacion de imagenes; no aplica idioma de texto) |
| Licencia | other (terminos mixtos heredados de cada modelo upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe una arquitectura única. El repositorio agrupa checkpoints de modelos de difusión para generación de imágenes procedentes de tres linajes: Krea 2 (`Krea2_*`, con variantes Raw y Turbo), MOSS-Image (`moss_image-*`, con variantes Base y SFT) y rRealisMAX (`rRealisMAX-*`, ligado a la línea H3 / MiniMax-H3 y a adaptadores de realismo como el LoRA de fal). Sobre esos modelos base se aplican fusiones (merges) y cuantizaciones propias del mantenedor.

No se proporcionan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas específicas más allá de las cuantizaciones `int8` e `int8_convrot` y las fusiones de checkpoints. El propósito declarado es servir de banco de pruebas para experimentación y comprobaciones de calidad de cuantización.

## Capacidades

- Generación de imágenes mediante modelos de difusión (a partir de los linajes Krea 2, MOSS-Image y rRealisMAX).
- Fusión de pesos (merge) de checkpoints para combinar estilos o capacidades de distintos modelos base.
- Distribución de variantes cuantizadas en `int8` e `int8_convrot` para reducir el footprint de memoria.
- Experimentación con adaptadores de realismo (p. ej. LoRA de la línea MiniMax-H3).
- Uso como banco de pruebas de cuantización y calidad, según el alcance declarado por el autor.
- No hay información sobre capacidades de texto, razonamiento, código, tool calling, agentes o multimodalidad de texto; el repositorio se centra en generación de imágenes.

## Casos de uso

- Evaluación de cuantización `int8`: cargar las variantes `int8`/`int8_convrot` y comparar la calidad visual frente a los pesos safetensors originales para decidir qué nivel de cuantización usar en despliegue.
- Experimentación con merges de estilos: combinar checkpoints de Krea 2, MOSS-Image o rRealisMAX para obtener estilos híbridos y validar resultados en un entorno de pruebas antes de fijar una versión.
- Pruebas de adaptadores de realismo: aplicar el linaje rRealisMAX (H3 + LoRA de realismo) para generar retratos fotorrealistas y medir la fidelidad frente al modelo base.
- Banco de pruebas para CI de modelos generativos: integrar los checkpoints en pipelines de comprobación de calidad (identidad de caras, artefactos, coherencia) antes de promover una versión.
- Comparación de checkpoints upstream: usar el repositorio como punto único para descargar y comparar variantes Raw/Turbo (Krea 2) y Base/SFT (MOSS-Image) bajo las mismas condiciones de inferencia.
- Repackaging para ComfyUI: aprovechar las variantes cuantizadas y los merges para flujos de trabajo en ComfyUI (existen repackagings upstream como Comfy-Org/MOSS-Image), reduciendo el uso de VRAM en equipos de consumo.
- Investigación sobre degradación por cuantización: medir métricas objetivas (FID, CLIP, SSIM) entre builds `int8` y `fp16`/`bf16` para cuantificar la pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del checkpoint concreto y de su cuantización. El repositorio completo ocupa 286,1 GB, por lo que no cabe en una única GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada. Para modelos de difusión de este tamaño, en general se requiere al menos una GPU de 24 GB o superior (p. ej. RTX 4090) en cuantización `int8`, y GPUs de datacenter (A100, H100) para pesos sin cuantizar.
- Cabida en GPU de consumo: no confirmada; las variantes `int8` pueden ser candidatas a GPUs de 24 GB, pero no hay datos específicos por checkpoint.
- Opciones de despliegue: no se listan explícitamente. Por el formato safetensors y las cuantizaciones `int8`, son plausibles difflib/ComfyUI y runners de difusión compatibles con safetensors; vLLM, llama.cpp y Ollama no aplican al tratarse de modelos de difusión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos concretos (parámetros, contexto, benchmarks) en la información proporcionada. A nivel de disponibilidad y licencia:

| Repositorio | Familia | Licencia | Disponibilidad |
|---|---|---|---|
| riWa/rMix (este repo) | Krea 2, MOSS-Image, rRealisMAX (agregado) | other (mixta) | 0 descargas, 0 likes; repo de 286,1 GB |
| krea/Krea-2-Raw y Krea-2-Turbo | Krea 2 | Krea 2 Community License | upstream oficial |
| OpenMOSS-Team/MOSS-Image-Base y -SFT | MOSS-Image | ver card de cada repo | upstream oficial |
| MiniMaxAI/MiniMax-H3 | H3 | ver card del repo upstream | upstream oficial |

## Limitaciones y advertencias

- Licencia `other` de ámbito repositorio que refleja términos upstream mixtos, no un permiso global; para fusiones de varios modelos se aplica la licencia upstream más restrictiva.
- Uso previsto por el autor: experimentación y comprobaciones de cuantización/calidad; no está orientado a producción ni a uso comercial sin verificar la procedencia y las licencias de cada modelo base, adaptador y dataset.
- No se publican especificaciones de arquitectura, parámetros, contexto ni idiomas, por lo que no es posible evaluar el rendimiento de forma rigurosa.
- El estado del repo (0 descargas, 0 likes) y la etiqueta `testing` sugieren un uso experimental y sin validación comunitaria.
- Ausencia de benchmarks que permitan comparar calidad frente a los modelos upstream originales.
- Riesgo de deriva de calidad al aplicar cuantizaciones `int8`/`int8_convrot` y merges sin datos de evaluación publicados.
- Repositorio muy voluminoso (286,1 GB); la descarga y el almacenamiento parcial deben planificarse por checkpoint individual.

## Enlaces

- Repositorio Hugging Face de rMix: https://huggingface.co/riWa/rMix
- Autor: https://huggingface.co/riWa
- Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repackaging ComfyUI de MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de realismo de la línea H3: https://huggingface.co/fal/MiniMax-H3-Realism-People-LoRA
