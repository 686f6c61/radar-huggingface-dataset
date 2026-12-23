# rainy-juzixiao/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-Abenzerps-GGUF es un repositorio de cuantizaciones GGUF y safetensors del modelo de generación de imágenes Qwen/Qwen-Image-2.1, publicado por el usuario rainy-juzixiao (con enlaces a archivos alojados en la cuenta abenzerps). El modelo base es un text-to-image de Qwen con 7.115.124.736 parámetros según los metadatos del Hub, y este repositorio ofrece versiones cuantizadas en formatos GGUF (Q4_0 a Q8_0, BF16), safetensors (FP8, INT8 ConvRot, NVFP4) y MLX (4, 6 y 8 bits), además de los componentes auxiliares necesarios: text encoder Qwen3-VL 8B y VAE.

La propuesta del repositorio es permitir la inferencia local del modelo en ComfyUI mediante el nodo ComfyUI-GGUF, reduciendo el peso del transformer de 14,23 GB en BF16 hasta 4,05-4,15 GB en Q4_0. La variante "Uncensored" indica que se han eliminado o relajado los filtros de contenido del modelo original, aunque la model card no documenta el procedimiento exacto de modificación.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamaño total de 105,2 GB (incluye todas las variantes y los componentes auxiliares). La licencia declarada es `qwen-research` (etiquetada como `other` en el Hub), lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 7.115.124.736 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; safetensors: FP8, INT8 ConvRot, NVFP4; MLX: 4-bit, 6-bit, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (transformer), safetensors (FP8, INT8, NVFP4, MLX, text encoder, VAE) |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Pipeline | text-to-image |
| Libreria | gguf |
| Tamano del repo | 105,2 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del transformer de difusion ni los datos de entrenamiento del modelo base Qwen/Qwen-Image-2.1. Lo que sí se detalla es la estructura de componentes necesarios para la inferencia en ComfyUI: un transformer de difusión (el archivo GGUF o safetensors cuantizado), un text encoder Qwen3-VL 8B (disponible en BF16 de 17,53 GB o INT8 ConvRot de 9,35 GB) y un VAE en BF16 de 676 MB.

El repositorio es una redistribución cuantizada, no un modelo entrenado desde cero. La model card indica que las cuantizaciones se generaron "using the original upstream base weights", y que la variante "Uncensored" (prefijo UC en los nombres de archivo) se deriva del modelo base. No se especifica el método de cuantización (por ejemplo, si se usó calibración para Q4_K_M o si las variantes INT8 ConvRot y NVFP4 emplean técnicas específicas de rotación o formato de punto flotante de 4 bits). Tampoco se documenta si hubo ajuste fino, ablación de filtros de seguridad o cualquier otro proceso sobre los pesos originales.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Cuantizaciones múltiples para adaptarse a distintos presupuestos de memoria: desde BF16 (14,23 GB) hasta Q4_0 (4,05-4,15 GB).
- Compatibilidad con ComfyUI mediante el nodo Unet Loader (GGUF) de ComfyUI-GGUF.
- Incluye text encoder Qwen3-VL 8B y VAE empaquetados en el mismo repositorio para facilitar el despliegue.
- Variante "Uncensored" que, según el nombre, relaja las restricciones de contenido del modelo original (el procedimiento no está documentado).
- Soporte de formatos MLX (4, 6 y 8 bits) para hardware Apple Silicon.
- Soporte de NVFP4 para GPU NVIDIA con soporte de punto flotante de 4 bits.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de imágenes en local con ComfyUI: el flujo principal documentado. Se descarga el GGUF Q4_K_M (4,60 GB), el text encoder Qwen3-VL 8B y el VAE, se colocan en `models/diffusion_models/`, `models/text_encoders/` y `models/vae/`, y se conectan con los nodos Unet Loader (GGUF), CLIPLoader (type `qwen_image`) y VAELoader.
- Despliegue en equipos con VRAM limitada: la cuantización Q4_0 (4,05-4,15 GB) permite ejecutar el transformer en GPUs de consumo, sumando el text encoder INT8 (9,35 GB) o BF16 (17,53 GB) según memoria disponible.
- Prototipado de pipelines text-to-image en investigación: al estar bajo licencia qwen-research, encaja en entornos académicos o de evaluación interna donde no se requiere uso comercial.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes del transformer (GGUF, safetensors y MLX) para medir el impacto de la cuantización en calidad de imagen y velocidad.
- Integración en flujos de trabajo de generación de contenido sin filtros: la variante Uncensored está orientada a casos donde el modelo base aplica restricciones de contenido, aunque no se documenta el alcance exacto de la relajación.
- Despliegue en macOS con Apple Silicon: las variantes MLX 4-bit (4,00 GB), 6-bit (5,78 GB) y 8-bit (7,56 GB) permiten ejecutar el modelo en equipos con memoria unificada.
- Generación de imágenes en servidores con GPU NVIDIA Blackwell o Ada: la variante NVFP4 (4,20 GB) aprovecha el formato de 4 bits nativo de estas arquitecturas.

## Benchmarks y rendimiento

La model card incluye una imagen de referencia (`assets/Qwen-Image-2.1-Benchmark.png`) con resultados de benchmark del modelo base, pero los valores numéricos no están transcritos en el texto disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el transformer: 14,23 GB en BF16, 7,59 GB en Q8_0, 5,88 GB en Q6_K, 5,22 GB en Q5_K_M, 4,60 GB en Q4_K_M, 4,05-4,15 GB en Q4_0, 4,20 GB en NVFP4, 4,00-7,56 GB en MLX.
- Componentes adicionales: text encoder Qwen3-VL 8B en BF16 (17,53 GB) o INT8 ConvRot (9,35 GB); VAE BF16 (676 MB). La model card recomienda el text encoder INT8 para reducir memoria.
- VRAM total orientativa: con Q4_K_M + text encoder INT8 + VAE, la suma de pesos ronda los 14,6 GB, por lo que se necesita una GPU con al menos 16 GB de VRAM para cargar todo en memoria, más margen para activaciones y latentes.
- GPU recomendadas: no disponible en la documentación. Por tamaño de pesos, GPUs de 16-24 GB (RTX 4080/4090, RTX A5000) pueden ejecutar las configuraciones cuantizadas; GPUs de 40-80 GB (A100, H100) permiten BF16 completo con text encoder BF16.
- Cabe en consumer GPU: sí, en configuraciones cuantizadas (Q4_K_M o inferior) con text encoder INT8, en GPUs de 16 GB o más.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork de leejet, con soporte nativo de Qwen-Image 2.1); formatos MLX para Apple Silicon; NVFP4 para GPUs compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no de difusión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Abenzerps-GGUF | 7.115.124.736 | no disponible | qwen-research | GGUF, safetensors, MLX | Cuantizaciones del base Qwen-Image-2.1; variante Uncensored |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | qwen-research | no disponible | Modelo original sin cuantizar ni modificar |
| Otros modelos text-to-image (p. ej. FLUX, SDXL) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial. Cualquier despliegue en producción con fines comerciales requiere revisar los términos de la licencia del modelo base Qwen/Qwen-Image-2.1.
- Variante "Uncensored": el procedimiento de modificación no está documentado, por lo que no se puede evaluar su impacto en la calidad de imagen, la coherencia ni la seguridad del contenido generado.
- Riesgo de contenido inapropiado: al tratarse de una variante sin filtros, el modelo puede generar contenido sensible; se recomienda supervisión y políticas de uso en cualquier despliegue.
- Sin benchmarks numéricos en el texto: solo hay una imagen de referencia; no se pueden verificar métricas de calidad frente al modelo base.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia comunitaria de funcionamiento ni de incidencias resueltas.
- Dependencia de un fork específico de ComfyUI-GGUF (leejet): con el fork antiguo (city96) puede aparecer el error `Unknown model architecture!`; requiere actualizar o añadir `ModelQwenImage` a `tools/convert.py`.
- Tamaño del repo de 105,2 GB: descargar el repositorio completo no es práctico; hay que seleccionar archivos individuales.
- Idiomas soportados no disponibles: se desconoce si el text encoder Qwen3-VL 8B maneja prompts en castellano con la misma calidad que en inglés.
- No se documenta la longitud de contexto del text encoder ni el número máximo de tokens de prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rainy-juzixiao/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de archivos referenciado en la model card: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork de leejet): https://github.com/leejet/ComfyUI-GGUF
- Imagen de benchmark del modelo base: assets/Qwen-Image-2.1-Benchmark.png (dentro del repositorio)
