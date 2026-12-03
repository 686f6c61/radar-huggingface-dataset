# nfc22/realitycheck-policy

## Resumen

Reality Check policy (equipo "robot go brrrr") es un paquete de pesos para robótica de manipulación publicado por el usuario nfc22 en Hugging Face bajo el identificador `nfc22/realitycheck-policy`. No se trata de un modelo de lenguaje, sino de una colección de políticas y modelos perceptivos que un enrutador (`policy.router:RouterPolicy`) carga desde el directorio `/weights` para resolver tareas de ensamblaje mecánico a partir de instrucciones en lenguaje natural: cada episodio se delega a una sub-política según la instrucción recibida.

El paquete combina detección y segmentación con YOLO11s-seg (14 clases de piezas, incluida la tuerca m36), estimación de pose con YOLO11s-pose (11 puntos clave sobre el utillaje: 7 bocas de asiento y 4 esquinas de huella), un modelo gaussiano por cámara para corregir etiquetas de tamaño de tornillo, y dos políticas de imitación basadas en ACT (Action Chunking Transformer) para tareas concretas: colocar una arandela sobre un tornillo vertical y apilar arandela y tornillo.

Es relevante porque ejemplifica el patrón actual de "policy router + especialistas" en robótica open source: modelos pequeños, entrenados con datos de simulador propios, empaquetados junto a los artefactos de calibración (plantillas `.npz`, JSON de inferencia) y publicados con licencia AGPL-3.0 heredada de Ultralytics. El repositorio ocupa 0,1 GB y acumula 500 descargas, sin likes, con creación y última actualización en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (segmentacion de instancias), YOLO11s-pose (estimacion de pose de keypoints) y ACT (Action Chunking Transformer) para las politicas de manipulacion |
| Parametros totales | no disponible (pesos YOLO11s y ACT; el autor no publica recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos perceptivos y de politica, no generativos de texto) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch/Ultralytics y `.json`/`.npz`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones se procesan en el enrutador, no en estos pesos) |
| Licencia | AGPL-3.0 (los pesos YOLO son fine-tunes de Ultralytics; la descripcion del robot conserva LICENSE-UR12e y LICENSE-2F140) |
| Formato de pesos | `.pt` (PyTorch/Ultralytics), `.json` (modelos gaussianos e inferencia) y `.npz` (plantillas y landmarks) |

## Arquitectura y entrenamiento

El sistema se organiza en un enrutador (`RouterPolicy`) que inspecciona la instrucción del episodio y la deriva a una de las sub-políticas. La rama perceptiva usa dos redes YOLO11s: `part_seg.pt`, un detector-segmentador de 14 clases (el utillaje más cada pieza del kit, incluida `nut_m36`), entrenado por Tika sobre renders de simulador de las tareas públicas y escenas sintéticas con todas las piezas, con imágenes de cámara de muñeca, izquierda y derecha; y `fixture_pose.pt`, un YOLO11s-pose ajustado sobre renders de simulador que localiza el utillaje mediante 11 keypoints. Ambos son fine-tunes de los pesos preentrenados de Ultralytics YOLO11.

La rama de manipulación emplea políticas ACT entrenadas por el equipo con datos de su propio simulador, sin checkpoints de modelos fundacionales de terceros. `ring_act/` contiene `act.pt`, `ring_act.pt`, `wrist.pt` y los artefactos `landmarks.npz`, `size.npz` e `inference.json` para la tarea de arandela sobre tornillo vertical. `lean_stack/` agrupa `m36_pose.pt`, `m30_pose.pt`, `stack_pose.npz`, `stack_goal.npz` y `face_scan.npz` para el apilado arandela-tornillo con cámara de muñeca. Además, `bolt_size_model.json` modela una gaussiana por cámara sobre (log ancho de cabeza, log ancho de vástago) de las máscaras de tornillo, usada para corregir las etiquetas de tamaño a partir de la geometría métrica. No se documentan número de tokens, composición del dataset ni fases de RLHF/DPO, por no tratarse de un modelo de lenguaje.

## Capacidades

- Segmentación de instancias de piezas mecánicas en 14 clases, incluida la tuerca m36, sobre imágenes de tres cámaras.
- Estimación de pose del utillaje con 11 keypoints (7 bocas de asiento y 4 esquinas de huella).
- Corrección de etiquetas de tamaño de tornillo mediante un modelo gaussiano calibrado por cámara.
- Ejecución de la política ACT para colocar una arandela alrededor de un tornillo vertical.
- Ejecución de políticas de pose con cámara de muñeca para apilar arandela y tornillo (tamaños m36 y m30).
- Enrutado de episodios por instrucción en lenguaje natural hacia la sub-política adecuada.
- No soporta tool calling, function calling, razonamiento multi-paso generativo ni capacidades multilingües en el sentido de los LLM: es un paquete de percepción y control robótico.

## Casos de uso

- Ensamblaje de kits mecánicos en simulador: el enrutador dirige cada episodio a `part_seg.pt` y `fixture_pose.pt` para localizar piezas y utillaje antes de que la política ACT actúe, lo que permite evaluar el pipeline completo sin hardware real.
- Colocación de arandelas sobre tornillos verticales: la política `ring_act/` ejecuta la tarea usando los modelos de cámara de muñeca y las plantillas `landmarks.npz` y `size.npz`, adecuada para tareas de inserción de precisión repetitivas.
- Apilado arandela-tornillo con tamaños m36 y m30: `lean_stack/` aporta los modelos de pose `m36_pose.pt` y `m30_pose.pt` junto a `stack_goal.npz` para planificar la pila, útil en escenarios de ensamblaje por capas.
- Etiquetado automático de datos de robótica: las máscaras de `part_seg.pt` y el modelo `bolt_size_model.json` permiten corregir etiquetas de tamaño de tornillo a partir de la geometría métrica, reduciendo el trabajo manual de anotación.
- Detección de utillaje en células de fabricación: `fixture_pose.pt` localiza las 7 bocas de asiento y las 4 esquinas de huella, lo que sirve para verificar la colocación correcta del utillaje antes de una operación.
- Investigación en políticas de imitación: al incluir pesos ACT entrenados solo con datos de simulador propios, el paquete sirve como línea base reproducible para comparar variantes de ACT y de percepción YOLO en tareas de inserción.
- Prototipado de enrutadores de políticas: `RouterPolicy` es un ejemplo concreto de despacho por instrucción que se puede reutilizar para orquestar especialistas en otros dominios de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,1 GB) y el uso de YOLO11s y ACT, el conjunto es ligero y probablemente quepa en GPUs de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponible; YOLO11s y ACT son modelos pequeños, por lo que una RTX 4090 o incluso GPUs de gama media serían suficientes en principio, sin confirmación del autor.
- Cabe en GPU de consumo: previsiblemente sí, al tratarse de YOLO11s y ACT, pero no se documenta.
- Opciones de despliegue: carga mediante la librería `ultralytics` y el enrutador `policy.router:RouterPolicy` desde `/weights`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nfc22/realitycheck-policy | YOLO11s-seg + YOLO11s-pose + ACT | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11s | Deteccion/segmentacion/pose | no disponible en la informacion | no aplica | AGPL-3.0 | GitHub y Hugging Face |
| ACT (Action Chunking Transformer) original | Politica de imitacion | no disponible en la informacion | no aplica | no disponible en la informacion | Repositorio de los autores |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre renders de simulador y escenas sintéticas propias: el salto a imágenes reales (sim-to-real) no está validado en la model card.
- Las políticas ACT se entrenaron con datos del simulador del equipo, sin checkpoints fundacionales, lo que limita su generalización a tareas y objetos no vistos.
- El detector cubre 14 clases concretas (utillaje y piezas del kit); cualquier pieza fuera de ese conjunto no será reconocida.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red exige liberar el código derivado, lo que condiciona su integración en productos propietarios.
- La descripción del robot incluida en el código conserva avisos propios (LICENSE-UR12e, LICENSE-2F140) que deben respetarse por separado.
- No se documentan sesgos, tasas de alucinación ni métricas de error; al no ser un modelo generativo, los riesgos se centran en fallos de percepción y de control.
- El repositorio no tiene likes y solo 500 descargas, con lo que la validación por la comunidad es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nfc22/realitycheck-policy
- Ultralytics YOLO11 (pesos base): https://github.com/ultralytics/ultralytics
- Ultralytics (licencia AGPL-3.0): https://www.ultralytics.com/license
- No se han encontrado en la busqueda web papers, blogs, repos ni demos adicionales asociados a este modelo.
