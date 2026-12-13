# Yihan1117/Field2Pose

## Resumen

Field2Pose es un modelo de visión por computador para la estimación de pose y tamano 6D de objetos a nivel de categoría (category-level object pose estimation) a partir de una única imagen RGB-D. Lo desarrolla el autor identificado como Yihan1117 y se presenta en el artículo "From Correspondence to Pose: Semantic Canonical Fields for Category-Level Object Pose Estimation", aceptado en AAAI 2027 (arXiv:2612.14750). No es un modelo de lenguaje: es un pipeline de estimación de pose que combina un backbone ViT (DINOv2) con campos canónicos semánticos.

El modelo aborda el problema de estimar la transformación rígida (rotación y traslación) y las dimensiones de objetos de una categoría conocida sin disponer de una malla CAD específica de la instancia, usando solo una vista RGB-D. La propuesta central son los "semantic canonical fields", que establecen correspondencias semánticas entre la observación y un espacio canónico de la categoría, y de ahí derivan la pose. Se publican tres checkpoints oficiales sobre los benchmarks HouseCat6D y NOCS REAL275.

El repositorio de Hugging Face (0,7 GB) aloja únicamente los pesos entrenados y los campos semánticos asociados; el código de evaluación e inferencia reside en el repositorio de GitHub del proyecto. Es relevante para investigación en robótica de manipulación, realidad aumentada y percepción 3D, no para tareas de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT (DINOv2) con campos canónicos semánticos para estimación de pose 6D |
| Parametros totales | no disponible (depende de la variante: ViT-S/14 o ViT-B/14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (parámetros DINOv2 congelados bajo Apache-2.0) |
| Formato de pesos | checkpoints PyTorch (.pth) |
| Entrada | imagen RGB-D única |
| Salida | pose 6D (rotación + traslación) y tamano del objeto |
| Benchmarks evaluados | HouseCat6D, NOCS REAL275 |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

Field2Pose emplea un backbone Vision Transformer de DINOv2 (variantes ViT-S/14 y ViT-B/14) con parámetros congelados, sobre el que se construyen los campos canónicos semánticos. La idea es aprender una representación canónica por categoría que permita establecer correspondencias entre píxeles de la imagen de entrada y un espacio de referencia normalizado de la categoría; a partir de esas correspondencias se resuelve la pose y el tamano del objeto. El checkpoint de HouseCat6D con ViT-B/14 incorpora una fusión de características de cuatro capas, y el de NOCS REAL275 con ViT-S/14 usa una fusión orientada a la rotación.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta de los datasets ni si se empleó RLHF/DPO (no aplicable en un modelo de visión). Los benchmarks sobre los que se entrena y evalúa son HouseCat6D y NOCS REAL275, ambos estándar en estimación de pose a nivel de categoría. La innovación técnica destacable es el uso de campos semánticos canónicos como puente entre correspondencia y pose, en lugar de regresión directa.

## Capacidades

- Estimación de pose 6D (rotación y traslación) de objetos a nivel de categoría desde una sola imagen RGB-D.
- Estimación del tamano del objeto dentro de la categoría.
- Establecimiento de correspondencias semánticas entre la observación y un espacio canónico de la categoría.
- Funciona con categorías conocidas en entrenamiento (HouseCat6D, NOCS REAL275).
- Uso de información de profundidad (RGB-D) además del color.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Robótica de manipulación: estimar la pose y el tamano de objetos domésticos (categorías de HouseCat6D) para que un brazo robótico planifique agarres, usando una única cámara RGB-D.
- Realidad aumentada: anclar contenido virtual sobre objetos reales detectando su pose 6D en tiempo de ejecución a partir de la cámara del dispositivo.
- Inspección y bin picking industrial: localizar piezas de una categoría conocida en una bandeja o cinta para su recogida automatizada, aprovechando la estimación de tamano para validar la pieza.
- Evaluación de percepción 3D en investigación: reproducir los resultados de los checkpoints sobre HouseCat6D y NOCS REAL275 como línea base en experimentos académicos.
- Escaneo y reconstrucción: alinear múltiples vistas de un mismo objeto usando las poses estimadas para construir una reconstrucción 3D consistente.
- Control de calidad en logística: verificar orientación y dimensiones de paquetes u objetos en una estación de clasificación con una sola captura RGB-D.

## Benchmarks y rendimiento

La model card indica que la guía de evaluación del repositorio de GitHub recoge los comandos y el AP medido para los tres checkpoints, pero no se incluyen los valores numéricos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,7 GB, lo que sugiere que los checkpoints caben holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible en la información; por el tamano del backbone (ViT-S/14 o ViT-B/14) es previsible que funcione en GPUs de gama media, pero no se confirma.
- Cabe en GPU de consumo: probablemente sí, dado el tamano del repo, aunque no se especifica.
- Opciones de despliegue: evaluación mediante `evaluate.py` del repositorio de GitHub con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de estimación de pose 6D a nivel de categoría (por ejemplo, NOCS, SPD, SGPA). No es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Field2Pose | no disponible (ViT-S/14 o ViT-B/14) | no aplica | no disponible | MIT | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo estima pose para las categorías vistas en entrenamiento (HouseCat6D y NOCS REAL275); no generaliza a categorías arbitrarias sin reentrenamiento.
- Requiere entrada RGB-D; no funciona solo con RGB según la información disponible.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- No se han publicado métricas numéricas en la información disponible, por lo que no es posible validar el rendimiento real sin ejecutar la evaluación.
- Riesgo de fallo en objetos ocluidos, simétricos o con poca textura, habitual en estimación de pose 6D, aunque no se detalla en la model card.
- La licencia MIT permite uso comercial, pero los parámetros DINOv2 congelados están bajo Apache-2.0; conviene revisar el aviso de terceros (NOTICE) del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Yihan1117/Field2Pose
- Paper (arXiv): https://arxiv.org/abs/2612.14750
- Repositorio GitHub: https://github.com/Cyhhzo02/Field2Pose
- Release de checkpoints: https://github.com/Cyhhzo02/Field2Pose/releases/tag/v0.1.0
- Guía de reproducción y evaluación: https://github.com/Cyhhzo02/Field2Pose/blob/main/docs/reproduce.md
- Aviso de terceros: https://github.com/Cyhhzo02/Field2Pose/blob/main/NOTICE
