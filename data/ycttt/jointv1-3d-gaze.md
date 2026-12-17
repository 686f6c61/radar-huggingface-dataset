# ycttt/JointV1-3D-Gaze

## Resumen

JointV1-3D-Gaze es un sistema de estimación de mirada 3D monocular publicado por el usuario ycttt en Hugging Face. Recibe una única imagen RGB junto con los parámetros intrínsecos de la cámara y devuelve, para cada persona detectada (hasta dos por fotograma), un punto de mirada tridimensional y su proyección en coordenadas de píxel de la imagen original. No requiere cajas de cabeza, puntos oculares ni cámaras adicionales en inferencia: el propio pipeline detecta personas, localiza los ojos y estima profundidad monocular de forma automática.

El repositorio no contiene un único modelo, sino un ensamblaje de 12 archivos de pesos (aproximadamente 1,75 GB) que combina RT-DETR, HRNet, Depth Anything V2, DINOv2, Gaze-LLE, un GaT ajustado y un cabezal de ordenación de candidatos 3D y corrección de coordenadas denominado `joint.pt`. El entrenamiento conjunto se realizó sobre EgoBody, GFIE y MVGT, reservando CAD como conjunto de prueba entre dominios. El modelo procesa fotograma a fotograma y no realiza seguimiento de identidad.

Su relevancia radica en plantear la estimación de mirada 3D sin calibración por sujeto ni geometría multicámara, un escenario habitual en robótica asistencial, análisis de atención en entornos de realidad aumentada y estudios de conducta en primera y tercera persona. La documentación está íntegramente en chino y la ficha del repositorio no declara licencia ni metadatos de pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de múltiples modelos: RT-DETR (detección), HRNet (puntos faciales/oculares), Depth Anything V2 (profundidad monocular), DINOv2 (representaciones), Gaze-LLE y GaT ajustado (mirada), más cabezal `joint.pt` de ordenación de candidatos 3D y corrección de coordenadas |
| Parametros totales | no disponible (el repositorio ocupa 2,2 GB; los pesos de inferencia suman aproximadamente 1,75 GB repartidos en 12 archivos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión por fotograma, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (según metadatos del repositorio; el modelo no procesa texto, la etiqueta refleja el idioma de la documentación) |
| Licencia | no disponible en la ficha; la model card advierte de que algunos componentes de terceros incluyen restricciones de uso no comercial, detalladas en `NOTICE.md` del paquete de código |
| Formato de pesos | PyTorch (`.pt`) y safetensors como formato de repositorio; el archivo principal es `weights/joint.pt` |

## Arquitectura y entrenamiento

JointV1 no es un transformer único sino un pipeline modular acoplado. La detección de personas corre a cargo de RT-DETR; la localización de ojos y puntos faciales, de HRNet; la profundidad monocular, de Depth Anything V2; y las representaciones visuales de DINOv2. Sobre esas salidas se aplican Gaze-LLE y un GaT ajustado para producir candidatos de mirada, que un cabezal específico (`joint.pt`) ordena en el espacio 3D y corrige en coordenadas de imagen. Un "profesor" de geometría multivista se emplea únicamente durante el entrenamiento, de modo que en inferencia basta una sola cámara RGB con intrínsecos conocidos.

El entrenamiento conjunto se llevó a cabo sobre EgoBody, GFIE y MVGT, dejando CAD como conjunto de evaluación entre dominios. La model card indica que el sistema infiere fotograma a fotograma, sin suavizado temporal ni interpolación de trayectorias. No se documentan en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de ajuste por preferencias; tampoco se detalla el esquema de fusión entre los distintos módulos más allá de la descripción del cabezal de ordenación.

## Capacidades

- Estimación de mirada 3D monocular a partir de una única imagen RGB y los intrínsecos de cámara.
- Detección automática de personas y localización de ojos sin cajas de cabeza ni puntos oculares anotados manualmente.
- Estimación de profundidad monocular integrada mediante Depth Anything V2.
- Salida conjunta de punto de mirada en 3D y su proyección en píxeles de la imagen original.
- Soporte de hasta dos personas por fotograma.
- Procesamiento de vídeo mediante inferencia fotograma a fotograma, con salida en JSONL y vídeo con superposición (`--overlay`).
- Verificación de integridad de pesos mediante `SHA256SUMS` y script de descarga con comprobación (`--check`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No dispone de modo de razonamiento, visión generalista, audio ni capacidades multilingües de texto.

## Casos de uso

- Análisis de atención en entornos de realidad aumentada y gafas inteligentes: con una sola cámara y los intrínsecos calibrados, el sistema devuelve el punto de mirada 3D que puede proyectarse sobre el mundo virtual para determinar qué objeto observa el usuario, sin necesidad de calibración por sujeto.
- Robótica asistencial y colaborativa: en escenarios de interacción persona-robot (los demos incluyen escenas de entrega de objetos), el modelo permite inferir a qué objeto o región mira el operario para anticipar la intención y seleccionar el siguiente paso de la tarea.
- Estudios de conducta en primera persona: los datasets EgoBody y GFIE capturan actividades cotidianas (cocina, lectura, manipulación de objetos); el modelo facilita anotar automáticamente puntos de mirada 3D en vídeos egocéntricos sin instrumentación adicional.
- Análisis de interacción social en escenas de dos personas: al soportar hasta dos sujetos por fotograma, puede emplearse en estudios de atención conjunta o de dinámica de conversación, aunque la model card advierte de que los puntos pueden confundirse con la cara del interlocutor.
- Evaluación de usabilidad y atención visual en interfaces: proyectando la mirada 3D sobre planos de pantalla o superficies calibradas, se obtienen mapas de fijación para estudios de experiencia de usuario con una única cámara.
- Monitorización de atención en entornos educativos o de formación: en escenas de pizarra o presentación (los demos incluyen explicaciones en pizarra), el modelo puede registrar hacia dónde mira el estudiante como señal aproximada de implicación.
- Investigación en visión por computador: el repositorio sirve como referencia reproducible para comparar pipelines modulares de mirada 3D monocular frente a enfoques end-to-end, con evaluación entre dominios sobre CAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye 17 vídeos de demostración con anotaciones GT superpuestas, pero advierte explícitamente de que los fragmentos se seleccionaron manualmente entre intervalos con doble punto visible y que no deben usarse para estimar precisión global ni cobertura de detección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los pesos de inferencia suman aproximadamente 1,75 GB en 12 archivos; con activaciones y los modelos auxiliares (RT-DETR, HRNet, Depth Anything V2, DINOv2, Gaze-LLE, GaT) es razonable esperar un consumo en el rango de 4 a 8 GB en precisión completa, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: no especificadas por el autor. Por el conjunto de componentes, cabría esperar buen rendimiento en GPUs de gama media-alta (RTX 3090/4090, A10, L4) y en A100/H100 para procesamiento por lotes.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: el repositorio se distribuye como paquete de código PyTorch con scripts `download_weights.py` y `predict.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo perceptivo de este tipo.
- Latencia y throughput estimados: no disponibles. La model card aclara que la tasa de reproducción de los vídeos de demostración (24 fps en GFIE y EgoBody, 4 fps en CAD, 1,25 s por imagen en MVGT) no guarda relación con el tiempo de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como alternativas de la misma categoría (estimación de mirada 3D monocular) podrían citarse Gaze-LLE, del que JointV1 reutiliza componente, o enfoques basados en GaT, pero no hay cifras en el repositorio que permitan una comparación cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JointV1-3D-Gaze | no disponible (12 archivos, ~1,75 GB) | no aplica | sin benchmarks publicados | no disponible; componentes de terceros con posible restricción no comercial | Hugging Face, descarga sin login |
| Gaze-LLE | no disponible | no aplica | no disponible | no disponible | componente reutilizado por JointV1 |
| GaT (ajustado) | no disponible | no aplica | no disponible | no disponible | componente reutilizado por JointV1 |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente, pero los datasets de entrenamiento (EgoBody, GFIE, MVGT) proceden de escenarios acotados (interiores, actividades cotidianas, sujetos con gafas o visores), lo que puede limitar la generalización a otras poblaciones y condiciones de iluminación.
- Riesgo de alucinación geométrica: en escenas con varias personas, el punto de mirada puede desplazarse hacia la cara del interlocutor; los objetivos lejanos y los objetos adyacentes en estanterías densas se confunden con facilidad, según la propia model card.
- Limitaciones de contexto e idioma: el modelo no procesa texto; la etiqueta de idioma `zh` refleja el idioma de la documentación. No hay soporte multilingüe de texto.
- Sin seguimiento temporal: la inferencia es fotograma a fotograma, sin suavizado ni interpolación de trayectorias, lo que puede producir oscilaciones entre fotogramas consecutivos.
- Límite de dos personas por fotograma: escenas con más sujetos quedan fuera del alcance declarado.
- Restricciones de licencia: la ficha no declara licencia y la model card advierte de que algunos componentes de terceros incluyen restricciones de uso no comercial; antes de un despliegue comercial es imprescindible revisar `NOTICE.md` y las licencias de RT-DETR, HRNet, Depth Anything V2, DINOv2, Gaze-LLE y GaT.
- Dependencia de los intrínsecos de cámara: la precisión en 3D depende de una calibración correcta; sin ella, la proyección a píxeles puede ser errónea.
- Madurez del repositorio: cero descargas y cero likes en el momento de la consulta, lo que sugiere un proyecto reciente o poco validado por la comunidad.
- Los vídeos de demostración no constituyen una evaluación de precisión: fueron seleccionados manualmente en intervalos favorables y no permiten extrapolar métricas globales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ycttt/JointV1-3D-Gaze
- Explorador de archivos: https://huggingface.co/ycttt/JointV1-3D-Gaze/tree/main
- Descarga del cabezal principal `joint.pt`: https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/weights/joint.pt?download=true
- Sumas de verificación SHA256: https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/SHA256SUMS
- Vídeo demostración completo (8 min 31 s): https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/demos/JointV1-All.mp4
- Paquete ZIP con todas las demostraciones (239 MB): https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/demos/JointV1-Demos.zip?download=true
- Directorio de clips individuales: https://huggingface.co/ycttt/JointV1-3D-Gaze/tree/main/demos/clips
