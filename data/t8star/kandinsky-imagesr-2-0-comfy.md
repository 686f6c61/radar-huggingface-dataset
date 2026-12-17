# t8star/Kandinsky-ImageSR-2.0-Comfy

## Resumen

Kandinsky-ImageSR-2.0-Comfy es un empaquetado comunitario para ComfyUI del modelo de superresolución de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por Kandinsky Lab y redistribuido por el usuario t8star. No es un fine-tune ni un modelo nuevo: agrupa en un único repositorio los pesos del DiT de Kandinsky Lab, el VAE de FLUX y la configuración de inferencia necesaria, de modo que el usuario no tenga que descargar por separado el VAE ni un text encoder.

El modelo resuelve dos tareas de restauración y ampliación de imagen: restauración sin aumento de escala (×1) y superresolución ×2 y ×4. La relevancia de este empaquetado radica en su orientación práctica: incluye checkpoints en un solo archivo (BF16 de 8,10 GB con soporte ×1/×2/×4 y el original de 10,42 GB solo para ×2/×4), instrucciones de colocación de archivos en ComfyUI y referencias a versiones cuantizadas (Q8_0 en GGUF, INT8 y W4A8 con ConvRot, y FP8 vía TorchAO).

El repositorio ocupa 18,5 GB e incluye pesos en formato safetensors y GGUF. No se dispone de datos sobre el número de parámetros, la longitud de contexto (no aplica a un modelo de imagen) ni los idiomas soportados, ya que la model card no los documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE de FLUX, según la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | BF16, Q8_0 (GGUF), INT8 (ConvRot), W4A8 (ConvRot), FP8 (TorchAO) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | mit-and-apache-2.0 (etiqueta `license: other` en metadatos) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card indica que el paquete contiene el DiT original de Kandinsky Lab, el VAE de FLUX y la configuración de inferencia. Se trata de un modelo de difusión basado en transformer (DiT) para tareas de imagen a imagen, concretamente restauración y superresolución. El empaquetado no modifica los pesos: es una release de distribución comunitaria, no un fine-tune.

No se han publicado en la información disponible datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura DiT y del uso del VAE de FLUX. El paquete sí documenta un detalle operativo relevante: en modo ×1 (restauración), con creatividad 4 se usa t=0.05.

## Capacidades

- Superresolución de imagen ×2 y ×4 sobre imágenes de entrada.
- Restauración de imagen a escala ×1 (solo disponible en el checkpoint BF16 nuevo de 8,10 GB).
- Integración nativa con ComfyUI mediante el nodo T8star's ComfyUI node (v1.1.0 o superior; v1.2.0 o superior para FP8).
- Funcionamiento offline: los checkpoints BF16 de un solo archivo ya incluyen el VAE, por lo que no requieren VAE ni text encoder separados.
- Soporte de cuantización para reducir requisitos de memoria: Q8_0, INT8, W4A8 y FP8.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Restauración de fotografías antiguas o degradadas: el modo ×1 del checkpoint BF16 nuevo permite recuperar detalle sin reescalar, usando el nodo Kandinsky ImageSR 2.0 Upscale con creatividad 4 y t=0.05.
- Ampliación de imágenes para impresión: el modo ×4 permite obtener resoluciones aptas para impresión a partir de originales de baja resolución, con un único paso de inferencia.
- Preparación de datasets de entrenamiento: el modo ×2 permite normalizar la resolución de imágenes de entrada antes de alimentar pipelines de entrenamiento de otros modelos.
- Flujos de trabajo en ComfyUI para artistas digitales: el paquete incluye un workflow de restauración ×1 listo para usar, lo que simplifica la integración en cadenas de postprocesado.
- Despliegue en equipos con VRAM limitada: las versiones cuantizadas Q8_0, INT8, W4A8 y FP8 permiten ejecutar el modelo en GPUs de gama media sin descargar los 8,10 GB del BF16 completo, usando el paquete `Kandinsky-ImageSR-2.0-quant-base`.
- Automatización de pipelines de imagen a imagen: al ser un modelo de difusión image-to-image, puede encadenarse con otros nodos de ComfyUI (por ejemplo, generación previa con un modelo de texto a imagen y posterior ampliación con este modelo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el checkpoint BF16 de un solo archivo pesa 8,10 GB y el original 10,42 GB, por lo que la inferencia en BF16 requiere al menos esa cantidad de memoria más el overhead de activaciones.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; las versiones cuantizadas (Q8_0, INT8, W4A8, FP8) están pensadas para reducir el consumo de memoria, lo que sugiere compatibilidad con GPUs de gama media, pero no se especifican modelos concretos.
- Opciones de despliegue: ComfyUI con el nodo T8star's ComfyUI node (v1.1.0+; v1.2.0+ para FP8 con TorchAO). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de superresolución basados en difusión, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Comfy | no disponible | no aplica | no disponible | mit-and-apache-2.0 | Hugging Face (este repo) |
| Kandinsky-ImageSR-2.0 (original) | no disponible | no aplica | no disponible | no disponible en esta ficha | Hugging Face (kandinskylab) |
| Alternativas de superresolución por difusión | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un empaquetado comunitario, no un modelo entrenado por t8star; la calidad y el comportamiento dependen íntegramente de los pesos originales de Kandinsky Lab.
- La licencia figura como `mit-and-apache-2.0` con etiqueta `license: other`; conviene revisar el archivo LICENSE.md del repositorio antes de un uso comercial, ya que la combinación de licencias puede imponer condiciones adicionales.
- El checkpoint original de 10,42 GB solo soporta ×2 y ×4; la restauración ×1 requiere el checkpoint BF16 nuevo de 8,10 GB.
- Las versiones cuantizadas no pueden ejecutarse solas: necesitan un paquete base (`Kandinsky-ImageSR-2.0-quant-base` o el BF16 completo) y el nodo T8star en la versión adecuada.
- El nodo genérico Load Checkpoint de ComfyUI no es válido para este modelo; debe usarse Kandinsky ImageSR 2.0 Upscale.
- No hay información sobre sesgos, riesgo de alucinación visual ni limitaciones de resolución de entrada en la documentación disponible.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Kandinsky-ImageSR-2.0-Comfy
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Revisión concreta del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0/tree/44f95143faaac940723baba66e82ad01e8f0cba7
- Nodo de ComfyUI: https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8
- Workflow de restauración ×1: https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8/blob/main/example_workflows/Kandinsky-ImageSR-2.0-restore-x1.json
- Guía de instalación en inglés: https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8/blob/main/README.md#model-folders
- Guía de instalación en chino: https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8/blob/main/README.zh-CN.md#模型放在哪个目录
- Versión GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Versión INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Versión W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Documentación de optimizaciones y exportación FP8: https://github.com/kandinskylab/kandinsky-image-sr/blob/908daa1a26cf942b1ecb06a0b02cab5776e39bb6/docs/optimizations.md#export-and-run
