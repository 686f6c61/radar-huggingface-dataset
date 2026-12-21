# Neurobrix/SANA-Video_2B_720p_diffusers-nbx

## Resumen

SANA-Video_2B_720p_diffusers-nbx es una conversión al formato NBX del modelo de generación de vídeo a partir de texto SANA-Video 2B 720p, desarrollado originalmente por Efficient-Large-Model (NVIDIA) y empaquetado por Neurobrix para inferencia local con kernels Triton. El modelo genera clips de vídeo a resolución 720p a partir de una descripción textual, con un total de 2.000 millones de parámetros, lo que lo sitúa en la categoría de modelos de difusión ligeros para vídeo.

La relevancia de esta ficha radica en que el repositorio original está orientado a la librería `diffusers`, mientras que esta variante `-nbx` emplea la librería propietaria `neurobrix` con aceleración Triton, pensada para despliegue local en GPU de consumo. El repositorio ocupa 55,2 GB y su acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es Apache 2.0, lo que permite uso comercial con atribución.

No se dispone de información detallada sobre la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks en la información proporcionada; los apartados correspondientes lo indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para texto-a-vídeo; detalles internos no publicados en la ficha) |
| Parametros totales | 2B (según el nombre del modelo: SANA-Video_2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo pesa 55,2 GB, compatible con pesos en precisión alta; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | formato NBX (librería `neurobrix`); el modelo base está en formato `diffusers` |
| Pipeline | text-to-video |
| Resolución de salida | 720p |
| Tamaño del repositorio | 55,2 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo de difusión para generación de vídeo a partir de texto (pipeline `text-to-video`), con 2.000 millones de parámetros y resolución de salida 720p. El modelo base es `Efficient-Large-Model/SANA-Video_2B_720p_diffusers`, lo que sugiere que la arquitectura subyacente es la de SANA-Video, pero no se detallan en la ficha el tipo de backbone (transformer de difusión, atención lineal, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica destacable de esta variante concreta es el empaquetado en formato NBX con kernels Triton (`triton`, `local-inference` en los tags), orientado a reducir la fricción de despliegue local frente al flujo estándar de `diffusers`. No se dispone de más detalles sobre el proceso de conversión ni sobre posibles optimizaciones de decodificación.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a resolución 720p.
- Inferencia local acelerada con Triton mediante la librería `neurobrix`.
- Integración con el ecosistema de modelos base `diffusers` (el modelo original).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.
- No se documentan capacidades de visión, audio ni modos de pensamiento (thinking) en la información disponible.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo 720p a partir de prompts textuales, adecuado para prototipado rápido de anuncios y creatividades antes de pasar a producción con herramientas de renderizado tradicionales.
- Creación de contenido para redes sociales: con 2B de parámetros y despliegue local vía Triton, permite generar borradores de vídeo en máquinas propias sin depender de APIs de pago, útil para equipos que necesitan iterar prompts con frecuencia.
- Prototipado de storyboards: guionistas y directores pueden convertir descripciones de escenas en clips de referencia para validar ritmo y composición antes del rodaje.
- Investigación en generación de vídeo: al ser una conversión de un modelo base `diffusers` con licencia Apache 2.0, sirve como punto de partida para fine-tuning o para estudiar el efecto de kernels Triton en la calidad y latencia de la difusión.
- Integración en pipelines de datos sintéticos: generación de vídeo sintético para aumentar datasets de entrenamiento de modelos de visión por computador, siempre que se respete la licencia y las condiciones de acceso gated.
- Demos interactivas en local: el formato NBX con Triton está pensado para inferencia local, lo que facilita montar demos en estaciones de trabajo con GPU sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2B de parámetros y un repositorio de 55,2 GB, el peso en disco sugiere pesos en precisión alta (posiblemente FP16/BF16 con múltiples componentes del pipeline de difusión); se recomienda al menos 16-24 GB de VRAM para inferencia en precisión completa, aunque no es un dato confirmado en la ficha.
- GPU recomendadas: no disponible. Por el tamaño del modelo (2B) y el uso de Triton, cabría esperar compatibilidad con GPU NVIDIA consumer de gama alta (RTX 4090, RTX 3090) y profesionales (A100, H100), pero no se especifica en la información proporcionada.
- ¿Cabe en consumer GPU?: no disponible de forma confirmada; el tamaño del repositorio (55,2 GB) excede la VRAM de muchas consumer GPU si se carga completo, por lo que puede requerir offloading o cuantización no documentada.
- Opciones de despliegue: librería `neurobrix` (formato NBX); el modelo base es compatible con `diffusers`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión de vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base `Efficient-Large-Model/SANA-Video_2B_720p_diffusers` es el punto de comparación directo (misma arquitectura y parámetros, formato `diffusers` en lugar de NBX). No se indica "no disponible" para el resto de comparativas por falta de datos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SANA-Video_2B_720p_diffusers-nbx (este) | 2B | no disponible | Apache 2.0 | NBX (neurobrix) | Conversión con Triton, acceso gated |
| Efficient-Large-Model/SANA-Video_2B_720p_diffusers | 2B | no disponible | Apache 2.0 (según modelo base) | diffusers | Modelo original |
| Otros modelos de vídeo | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear flujos automatizados de CI/CD.
- Tamaño del repositorio elevado (55,2 GB): requiere espacio en disco y ancho de banda considerables; puede no caber en GPUs consumer sin técnicas de offloading no documentadas.
- Dependencia de la librería `neurobrix`: no es una librería estándar del ecosistema (a diferencia de `diffusers`), lo que puede limitar la portabilidad y el soporte comunitario.
- Sin datos de benchmarks: no es posible evaluar la calidad de generación frente a alternativas con números objetivos.
- Sin información sobre sesgos, alucinación visual o limitaciones de idioma en los prompts: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y del acceso gated por si añaden restricciones adicionales.
- Modelo de difusión de vídeo: la generación de vídeo sintético puede producir contenido incorrecto o no deseado; se recomienda moderación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/SANA-Video_2B_720p_diffusers-nbx
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2B_720p_diffusers
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
