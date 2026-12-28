# Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx

## Resumen

Wan2.1-VACE-1.3B-diffusers-nbx es un paquete de inferencia en formato nbx (Neurobrix) para el modelo de generación de vídeo Wan2.1-VACE-1.3B en su variante diffusers. Lo publica la organización Neurobrix, no el autor original del modelo, y está orientado a ejecución local mediante kernels Triton. Es, por tanto, una conversión orientada al rendimiento y al despliegue en hardware local del modelo Wan-AI/Wan2.1-VACE-1.3B-diffusers, no un modelo entrenado desde cero.

El pipeline declarado es image-to-video, con tarea de vídeo (VACE: All-in-One Video Creation and Editing) sobre 1,3 mil millones de parámetros. Su relevancia práctica radica en que permite ejecutar localmente un modelo de generación y edición de vídeo de tamaño contenido, con licencia Apache 2.0, sin depender de infraestructura en la nube. El repositorio ocupa 19,6 GB y acumula 732 descargas, con acceso restringido (gated) que exige aceptar condiciones antes de la descarga.

La información pública disponible en la ficha de Hugging Face es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks; los apartados correspondientes recogen únicamente lo que consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (variante diffusers); detalles internos no disponibles |
| Parametros totales | 1,3 mil millones (según el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | nbx (librería neurobrix); repo de 19,6 GB |

## Arquitectura y entrenamiento

Se trata de una conversión del modelo base Wan-AI/Wan2.1-VACE-1.3B-diffusers al formato nbx de Neurobrix, con kernels Triton y enfoque en inferencia local. Al estar etiquetado como `base_model:finetune`, el contenido es un reempaquetado o ajuste del modelo original de Wan-AI, no un entrenamiento nuevo de Neurobrix.

No consta en la información proporcionada el número de tokens, la composición del dataset, ni si el modelo original empleó técnicas como RLHF, DPO o decodificación especulativa. Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá del uso de Triton estar orientado a inferencia local.

## Capacidades

- Generación de vídeo a partir de imágenes (pipeline image-to-video declarado).
- Edición y creación de vídeo conforme a la tarea VACE del modelo base (All-in-One Video Creation and Editing).
- Ejecución local en hardware propio mediante la librería neurobrix y kernels Triton.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Otras modalidades (visión, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado local de animación de imágenes fijas: convertir fotografías o ilustraciones en clips de vídeo sin depender de servicios en la nube, aprovechando el tamaño reducido de 1,3B para mantener todo en una máquina local.
- Creación de contenido para redes sociales: generar clips cortos animados a partir de una imagen de portada o de un producto, con inferencia repetible y controlada por el usuario.
- Edición de vídeo asistida por modelo generativo: usar las capacidades VACE del modelo base para rellenar, modificar o extender escenas a partir de una imagen de referencia.
- Investigación en difusión para vídeo: analizar y experimentar con una variante diffusers de 1,3B en un entorno local reproducible y bajo licencia Apache 2.0.
- Evaluación de la stack Neurobrix/Triton: servir de caso de prueba para medir rendimiento de inferencia local frente a implementaciones estándar de diffusers.
- Integración en pipelines creativos automatizados: encadenar la generación de vídeo a partir de bancos de imágenes gestionados por script, con la ventaja de que el acceso gated obliga a aceptar condiciones de uso una sola vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,3 mil millones de parámetros, una estimación razonable es de varios GB en precisión media, aunque no hay datos oficiales en la ficha.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada (el uso de Triton sugiere GPU con soporte de kernels compatibles, pero no se especifica).
- Opciones de despliegue: librería neurobrix con kernels Triton; no se listan alternativas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pipeline | Notas |
|---|---|---|---|---|---|
| Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx | 1,3B | No disponible | Apache 2.0 | image-to-video | Conversión nbx + Triton, acceso gated |
| Wan-AI/Wan2.1-VACE-1.3B-diffusers | 1,3B (según nombre) | No disponible | No disponible en esta ficha | Diffusers | Modelo base original del que deriva |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para realizar una comparación de rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Es una conversión de terceros (Neurobrix), no el modelo oficial de Wan-AI; la calidad y el comportamiento pueden depender de la implementación nbx/Triton.
- No hay información pública sobre sesgos, idiomas soportados ni composición de los datos de entrenamiento originales en esta ficha.
- Riesgo de alucinación y artefactos en la generación de vídeo: no se detalla en la información disponible, pero es un parámetro de evaluación que el usuario debería comprobar en sus propios casos.
- Licencia Apache 2.0 en la ficha; deben verificarse las condiciones del modelo base original antes de uso comercial.
- El tamaño del repositorio (19,6 GB) implica requisitos de almacenamiento considerables y tiempos de descarga relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx
- Modelo base en Hugging Face: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
