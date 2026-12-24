# Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx

## Resumen
Wan2.1-VACE-1.3B-diffusers-nbx es una adaptacion del modelo Wan2.1-VACE de 1.3B parametros, orientada a inferencia local sobre backend Triton, publicada por el usuario Neurobrix. El modelo base, Wan-AI/Wan2.1-VACE-1.3B-diffusers, es un modelo de difusion especializado en generacion y edicion de video con soporte de canal de condicionamiento visual (VACE), pensado para tareas de image-to-video y video-to-video guiadas por imagen o video de referencia. La pieza de Neurobrix anade el paquete de ejecucion propio (libreria `neurobrix`, tags `nbx` y `triton`) para que el modelo se pueda ejecutar sin depender del entorno estandar de diffusers.

Por el uso de tags y el tamano del repositorio (78,3 GB), se trata de un empaquetado listo para despliegue local con kernels Triton y pesos conversos, no de un modelo entrenado desde cero. Mantiene la licencia Apache 2.0 del modelo base y la misma capacidad de generacion de video corto a partir de fotogramas condicionantes.

La relevancia practica es doble: por un lado reduce la friccion de ejecutar un modelo de video de 1,3B en GPU de consumo o estaciones de trabajo locales; por otro, el repositorio esta restringido (gated) en Hugging Face, por lo que la adopcion exige aceptar condiciones de acceso antes de descargar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (familia Wan2.1, arquitectura DiT/video diffusion con condicionamiento VACE; el detalle interno no se especifica en la ficha del repositorio) |
| Parametros totales | 1,3 mil millones (1.3B, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la ficha solo indica tags `neurobrix`, `nbx`, `triton`; no se detallan niveles de precision) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje; la salida es video, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio de 78,3 GB con libreria `neurobrix`; los formatos concretos de los ficheros de pesos no se detallan en la informacion proporcionada |

## Arquitectura y entrenamiento
La informacion disponible identifica el modelo como un fine-tune del Wan-AI/Wan2.1-VACE-1.3B-diffusers, que pertenece a la familia Wan2.1 de modelos de difusion para video. Los modelos VACE extienden el pipeline de difusion con un mecanismo de control de video-versus-video, permitiendo condicionar la generacion con una secuencia de control o con una imagen inicial. El pipeline declarado en la ficha es `image-to-video`.

La aportacion de Neurobrix se centra en el empaquetado para ejecucion local: los tags `neurobrix`, `nbx` y `triton` indican que la inferencia se apoya en kernels Triton personalizados y en la libreria propia del autor en lugar de en el pipeline estandar de diffusers. No consta informacion sobre volumen de datos de entrenamiento, composicion del dataset, tecnicas de RLHF/DPO (no aplicables en un modelo generativo de video de difusion) ni innovaciones de decodificacion especulativa.

## Capacidades
- Generacion de video a partir de una imagen de entrada (pipeline `image-to-video`).
- Condicionamiento visual tipo VACE, orientado a edicion o transformacion de video a partir de una senal de control.
- Ejecucion local con backend Triton y libreria `neurobrix`.
- Inferencia sin dependencias obligatorias del stack estandar de diffusers.
- Generacion de video de resolucion y duracion limitadas por el modelo base; los valores exactos no estan disponibles en la ficha.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles (modelo de video, no de texto).
- Capacidades especiales adicionales (audio, thinking mode): no disponible.

## Casos de uso
- Generacion de clips cortos para redes sociales: a partir de una fotografia fija se produce un video animado de pocos segundos, con el coste de un modelo de 1,3B que cabe en una GPU de consumo.
- Prototipado de storyboards publicitarios: se parte de ilustraciones clave y el modelo interpola movimiento para previsualizar el montaje antes de filmar.
- Enriquecimiento de catalogos de producto: convertir imagenes de producto en clips rotativos para fichas de e-commerce, usando el condicionamiento por imagen inicial.
- Edicion y restilizado de video existente (video-to-video): el mecanismo VACE permite reestilizar una secuencia manteniendo la estructura original, util en postproduccion ligera.
- Generacion de material de fondo para videojuegos o prototipos de interfaz: clips de ambientes o animaciones cortas sin recurrir a motores 3D.
- Pruebas de concepto en investigacion sobre difusion de video: al ser un modelo pequeno (1,3B) y ejecutable en Triton, sirve como banco de pruebas reproducible para experimentos de edicion guiada.
- Demos locales y education: permite mostrar generacion de video en un portatil o equipo de escritorio sin acceso a infraestructura en la nube, siempre que se acepten las condiciones de acceso.
- Pipelines internos de automatizacion de video: integrable como paso de generacion dentro de un flujo de produccion local, siempre que la licencia Apache 2.0 y las condiciones de acceso lo permitan.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; por el tamano del modelo (1,3B parametros) y el tamano del repositorio (78,3 GB), el requisito dependera del nivel de precision y de la longitud y resolucion del video generado.
- GPU recomendadas: no se especifican; el uso de Triton sugiere GPUs NVIDIA compatibles con Triton (familia Ampere o superior).
- Cabe en GPU de consumo: altamente probable para un modelo de 1,3B, aunque no hay confirmacion explicita en la informacion proporcionada.
- Opciones de despliegue: libreria `neurobrix` con backend Triton; no consta soporte documentado de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a difusion de video).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx | 1,3B | No disponible | Apache 2.0 | Gated en Hugging Face | Ejecucion local con Triton / libreria `neurobrix` |
| Wan-AI/Wan2.1-VACE-1.3B-diffusers (base) | 1,3B | No disponible | Apache 2.0 | Publico | Modelo original del que deriva; pipeline diffusers estandar |
| Otros modelos de difusion de video de tamano similar | No disponible | No disponible | No disponible | No disponible | No hay datos verificables en la informacion proporcionada |

## Limitaciones y advertencias
- Acceso restringido: el repositorio esta marcado como gated, por lo que requiere aceptar condiciones en Hugging Face antes de descargar.
- Tamano del repositorio: 78,3 GB, lo que implica una descarga y un almacenamiento considerables.
- No se especifican los formatos de pesos, niveles de cuantizacion ni requisitos de VRAM; hay que validar la compatibilidad con el hardware propio antes de desplegar.
- Dependencia de la libreria `neurobrix` y de kernels Triton: menor portabilidad que un pipeline estandar de diffusers y riesgo de rotura con versiones de CUDA/Triton.
- Rendimiento y calidad de generacion no documentados con benchmarks; la licencia Apache 2.0 no garantiza idoneidad para uso comercial sin revisar las condiciones de acceso.
- Riesgo de artefactos y sesgos en la generacion de video inherente a los modelos de difusion; no se documentan medidas de mitigacion.
- Al ser un adaptador de un modelo base, no se detalla si el fine-tune altera la capacidad del original en edicion video-to-video.
- El modelo no procesa texto ni conversa: no debe evaluarse como un LLM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- Perfil del autor: https://huggingface.co/Neurobrix
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
