# Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx

## Resumen

Wan2.1-VACE-1.3B-diffusers-nbx es una redistribucion del modelo Wan2.1-VACE-1.3B-diffusers de Wan-AI, publicada por el usuario Neurobrix bajo el formato y la libreria propios "neurobrix" (etiqueta nbx), orientada a inferencia local acelerada con Triton. Se trata de un modelo de generacion de video condicionada por imagen (pipeline image-to-video), con 1.300 millones de parametros, disenado para tareas de generacion y edicion de video a partir de una imagen de entrada y, por la naturaleza de la familia VACE (Versatile and Composable Video Editing), tambien para tareas composicionales de video como referencia, edicion guiada y transferencia de movimiento.

El modelo base pertenece a la familia Wan2.1 de Wan-AI y se distribuye con licencia Apache 2.0. Esta variante concreta anade una capa de empaquetado y runtime (Triton, inferencia local) que busca facilitar el despliegue en hardware de consumo sin depender de infraestructura en la nube. El repositorio ocupa 58,7 GB, lo que indica que incluye pesos en varios formatos o precisiones ademas del checkpoint principal.

Es relevante ahora porque la generacion de video local con modelos de ~1.3B parametros se ha convertido en un caso de uso viable en GPUs de consumo, y esta redistribucion apunta explicitamente a ese escenario (tags "local-inference", "triton"). No obstante, el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video, familia Wan2.1-VACE; detalles de backbone no especificados en la informacion proporcionada) |
| Parametros totales | 1.300 millones (1.3B, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de difusion de video; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el repo de 58,7 GB sugiere multiples precisiones, pero no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria "neurobrix", formato nbx; el modelo base usa diffusers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por el nombre y el pipeline declarado (image-to-video), se trata de un modelo de difusion para generacion de video de la familia Wan2.1-VACE (Versatile and Composable Video Editing) de Wan-AI, en su variante de 1.3B parametros. El modelo base se distribuye en formato diffusers, y esta variante lo reempaqueta para la libreria neurobrix con soporte de kernels Triton para inferencia local.

No se proporcionan datos sobre el numero de tokens o frames de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de esta redistribucion mas alla del empaquetado nbx y la integracion con Triton. Cualquier afirmacion sobre detalles de entrenamiento o arquitectura interna quedaria fuera de la informacion disponible.

## Capacidades

- Generacion de video condicionada por imagen (image-to-video): produce una secuencia de video a partir de una imagen de entrada.
- Edicion y composicion de video: la familia VACE esta orientada a tareas versatiles y componibles de edicion de video (referencia, control de movimiento, edicion guiada), aunque esta ficha no detalla que subtareas estan expuestas en esta variante concreta.
- Inferencia local acelerada: integracion con Triton y la libreria neurobrix para ejecucion en hardware propio.
- Capacidades de texto, razonamiento, codigo, matematicas, tool calling, agentes o multilingue: no disponibles; no es un modelo de lenguaje, sino un modelo de difusion de video.
- Modo thinking, vision o audio: no disponible (la entrada es imagen y la salida es video).

## Casos de uso

- Prototipado de video generativo en local: un desarrollador puede generar clips cortos a partir de imagenes fijas en su propia GPU, sin enviar datos a servicios en la nube, gracias al empaquetado orientado a inferencia local con Triton.
- Animacion de imagenes para redes sociales o marketing: convertir una fotografia de producto o un fotograma clave en un clip animado de duracion corta para piezas promocionales.
- Previsualizacion de storyboards: generar animaticos rapidos a partir de ilustraciones o keyframes antes de producir el video final con pipelines mas pesados.
- Edicion de video asistida: usar la capacidad VACE del modelo base para tareas de edicion composicional (por ejemplo, transferir movimiento o aplicar referencias) en flujos de postproduccion de bajo coste.
- Investigacion en difusion de video: servir como checkpoint de 1.3B parametros para experimentos de fine-tuning o comparacion de tecnicas de muestreo en un entorno reproducible.
- Integracion en pipelines de generacion de contenido por lotes: al ser un modelo pequeno (1.3B) y con licencia Apache 2.0, puede ejecutarse en servidores con GPUs de gama media para producir variaciones de video de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de difusion de 1.3B parametros, la inferencia en precision completa suele requerir del orden de 8-16 GB de VRAM, y menos con cuantizacion, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles. El tag "local-inference" sugiere compatibilidad con GPUs de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: probablemente si, dado el tamano de 1.3B parametros y la orientacion a inferencia local, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: libreria neurobrix con kernels Triton (segun los tags). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-VACE-1.3B-diffusers-nbx (este) | 1.3B | no aplica (video) | no disponible | Apache 2.0 | Gated en Hugging Face |
| Wan-AI/Wan2.1-VACE-1.3B-diffusers (base) | 1.3B | no aplica (video) | no disponible | Apache 2.0 (segun el repo derivado) | Publico en Hugging Face |
| Otras variantes de la familia Wan2.1 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Sesgos conocidos: no disponibles; los modelos de difusion de video pueden heredar sesgos de sus datos de entrenamiento, pero no se documentan aqui.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir artefactos, incoherencias temporales o contenido no fiel a la imagen de entrada; no hay evaluaciones publicadas en la informacion disponible.
- Limitaciones de contexto o idioma: no aplica contexto de texto; no se documentan capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del acceso gated y los terminos del modelo base Wan-AI.
- Caveats para produccion: el proyecto usa una libreria propia (neurobrix) menos extendida que diffusers, lo que puede implicar menor soporte comunitario, dependencias especificas de Triton y posible fragmentacion de herramientas. El tamano del repo (58,7 GB) exige espacio en disco considerable. No hay resultados de benchmarks ni documentacion de latencia que permitan estimar costes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Wan2.1-VACE-1.3B-diffusers-nbx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
