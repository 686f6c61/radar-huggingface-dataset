# Small-ML/aViT

## Resumen

aViT (Active Vision Transformers) es una familia de modelos de visión artificial desarrollada por Small-ML que implementa un paradigma de visión activa: en lugar de procesar la imagen completa de una vez, el modelo acumula información a través de una secuencia de vistazos foveados (glimpses) y actualiza una memoria tras cada uno. Esto lo diferencia de los ViT convencionales, que aplican atención global sobre toda la imagen en una sola pasada.

El modelo se construye sobre backbones ViT preentrenados de terceros (DINOv3, DINOv2, iBOT, C-RADIOv3 y VGGT-Ω) y añade un modelo de memoria que integra la información de cada foveación. El repositorio incluye once checkpoints exportados para inferencia en formato `.pt`, con resoluciones de marco de 512 px (canvas de 32×32) o 720 px (canvas de 45×45), y distintos números de pasadas de lectura-escritura por vistazo.

Es relevante porque propone una alternativa computacionalmente selectiva al procesamiento denso de imágenes: el modelo solo atiende a regiones concretas de la escena, lo que puede reducir el coste por inferencia en tareas de percepción secuencial (navegación, robótica, vídeo egocéntrico). La licencia es específica por backbone, lo que condiciona el uso comercial según el checkpoint elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con memoria activa y foveación secuencial (aViT sobre backbones ViT) |
| Parametros totales | No disponible (depende del backbone: ViT-B, ViT-L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); marco de 512 px (canvas 32×32) o 720 px (canvas 45×45) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Específica por backbone: DINOv3 License (Meta), Apache 2.0, NVIDIA Open Model License, FAIR Noncommercial Research License |
| Formato de pesos | `.pt` (checkpoints de inferencia exportados con `export.py`) |

## Arquitectura y entrenamiento

aViT es un transformer de visión activo: procesa la escena mediante una secuencia de vistazos foveados, cada uno centrado en una coordenada `(x, y)` en píxeles, y actualiza un estado de memoria tras cada vistazo. El modelo se compone de un encoder ViT preentrenado (fine-tuneado) y un modelo de memoria, empaquetados junto con las estadísticas de estandarización en un único fichero `.pt` que `avit.load` lee directamente. El número de pasadas de lectura-escritura por vistazo (`model.passes`) es configurable tras la carga; los checkpoints usan 1 o 3 pasadas según la variante.

Los checkpoints se entrenaron sobre fotogramas de vídeo de SA-V, salvo los dos checkpoints `egomix` de VGGT-Ω, que mezclan SA-V y Ego-Exo4D al 50/50. El número de pasos de entrenamiento oscila entre 100k y 150k, con fine-tuning adicional (4k a 20k pasos) en las variantes multifovea y level sets. El autor recomienda aplicar LoRA en lugar de fine-tuning extremo a extremo. La innovación principal es la foveación con memoria persistente entre fotogramas: la salida `out["last"]` puede pasarse como `canvas` al siguiente fotograma para mantener el estado.

## Capacidades

- Extracción de características visuales mediante vistazos foveados secuenciales, con mapa de características por vistazo (`out["features"]`, forma `(1, n_glimpses, 32, 32, 768)` en el modelo por defecto).
- Memoria persistente entre fotogramas: el estado `canvas` se reutiliza en la siguiente inferencia, lo que habilita percepción secuencial sobre vídeo.
- Soporte de múltiples fijaciones por vistazo (variantes `multifovea` y `levelsets`).
- Predicción opcional del token CLS en el checkpoint `avit_dinov3_vitb16_512_cls.pt` (`out["cls"]`).
- Vistazos con cajas personalizadas y zoom (según la documentación del repositorio).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Robótica y navegación activa: el modelo puede procesar solo las regiones de la escena relevantes para la tarea mediante fijaciones dirigidas, reduciendo el coste de percepción en bucles de control en tiempo real.
- Vídeo egocéntrico: los checkpoints `egomix` (entrenados con Ego-Exo4D) están pensados para secuencias en primera persona, donde la memoria entre fotogramas permite mantener la coherencia de la escena.
- Demostración en vivo con teléfono móvil: el checkpoint `avit_vggt_omega_enc_512_egomix_multifovea.pt` se usa en la demo del proyecto, lo que indica viabilidad de despliegue en dispositivos con recursos limitados.
- Seguimiento visual con memoria: reutilizando `out["last"]` como `canvas` del siguiente fotograma, se puede construir un pipeline de seguimiento que no reprocesa la imagen completa en cada paso.
- Investigación en atención selectiva: la familia de checkpoints permite comparar backbones (DINOv3, DINOv2, iBOT, C-RADIOv3, VGGT-Ω) bajo el mismo paradigma de foveación.
- Preentrenamiento de cabezas de tareas visuales: las características por vistazo (`out["features"]`) sirven como entrada para clasificación, detección o estimación de pose, con LoRA como método recomendado de adaptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 7,5 GB e incluye once checkpoints; el backbone ViT-B/16 implica del orden de 86M parámetros por encoder, más el modelo de memoria.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de backbone (ViT-B y ViT-L), cabría esperar ejecución en GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no confirmado; el uso en una demo con teléfono móvil sugiere que al menos la variante VGGT-Ω multifovea es desplegable en hardware limitado, aunque no se detallan las condiciones.
- Opciones de despliegue: paquete `avit` desde el repositorio `github.com/nmjfry/active-vision-transformers`, con carga vía `avit.load` sobre ficheros `.pt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aViT (DINOv3 ViT-B/16) | ViT activo con foveación | ViT-B + memoria | Marco 512/720 px, vistazos secuenciales | DINOv3 License (Meta) | Hugging Face (`Small-ML/aViT`) |
| DINOv3 ViT-B/16 | ViT denso (backbone) | ViT-B | Imagen completa | DINOv3 License (Meta) | Hugging Face (`facebook/dinov3-vitb16-pretrain-lvd1689m`) |
| DINOv2 ViT-B/14 con registers | ViT denso (backbone) | ViT-B | Imagen completa | Apache 2.0 | Hugging Face (Meta) |
| iBOT ViT-B/16 | ViT denso (backbone) | ViT-B | Imagen completa | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento no está disponible: no se han publicado métricas de aViT frente a sus backbones en la información proporcionada.

## Limitaciones y advertencias

- Licencia heterogénea: cada checkpoint hereda la licencia de su backbone. Los modelos VGGT-Ω usan la FAIR Noncommercial Research License, que prohíbe el uso comercial. Los DINOv3 usan la licencia de Meta, con posibles restricciones adicionales.
- Modelo puramente visual: no procesa texto ni mantiene conversaciones; no es apto para tareas de lenguaje.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la evaluación previa a producción.
- Dependencia del backbone: la calidad y los sesgos del modelo heredan los del ViT preentrenado subyacente (posibles sesgos de los datasets de preentrenamiento, no detallados).
- Riesgo de alucinación visual: no documentado, pero inherente a modelos de representación visual en tareas de predicción.
- Configuración sensible: el número de pasadas (`model.passes`) afecta al comportamiento y el autor indica que 1 funciona mejor en muchos casos; requiere ajuste empírico.
- Madurez: repositorio con 0 descargas y creado recientemente; ecosistema de herramientas limitado al paquete `avit`.

## Enlaces

- Hugging Face: https://huggingface.co/Small-ML/aViT
- Paper: https://arxiv.org/abs/2611.39952
- Vídeo: https://youtu.be/8SmHFj2sOOQ
- Página del proyecto: https://www.shinjeongkim.com/avit/
- Código: https://github.com/nmjfry/active-vision-transformers
- Backbone DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Backbone C-RADIOv3-B: https://huggingface.co/nvidia/C-RADIOv3-B
- Backbone VGGT-Ω: https://huggingface.co/facebook/VGGT-Omega
