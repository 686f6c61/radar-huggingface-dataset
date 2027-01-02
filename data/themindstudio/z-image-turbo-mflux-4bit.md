# themindstudio/Z-Image-Turbo-mflux-4bit

## Resumen

Z-Image-Turbo-mflux-4bit es un espejo cuantizado a 4 bits del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, publicado por themindstudio. Se trata de una conversión optimizada para Apple Silicon (M1–M5) mediante MLX y el formato mflux, orientada a ejecutar localmente en macOS sin necesidad de GPU dedicada ni de terminal. El paquete ocupa aproximadamente 5,9 GB en el repositorio, lo que corresponde al modelo base de 6.000 millones de parámetros cuantizado a 4 bits.

El modelo resuelve un problema concreto: la generación de imágenes texto-a-imagen de alta calidad en hardware Apple, un ecosistema tradicionalmente desatendido por las herramientas de difusión basadas en CUDA. Z-Image-Turbo es un modelo destilado de 8 pasos, lo que reduce drásticamente los tiempos de inferencia frente a los modelos de difusión estándar de 20–50 pasos. La ficha está pensada para desarrolladores e investigadores que quieran evaluar el modelo antes de integrarlo en una aplicación de escritorio o en una pipeline local.

La licencia es Apache-2.0, heredada del modelo original, y el modelo soporta prompts en inglés y chino. No hay datos publicados de benchmarks ni métricas de rendimiento cuantitativas más allá de los 8 pasos de inferencia y el tamaño del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen destilado (8 pasos), base Tongyi-MAI/Z-Image-Turbo |
| Parametros totales | ~6B (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX/mflux) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 4 bits del modelo base Tongyi-MAI/Z-Image-Turbo, que según la model card es un modelo de difusión texto-a-imagen destilado de 6B de parámetros optimizado para inferencia en 8 pasos. La conversión a 4 bits se realiza mediante MLX, el framework de Apple Silicon, empaquetado con el formato mflux que permite ejecutar el modelo en macOS sobre chips M1 a M5.

No se proporcionan detalles sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. Tampoco se documenta la arquitectura interna del backbone de difusión (UNet o DiT) ni si el destilado a 8 pasos se obtuvo mediante métodos como LCM o rectified flow.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en 8 pasos de inferencia.
- Soporte de prompts en inglés y chino.
- Ejecución local en Apple Silicon (M1–M5) sin dependencia de GPU NVIDIA.
- Integración con la aplicación de escritorio MindCraft Studio y con flujos de MLX/mflux.
- Modelo destilado que reduce el número de pasos frente a modelos de difusión estándar.
- No se documentan capacidades de edición de imagen, inpainting, control por estructura (ControlNet) ni visión.

## Casos de uso

- Generación local de ilustraciones en macOS: ejecutar el modelo en un MacBook con chip M1–M5 mediante MLX, sin conexión a internet ni suscripción, usando la app de escritorio o mflux directamente.
- Prototipado rápido de assets visuales para diseño de producto: gracias a los 8 pasos de inferencia el ciclo de iteración sobre prompts es corto, adecuado para explorar variantes de estilo antes de fijar una dirección.
- Generación de imágenes en entornos oficiosos o de privacidad estricta: al correr completamente en local, los prompts y las imágenes no salen del equipo, lo que encaja en flujos donde no se puede usar un servicio en la nube.
- Integración en aplicaciones de escritorio para Mac: el formato safetensors de MLX permite cargar el modelo directamente desde Swift/Python con la librería mlx, sin dependencias de CUDA.
- Creación de contenido en inglés y chino: útil para equipos que generan prompts o material visual en ambos idiomas, con soporte declarado para las dos lenguas.
- Evaluación comparativa de cuantizaciones: el modelo sirve como referencia para medir la degradación de calidad al pasar de fp16 a 4 bits en MLX, dentro de pipelines de validación de cuantizaciones.
- Generación de imágenes en lotes para aplicaciones de bajo consumo: con 6B parámetros a 4 bits (~5,9 GB), el modelo cabe en memoria unificada de Macs de gama alta y puede usarse para generación por lotes sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 5,9 GB en disco para pesos a 4 bits; se requiere al menos ~6 GB de memoria unificada libre para cargar el modelo, más overhead de runtime MLX (no cuantificado en la información).
- GPU/plataforma recomendada: Apple Silicon M1 a M5 (requisito declarado en la model card); no se soporta oficialmente CUDA ni GPU dedicada.
- Cabe en consumer: sí, en Macs con memoria unificada suficiente (los modelos con 16 GB o más de memoria unificada son el escenario natural; los de 8 GB pueden quedar justos, sin dato confirmado).
- Opciones de despliegue: librería mlx, formato mflux, app de escritorio MindCraft Studio (Mac App Store); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se conoce el número de pasos de inferencia (8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-mflux-4bit (este) | ~6B (4-bit) | no disponible | 8 pasos de inferencia | apache-2.0 | Hugging Face, MLX/macOS |
| Tongyi-MAI/Z-Image-Turbo (base) | ~6B | no disponible | 8 pasos de inferencia | apache-2.0 | Hugging Face, upstream |
| filipstrand/Z-Image-Turbo-mflux-4bit | ~6B (4-bit) | no disponible | 8 pasos de inferencia | apache-2.0 | Hugging Face, MLX/macOS |

Los tres modelos comparten arquitectura y tamaño; la diferencia principal es el empaquetado y la orientación a plataforma (este repo es un espejo verificado para macOS Apple Silicon del paquete de filipstrand). No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan comparar la calidad de la cuantización a 4 bits frente al modelo base en fp16.
- La cuantización a 4 bits introduce degradación en la calidad de imagen, aunque no se cuantifica en la información disponible.
- La model card no documenta sesgos conocidos ni riesgos de alucinación visual, pero al ser un modelo de difusión puede generar contenido sesgado según el prompt y los datos de entrenamiento del modelo base.
- El soporte de idiomas declarado se limita a inglés y chino (en, zh); no se garantiza calidad en castellano.
- La licencia Apache-2.0 se hereda del modelo base; el autor indica que se debe revisar la licencia del modelo original antes de uso comercial.
- El modelo está orientado exclusivamente a Apple Silicon y macOS; no hay soporte documentado para CUDA, Linux ni Windows.
- El repositorio se publicó y actualizó el 2027-01-02 con 0 descargas y 0 likes, sin historial de mantenimiento que permita valorar su estabilidad.
- No se documentan capacidades de edición, inpainting ni condicionamiento por estructura.

## Enlaces

- Hugging Face: https://huggingface.co/themindstudio/Z-Image-Turbo-mflux-4bit
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repo origen del paquete: https://huggingface.co/filipstrand/Z-Image-Turbo-mflux-4bit
- App de escritorio MindCraft Studio: https://apps.apple.com/app/id6756837590?ct=hf_zimage_q4&mt=12
- Guía y documentación de prompts: https://themindstudio.cc/mindcraft/docs/tutorial/prompt-guide-z-image-turbo?utm_source=huggingface&utm_medium=model_card&utm_campaign=z_image_turbo_q4
- Web de MindCraft: https://themindstudio.cc/mindcraft?utm_source=huggingface&utm_medium=model_card&utm_campaign=z_image_turbo_q4
