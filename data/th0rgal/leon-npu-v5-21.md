# th0rgal/leon-npu-v5.21

## Resumen

LEON-NPU V5.21 es un modelo transformer de 22,1 millones de parámetros desarrollado por th0rgal (Thomas) para estimar la pose humana y la activación muscular durante un entrenamiento de natación a partir de una única cámara de piscina y los datos de un anillo Oura. El modelo forma parte de un proyecto personal de biomecánica acuática llamado LEON-M, cuyo objetivo es reconstruir en 3D lo que hacían los brazos del autor bajo el agua cuando la cámara solo cubría unos 5,5 m de una piscina de 18 m.

La arquitectura combina dos ramas (visión y Oura) más un módulo de acoplamiento físico que fusiona las predicciones a lo largo del tiempo. Es relevante como ejemplo de modelo pequeño, especializado y entrenado con datos de un único sujeto, orientado a un dispositivo NPU de móvil (aunque el autor indica que aún no lo ha evaluado en una NPU de teléfono). La página documenta el modelo, pero los pesos entrenados no están disponibles públicamente: solo se distribuye una reproducción precalculada de las predicciones para esa sesión concreta, que no puede ejecutar inferencia sobre vídeo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con rama de visión, rama Oura y acoplamiento físico |
| Parametros totales | 22.112.123 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo multimodal de visión y series temporales) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos no publicados; se distribuye un binario de replay precalculado SWM5) |

Desglose de parámetros por componente:

| Componente | Parametros | Funcion |
|---|---:|---|
| Vision | 9.529.738 | Sigue el cuerpo a lo largo de los fotogramas con vista amplia y recortes menores |
| Oura | 12.412.858 | Usa señales de esfuerzo y temporización para estimar movimiento cuando las articulaciones desaparecen |
| Acoplamiento fisico | 169.527 | Combina las predicciones a lo largo del tiempo |
| Total | 22.112.123 | Pose y activación estimada de 10 grupos musculares por lado |

## Arquitectura y entrenamiento

LEON-NPU V5.21 es una reducción del modelo original LEON-M, un transformer de 47,3 millones de parámetros. La reducción consistió en dejar las ramas de visión y Oura en cuatro capas cada una. La rama de visión procesa fotogramas de vídeo con una vista amplia y recortes más pequeños para seguir la pose; la rama Oura consume las series temporales del anillo (esfuerzo y temporización) para inferir movimiento cuando la oclusión del agua o el encuadre impiden ver las articulaciones. Un módulo de acoplamiento físico de 169.527 parámetros integra ambas señales temporalmente.

No se dispone de información pública sobre el número de tokens o fotogramas de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica explícitamente que fue el único nadador en los datos de entrenamiento, por lo que el modelo está sobreajustado a su cuerpo y a su estilo de brazada. El sistema de replay híbrido añade un paso físico separado para la trayectoria y los giros del cuerpo, y el renderizador mezcla las estimaciones musculares del modelo físico y de LEON-M, dando más peso a LEON-M cuando las poses coinciden.

## Capacidades

- Estimación de pose humana 3D a partir de vídeo de una única cámara.
- Estimación de activación de 10 grupos musculares por lado (izquierdo y derecho).
- Fusión multimodal de vídeo e información de un anillo Oura (esfuerzo y temporización).
- Inferencia temporal a lo largo de fotogramas con acoplamiento físico para suavizar y combinar predicciones.
- Diseñado para ejecutarse en NPU de dispositivo móvil, aunque sin benchmark publicado en esa plataforma.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo de visión y series temporales, no un LLM.

## Casos de uso

- Análisis biomecánico de natación personal: reconstruir la trayectoria de brazos y piernas a partir de vídeo de cámara fija para revisar la técnica de brazada tras una sesión de entrenamiento.
- Estimación de reclutamiento muscular cuando la cámara pierde el cuerpo: la rama Oura cubre los tramos fuera de encuadre usando señales de esfuerzo y temporización, algo útil en piscinas donde una sola cámara no cubre toda la longitud.
- Replay 3D de entrenamientos: el sistema genera una reproducción visual con colores que indican reclutamiento muscular estimado, comparable en el reproductor con el modelo físico híbrido.
- Investigación metodológica sobre fusión de sensores: sirve como referencia para combinar visión con datos de wearables en modelos pequeños de menos de 25 millones de parámetros.
- Prototipado de inferencia en NPU móvil: el objetivo declarado es ejecutar el modelo en el NPU de un teléfono (el checkpoint se etiqueta con un dispositivo Razr 60 Ultra Edge), aunque falta el benchmark de rendimiento.
- Docencia sobre sobreajuste y evaluación: el caso ilustra los riesgos de entrenar con un único sujeto y de no poder generalizar a otros nadadores.
- Exploración de modelos de biomecánica acuática de bajo coste: demuestra una pipeline completa (vídeo, wearable, física, render) replicable con hardware doméstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que aún no ha evaluado el modelo en una NPU de teléfono. Tampoco hay métricas de precisión de pose ni de estimación muscular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 22,1 millones de parámetros, el peso en fp32 sería de aproximadamente 88 MB y en fp16 de unos 44 MB, pero no se publican requisitos oficiales.
- GPU recomendadas: no disponible. El objetivo declarado es ejecución en NPU de móvil, no en GPU de servidor.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, aunque no hay datos confirmados de despliegue.
- Opciones de despliegue: no disponible. No se publican pesos, por lo que no hay integración con vLLM, llama.cpp, Ollama ni TGI; solo existe un binario de replay precalculado (SWM5) y su decodificador en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (estimación de pose acuática con fusión de wearable en un transformer de ~22 millones de parámetros).

## Limitaciones y advertencias

- Sobreajuste severo: el autor fue el único nadador en el entrenamiento; el modelo está ajustado a su cuerpo y su brazada y no hay evidencia de que funcione con otras personas.
- Pesos no publicados: la página documenta el modelo, pero los pesos entrenados no están disponibles. El replay distribuido solo contiene las predicciones para esa sesión y no puede ejecutar inferencia sobre vídeo nuevo.
- Activación muscular no medida: las estimaciones de reclutamiento muscular y de composición de fibras son inferencias del modelo, no mediciones reales.
- Errores de pose: la pose cruda puede cruzar la pared de la piscina, según el propio autor.
- Cobertura limitada de la cámara: la cámara solo cubría unos 5,5 m de 18 m; fuera de encuadre el anillo informa del esfuerzo pero no del ángulo de las articulaciones.
- Licencia no disponible: no se especifican términos de uso comercial.
- Sin benchmark en NPU: el rendimiento en el dispositivo objetivo está sin medir.
- Modelo de nicho: no es un modelo de propósito general; no sirve para generación de texto, código ni tareas fuera de la biomecánica de natación.

## Enlaces

- Hugging Face: https://huggingface.co/th0rgal/leon-npu-v5.21
- Vídeo de presentación (20 s): https://share.thomas.md/swimming/pitch/editorial/d.mp4?v=agi40
- Reproductor del modelo: https://share.thomas.md/swimming?model=v521
- Vídeo con fondo desenfocado: https://kear9ofynjndqeod.public.blob.vercel-storage.com/swimming/2026-11-29/session_v5_43loops.mp4
- Código de entrenamiento/autoresearch: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/tools/biogpt/autoresearch_npu_v521.py
- Replay híbrido (renderizador): https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/hybrid.ts
- Clips de referencia: https://github.com/Th0rgal/share.thomas.md/tree/main/app/swimming/references
- Series de la sesión Oura: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/sessionData.ts
- Replay precalculado SWM5: https://share.thomas.md/swimming/v5/session_v5_leon_npu_v521.bin
- Decodificador del replay: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/sessionV5.ts
- Scorecard del modelo: https://github.com/Th0rgal/share.thomas.md/blob/main/public/swimming/v5/leon_npu_v521_scorecard.json
- Checksum del checkpoint: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/tools/biogpt/artefacts/razr60_ultra_edge_leon_v521/sha256sums_run_full.txt
- Notas de biomecánica: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/tools/biogpt/BIOMECHANICS.md
