# Neurobrix/CogVideoX-5b-I2V-nbx

## Resumen

Neurobrix/CogVideoX-5b-I2V-nbx es una adaptación del modelo de generación de vídeo imagen-a-vídeo CogVideoX-5b-I2V de zai-org (Zhipu AI), empaquetada por Neurobrix para inferencia local mediante su runtime propio basado en Triton. El modelo conserva la arquitectura y los pesos del CogVideoX-5b-I2V original (un modelo de difusión de tipo DiT con unos 5.000 millones de parámetros) y añade compatibilidad con el formato NBX y el stack de ejecución de Neurobrix, orientado a reducir la dependencia de infraestructura cloud en cargas de generación de vídeo.

El interés de esta ficha radica en que permite ejecutar un modelo de vídeo de 5B en hardware local con un runtime optimizado, algo relevante para desarrolladores que necesitan pipelines de vídeo reproducibles sin depender de APIs externas. El repositorio ocupa 67,9 GB, está sujeto a la licencia CogVideoX y requiere acceso restringido (gated) en Hugging Face: hay que aceptar las condiciones antes de descargarlo.

No se dispone de información publicada sobre idiomas soportados, cuantizaciones específicas ni benchmarks en la información proporcionada; todos esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de tipo DiT (base: zai-org/CogVideoX-5b-I2V) |
| Parametros totales | ~5.000 millones (según nombre y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cogvideox-license (acceso restringido / gated) |
| Formato de pesos | formato NBX (runtime Neurobrix); tamaño de repo 67,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CogVideoX-5b-I2V de zai-org: un modelo de difusión con backbone transformer (DiT) condicionado por una imagen de entrada, que genera una secuencia de vídeo a partir de esa imagen. El paquete de Neurobrix añade un runtime de inferencia local basado en Triton y un formato de pesos propio (NBX), pensado para ejecutar el modelo sin depender de servicios cloud.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (número de tokens, composición, uso de RLHF/DPO) ni sobre innovaciones técnicas adicionales introducidas por Neurobrix más allá del empaquetado y el runtime Triton. Cualquier dato de entrenamiento debe consultarse en la model card del modelo base zai-org/CogVideoX-5b-I2V.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video).
- Inferencia local mediante runtime Neurobrix con kernels Triton.
- Compatibilidad con el formato de pesos NBX del ecosistema Neurobrix.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión general (más allá de la condición de imagen) ni multilingüismo.

## Casos de uso

- Generación de clips a partir de imágenes fijas en pipelines de contenido: el modelo toma una imagen y produce una secuencia de vídeo, útil para prototipado rápido de storyboards o animaciones de producto.
- Automatización de marketing y redes sociales: convertir fotos de producto en vídeos cortos sin salir del entorno local, evitando costes de API y problemas de privacidad.
- Investigación en generación de vídeo: el runtime Triton y el formato NBX permiten experimentar con el modelo en clústeres propios y comparar configuraciones de inferencia.
- Prototipado de efectos visuales: generar variaciones de movimiento a partir de un frame clave para evaluar composiciones antes de pasar a producción.
- Pipelines de datos sintéticos: producir vídeos etiquetados a partir de imágenes para entrenar o evaluar otros modelos de visión.
- Demos y aplicaciones interactivas offline: al ejecutarse en local con Neurobrix, se puede integrar en herramientas de escritorio o entornos sin conexión a internet.
- Evaluación de infraestructura: medir rendimiento de kernels Triton y del formato NBX frente a otras implementaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (67,9 GB) sugiere que la carga completa de pesos en precisión de entrenamiento requiere del orden de decenas de GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible; no se especifica.
- Opciones de despliegue: runtime Neurobrix con Triton (librería `neurobrix`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/CogVideoX-5b-I2V-nbx | ~5B | no disponible | no disponible | cogvideox-license | Gated en HF |
| zai-org/CogVideoX-5b-I2V (base) | ~5B | no disponible | no disponible | cogvideox-license | HF |
| Otros modelos image-to-video de ~5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia cogvideox-license: revisar las restricciones de uso comercial antes de integrarlo en producción.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- No se especifican idiomas soportados ni limitaciones de contexto.
- Dependencia del runtime Neurobrix y del formato NBX: la portabilidad a otros stacks (vLLM, Diffusers, ComfyUI) no está garantizada por la información disponible.
- El tamaño del repositorio (67,9 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- Al ser un finetune/empaquetado de un modelo base, el comportamiento cualitativo dependerá en gran medida de CogVideoX-5b-I2V; conviene validar en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/CogVideoX-5b-I2V-nbx
- Modelo base: https://huggingface.co/zai-org/CogVideoX-5b-I2V
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repos, demos).
