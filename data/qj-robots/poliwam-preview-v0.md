# qj-robots/PoliWAM-preview-v0

## Resumen

PoliWAM-preview-v0 es un modelo de política robótica (world-action model) desarrollado por qj-robots que predice secuencias de acciones de control a partir de observaciones multivista recientes, una instrucción en lenguaje natural y el estado del robot. Se construye sobre el backbone de difusión de vídeo Wan2.2-TI2V-5B, cuyo DiT se reutiliza en el espacio latente de vídeo para anticipar la evolución futura de la escena, mientras una cabeza de acción ligera lee directamente sus características espacio-temporales y regresa comandos continuos.

La versión publicada corresponde al ajuste sobre LIBERO-Goal y emite 16 pasos nativos de control de 7 dimensiones (traslación y rotación del efector final más garra), compatibles con el controlador `OSC_POSE` de LIBERO. El modelo se preentrenó primero sobre el dataset abierto DROID y después se ajustó en LIBERO-Goal, congelando el VAE, el codificador de texto UMT5 y los pesos base del DiT, y entrenando solo LoRA (rank 16, alpha 32) más una cabeza de acción de unos 10,8M de parámetros.

Es relevante porque demuestra que un modelo de vídeo generativo de gran escala puede convertirse en política de manipulación con un acoplamiento mínimo (0,22% de parámetros entrenables respecto al backbone) y ofrece pesos BF16 completos con interfaz `transformers`, lo que facilita su evaluación y reproducción en entornos de investigación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de difusión de vídeo (Wan2.2-TI2V-5B) con cabeza de acción de cross-attention ligera; VAE causal y codificador de texto UMT5 congelados |
| Parametros totales | no disponible (tamaño del repo: 22,8 GB en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 9 frames de observación (3 latentes de observación) y 16 frames futuros (4 latentes futuros); instrucción codificada por UMT5 |
| Tipos de cuantizacion | no disponible (publicado en BF16) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural vía UMT5) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, LoRA ya fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Wan2.2-TI2V-5B, un transformer de difusión (DiT) para generación de vídeo. Las observaciones de cámara de muñeca y externa se concatenan en un lienzo RGB de 512 × 256; los 9 frames más recientes se codifican con el VAE causal de Wan en 3 latentes de observación. La instrucción se codifica con el UMT5 congelado y el estado del robot (8 dimensiones) entra en la cabeza de acción. El bucle de difusión reutiliza el mismo DiT con un scheduler Euler de 4 pasos: solo los latentes futuros, inicializados desde ruido gaussiano, se actualizan, mientras los latentes de observación permanecen fijos. La cabeza de acción (2 capas, ~10,8M de parámetros) fusiona la consulta de acción con el estado actual y aplica cross-attention con sesgo temporal suave sobre los tokens espacio-temporales de la última pasada del DiT, regresando de una vez 16 comandos continuos.

El entrenamiento es conjunto con dos pérdidas: una L1 sobre acciones normalizadas válidas y una pérdida de flow matching sobre los latentes futuros ponderada con factor 0,1. Se congela el backbone y se entrenan LoRA (rank 16, alpha 32) sobre las consultas y proyecciones de valor del DiT junto con la cabeza de acción; los gradientes se propagan solo por la última pasada del DiT. El preentrenamiento usa DROID (L1 normalizada de 0,358 a 0,079 y MSE de vídeo de 0,333 a 0,300) y el ajuste posterior sobre LIBERO-Goal reinicializa únicamente la última capa de la cabeza para emitir 7 dimensiones OSC y recalcula las estadísticas de normalización.

## Capacidades

- Predicción de acciones robóticas continuas de 7 dimensiones (6 de pose incremental más garra) en bloques de 16 pasos.
- Condicionamiento por instrucción en lenguaje natural a través de UMT5.
- Fusión de observaciones multivista (cámara de muñeca y vista externa) con estado propioceptivo del robot.
- Modelado de dinámica futura en espacio latente de vídeo como señal auxiliar de entrenamiento.
- Control en bucle cerrado: predice 16 pasos y ejecuta los 8 primeros antes de replanificar con nuevas observaciones.
- Interfaz `transformers` con `AutoModel` y `AutoProcessor` (requiere `trust_remote_code=True`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación de escritorio en simulación LIBERO: ejecutar tareas como abrir cajones, colocar objetos o accionar el fogón usando las observaciones de las dos cámaras y el estado articular, con la política emitiendo comandos OSC directamente.
- Investigación en world-action models: servir de base para estudiar cómo las representaciones latentes de vídeo de un DiT facilitan el aprendizaje de políticas con pocos parámetros entrenables.
- Evaluación comparativa de políticas robóticas: emplear el checkpoint como referencia en benchmarks LIBERO-Goal con el protocolo estándar (10 tareas × 50 estados iniciales, semilla 42, 300 pasos máximos).
- Ajuste fino a nuevos dominios: reutilizar el LoRA y la cabeza preentrenados en DROID y reinicializar solo la capa final para adaptarse a otro conjunto de acciones o robot, como se hizo para LIBERO.
- Prototipado de control visuomotor: integrar el modelo en un pipeline de simulación para probar instrucciones en lenguaje natural sobre escenas de cocina antes de transferir a hardware.
- Estudio de condicionamiento multimodal: analizar la contribución de la supervisión de vídeo (pérdida auxiliar) frente a la supervisión puramente de acciones en tareas de manipulación.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre LIBERO-Goal (10 tareas × 50 estados iniciales oficiales, semilla 42, máximo 300 pasos de control, predicción de 16 pasos ejecutando 8):

| Tarea | Éxito |
|---|---|
| Abrir el fogón | 49/50 (98%) |
| Abrir el cajón central del armario | 46/50 (92%) |
| Poner la botella de vino en la parte superior del armario | 46/50 (92%) |
| Empujar el plato frente al fogón | 46/50 (92%) |
| Poner el bol sobre el fogón | 43/50 (86%) |
| Abrir el cajón superior y meter el bol | 36/50 (72%) |
| Poner la botella de vino en la estantería | 36/50 (72%) |
| Poner el bol sobre el plato | 35/50 (70%) |
| Poner el bol en la parte superior del armario | 23/50 (46%) |
| Meter el queso crema en el bol | 14/50 (28%) |
| **Total** | **374/500 (74,8%)** |

Curvas de preentrenamiento en DROID: L1 de acción normalizada de 0,358 a 0,079; MSE de flow de vídeo de 0,333 a 0,300. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 22,8 GB en BF16, lo que implica al menos ese orden de VRAM para cargar los pesos completos; no se dispone de estimaciones oficiales de VRAM para inferencia.
- GPU recomendadas: no disponible de forma explícita; por tamaño, se necesita una GPU con memoria suficiente para el checkpoint BF16 (por ejemplo, A100 o H100 de 40/80 GB). No se confirma que quepa en GPU de consumo.
- No se documentan opciones de cuantización ni despliegue alternativo (vLLM, llama.cpp, Ollama, TGI); la vía indicada es `transformers` con `trust_remote_code=True` y el `requirements.txt` del repositorio.
- Latencia y throughput: no disponibles. El bucle de difusión usa 4 pasos Euler por predicción de 16 acciones.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para construir una comparativa fiable de parámetros, contexto, rendimiento y licencia. Se indica "no disponible".

## Limitaciones y advertencias

- Es una versión "preview" (v0) y el ajuste publicado está orientado a LIBERO-Goal; no se garantiza generalización a otros entornos o robots.
- El rendimiento es muy desigual por tarea: del 98% al 28%, con tareas de manipulación fina (queso crema) claramente por debajo de la media.
- La licencia no está disponible, por lo que el uso comercial no puede asumirse permitido.
- Los idiomas soportados no están documentados; el condicionamiento lingüístico depende de UMT5 y no se detalla su cobertura.
- Requiere `trust_remote_code=True` y la instalación del `requirements.txt` del repositorio, lo que implica ejecutar código del autor.
- Riesgo de alucinación no evaluado en el sentido de generación de texto; en robótica el riesgo equivalente es la predicción de acciones inválidas o inseguras, sin métricas publicadas al respecto.
- No se documentan sesgos ni evaluaciones de robustez ante cambios de iluminación, oclusiones o variaciones de cámara.
- El modelo depende del VAE causal y del DiT de Wan2.2; cualquier restricción de uso del modelo base podría afectar a este derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qj-robots/PoliWAM-preview-v0
- Model card en inglés: https://huggingface.co/qj-robots/PoliWAM-preview-v0/blob/main/README.en.md
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset DROID: https://droid-dataset.github.io/
- Dataset LIBERO: https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets
