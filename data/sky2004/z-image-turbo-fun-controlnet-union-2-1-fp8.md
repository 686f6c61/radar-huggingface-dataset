# sky2004/Z-Image-Turbo-Fun-Controlnet-Union-2.1-FP8

## Resumen

Z-Image-Turbo-Fun-ControlNet-Union-2.1-FP8 es una conversión de formato a FP8 (float8_e4m3fn) del modelo de difusión Z-Image-Turbo-Fun-ControlNet-Union-2.1, publicado por Alibaba PAI y redistribuido por el usuario sky2004. Se trata de un modelo de generación de imágenes con ControlNet de tipo Union (un único módulo que admite múltiples modalidades de condicionamiento), pensado para integrarse en ComfyUI mediante parches de modelo (`model_patches`).

El propósito de esta variante no es cambiar la arquitectura ni reentrenar, sino reducir el peso en disco y en memoria para hacer viable la inferencia en GPUs con poca VRAM, como la T4 gratuita de Colab. Los pesos 2D y las matrices de mayor dimensión se convierten a float8_e4m3fn, mientras que las normas, los sesgos y `control_noise_refiner.0.after_proj.weight` se mantienen en su precisión original.

El modelo base pertenece a la familia Z-Image-Turbo, orientada a generación de imágenes rápida (variante configurada para 8 pasos), y se distribuye bajo licencia Apache-2.0. Esta conversión tiene un tamaño de repositorio de 3,4 GB y, en el momento de la consulta, no registra descargas ni valoraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con ControlNet Union (familia Z-Image-Turbo); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | FP8 (float8_e4m3fn) en matrices 2D y pesos de mayor dimensión; normas, sesgos y `control_noise_refiner.0.after_proj.weight` en precisión original |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (conversión FP8 para ComfyUI `model_patches`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de identificar el modelo como un sistema de difusión con ControlNet de tipo Union. El ControlNet Union permite aplicar una única red de control que admite varias modalidades de condicionamiento (por ejemplo, bordes, profundidad o pose), en lugar de requerir un ControlNet distinto por cada tipo de señal. El sufijo "2602, 8steps" indica una configuración optimizada para 8 pasos de muestreo.

Esta ficha corresponde a una conversión de formato, no a un entrenamiento nuevo: los pesos proceden de `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2602-8steps.safetensors` del repositorio de Alibaba PAI. No se dispone de datos sobre número de tokens, composición del dataset, ni sobre si hubo RLHF o DPO. Como innovación técnica destacable de esta variante, la conversión a FP8 permite cargar el modelo en GPUs con poca memoria, y ComfyUI realiza un `manual_cast` que devuelve los pesos a FP16 en el momento del cálculo.

## Capacidades

- Generación de imágenes condicionada mediante ControlNet Union, con soporte para múltiples modalidades de control en un solo módulo.
- Muestreo rápido: la variante está configurada para 8 pasos.
- Integración con ComfyUI a través de `model_patches`, con carga en GPUs de baja VRAM.
- Control de la intensidad del condicionamiento: el autor recomienda un valor de control de aproximadamente 0,65; valores cercanos a 0,85 producen resultados lavados.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión o audio, dado que es un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en entornos con poca VRAM: al estar convertido a FP8, el modelo puede cargarse en una T4 gratuita de Colab o en GPUs consumer con memoria limitada, usando ComfyUI con `model_patches`.
- Flujos de trabajo de ControlNet en ComfyUI: el formato Union permite aplicar condicionamiento por bordes, profundidad o pose desde un único módulo, simplificando los grafos de nodos.
- Prototipado rápido de pipelines de imagen: la configuración de 8 pasos reduce el tiempo de muestreo, lo que facilita iterar sobre prompts y parámetros de control.
- Pruebas de concepto en investigación: útil para evaluar el comportamiento de ControlNet Union sin necesidad de hardware de gama alta.
- Producción con restricciones de memoria: en servidores con GPUs modestas, la conversión FP8 reduce la huella de memoria del modelo respecto a los pesos originales.
- Educación y demostraciones: al caber en GPUs consumer y en entornos gratuitos, permite mostrar técnicas de condicionamiento de difusión en talleres o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,4 GB en disco y está pensado para GPUs de baja RAM, como la T4 gratuita de Colab.
- GPU recomendadas: el autor cita explícitamente la T4 de Colab como objetivo; no se especifican otras GPU.
- Compatibilidad con GPU consumer: sí, según el propósito declarado de la conversión (GPUs de baja RAM).
- Opciones de despliegue: ComfyUI con `model_patches` y `manual_cast` a FP16 en tiempo de cálculo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño de repo | Licencia | Notas |
|---|---|---|---|---|
| Z-Image-Turbo-Fun-Controlnet-Union-2.1-FP8 (este) | FP8 (e4m3fn) | 3,4 GB | Apache-2.0 | Conversión para GPUs de baja VRAM |
| Z-Image-Turbo-Fun-Controlnet-Union-2.1 (base) | Precisión original | no disponible | Apache-2.0 | Modelo original de Alibaba PAI |
| Versión "lite" del ControlNet | no disponible | no disponible | no disponible | El autor indica que la versión completa de 15 capas es mucho más fuerte que la lite |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados más allá de lo indicado.

## Limitaciones y advertencias

- Es una conversión de formato únicamente: no se ha reentrenado ni mejorado el modelo base.
- La intensidad de control debe ajustarse con cuidado: alrededor de 0,65 es lo recomendado; valores de 0,85 producen salidas lavadas.
- La versión completa de 15 capas es mucho más fuerte que la versión lite, lo que puede requerir ajustes adicionales de parámetros.
- No hay información sobre sesgos, riesgo de alucinación visual ni limitaciones de idioma.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Alibaba PAI.
- El repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento en producción.
- El uso de `manual_cast` en ComfyUI implica que el cálculo se realiza en FP16, por lo que el ahorro de memoria se produce en el almacenamiento y la carga, no necesariamente en el pico de cómputo.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/sky2004/Z-Image-Turbo-Fun-Controlnet-Union-2.1-FP8
- Modelo base: https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1
