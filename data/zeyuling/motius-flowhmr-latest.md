# ZeyuLing/Motius-FlowHMR-Latest

## Resumen

FlowHMR Latest es un modelo de captura de movimiento monocular (motion capture, MOCAP) desarrollado por ZeyuLing que reconstruye movimiento humano en el espacio de parametros SMPL-H de 491 dimensiones a partir de video RGB monocular. No es un modelo de lenguaje: es un modelo de vision especializado en video-to-motion, con arquitectura de flow matching nativa y 460 millones de parametros (0,46B). La revision publicada corresponde al checkpoint "Latest", obtenido tras un post-entrenamiento con PHC+ y GRPO sobre el checkpoint "Base".

El modelo resuelve el problema de estimar rotaciones articulares, forma corporal y traslacion global de una persona a partir de una unica camara, generando secuencias temporales coherentes. Su interes actual radica en que integra en un unico paquete de inferencia el frontend completo (YOLOX para deteccion, VGGT-Omega para estimacion de camara y SAM-3D-Body para caracteristicas) junto con los pesos del modelo generativo, de modo que no requiere un checkout externo del repositorio original de FlowHMR.

La licencia es de tipo research-nonprofit (flowhmr-research-nonprofit), lo que restringe el uso comercial. El modelo se distribuye en formato safetensors con un repositorio de 9,7 GB, y el modelo corporal SMPL-H con licencia debe aportarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre representacion de movimiento (no transformer de lenguaje); frontend con YOLOX, VGGT-Omega y SAM-3D-Body |
| Parametros totales | 460.399.159 (0,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de entrenamiento de 360 frames a 30 fps (12 s); inferencia sobre secuencias completas mediante keyframes de camara |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/motion, no linguistico) |
| Licencia | flowhmr-research-nonprofit (research, no comercial) |
| Formato de pesos | safetensors |
| Representacion de salida | SMPL-H de 491 dimensiones (52 joints, 16 parametros de forma) |
| Frecuencia nativa | 30 fps |
| Tamano del repositorio | 9,7 GB |

## Arquitectura y entrenamiento

El modelo emplea flow matching como paradigma generativo para producir secuencias de movimiento en el espacio SMPL-H de 491 dimensiones. La inferencia se realiza con un sampler Euler (20 pasos en la demo publicada, CFG 1, seed 0). El pipeline integra un frontend de percepcion compuesto por YOLOX para el seguimiento de bounding boxes, VGGT-Omega para la estimacion de camara (muestreo cada 100 frames con interpolacion de keyframes) y SAM-3D-Body para la extraccion de caracteristicas. Las caracteristicas se empaquetan en tokens de forma (T, 3072) que alimentan al modelo generativo.

El entrenamiento se realiza sobre ventanas de 360 frames a 30 fps. La version "Base" corresponde al entrenamiento base de flow matching, mientras que "Latest" incorpora un post-entrenamiento con PHC+ y GRPO (optimizacion por preferencias) que segun el autor mejora la calidad de la inferencia. El release implementa el entrenamiento base; el entrenamiento PHC+ GRPO queda fuera del alcance del paquete publicado. La model card documenta hashes SHA256 de los checkpoints oficial y del safetensors de inferencia, asi como un frontend compartido entre Base y Latest, lo que permite comparaciones reproducibles entre ambos.

## Capacidades

- Captura de movimiento monocular: reconstruccion de rotaciones articulares, forma y traslacion global desde video RGB de una sola camara.
- Salida SMPL-H de 491 dimensiones con 52 articulaciones y 16 parametros de forma.
- Generacion temporal coherente de secuencias largas (demo de 750 frames, 25 segundos a 30 fps).
- Estimacion de camara integrada mediante VGGT-Omega con muestreo de keyframes e interpolacion.
- Deteccion y seguimiento de persona mediante YOLOX y extraccion de caracteristicas con SAM-3D-Body.
- Inferencia desde caracteristicas precalculadas mediante `infer_from_feature(tokens, camera_RT)`.
- Reconstruccion de malla SMPL-H incluida en el paquete Motius, sin necesidad de checkout externo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o de audio.

## Casos de uso

- Animacion de personajes en produccion audiovisual: el modelo genera secuencias SMPL-H temporalmente coherentes a partir de video de referencia, lo que permite retargeting a rigs de animacion sin marcadores fisicos ni trajes de captura.
- Analisis biomecanico y deportivo: la salida de 52 articulaciones y traslacion global permite medir angulos articulares y trayectorias en video de una sola camara, util para evaluacion de movimiento en investigacion.
- Reconstruccion 3D de escenas con personas: la estimacion de camara integrada (VGGT-Omega) y la traslacion global permiten situar al sujeto en un espacio mundial, util para realidad aumentada y gemelos digitales.
- Generacion de datos sinteticos para entrenamiento: las secuencias de movimiento producidas pueden alimentar pipelines de entrenamiento de otros modelos de vision o de control, ampliando datasets de motion capture sin captura fisica.
- Interaccion humano-computador y motion gaming: el modelo puede procesar video de webcam a 30 fps para controlar avatares en tiempo cuasi-real, gracias a su tamano de 0,46B y a la ventana nativa de 360 frames.
- Investigacion en generacion de movimiento: al ser flow matching nativo y liberar checkpoints Base y Latest con hashes verificables, sirve como linea base reproducible para estudiar post-entrenamiento con GRPO en dominios de movimiento.
- Telepresencia y captura en entornos no controlados: el frontend integrado (deteccion, segmentacion y camara) reduce la dependencia de configuracion manual de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MPJPE, PA-MPJPE, aceleracion, etc.) en la informacion disponible. La model card enlaza a un leaderboard de captura de movimiento monocular en Hugging Face Spaces, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,46B de parametros el modelo generativo es ligero, pero el pipeline completo incluye YOLOX, VGGT-Omega y SAM-3D-Body, que dominan el consumo de memoria.
- GPU recomendadas: el ejemplo oficial usa `device="cuda"`; se recomienda una GPU con al menos 16-24 GB de VRAM para alojar el frontend completo (VGGT y SAM-3D-Body son los componentes mas pesados).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y posiblemente en RTX 3090; no confirmado en la informacion disponible.
- Opciones de despliegue: paquete `motius` con `Pipeline.from_pretrained` e `infer_monocular_motion_capture`; requiere instalar extras `.[flowhmr,video-to-motion]`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. La demo procesa 750 frames con 20 pasos Euler y CFG 1, pero no se publica tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Representacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowHMR Latest | 0,46B | Video RGB monocular | SMPL-H 491-D | research-nonprofit | Hugging Face (safetensors) |
| FlowHMR Base | 0,46B | Video RGB monocular | SMPL-H 491-D | research-nonprofit | Hugging Face (safetensors) |
| HYMotionV2M (retirado) | no disponible | Video a movimiento | no disponible | no disponible | no incluido en este release |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia research-nonprofit: el uso comercial esta restringido; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue productivo.
- Dependencia de SMPL-H con licencia: el modelo corporal neutral (52 articulaciones, 16 parametros de forma) y el regresor de articulaciones deben aportarse por separado y estan sujetos a sus propias licencias.
- Entrada monocular: la precision depende de la calidad del video, la oclusion y la estimacion de camara; no se documentan metricas de error.
- Ventana de entrenamiento de 360 frames (12 s a 30 fps): secuencias mas largas requieren estrategias de ventana o interpolacion de keyframes, con posible perdida de coherencia global.
- Frecuencia nativa fija de 30 fps: videos a otras frecuencias deben convertirse preservando la duracion.
- Riesgo de artefactos en movimiento rapido, contacto fisico o escenas con multiples personas, no cuantificado en la informacion disponible.
- El entrenamiento PHC+ GRPO no esta incluido en el paquete; solo se libera la inferencia del checkpoint Latest.
- No es un modelo linguistico: no soporta generacion de texto, codigo ni tool calling.
- Sin datos publicados de sesgos, alucinacion (en el sentido de artefactos de movimiento) ni evaluacion en dominios diversos.

## Enlaces

- [Hugging Face: ZeyuLing/Motius-FlowHMR-Latest](https://huggingface.co/ZeyuLing/Motius-FlowHMR-Latest)
- [Checkpoint Base](https://huggingface.co/ZeyuLing/Motius-FlowHMR-Base)
- [Proyecto y actualizaciones del paper](https://flowhmr.github.io/)
- [Repositorio original en GitHub](https://github.com/flowhmr/flowhmr)
- [Leaderboard de captura de movimiento monocular](https://huggingface.co/spaces/ZeyuLing/monocular-motion-capture-leaderboard)
- [Demo de video (mesh)](https://huggingface.co/ZeyuLing/Motius-FlowHMR-Latest/resolve/main/media/demo_latest_mesh.mp4)
- [Video de entrada de la demo](https://huggingface.co/ZeyuLing/Motius-FlowHMR-Latest/resolve/main/media/demo_input.mp4)
