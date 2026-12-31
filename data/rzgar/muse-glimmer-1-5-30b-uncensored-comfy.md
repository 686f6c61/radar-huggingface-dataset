# rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-Comfy es una versión "abliterated" (sin los mecanismos de rechazo de contenido habituales) de Muse-Glimmer-1.5-30B, un modelo de 30.000 millones de parámetros desarrollado por meta-models que acepta entradas de imagen y texto (pipeline image-text-to-text). El empaquetado y la cuantización los realiza el usuario rzgar, y los pesos se distribuyen como archivos safetensors únicos dentro de la librería diffusion-single-file, pensados para la integración nativa de Muse-Glimmer en ComfyUI; cada archivo incluye los pesos del modelo, el tokenizador, la configuración y un modelo borrador DFlash2 para decodificación especulativa. El modelo base es meta-models/Muse-Glimmer-1.5-30B y el autor publica seis variantes cuantizadas (W4A8, NVFP4 e INT8 con rotación de convolución), cada una en versión solo texto y versión visión-texto. Su interés inmediato para desarrolladores es disponer de la capacidad multimodal en un formato listo para ComfyUI y sin restricciones de contenido, si bien el soporte de visión en ComfyUI todavía depende de un pull request pendiente (#18650) y el repo ocupa 152,4 GB. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), según etiqueta del pipeline; no disponible detalles internos |
| Parámetros totales | 30.000 millones (30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W4A8, NVFP4 e INT8 convrot |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en archivo único (diffusion-single-file), con tokenizador, configuración y modelo borrador DFlash2 embebidos |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Muse-Glimmer 1.5 de 30.000 millones de parámetros, etiquetada como image-text-to-text, lo que indica una arquitectura de entrada multimodal que admite texto e imagen. La información disponible no detalla la arquitectura interna (número de capas, tipo de atención, componente de visión) ni los datos de entrenamiento del modelo original. Los archivos incluyen un modelo borrador DFlash2, empleado para decodificación especulativa, y una configuración embebida en el mismo archivo de pesos.

La versión Uncensored es un derivado "abliterated" que elimina los mecanismos de rechazo del modelo alineado original, publicado por el mismo autor en formato NVFP4 (https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored). El post-procesado de cuantización aplicado por rzgar es de tres tipos: W4A8, NVFP4 e INT8 convrot. No se indica si hubo reelaboración de datos o ajuste fino adicional tras la abliteración.

## Capacidades
- Generación de texto e interacción conversacional (hay workflows de instruct y de chat publicados en el repositorio).
- Entrada multimodal imagen-texto en las variantes `_vision`, aunque el codificador de visión todavía no está integrado en el soporte general de ComfyUI.
- Decodificación especulativa mediante el borrador DFlash2 incluido en cada archivo.
- Modo sin restricciones de contenido (abliterated): reduce los rechazos ante solicitudes sensibles del modelo base alineado.
- Inferencia cuantizada para reducir huella de memoria: W4A8, NVFP4 e INT8 convrot.
- No se confirman capacidades de tool calling, agentes, razonamiento multi-paso ni habilidades matemáticas o de código en la información disponible.
- Capacidades multilingües no disponibles (idiomas no especificados).

## Casos de uso
- Generación de imágenes en ComfyUI con codificador de texto alternativo: los archivos funcionan como codificadores de texto individuales, lo que permite usarlos como encoder de prompts en flujos de difusión (texto a imagen) junto con modelos de difusión.
- Flujos multimodales de imagen a análisis experimental: las variantes `_vision` podrán procesar imágenes cuando se integre la PR #18650 de ComfyUI; el modelo acepta entradas imagen-texto, de modo que sirve para describir, etiquetar o narrar imágenes en un lienzo de ComfyUI.
- Creación de personajes y fan art: la versión sin restricciones permite redactar prompts sobre contenido sensible que el modelo alineado rechazaría, reduciendo falsos rechazos en escritura creativa.
- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para medir el efecto de la abliteración sobre seguridad y utilidad frente a la versión alineada del modelo original.
- Redacción de prompts complejos y lenguajes naturales de usuario: los workflows de chat permiten conversar con el modelo antes de fijar un prompt para la generación de imágenes.
- Ajuste de precisión para GPU de gama alta en flujos de ComfyUI: las variantes NVFP4 (Blackwell) e INT8 convrot (Ampere/Hopper) permiten elegir el formato de cuantización según la GPU disponible, reduciendo VRAM frente a 16 bits.
- Entornos offline/embebidos en ComfyUI: al ser archivos únicos autosuficientes (pesos, tokenizador, configuración y borrador), simplifican el despliegue en instalaciones sin acceso a descargas múltiples.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño: 30B en 16 bits ≈ 60 GB; en INT8 ≈ 30 GB; en W4A8/NVFP4 ≈ 15-20 GB, más la sobrecarga del codificador de texto/tokenizador y del borrador. El repo completo ocupa 152,4 GB.
- GPU recomendada para cuantización NVFP4: NVIDIA Blackwell (necesaria para NVFP4). Para INT8 convrot: Ampere/Hopper (A100, H100, RTX 4090). Para W4A8: según soporte de kernels de ComfyUI, no disponible en detalle.
- En GPU de consumo: probablemente SÍ para W4A8/NVFP4 en RTX 4090/5090 si se cumplen los requisitos de memoria; no cabe en tarjetas de menos de 16-20 GB.
- Despliegue: ComfyUI con soporte nativo de Muse-Glimmer (requiere la PR #18650 para visión). Los archivos están cuantizados en formato diffusion-single-file, no son GGUF ni safetensors de formato estándar para vLLM, llama.cpp, Ollama o TGI; el despliegue fuera de ComfyUI no está soportado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | Hugging Face (meta-models) | Modelo alineado original |
| rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy | 30B | No disponible | Apache 2.0 | Este repo (ComfyUI) | Versión abliterated y cuantizada para ComfyUI |
| rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored | 30B | No disponible | No disponible | Hugging Face | Otra versión sin censura del mismo autor |

No se dispone de datos de benchmarks para comparar rendimiento frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias
- La abliteración reduce los rechazos de contenido dañino: el modelo puede generar contenido sensible, ofensivo o inapropiado; se recomienda supervisión en producción.
- Sesgos conocidos: no disponibles; el modelo base proviene de un entrenamiento original no documentado en la información.
- Riesgo de alucinación: no evaluado en la información disponible.
- Soporte de visión aún incompleto: los archivos de visión no funcionarán hasta que se fusione la PR #18650 del repositorio Comfy-Org/ComfyUI; el estándar actual no incluye el codificador de visión de Muse-Glimmer.
- Los archivos son de solo texto por ahora (fecha de la nota: 28/12/2026).
- Formato específico de ComfyUI (diffusion-single-file): no es utilizable de forma directa con vLLM, llama.cpp, Ollama o TGI.
- Repositorio muy pesado (152,4 GB): la descarga y el almacenamiento local requieren espacio significativo.
- Licencia Apache 2.0 declarada: permite uso comercial, aunque las obligaciones de atribución propias de la licencia deben respetarse.
- Contexto, idiomas y datos de entrenamiento no documentados, lo que limita la evaluación previa a pruebas propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy
- Repositorio de la versión sin censura NVFP4/Unsloth: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored
- Pull request de ComfyUI para visión: https://github.com/Comfy-Org/ComfyUI/pull/18650
- Workflows (instruct y chat): https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/tree/main/workflow
- Archivos individuales:
  - https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_w4a8.safetensors
  - https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_nvfp4.safetensors
  - https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_int8_convrot.safetensors
  - https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_w4a8_vision.safetensors
  - https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_nvfp4_vision.safetensors
  - https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_int8_convrot_vision.safetensors
- Capturas de los workflows: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/workflow/Screenshot_muse.png y https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/workflow/Screenshot_muse_chat.png
