# zcheng256/Rehearse-4B-LIBERO

## Resumen

Rehearse-4B-LIBERO es un modelo vision-lenguaje de 5.174.964.736 parámetros (etiquetado como 4B por su base) desarrollado por el usuario zcheng256, derivado de Qwen/Qwen3.5-4B mediante ajuste supervisado. Su propósito es actuar como agente de control robótico ("robot-use-agent"): recibe el texto de la tarea, el historial de conversación multi-turno, el estado medido del robot y dos vistas de cámara (fija y de muñeca, 512×512 RGB) y devuelve un único comando JSON con siete campos de acción.

El modelo se entrenó en tres etapas supervisadas —mid-training de lenguaje, mid-training visual y SFT multi-turno— sobre 8 GPU A100 80 GB, con un coste total de 10,694 horas-GPU A100 y sin refuerzo por aprendizaje. En el benchmark LIBERO alcanza un 87,15% (1.743/2.000 episodios) y un 74,2% en LIBERO-Long con decodificación voraz y modo thinking desactivado.

Es relevante ahora porque demuestra que un modelo de ~5.000 millones de parámetros puede actuar como política de control robótico competitiva con un presupuesto de entrenamiento muy reducido, y porque libera datos de entrenamiento, trazas de evaluación de 2.000 episodios y resultados emparejados, lo que permite reproducir y auditar la contribución de cada etapa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers, vision-language (hereda arquitectura Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 5.174.964.736 (metadatos del Hub; el nombre del modelo indica 4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors con precisión nativa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 10,4 GB, librería transformers) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | zcheng256/Rehearse-4B-Data (6.868 documentos, 110.514 imágenes distintas) |
| Entrada visual | Dos vistas 512×512 RGB: `[agentview]` (cámara fija) y `[wrist]` (cámara de muñeca) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal imagen-texto, y se ajusta para la tarea de control robótico en simulación LIBERO. El entrenamiento consta de tres fases estrictamente supervisadas, sin RL, ejecutadas sobre 8 NVIDIA A100 80 GB:

- **Mid-training de lenguaje**: 32 actualizaciones, 2.048 respuestas supervisadas, 0,545 horas-GPU A100. El modelo aprende a expresar comandos en el formato de acción del robot, convertir posiciones objetivo en desplazamientos relativos y recuperar puntos de paso anteriores (por ejemplo, un objetivo a 48 cm cuando el brazo está a 45 cm exige un comando de +3 cm).
- **Mid-training visual**: 64 actualizaciones, 4.096 respuestas supervisadas, 0,486 horas-GPU A100. Usa trayectorias simuladas recopiladas con PEAR (mit-han-lab/Qwen3.8-27B-PEAR) para aprender a inferir el movimiento entre observaciones, predecir el efecto de un comando y escoger la siguiente acción ante un resultado inesperado.
- **SFT multi-turno de robot**: 2.560 actualizaciones, 163.840 respuestas supervisadas, 9,663 horas-GPU A100. Emplea trayectorias verificadas por repetición de TurboRUA (336labs/TurboRUA-Data) y SPAR (manyuan97/SPAR-CoSFT-Sim), incrementando la proporción de tareas largas en cada pasada. El entrenamiento terminó en la actualización 2.560, tras dos pasadas y media.

El total son 2.656 actualizaciones, 169.984 respuestas supervisadas y 10,694 horas-GPU A100. El dataset incluye máscaras de supervisión y el orden original de los lotes. El bucle de control es de un paso: el modelo emite un comando JSON de siete campos (incrementos de posición y variación de apertura de la pinza en centímetros, incrementos de orientación en radianes; ancho negativo cierra la pinza, positivo la abre, cero mantiene la apertura), el controlador lo ejecuta y la siguiente observación se añade a la conversación.

## Capacidades

- Control robótico paso a paso en tareas simuladas LIBERO, con realimentación tras cada acción.
- Comprensión de instrucciones en lenguaje natural para manipulación de objetos ("pon el cuenco negro en el cajón inferior del armario y ciérralo").
- Razonamiento multi-turno sobre el historial de observaciones y acciones, con corrección de trayectorias.
- Aritmética de control: conversión de posiciones absolutas a desplazamientos relativos y recuperación de puntos de paso previos.
- Predicción del efecto de un comando y reevaluación tras resultados inesperados.
- Comprensión de dos vistas de cámara simultáneas (fija y de muñeca) etiquetadas en el prompt.
- Salida estructurada: un único comando JSON cercado en bloque de código con siete campos.
- Soporte de modo thinking: las evaluaciones se realizan con thinking desactivado y decodificación voraz; el modelo puede operar con etiquetas think.
- Solo idioma inglés.

## Casos de uso

- **Evaluación reproducible de políticas robóticas en LIBERO**: ejecutar el modelo sobre los 40 conjuntos de tareas y 50 estados iniciales por tarea, comparando con los resultados emparejados publicados en el dataset de evaluación para validar mejoras de entrenamiento.
- **Control de manipulación en entornos simulados con brazo de 7 grados de libertad**: el modelo devuelve incrementos de posición y orientación junto con apertura de pinza, lo que permite conectarlo directamente a un controlador de robot en simulación sin postproceso complejo.
- **Aprendizaje por imitación de tareas largas**: usar las trazas de demostración y el dataset de SFT para reproducir el ajuste de un modelo base en tareas de manipulación de varios pasos, como la tarea de 19 acciones del vídeo de demostración.
- **Investigación sobre mid-training visual**: el diseño emparejado (política de control sin mid-training visual frente a Rehearse-4B con 64 actualizaciones adicionales) permite medir el impacto de añadir preentrenamiento visual sobre la tasa de éxito en tareas Long (+4,4 puntos porcentuales).
- **Generación de datos sintéticos de control**: integrar el modelo en un bucle cerrado de simulación para producir episodios nuevos con el formato de acción JSON y alimentar el dataset de entrenamiento.
- **Evaluación comparativa en leaderboards de agentes robóticos**: participar en el RUA Leaderboard con la configuración de decodificación voraz a temperatura 0 y thinking desactivado.
- **Investigación sobre corrección de trayectorias**: aprovechar el entrenamiento multi-turno con el historial de observaciones y acciones para estudiar cómo el modelo reacciona ante fallos de agarre o desviaciones imprevistas.

## Benchmarks y rendimiento

Evaluación sobre 40 tareas de LIBERO con 50 estados iniciales por tarea, decodificación voraz (temperatura 0) y thinking desactivado. La política de control ("Language + SFT") comparte checkpoint de lenguaje con Rehearse-4B, pero no recibió las 64 actualizaciones de mid-training visual.

| Suite LIBERO | Language + SFT | Rehearse-4B | Diferencia |
|:---|---:|---:|---:|
| Spatial | 439/500 (87,8%) | 444/500 (88,8%) | +1,0 pp |
| Object | 489/500 (97,8%) | 494/500 (98,8%) | +1,0 pp |
| Goal | 431/500 (86,2%) | 434/500 (86,8%) | +0,6 pp |
| Long | 349/500 (69,8%) | 371/500 (74,2%) | +4,4 pp |
| **Total** | **1.708/2.000 (85,40%)** | **1.743/2.000 (87,15%)** | **+1,75 pp** |

El mid-training visual añadió 35 episodios completados de 2.000, con la mayor ganancia en Long (22 éxitos más sobre 500 inicios). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: los pesos ocupan 5.174.964.736 parámetros; el repo safetensors pesa 10,4 GB, lo que sugiere pesos en precisión de 16 bits. No se publican estimaciones de VRAM por cuantización.
- **GPU de entrenamiento**: 8 NVIDIA A100 80 GB, con un coste total de 10,694 horas-GPU A100 para las tres fases.
- **Demo en producción**: una sesión se ejecutó en una única A100 con thinking desactivado.
- **GPU recomendadas**: A100 (entrenamiento y demo); no se especifican recomendaciones para H100, RTX 4090 ni otras tarjetas.
- **Consumer GPU**: no disponible. No hay datos publicados sobre cuantizaciones GGUF/INT4 ni confirmación de que quepa en tarjetas de consumo.
- **Opciones de despliegue**: librería `transformers` con pipeline `image-text-to-text`; el modelo tiene la etiqueta `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: en la demo de una sola sesión en A100, 19 acciones con un total de 13,45 segundos de tiempo de decisión medido y 10,60 segundos de movimiento del robot a 20 Hz (excluyendo cálculo físico y renderizado). No se publican latencias medias por token ni throughput agregado.
- **Perfil de consumo**: el entrenamiento completo requiere aproximadamente 10,7 horas-GPU A100, un presupuesto muy bajo para ajustar un modelo multimodal de este tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehearse-4B-LIBERO | 5.174.964.736 | No disponible | 87,15% (1.743/2.000) | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Política de control (Language + SFT, del mismo autor) | No disponible (derivada de Qwen3.5-4B) | No disponible | 85,40% (1.708/2.000) | No disponible | No publicada como modelo separado |
| Qwen3.5-4B (base) | 4B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |
| mit-han-lab/Qwen3.8-27B-PEAR | 27B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |

La única comparativa cuantitativa publicada es la del control emparejado sin mid-training visual (+1,75 pp a favor de Rehearse-4B). No se aportan datos para comparar con otras políticas robóticas ni con los modelos citados como fuentes de datos (TurboRUA, SPAR).

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en simulación LIBERO; no hay evidencia de transferencia a robots físicos ni a entornos distintos de LIBERO.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Está especializado en un único intervalo de control (bucle de un paso con dos vistas de cámara 512×512 y estado medido del robot); fuera de ese formato de observación y de acción no hay garantías.
- La evaluación se realiza con decodificación voraz a temperatura 0 y thinking desactivado; no se reportan resultados con decodificación estocástica ni con el modo thinking activo.
- Riesgo de alucinación en el comando JSON: el modelo puede emitir incrementos físicamente inválidos o incoherentes con el estado descrito; se recomienda validar rangos y límites del controlador antes de ejecutar.
- Riesgo de deriva en tareas largas: la tasa de éxito en LIBERO-Long es del 74,2%, claramente inferior a Spatial (88,8%) y Object (98,8%).
- El tamaño real del repo (10,4 GB) y los 5.174.964.736 parámetros no coinciden con la etiqueta "4B" del nombre; conviene verificar la configuración de carga antes de dimensionar el hardware.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni documentación de despliegue en motores de inferencia alternativos a transformers.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue publicado el 26 de diciembre de 2026; no existe aún validación independiente de los resultados.
- La licencia Apache 2.0 permite uso comercial, pero la cadena de licencias del modelo base y de los datasets derivados (TurboRUA, SPAR) no se detalla en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zcheng256/Rehearse-4B-LIBERO
- Dataset de entrenamiento: https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data
- Resultados de evaluación LIBERO: https://huggingface.co/datasets/zcheng256/rehearse-4b-libero-eval-results
- Trazas de 2.000 episodios: https://huggingface.co/datasets/zcheng256/rehearse-4b-libero-eval-results/tree/main/traces
- Resultados emparejados de ambas políticas: https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/tree/main/outcomes
- RUA Leaderboard: https://littleor.github.io/RUA-Leaderboards/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- PEAR (fuente de trayectorias simuladas): https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
- TurboRUA (datos de trayectorias verificadas): https://huggingface.co/datasets/336labs/TurboRUA-Data
- SPAR (datos de trayectorias verificadas): https://huggingface.co/datasets/manyuan97/SPAR-CoSFT-Sim
- Vídeo de demo en una A100: https://huggingface.co/zcheng256/Rehearse-4B-LIBERO/resolve/main/assets/drawer.mp4
- Traza de benchmark de la demo: https://huggingface.co/datasets/zcheng256/rehearse-4b-libero-eval-results/blob/main/traces/long-03-07.json
