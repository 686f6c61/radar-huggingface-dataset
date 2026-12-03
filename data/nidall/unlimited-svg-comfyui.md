# NidAll/Unlimited-SVG-ComfyUI

## Resumen

Unlimited-SVG-ComfyUI es una redistribución empaquetada del modelo baidu/Unlimited-SVG, un modelo vision-language de 2,93 mil millones de parámetros orientado a la conversión de imágenes a gráficos vectoriales SVG. El autor original es el equipo multimodal ERNIE de Baidu; esta versión la publica NidAll como checkpoints de fichero único listos para ComfyUI, con el tokenizador y la configuración embebidos en cada `.safetensors`.

La contribución principal de este repositorio no es el modelo en sí, sino el trabajo de empaquetado: fusión de proyecciones `qkv_proj` y `gate_up_proj`, agrupación de los 64 expertos MoE por capa en bancos nativos `MoEExperts` de ComfyUI, y padding de la proyección `down_proj` de los expertos enrutados (de 896 a 1024) para encajar con los kernels ortogonales ConvRot-256 de `comfy_kitchen`. Se ofrecen cuatro variantes con distintos niveles de cuantización, desde 2,19 GB en w4a8 hasta 6,22 GB en bf16.

Es relevante para quienes quieran ejecutar vectorización imagen-a-SVG de forma local dentro de un flujo ComfyUI, incluyendo GPUs de consumo con 4-6 GB de VRAM en el caso de la variante w4a8. La licencia es MIT tanto en los pesos originales como en el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language con mezcla de expertos (MoE); decodificador de 2,93B parámetros según la model card |
| Parametros totales | 2,93 mil millones (decodificador) |
| Parametros activos | no disponible (MoE con 64 expertos por capa, número de expertos activos no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 (ConvRot-256), w6a8 (6 bits uniforme en MoE y `lm_head`), w4a8 (híbrida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fichero único con `tokenizer_json` y `config_json` embebidos) |

Variantes publicadas:

| Fichero | Variante | Tamano | Tensores | MoE Down K |
|---|---|---:|---:|---|
| `unlimited-svg-hybrid-w4a8.safetensors` | `hybrid_w4a8` | 2,19 GB | 1062 | 1024 |
| `unlimited-svg-quality-w6a8.safetensors` | `quality_w6a8` | 2,78 GB | 1040 | 1024 |
| `unlimited-svg-int8-convrot.safetensors` | `int8_convrot` | 3,25 GB | 1017 | 1024 |
| `unlimited-svg-bf16.safetensors` | `bf16` | 6,22 GB | 585 | 896 |

## Arquitectura y entrenamiento

La información disponible describe un decodificador de 2,93B parámetros con arquitectura MoE de 64 expertos por capa. El empaquetado fusiona las proyecciones `qkv_proj` y `gate_up_proj`, y agrupa los expertos en bancos `MoEExperts` nativos de ComfyUI. En las variantes cuantizadas, la `down_proj` de los expertos enrutados se rellena de 896 a 1024 para que los kernels ConvRot-256 de `comfy_kitchen` operen con dimensiones ortogonales exactas; la variante bf16 conserva `K=896`.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se especifican innovaciones de decodificación o mecanismos de atención. La naturaleza vision-language se deduce de las etiquetas del repositorio y de la tarea declarada (imagen a SVG).

## Capacidades

- Conversión de imágenes raster a gráficos vectoriales SVG, tarea principal del modelo.
- Procesamiento vision-language: entrada de imagen y salida de texto estructurado en formato SVG.
- Integración nativa en ComfyUI mediante los nodos Load Unlimited-SVG Model, Image to SVG (Unlimited-SVG) y Save SVG.
- Ejecución local con cuantización agresiva (w4a8) para GPUs de consumo.
- Soporte de tool calling, agentes, matemáticas o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo convierte un PNG o JPG de un logotipo en un SVG editable, adecuado para flujos de diseño donde se necesita escalado sin pérdida dentro de ComfyUI.
- Preparación de assets para impresión: transformar ilustraciones raster en SVG para impresión a gran formato, aprovechando la salida vectorial para evitar pixelado.
- Automatización de pipelines de diseño gráfico: encadenar el nodo Image to SVG con otros nodos de ComfyUI para generar lotes de vectores a partir de una carpeta de imágenes.
- Prototipado en GPUs de consumo: la variante w4a8 permite ejecutar el decodificador completo en aproximadamente 1,76 GB de VRAM, lo que facilita pruebas en equipos con 4-6 GB.
- Conversión de iconografía para interfaces: generar SVG ligeros a partir de capturas o bocetos para su uso en aplicaciones web y móviles.
- Investigación en visión-lenguaje: usar el modelo como referencia reproducible en experiments de image-to-vector con checkpoints de fichero único y configuración embebida.
- Despliegue en entornos con GPUs Turing: la variante int8 ConvRot está pensada para RTX 20xx y T4 (SM 7.5+), útil en servidores heredados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,76 GB para el decodificador completo con la variante `hybrid_w4a8`; el resto de variantes requiere más según el tamaño del fichero (2,78 GB, 3,25 GB y 6,22 GB respectivamente).
- GPUs recomendadas por variante:
  - `hybrid_w4a8`: Ampere o superior (SM 8.0+), 4-6 GB de VRAM.
  - `quality_w6a8`: Ampere o superior (SM 8.0+), 8+ GB de VRAM.
  - `int8_convrot`: Turing (RTX 20xx, T4, SM 7.5+).
  - `bf16`: referencia sin pérdida, 12+ GB de VRAM.
- Cabe en GPU de consumo: sí, la variante w4a8 en GPUs Ampere con 4-6 GB.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-Unlimited-SVG; no se documentan vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (image-to-SVG) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo se ha validado el uso dentro de ComfyUI con el plugin ComfyUI-Unlimited-SVG; otros runners no están soportados por este empaquetado.
- Las variantes cuantizadas modifican la `down_proj` de los expertos (padding de 896 a 1024); la variante bf16 es la única referencia sin pérdida.
- La variante w4a8 requiere SM 8.0+; la int8 ConvRot requiere SM 7.5+. Verificar la arquitectura de la GPU antes de desplegar.
- No se documentan sesgos conocidos, riesgo de alucinación ni cobertura idiomática; al ser un modelo de conversión a SVG, la fidelidad geométrica de la salida debe validarse en producción.
- Licencia MIT permite uso comercial, pero conviene conservar la atribución al equipo ERNIE Multimodal de Baidu.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un empaquetado reciente y poco validado por la comunidad.
- El tamaño del repo (15,5 GB) incluye todas las variantes; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NidAll/Unlimited-SVG-ComfyUI
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Commit fijado del modelo base: `b75458ab68df9088cbb3ad64db7ea59ac6d062d6`
- Plugin ComfyUI: https://github.com/NidAll/ComfyUI-Unlimited-SVG
