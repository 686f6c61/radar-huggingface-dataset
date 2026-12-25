# TyKaoz/medgemma-2-26B-A4B-it-4bit

## Resumen

MedGemma 2 26B-A4B Instruct es un modelo de visión-lenguaje (VLM) médico de arquitectura Sparse-MoE construido sobre Gemma 4 y publicado por Google bajo la familia MedGemma. Esta ficha concreta corresponde a la cuantización 4-bit en formato MLX realizada por el usuario TyKaoz a partir de `google/medgemma-2-26B-A4B-it`, pensada para ejecutarse en Apple Silicon con `mlx-vlm` y un peso aproximado de 14 GB en disco.

El modelo resuelve tareas de imagen-texto a texto en dominio sanitario: interpretación de imágenes médicas, preguntas clínicas, resumen de informes y razonamiento multimodal. Su relevancia radica en que permite desplegar localmente, en equipos con memoria unificada de Apple, un VLM médico de 26B parámetros totales con activación dispersa (A4B), manteniendo el router de expertos en 8-bit para preservar la calidad de enrutamiento.

La ficha se limita a los datos disponibles en la información proporcionada; los apartados sin datos verificables se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse-MoE basada en Gemma 4 (vision-language, image-text-to-text) |
| Parametros totales | 26B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | A4B (aproximadamente 4B activos por token, según nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64; router de expertos (`router.proj`) en 8-bit |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, pipeline `image-text-to-text`) |
| Tamano del repositorio | 15.4 GB |
| Libreria de inferencia | mlx-vlm (no mlx-lm) |
| Modelo base | google/medgemma-2-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo es un VLM médico de arquitectura Sparse-MoE construido sobre Gemma 4, con 26B parámetros totales y aproximadamente 4B activos por token (nomenclatura A4B). Al ser una cuantización del modelo base de Google, la arquitectura subyacente, el proceso de entrenamiento, la composición del dataset, el número de tokens vistos y si hubo fases de RLHF o DPO no se detallan en la información proporcionada.

La innovación técnica de esta versión concreta es la conversión a MLX y la cuantización 4-bit con group size 64, manteniendo el router de expertos (`router.proj`) en 8-bit para no degradar la selección de expertos. El resultado es un checkpoint de aproximadamente 14 GB ejecutable en Apple Silicon mediante `mlx-vlm`.

## Capacidades

- Generación de texto e imagen-texto a texto en dominio médico (pipeline `image-text-to-text`).
- Razonamiento multimodal sobre imágenes médicas y consultas clínicas.
- Capacidad conversacional (tag `conversational`).
- Soporte multilingüe limitado a inglés y francés.
- Ejecución local en Apple Silicon mediante MLX.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión adicional, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente clínico de apoyo en consulta: el modelo puede responder preguntas médicas en inglés y francés sobre imágenes aportadas por el profesional, sirviendo como borrador que un clínico cualificado revisa antes de cualquier decisión.
- Educación médica y formación: generación de explicaciones sobre hallazgos en imágenes médicas para estudiantes, aprovechando la naturaleza multimodal del modelo.
- Triaje documental sanitario: extracción y resumen de información relevante de informes e imágenes escaneadas en entornos con requisitos de privacidad, al ejecutarse localmente en Apple Silicon sin enviar datos a la nube.
- Prototipado de aplicaciones de salud en macOS: integración en clientes nativos (como el cliente de chat de TyKaoz) mediante `mlx-vlm` para desarrolladores que necesitan un VLM médico local.
- Investigación en visión médica: evaluación de modelos MoE médicos cuantizados en 4-bit comparando calidad frente al modelo base en tareas de imagen-texto.
- Soporte en entornos con conectividad limitada: despliegue en portátiles Apple con memoria unificada suficiente para operar el modelo (~14 GB) sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 14 GB según la model card (memoria unificada en Apple Silicon).
- GPU recomendadas: equipos Apple Silicon con memoria unificada suficiente para alojar ~14 GB de pesos más overhead de inferencia (no se especifican modelos concretos en la información disponible).
- GPU consumer NVIDIA (RTX 4090, etc.): no aplica directamente, ya que el formato es MLX y la librería es `mlx-vlm`; no hay datos de despliegue en CUDA en la información proporcionada.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`). vLLM, llama.cpp, Ollama y TGI no están indicados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TyKaoz/medgemma-2-26B-A4B-it-4bit | 26B totales / ~4B activos (A4B) | no disponible | MLX 4-bit (safetensors) | Health AI Developer Foundations Terms | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/medgemma-2-26B-A4B-it | 26B totales / ~4B activos (A4B) | no disponible | no disponible | Health AI Developer Foundations Terms | Hugging Face (modelo base oficial) |
| Otras alternativas médicas VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: la model card advierte explícitamente de que las salidas no son consejo clínico y no deben usarse para diagnóstico o tratamiento sin revisión de un profesional cualificado.
- Limitaciones de idioma: solo inglés y francés; no hay soporte declarado de castellano.
- Restricciones de licencia: sujeta a los Health AI Developer Foundations Terms of Use; la Sección 3.2 prohíbe usos restringidos según la Prohibited Use Policy, cualquier uso que pudiera llevar a una autoridad reguladora sanitaria a considerar a Google fabricante de un dispositivo médico, y cualquier uso contrario a la legislación aplicable.
- Es una cuantización 4-bit no oficial realizada por un tercero (TyKaoz); la calidad puede diferir del modelo base y el router se mantiene en 8-bit como mitigación.
- Requiere `mlx-vlm` (no `mlx-lm`) y está orientado a Apple Silicon; no hay soporte CUDA documentado.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- En el momento de la consulta el repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/TyKaoz/medgemma-2-26B-A4B-it-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- MLX: https://github.com/ml-explore/mlx
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Política de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Autor: https://www.tykaoz.bzh
