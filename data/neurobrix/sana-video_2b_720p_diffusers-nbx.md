# Neurobrix/SANA-Video_2B_720p_diffusers-nbx

## Resumen

SANA-Video_2B_720p_diffusers-nbx es una distribución empaquetada para inferencia local del modelo de generación de vídeo a partir de texto SANA-Video_2B_720p, desarrollado originalmente por Efficient-Large-Model y redistribuido por Neurobrix bajo el formato y la librería propietarios `nbx` con kernels en Triton. El modelo es un generador text-to-video de aproximadamente 2.000 millones de parámetros (nomenclatura 2B del ID y del modelo base) orientado a la síntesis de clipos en resolución 720p, según indica el propio identificador del checkpoint.

La relevancia de esta ficha radica en que el checkpoint de Neurobrix se publica con licencia Apache 2.0 y con el objetivo declarado de habilitar inferencia local con aceleración Triton, lo que lo diferencia de otras distribuciones centradas en servicios en la nube. No obstante, el acceso al repositorio está restringido (gated) y el tamaño del repo es de 73,6 GB, dos factores que condicionan tanto la descarga como el despliegue. La información pública disponible en la model card es muy limitada: no se detallan arquitectura interna, datos de entrenamiento, benchmarks ni idiomas soportados.

La ficha describe, por tanto, lo que puede verificarse en los metadatos del repositorio y marca explícitamente como «no disponible» todo aquello que la información proporcionada no cubre, evitando cualquier inferencia sobre datos no publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el ID indica SANA-Video, modelo base de generación de vídeo; no se detalla la arquitectura interna) |
| Parametros totales | Aproximadamente 2B (según la nomenclatura del ID y del modelo base, no confirmado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el campo de idiomas del repo aparece vacío) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; el repo se distribuye bajo la librería `neurobrix`, con un tamaño de 73,6 GB, lo que sugiere pesos en precisión completa o mixta junto con componentes adicionales |
| Pipeline | text-to-video |
| Tamano del repositorio | 73,6 GB |
| Acceso | Restringido (gated): requiere aceptar las condiciones en Hugging Face |
| Modelo base | Efficient-Large-Model/SANA-Video_2B_720p_diffusers |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles de la arquitectura interna del modelo más allá de su clasificación en el pipeline `text-to-video` y de la referencia al modelo base `Efficient-Large-Model/SANA-Video_2B_720p_diffusers`, que sugiere una implementación en formato Diffusers del modelo SANA-Video de 2B para vídeo a 720p. No se confirma si se trata de un transformer de difusión, un modelo híbrido ni el mecanismo de atención empleado.

Tampoco se dispone de datos sobre el entrenamiento: no constan el número de tokens, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones técnicas del tipo decodificación especulativa o atención lineal. Esta distribución de Neurobrix añade un envoltorio propio (`neurobrix`, con kernels Triton orientados a inferencia local) cuyo funcionamiento interno concreto tampoco se describe en la información disponible.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) como tarea principal declarada en el pipeline.
- Salida orientada a resolución 720p, según la nomenclatura del checkpoint.
- Ejecución en inferencia local mediante la librería `neurobrix` y kernels Triton.
- Capacidad de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- B-roll generativo para piezas de vídeo cortas: el modelo puede generar clips breves a partir de `prompts` textuales que posteriormente se integran en editores como material de apoyo visual, evitando licencias de banco de imágenes.
- Prototipado de storyboards: equipos de preproducción pueden iterar rápidamente sobre descripciones textuales para evaluar composición y ambientación antes de rodar, reduciendo el coste de producción previa.
- Generación de contenido para redes sociales en formato corto: clips sintéticos para pruebas de concepto o publicaciones experimentales, siempre que la licencia Apache 2.0 y los términos de acceso lo permitan.
- Creación de anuncios o visuales de producto en fase de ideación: útil para validar direcciones creativas con clientes sin encargar renders 3D ni rodajes.
- Investigación en generación de vídeo: el repositorio, orientado a inferencia local con kernels Triton, sirve como base para experimentos de reproducción, estudio de latencias y comparación de cuantizaciones.
- Pipelines de aumento de datos sintéticos: generación de clips etiquetados por texto para alimentar modelos auxiliares de clasificación o detección sobre escenas sintéticas.
- Demos y aplicaciones interactivas en local: integración en herramientas de escritorio o notebooks que consumen la librería `neurobrix` sin depender de APIs de terceros, condicionado a aceptar las condiciones de acceso al repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño del repositorio es de 73,6 GB, por lo que se requiere capacidad de almacenamiento significativa; la VRAM de inferencia dependerá del formato de pesos y de las cuantizaciones disponibles, que no se documentan.
- GPU recomendadas: no disponibles. No constan pruebas publicadas en A100, H100, RTX 4090 ni otras tarjetas.
- Cabeza en GPU de consumo: no disponible; sin datos de VRAM por cuantización no puede confirmarse.
- Opciones de despliegue: librería `neurobrix` (con soporte Triton) según los metadatos del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/SANA-Video_2B_720p_diffusers-nbx | ~2B (según ID) | No disponible (720p según ID) | text-to-video | Apache 2.0 | Gated en Hugging Face |
| Efficient-Large-Model/SANA-Video_2B_720p_diffusers | ~2B (según ID) | No disponible (720p según ID) | text-to-video | No disponible en esta ficha | Repo base referenciado |
| Otras alternativas de text-to-video locales | No disponible | No disponible | text-to-video | No disponible | No disponible |

La única alternativa comparable identificable a partir de la información disponible es el propio modelo base `Efficient-Large-Model/SANA-Video_2B_720p_diffusers`, del que esta distribución es un `finetune` o paquete derivado. No se dispone de datos de rendimiento que permitan una comparación cuantitativa con otros modelos de generación de vídeo.

## Limitaciones y advertencias

- El acceso al repositorio está restringido (gated): es obligatorio aceptar las condiciones de la model card en Hugging Face antes de descargar los 73,6 GB del repo.
- No se documentan sesgos conocidos ni riesgos específicos de generación de contenido inapropiado; los modelos text-to-video de uso general suelen ser susceptibles a sesgos de representación y a la producción de contenido no deseado, pero aquí no hay confirmación publicada.
- Riesgo de alucinación visual: no disponible como dato documentado; no obstante, no hay evaluación publicada sobre fidelidad de la generación respecto al `prompt`.
- La ausencia de benchmarks impide garantizar el rendimiento en producción y comparar objetivamente con alternativas.
- No se especifican idiomas soportados para los `prompts`, lo que limita la planificación de despliegues multilingües.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que las restricciones del acceso gated y las del modelo base no añadan condiciones adicionales.
- La dependencia de la librería propietaria `neurobrix` (con kernels Triton) introduce un requisito de compatibilidad con el stack CUDA/Triton del entorno, no detallado en la información disponible.
- La longitud de contexto (duración máxima del vídeo generado) no está documentada, lo que impide planificar su uso para clips de longitud concreta.

## Enlaces

- [Ficha en Hugging Face: Neurobrix/SANA-Video_2B_720p_diffusers-nbx](https://huggingface.co/Neurobrix/SANA-Video_2B_720p_diffusers-nbx)
