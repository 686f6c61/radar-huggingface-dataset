# Neurobrix/Wan2.1-I2V-14B-480P-Diffusers-nbx

## Resumen

Wan2.1-I2V-14B-480P-Diffusers-nbx es una conversión del modelo Wan2.1 de imagen a vídeo (image-to-video) de Wan-AI, empaquetada por Neurobrix en su formato propietario NBX y orientada a inferencia local con kernels Triton. Genera clips de vídeo a partir de una imagen de entrada y una descripción textual, con resolución 480P, utilizando el backbone de 14.000 millones de parámetros de Wan2.1. Es relevante ahora porque permite ejecutar localmente un generador de vídeo de gran tamaño sin depender de APIs cerradas, con cuantización de precisión reducida y kernels de atención optimizados para GPU doméstica.

El repositorio ocupa 362,5 GB y está bajo licencia Apache 2.0, aunque el acceso en Hugging Face está restringido (gated) y requiere aceptar las condiciones del autor. La model card pública no publica idiomas soportados ni resultados de benchmarks propios, por lo que los datos de rendimiento del modelo base no están disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (image-to-video) basado en el backbone Wan2.1; no se detalla en la información disponible |
| Parámetros totales | ~14.000 millones (según el identificador del modelo) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantización | Formatos NBX del autor; se mencionan "cuantización de precisión mixta" y kernels Triton sin detallar tipos exactos |
| Idiomas soportados | No disponible (soporta prompts e imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | NBX (formato propietario de Neurobrix); no se ofrecen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint Wan-AI/Wan2.1-I2V-14B-480P-Diffusers en el formato NBX de Neurobrix, diseñado para inferencia local en GPU con kernels Triton. La arquitectura subyacente corresponde al modelo Wan2.1 de imagen a vídeo, un modelo de difusión condicionado por imagen y texto con 14.000 millones de parámetros. El wrapper NBX empaqueta los pesos y añade kernels aten-like optimizados para reducir requisitos de VRAM y latencia.

No se publican en la información disponible detalles del entrenamiento (número de tokens de vídeo, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas del pipeline de conversión). El modelo base Wan2.1 fue entrenado por Wan-AI, pero los datos específicos de su entrenamiento no se recogen en la model card de este repositorio.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video).
- Condicionamiento por prompt textual para controlar el contenido y el movimiento.
- Salida a resolución 480P.
- Optimizada para inferencia local en GPU con kernels Triton y precisión reducida.
- Pensada para ejecutarse con la librería neurobrix (no compatible directamente con pipelines de diffusers estándar al usar formato NBX).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo (no aplica a un modelo de difusión).

## Casos de uso

- Animación de fotografías para redes sociales: a partir de una imagen fija de producto o retrato, se genera un clip 480P de movimiento controlado por prompt, útil para crear contenido corto sin equipos de captura.
- Prototipado de previsualizaciones de cine y publicidad: el modelo permite obtener animáticas de bajo coste antes de pasar a producción con herramientas 3D o captura real.
- Reconstrucción de escenas para videojuegos e ilustración: se animan ilustraciones o conceptos de personajes a partir de un keyframe para validar dirección de arte.
- Generación de material de formación y e-learning: a partir de fotografías de procesos o productos se generan clips explicativos con movimientos suaves, aptos para vídeos internos.
- Creación de fondos animados para kioscos y señalización digital: el modelo produce bucles cortos a 480P que se pueden reescalar o integrar en pantallas sin recurrir a stock de pago.
- Investigación académica en difusión de vídeo: permite reproducir y comparar experimentos de image-to-video en local, con pesos abiertos bajo Apache 2.0, útil para estudios de método y ablaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; por el tamaño (~14B) y la mención de cuantización de precisión mixta, el modelo apunta a GPUs de 24 GB o superiores, pero no se confirma cifra exacta.
- GPU recomendadas: no disponibles en la información proporcionada; se indican genéricamente GPUs NVIDIA con soporte Triton.
- Capacidad en GPU de consumo: no confirmada; depende de la cuantización, no documentada aquí.
- Despliegue: librería neuróbrix (NBX); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. Este repositorio es una conversión del modelo Wan-AI/Wan2.1-I2V-14B-480P-Diffusers; la única alternativa directamente comparable es el checkpoint original de Wan-AI en formato diffusers, contra el cual no se publican métricas de rendimiento en este repo.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated en Hugging Face; requiere aceptar condiciones antes de descargar.
- Formato NBX propietario: la inferencia está atada a la librería neurobrix, lo que dificulta la integración con pipelines estándar de diffusers.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución del modelo base Wan2.1.
- Sin benchmarks ni idiomas documentados: no hay datos objetivos de calidad, sesgos ni cobertura lingüística en este repo.
- Riesgo de artefactos en vídeo generado por difusión (parpadeos, deformaciones de manos o texto) no cuantificado en esta ficha.
- Resolución limitada a 480P; no se documenta soporte de audio, texto en escena ni control de cámara avanzado.
- El tamaño del repositorio (362,5 GB) exige almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Wan2.1-I2V-14B-480P-Diffusers-nbx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P-Diffusers
- No se han encontrado papers, blogs, repos ni demos adicionales en la información disponible.
