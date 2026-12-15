# Poij3012/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-Abenzerps-GGUF es un repositorio de cuantizaciones GGUF y safetensors derivadas de Qwen/Qwen-Image-2.1, un modelo de generación de texto a imagen de la familia Qwen (Alibaba). El repositorio lo mantiene el usuario Poij3012 y redistribuye versiones "uncensored" (sin las capas de rechazo del modelo original) junto con los componentes auxiliares necesarios para ejecutarlo en local: text encoder Qwen3-VL de 8B y VAE.

El modelo base tiene 7.115.124.736 parámetros (unos 7,1 B) según los metadatos del Hub, y el repositorio ocupa 105,2 GB en total porque incluye múltiples cuantizaciones y los ficheros auxiliares. No es un modelo de lenguaje, sino un modelo de difusión para generación de imágenes, pensado para integrarse en ComfyUI mediante el nodo ComfyUI-GGUF.

Su relevancia práctica es doble: permite ejecutar un modelo de texto a imagen de ~7 B en GPUs de consumo gracias a las cuantizaciones Q4/Q5/Q6/Q8, y ofrece una variante sin filtros de contenido para casos de uso creativo o de investigación donde el modelo original rechaza ciertas peticiones. No hay información pública sobre el proceso de eliminación de censura ni sobre evaluación de calidad tras ese proceso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto a imagen (no se detalla la arquitectura interna en la información disponible) |
| Parámetros totales | 7.115.124.736 (aproximadamente 7,1 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit, MLX 6-bit, MLX 8-bit, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF y safetensors |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Tamaño del repositorio | 105,2 GB |
| Text encoder | Qwen3-VL 8B (BF16: 17,53 GB; INT8 ConvRot: 9,35 GB) |
| VAE | qwen_image_2.1_vae_bf16.safetensors (676 MB) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen-Image-2.1 (tipo de backbone de difusión, número de pasos de muestreo, mecanismo de condicionamiento). Lo que sí se documenta es la composición del paquete de inferencia: un transformer de difusión de ~7,1 B parámetros en formato GGUF o safetensors, un text encoder Qwen3-VL de 8B parámetros que codifica los prompts y un VAE de 676 MB en BF16 para decodificar latentes a píxeles.

El repositorio incluye cuantizaciones del transformer en dos familias: GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0) para ComfyUI-GGUF, y safetensors en precisiones alternativas (BF16, FP8, INT8 ConvRot, NVFP4, MLX 4/6/8-bit) para distintos backends y hardware, incluido Apple Silicon. El autor recomienda Q4_K_M como mejor equilibrio entre tamaño (4,60 GB) y calidad. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe el procedimiento de "uncensoring" aplicado sobre los pesos del modelo original.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline text-to-image).
- Condicionamiento con prompts largos gracias al text encoder Qwen3-VL de 8B, que aporta capacidad de comprensión textual y visual.
- Ejecución local en ComfyUI mediante el nodo Unet Loader (GGUF) y el ecosistema ComfyUI-GGUF.
- Variante "uncensored" que, según el autor, elimina las restricciones de contenido del modelo original; no se documenta el alcance exacto de esa modificación.
- Compatibilidad con múltiples precisiones para adaptarse a distintos presupuestos de VRAM (desde Q4_0 de 4,05 GB hasta BF16 de 14,23 GB).
- Soporte de MLX en 4, 6 y 8 bits para hardware Apple Silicon.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada más allá del text encoder.

## Casos de uso

- Generación de ilustraciones y arte digital en local: el modelo puede producir imágenes a partir de descripciones textuales en una GPU de consumo usando la cuantización Q4_K_M (4,60 GB), lo que permite flujos creativos sin depender de servicios en la nube.
- Prototipado de pipelines de texto a imagen en ComfyUI: al incluir transformer, text encoder y VAE en el mismo repositorio, se simplifica la configuración de entornos de prueba y la reproducibilidad de experimentos.
- Investigación sobre filtrado de contenido en modelos generativos: la variante uncensored permite estudiar el comportamiento del modelo ante prompts que el original rechaza, comparando salidas entre versiones.
- Generación de material visual para prototipos de producto: mockups, conceptos de interfaz o escenas ilustrativas generadas rápidamente con prompts descriptivos y el text encoder Qwen3-VL para prompts complejos.
- Despliegue en estaciones de trabajo con Apple Silicon: las cuantizaciones MLX 4/6/8-bit (4,00 a 7,56 GB) permiten ejecutar el modelo en Macs con memoria unificada, integrándolo en flujos de trabajo locales.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes del transformer, lo que facilita medir el impacto de la precisión en la calidad de imagen para un mismo prompt y semilla.
- Educación y demos técnicas: al estar todo empaquetado y documentado para ComfyUI, sirve para talleres o demostraciones sobre modelos de difusión cuantizados sin requerir infraestructura de servidor.

## Benchmarks y rendimiento

La model card incluye una imagen de referencia (`assets/Qwen-Image-2.1-Benchmark.png`) con resultados de benchmark del modelo base, pero no se proporcionan los valores numéricos en texto en la información disponible. No se han publicado resultados de benchmarks cuantitativos en la información disponible para las versiones cuantizadas ni para la variante uncensored.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización del transformer y del text encoder. Con Q4_K_M (4,60 GB) y el text encoder INT8 (9,35 GB) más el VAE (676 MB), el pico de memoria se sitúa aproximadamente entre 14 y 16 GB; con Q4_0 (4,05 GB) y text encoder INT8, ligeramente por debajo.
- Configuración mínima práctica: cuantización Q4_0 o Q4_K_M con text encoder INT8 ConvRot, apta para GPUs de 16 GB de VRAM.
- Configuración de alta calidad: BF16 del transformer (14,23 GB) más text encoder BF16 (17,53 GB), que requiere del orden de 32 GB de VRAM o más.
- GPUs recomendadas: RTX 4090 (24 GB) para configuraciones Q4/Q5/Q6 con text encoder INT8 o BF16; A100/H100 para BF16 completo y lotes mayores; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q4 con text encoder INT8.
- Apple Silicon: las variantes MLX 4/6/8-bit (4,00 a 7,56 GB) están pensadas para Macs con memoria unificada; no se especifican modelos concretos.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork de leejet, con soporte nativo de Qwen-Image 2.1); los ficheros safetensors (FP8, INT8 ConvRot, NVFP4, MLX) requieren backends compatibles distintos de GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Abenzerps-GGUF | ~7,1 B (transformer) + text encoder 8B | GGUF, safetensors | qwen-research | Variante uncensored con cuantizaciones múltiples para ComfyUI |
| Qwen/Qwen-Image-2.1 (base) | ~7,1 B (transformer) | Safetensors originales | qwen-research | Modelo original con filtros de contenido; referencia de calidad |
| Otras variantes GGUF de Qwen-Image-2.1 | ~7,1 B | GGUF | Según el autor | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables de otros desarrolladores (por ejemplo, de la familia Stable Diffusion o Flux) en la información proporcionada, por lo que no se incluyen cifras de comparación.

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso comercial; es necesario revisar los términos completos del modelo base antes de cualquier despliegue en producción.
- La variante "uncensored" elimina las capas de rechazo del modelo original, lo que implica riesgos legales y de contenido en función de la jurisdicción y del uso previsto; no se documenta cómo se realizó la modificación ni su impacto en la calidad.
- No hay evaluación publicada del efecto de las cuantizaciones (Q4, Q5, Q6, Q8, FP8, NVFP4, MLX) sobre la fidelidad de las imágenes generadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-15), por lo que no existe validación comunitaria de los ficheros.
- El tamaño total del repositorio (105,2 GB) obliga a descargar selectivamente los ficheros necesarios; no conviene clonar el repositorio completo.
- Los enlaces de la model card apuntan a otro repositorio (abenzerps/Qwen-Image-2.1-Uncensored-GGUF) distinto del repositorio actual (Poij3012/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF), lo que puede causar confusión sobre la ubicación real de los ficheros.
- Se requiere el fork leejet/ComfyUI-GGUF; con la versión city96 puede aparecer el error "Unknown model architecture!".
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento del text encoder ante prompts en castellano.
- Riesgo de alucinación visual y de artefactos propio de los modelos de difusión, agravado potencialmente por las cuantizaciones más agresivas (Q4_0, MLX 4-bit).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Poij3012/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio referenciado en la model card: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork con soporte Qwen-Image 2.1): https://github.com/leejet/ComfyUI-GGUF
