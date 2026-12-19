# snow884/forbidden-peach-the-painter

## Resumen

`snow884/forbidden-peach-the-painter` es un adaptador LoRA para el modelo de generacion de video texto-a-video Wan 2.2 T2V A14B, desarrollado por el usuario snow884. No es un modelo de lenguaje ni un modelo base: se trata de un LoRA de personaje ("character LoRA") entrenado sobre el personaje Forbidden Peach, con la palabra de activacion `fpchr0thepainter`, destinado a la generacion de video con la identidad visual de dicho personaje.

El repositorio incluye pesos para los dos expertos de ruido de Wan 2.2 (low-noise y high-noise), un retrato de referencia y el video fuente empleado en el entrenamiento. El tamano del repositorio es de 0,3 GB, coherente con un adaptador LoRA y no con un modelo completo. La licencia declarada es "other", heredada en la practica de las condiciones del modelo base y de la plataforma Forbidden Peach.

Su relevancia es acotada: interesa a quienes generan video con Wan 2.2 y quieren reproducir un personaje concreto de forma consistente. No aporta capacidades de razonamiento, codigo ni texto, y no dispone de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan 2.2 T2V A14B, con expertos low-noise y high-noise |
| Parametros totales | no disponible (adaptador LoRA; el modelo base A14B tiene aproximadamente 14 000 millones de parametros) |
| Parametros activos | no disponible (el modelo base Wan 2.2 T2V A14B es de tipo MoE con dos expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de texto depende del modelo base) |
| Licencia | other |
| Formato de pesos | no disponible (archivos de adaptador LoRA; el repo ocupa 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Wan-AI/Wan2.2-T2V-A14B, un modelo de difusion texto-a-video de la familia Wan 2.2 que emplea una arquitectura de mezcla de expertos con dos expertos de ruido (high-noise y low-noise). El LoRA proporciona pesos especificos para ambos expertos, de modo que la identidad del personaje se inyecta en las dos fases del proceso de denoising.

No se dispone de informacion sobre el numero de pasos de entrenamiento, el dataset utilizado (salvo el retrato y el video fuente incluidos en el repositorio), la resolucion o duracion de los clips de entrenamiento, ni sobre tecnicas de regularizacion o metodos de ajuste fino. Tampoco se documenta el rango del LoRA ni el factor de escala recomendado. La unica indicacion operativa es la palabra de activacion `fpchr0thepainter`.

## Capacidades

- Generacion de video texto-a-video con la identidad visual del personaje Forbidden Peach cuando se incluye la palabra de activacion `fpchr0thepainter` en el prompt.
- Consistencia de personaje entre planos, que es el objetivo declarado del LoRA.
- Compatibilidad con los dos expertos de ruido de Wan 2.2 (low-noise y high-noise).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; dependen del codificador de texto del modelo base.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Produccion de cortometrajes y piezas narrativas con un personaje recurrente: el LoRA mantiene la apariencia de Forbidden Peach en planos generados por separado, lo que reduce el trabajo de direccion de arte y coherencia visual en series cortas.
- Creacion de contenido para redes sociales: generacion de clips breves con un personaje fijo para cuentas tematicas, usando el trigger `fpchr0thepainter` en cada prompt para conservar la identidad.
- Prototipado de storyboards animados: conversion rapida de guiones en secuencias de video con un personaje concreto antes de pasar a produccion con actores o animacion tradicional.
- Ilustracion de universos narrativos propios: el repositorio incluye el video fuente y un retrato de referencia, lo que permite estudiar el estilo del personaje y reproducirlo en nuevas escenas.
- Investigacion sobre personalizacion de modelos de difusion de video: el LoRA sirve como caso de estudio de adaptadores de bajo rango aplicados a arquitecturas MoE con dos expertos de ruido.
- Integracion en pipelines de generacion de video con Wan 2.2: el adaptador se carga junto con el modelo base en frameworks compatibles con LoRA para difusion, permitiendo generar variaciones del personaje dentro de un flujo automatizado.
- Experimentacion con tecnicas de consistencia de personaje: comparar el efecto del LoRA frente a prompt engineering o referencias de imagen en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Wan 2.2 T2V A14B requiere una GPU de gama alta para inferencia de video, aunque no se especifican cifras en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el adaptador es un LoRA y debe cargarse sobre Wan-AI/Wan2.2-T2V-A14B en un framework compatible con LoRA para modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| snow884/forbidden-peach-the-painter | LoRA de personaje sobre Wan 2.2 T2V A14B | no disponible (adaptador) | no disponible | sin benchmarks | other | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video MoE | ~14 000 millones | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros LoRA de personaje para Wan 2.2 | Adaptadores LoRA | no disponible | no disponible | sin benchmarks | variable | Hugging Face / Forbidden Peach |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un LoRA de personaje, hereda los sesgos del modelo base y del dataset de entrenamiento, que no se documenta.
- Riesgo de alucinacion: aplicable a la generacion de video (artefactos visuales, deformaciones anatomicas), no a texto; no se han publicado evaluaciones al respecto.
- Limitaciones de contexto o idioma: no disponibles; la calidad del prompt depende del codificador de texto de Wan 2.2.
- Restricciones de licencia: la licencia es "other"; es necesario revisar las condiciones del modelo base Wan-AI/Wan2.2-T2V-A14B y de la plataforma Forbidden Peach antes de cualquier uso comercial.
- El personaje Forbidden Peach procede de una plataforma externa (forbiddenpeach.adamland.net); el uso del LoRA puede estar sujeto a condiciones adicionales de dicha plataforma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del adaptador.
- No se documentan hiperparametros de inferencia recomendados (escala del LoRA, pasos, CFG), lo que dificulta reproducir resultados.
- El adaptador solo es util combinado con el modelo base Wan 2.2 T2V A14B; no funciona de forma autonoma.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-the-painter
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/f1cf58b1-680d-4683-a534-8cfad1c8c3dc
- Proyecto From Beauty to Rot: https://forbiddenpeach.adamland.net/browse/v/0f2f07f9-38dd-4221-996a-acb9a29722e6
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
