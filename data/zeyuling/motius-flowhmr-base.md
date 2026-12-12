# ZeyuLing/Motius-FlowHMR-Base

## Resumen

Motius-FlowHMR-Base es un modelo de captura de movimiento (motion capture) a partir de vídeo RGB monococular que predice parámetros SMPL-H de 491 dimensiones. Lo desarrolla ZeyuLing y se distribuye bajo la librería `motius` con una licencia de investigación sin ánimo de lucro. El modelo resuelve el problema de reconstruir movimiento humano 3D detallado (rotaciones articulares, forma corporal y traslación) a partir de una única cámara, sin necesidad de marcadores ni de múltiples vistas.

La arquitectura emplea flow-matching nativo para el entrenamiento, con un total de 460.399.159 parámetros (aproximadamente 0,46B) y un peso de repositorio de 9,7 GB. El modelo opera sobre ventanas de 360 fotogramas a 30 fps nativos y se apoya en un frontend compartido que incluye YOLOX para detección de cajas, VGGT-Omega para estimación de cámara, SAM-3D-Body para características y MHR. No es un modelo de lenguaje: es un modelo especializado de visión por computador para reconstrucción de movimiento.

Es relevante ahora porque existen dos checkpoints oficiales (Base y Latest), donde Latest incorpora post-entrenamiento con PHC+ GRPO, y porque el ecosistema Motius empaqueta todos los pesos del frontend y el código de red, eliminando la necesidad de un checkout externo de FlowHMR para inferencia y reconstrucción de malla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching sobre representación de movimiento SMPL-H (no disponible el detalle de la red troncal) |
| Parametros totales | 460.399.159 (0,46B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 360 fotogramas a 30 fps) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | no aplica (modelo de visión, no lingüístico) |
| Licencia | flowhmr-research-nonprofit (research non-profit) |
| Formato de pesos | safetensors (inference safetensors incluidos en el bundle) |

## Arquitectura y entrenamiento

El modelo se basa en flow-matching, un paradigma generativo que aprende un campo de velocidad que transforma una distribución simple (ruido) en la distribución de movimientos SMPL-H objetivo. La representación de salida es de 491 dimensiones, que codifican rotaciones articulares, parámetros de forma y traslación del cuerpo en el espacio. El entrenamiento se realiza sobre ventanas de 360 fotogramas a 30 fps, lo que define el reloj temporal nativo del checkpoint.

El pipeline de inferencia integra un frontend multi-componente: YOLOX para el seguimiento de cajas delimitadoras, VGGT-Omega para la estimación de cámara (muestreo cada 100 fotogramas con interpolación de keyframes), SAM-3D-Body para la extracción de características y MHR. El checkpoint Base implementa el entrenamiento base de flow-matching; el checkpoint Latest añade post-entrenamiento con PHC+ GRPO, que queda fuera del alcance de esta release. La inferencia utiliza 20 pasos Euler con CFG 1 y semilla configurable, y acepta tanto vídeo como características precomputadas de forma (T, 3072) junto con transformaciones mundo-a-cámara en formato OpenCV.

## Capacidades

- Captura de movimiento monococular: reconstruye parámetros SMPL-H (52 articulaciones, 16 parámetros de forma) a partir de vídeo RGB.
- Predicción de rotaciones, forma y traslación corporal en el espacio mundial.
- Reconstrucción de malla SMPL-H a partir de las rotaciones predichas mediante la implementación incluida en Motius.
- Inferencia sobre vídeo completo con ventanas de 360 fotogramas a 30 fps.
- Acepta características precomputadas mediante `infer_from_feature(tokens, camera_RT)` con tokens de forma (T, 3072).
- Integración con frontend de seguimiento (YOLOX), estimación de cámara (VGGT-Omega), características (SAM-3D-Body) y MHR.
- Soporte de semillas y pasos de muestreo configurables (por ejemplo, 20 pasos Euler, CFG 1).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Animación y videojuegos: reconstruir movimiento humano desde vídeo de referencia para retargeting sobre personajes 3D, aprovechando la salida SMPL-H de 52 articulaciones y la reconstrucción de malla incluida.
- Análisis deportivo: extraer cinemática articular (rotaciones y traslación) de grabaciones monoculares de entrenamientos para evaluar técnica y trayectorias, con ventanas de 360 fotogramas que cubren secuencias de 12 segundos a 30 fps.
- Rehabilitación y biomecánica: cuantificar rangos de movimiento y postura a partir de vídeo de una sola cámara en entornos clínicos o domésticos, usando la forma corporal y las rotaciones articulares predichas.
- Producción audiovisual: generar capturas de movimiento para previsualización y previz de escenas, con inferencia sobre clips de hasta 750 fotogramas (25 segundos a 30 fps) como en la demo oficial.
- Investigación en visión por computador: servir como checkpoint base para experimentos de flow-matching aplicado a captura de movimiento, con pesos y procedencia verificables mediante SHA256.
- Datasets y anotación automática: etiquetar grandes volúmenes de vídeo con parámetros SMPL-H para entrenar otros modelos o construir datasets de movimiento, gracias a la API `infer_monocular_motion_capture` y al soporte de características precomputadas.
- Robótica e imitación: transferir movimiento humano capturado a avatares o políticas de imitación, usando la traslación y rotaciones en espacio mundial que produce el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 9,7 GB e incluye pesos de inferencia más frontend (YOLOX, VGGT-Omega, SAM-3D-Body, MHR), por lo que se requiere una GPU con memoria suficiente para cargar el bundle completo.
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo oficial usa `device="cuda"`.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del bundle y los componentes del frontend sugieren que puede requerir más de 8-12 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: pipeline `motius` (`Pipeline.from_pretrained` con `infer_monocular_motion_capture`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; la demo oficial procesa 750 fotogramas (25 segundos a 30 fps) con 20 pasos Euler y CFG 1, pero no se reporta tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Motius-FlowHMR-Base | 0,46B | 360 fotogramas a 30 fps | Captura de movimiento monococular SMPL-H | Research non-profit | Hugging Face (ZeyuLing) |
| Motius-FlowHMR-Latest | 0,46B (mismo checkpoint base + PHC+ GRPO) | 360 fotogramas a 30 fps | Captura de movimiento monococular SMPL-H | Research non-profit | Hugging Face (ZeyuLing) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: flowhmr-research-nonprofit limita el uso a investigación sin ánimo de lucro; el uso comercial requiere revisar los términos del archivo LICENSE.
- Dependencia de pesos SMPL-H con licencia separada: el modelo SMPL-H oficial (52 articulaciones, 16 parámetros de forma) y el regresor de articulaciones SMPL se suministran por separado y tienen sus propias licencias.
- Solo se soporta la release formal de 0,46B y 491 dimensiones; el modelo retirado HYMotionV2M no está incluido.
- El checkpoint Base no incluye el post-entrenamiento PHC+ GRPO; para inferencia tras ese post-entrenamiento debe usarse el checkpoint Latest.
- Riesgo de error en escenas con oclusiones, movimiento rápido o cámaras mal calibradas, dado que la estimación de cámara depende de VGGT-Omega con muestreo cada 100 fotogramas.
- La ventana de entrenamiento es de 360 fotogramas a 30 fps; secuencias más largas requieren procesamiento por ventanas y pueden acumular deriva temporal.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- No se documentan sesgos demográficos ni de otro tipo; no disponible.
- La licencia y los componentes del frontend (YOLOX, VGGT-Omega, SAM-3D-Body, MHR) tienen licencias propias que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeyuLing/Motius-FlowHMR-Base
- Checkpoint Latest: https://huggingface.co/ZeyuLing/Motius-FlowHMR-Latest
- Proyecto y paper: https://flowhmr.github.io/
- Repositorio original en GitHub: https://github.com/flowhmr/flowhmr
- Leaderboard de captura de movimiento monococular: https://huggingface.co/spaces/ZeyuLing/monocular-motion-capture-leaderboard
- Demo de vídeo Base: https://huggingface.co/ZeyuLing/Motius-FlowHMR-Base/resolve/main/media/demo_base_mesh.mp4
- Vídeo de entrada de la demo: https://huggingface.co/ZeyuLing/Motius-FlowHMR-Base/resolve/main/media/demo_input.mp4
- Procedencia del render: https://huggingface.co/ZeyuLing/Motius-FlowHMR-Base/resolve/main/media/demo_base_mesh.json
- Clip de validación Base (30 fotogramas): https://github.com/user-attachments/assets/791ec4c4-638d-478c-b79d-7ddb09d3582b
- Clip de validación Latest (30 fotogramas): https://github.com/user-attachments/assets/ca588fd7-52c8-49a8-af11-e0def808a715
