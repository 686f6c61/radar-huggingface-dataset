# Ziyaad30/sulphur-2-distilled-gguf

## Resumen

Sulphur 2 distilled GGUF es una redistribución cuantizada en formato GGUF (Q4_K_M) del transformer de difusión destilado de SulphurAI/Sulphur-2-base, un modelo de generación de vídeo (y vídeo con audio) construido sobre la familia LTX-2/LTX-2.3 de Lightricks. El paquete lo publica el usuario Ziyaad30 y no constituye una release oficial ni de SulphurAI ni de Lightricks: se trata de una conversión de pesos con componentes auxiliares de texto y audio en BF16, el VAE de vídeo completo de LTX y un flujo de trabajo validado para la API de ComfyUI.

El objetivo declarado del paquete es habilitar la inferencia en GPUs NVIDIA antiguas que carecen de tensor cores nativos para NVFP4, en particular la arquitectura Turing. Según la model card, en una RTX 2080 Ti modificada a 22 GB resultó 2,68 veces más rápido y consumió 3,65 GiB menos de VRAM en pico que el checkpoint NVFP4 de Sulphur en el mismo flujo de trabajo controlado. El repositorio ocupa 22,1 GB y el GGUF principal pesa 14,2 GiB.

La relevancia actual es práctica: permite ejecutar un modelo de vídeo-audio de la familia LTX-2.3 en hardware de consumo de gama alta con 22 GB de VRAM, algo que las versiones en precisión completa o en NVFP4 no permiten en esas GPUs. La licencia es la LTX-2 Community License Agreement, con la etiqueta adicional not-for-all-audiences.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión destilado (familia LTX-2.3), con componentes auxiliares de texto y audio |
| Parametros totales | 21.005.004.544 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) para el transformer de difusión; componentes de texto y audio en BF16; VAE de vídeo completo |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (license: other) |
| Formato de pesos | GGUF (sulphur-2-distilled-Q4_K_M.gguf, 14,2 GiB) más componentes BF16 y VAE |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión destilado perteneciente a la familia LTX-2/LTX-2.3 de Lightricks, orientado a generación de vídeo a partir de texto, imagen o texto más audio. La variante aquí publicada es una destilación, lo que reduce el número de pasos de muestreo necesarios respecto al modelo no destilado. El paquete incluye además el VAE de vídeo de LTX completo y los componentes auxiliares de texto y audio en BF16, necesarios para el pipeline de generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente describe la conversión a GGUF Q4_K_M y su empaquetado con un flujo de trabajo de ComfyUI validado, sin detallar el proceso de entrenamiento del modelo base. Tampoco se documentan innovaciones técnicas específicas más allá de la propia destilación y del soporte de audio y vídeo conjunto implícito en la etiqueta text-to-audio-video.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación conjunta de vídeo y audio a partir de texto (text-to-audio-video).
- Integración con ComfyUI mediante un flujo de trabajo de API validado incluido en el paquete.
- Inferencia en GPUs Turing sin tensor cores NVFP4, gracias a la cuantización Q4_K_M.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de clips de vídeo en estaciones de trabajo con RTX 2080 Ti de 22 GB: el paquete está optimizado para esta GPU concreta, con una mejora medida de 2,68 veces en velocidad y 3,65 GiB menos de VRAM pico frente al checkpoint NVFP4, lo que permite iterar sobre prompts sin cambiar de hardware.
- Creación de vídeo con audio sincronizado para prototipos de contenido: la etiqueta text-to-audio-video indica que el pipeline puede producir vídeo y audio conjuntamente, útil para maquetas de anuncios o vídeos explicativos antes de una producción final.
- Animación de imágenes fijas en flujos de previsualización: mediante image-to-video se pueden animar storyboards o fotografías para validar una idea de guion sin recurrir a renderizado tradicional.
- Automatización de pipelines creativos en ComfyUI: el flujo de trabajo de API incluido permite encadenar la generación con otros nodos (postprocesado, upscaling, composición) y lanzarlo por lotes desde scripts.
- Investigación sobre cuantización de modelos de difusión: al ser una conversión Q4_K_M de un transformer de difusión de 21 000 millones de parámetros, sirve para estudiar la degradación de calidad frente a BF16 y NVFP4 en tareas de vídeo.
- Despliegue en entornos con restricciones de VRAM: con 14,2 GiB de pesos en Q4_K_M más los componentes BF16 y el VAE, el paquete encaja en GPUs de 22 GB donde las versiones completas no caben, lo que facilita pruebas locales sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una comparación de eficiencia frente al checkpoint NVFP4 de Sulphur en el mismo flujo de trabajo:

| Metrica | Resultado declarado |
|---|---|
| Aceleracion frente a NVFP4 (RTX 2080 Ti 22 GB) | 2,68x mas rapido |
| Reduccion de VRAM pico frente a NVFP4 | 3,65 GiB menos |

No se aportan métricas de calidad (FVD, CLIP score, etc.) ni comparaciones con otros modelos de vídeo.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 14,2 GiB; sumando componentes BF16 y VAE, el requisito práctico se sitúa en torno a 22 GB, que es la configuración en la que el autor validó el paquete.
- GPU recomendadas: RTX 2080 Ti modificada a 22 GB (plataforma de referencia); en general, GPUs Turing con 22 GB o más. No se documenta comportamiento en Ampere, Ada o Hopper.
- Cabe en GPU de consumo: sí, en el caso concreto de la RTX 2080 Ti de 22 GB; no se indica compatibilidad con GPUs de 16 GB o menos.
- Opciones de despliegue: ComfyUI con el flujo de trabajo de API incluido; el formato GGUF sugiere compatibilidad con runners basados en llama.cpp/ggml para difusión, aunque no se detalla en la model card.
- Latencia y throughput: no disponibles más allá de la aceleración relativa de 2,68 veces frente al checkpoint NVFP4 en la misma máquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur 2 distilled GGUF Q4_K_M (este) | 21,0 B | no disponible | GGUF Q4_K_M | LTX-2 Community License | Hugging Face, 0 descargas |
| Sulphur-2-base (NVFP4) | 21,0 B (base) | no disponible | NVFP4 | LTX-2 Community License | Referenciado en la model card |
| SulphurAI/Sulphur-2-base (BF16) | 21,0 B | no disponible | safetensors (presumible) | LTX-2 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de vídeo de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una redistribución no oficial: no procede de SulphurAI ni de Lightricks, por lo que no cuenta con soporte de los autores originales.
- Etiquetado como not-for-all-audiences: puede generar contenido no apto para todos los públicos; se recomienda moderación en producción.
- La licencia LTX-2 Community License Agreement impone condiciones específicas para uso comercial; es imprescindible revisar el texto completo antes de desplegar.
- La cuantización Q4_K_M puede degradar la calidad visual y de audio respecto a BF16; no se aportan métricas de calidad que cuantifiquen esa pérdida.
- Validación limitada a una única GPU (RTX 2080 Ti de 22 GB); el rendimiento en otras arquitecturas no está documentado.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión de vídeo; no se documentan sesgos específicos.
- No se dispone de información sobre idiomas soportados ni sobre el comportamiento del modelo con prompts en castellano.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ziyaad30/sulphur-2-distilled-gguf
- Modelo base: https://huggingface.co/SulphurAI/Sulphur-2-base
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
- Repositorio LTX-2 de Lightricks: https://github.com/Lightricks/LTX-2
