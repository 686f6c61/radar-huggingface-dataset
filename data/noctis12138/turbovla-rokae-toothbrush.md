# Noctis12138/turbovla-rokae-toothbrush

## Resumen

TurboVLA Rokae v3 (toothbrush) es un modelo de visión-lenguaje-acción (VLA) para control robótico bimanual, desarrollado por el usuario Noctis12138 y publicado en Hugging Face. Está diseñado para un único cometido sobre un banco de pruebas real: un par de brazos Rokae AR5 con pinzas paralelas deben colocar una taza en una estantería amarilla con el brazo izquierdo y, acto seguido, introducir un cepillo de dientes en la taza con el brazo derecho. No es un modelo de propósito general, sino un checkpoint de investigación orientado a validar el pipeline de despliegue en hardware físico.

El modelo combina un backbone visual DINOv3-L (ViT-L/16) afinado, un codificador de texto BERT y una cabeza de acción que predice secuencias de comandos de efector final. Acepta tres cámaras RGB (cabeza y muñecas izquierda y derecha) más un vector de estado de 16 dimensiones, y devuelve 50 pasos de consigna absoluta de pose a 30 Hz. El repositorio ocupa 5,4 GB, aunque el checkpoint de inferencia pesa aproximadamente 1,8 GB y el requisito de VRAM declarado es de unos 3 GB.

Su relevancia es acotada pero significativa para la comunidad de robótica: documenta con detalle un flujo completo de entrenamiento y despliegue real (normalización por paso, filtro de histéresis para la pinza, integración IK y suavizado), e incorpora correcciones concretas respecto a la versión anterior del mismo autor, como la normalización de acciones por índice de paso o el aumento de batch global de 12 a 64.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA con backbone visual DINOv3-L (ViT-L/16) afinado, codificador de texto BERT y cabeza de predicción de acciones |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de tarea fijo, una sola frase) |
| Tipos de cuantización | no disponible (checkpoint en punto flotante `.pth`, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (el prompt de tarea está en inglés y debe usarse literalmente) |
| Licencia | other (DINOv3 License para el backbone visual; BERT Apache-2.0; terceros en `code/third_party/licenses/`) |
| Formato de pesos | `.pth` (PyTorch) en `checkpoints/turbovla_step_XXXX.pth` y `stats.json` |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón VLA: tres imágenes RGB se reescalan internamente a 224×224 con relleno negro y se procesan con un ViT-L/16 DINOv3 afinado; el texto de la instrucción pasa por un codificador BERT congelado; ambas representaciones se combinan con el estado propioceptivo de 16 dimensiones (posición xyz, cuaternión xyzw y apertura de pinza por brazo, en el sistema de coordenadas base de cada brazo) para producir una secuencia de 50 comandos absolutos de efector final. El modelo está entrenado para operar a 30 Hz y las consignas van adelantadas unas 4-5 frames respecto a la pose medida.

El entrenamiento se realizó sobre un conjunto de 50 episodios de la tarea única del cepillo de dientes, con aumento de datos inspirado en pi0.5 (recorte y rotación de la cámara de cabeza, color jitter) y relleno al final de los fragmentos. Se usó batch global de 64 (frente a 12 en la versión previa), BERT congelado y tasa de aprendizaje constante tras un warmup. La innovación técnica más relevante de esta versión es la normalización de acciones por paso de predicción: la versión anterior compartía un único rango para los 50 pasos, lo que hacía que los movimientos milimétricos cercanos cayeran en la misma celda gruesa de la rejilla de acción y provocaran fallos de agarre y colocación. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Predicción de trayectorias bimanuales de efector final: devuelve `[50, 16]` comandos absolutos de pose (posición, cuaternión y pinza por brazo) a 30 Hz.
- Percepción visual multi-cámara: consume tres vistas RGB simultáneas (cabeza, muñeca izquierda, muñeca derecha) a resolución nativa, típicamente 640×480.
- Condicionamiento por instrucción en lenguaje natural mediante una frase de tarea fija que debe reproducirse literalmente.
- Control de pinza paralela con salida probabilística 0..1 y precisión paso a paso declarada de aproximadamente el 99 %.
- Ejecución de una tarea compuesta de dos fases encadenadas (colocación con brazo izquierdo y manipulación con brazo derecho).
- No soporta tool calling, function calling, razonamiento multi-paso genérico, modo thinking, visión general, audio ni capacidades multilingües más allá del prompt fijo en inglés.

## Casos de uso

- Validación de pipelines VLA en hardware real: el paquete `deploy/` permite arrancar el servicio de modelo, la IK y el suavizado de integración sobre los brazos Rokae AR5 siguiendo el flujo documentado, con `TASK=dual_arm_toothbrush_in_cup_to_yellow_shelf`.
- Investigación en manipulación bimanual: sirve como referencia reproducible de una tarea de coordinación entre dos brazos con instrucción en lenguaje natural y estado propioceptivo de 16 dimensiones.
- Pruebas de robustez de filtros de pinza: el `GripperHysteresis` con umbrales 0.3/0.7 y confirmación en 3 pasos consecutivos es un componente reutilizable para estudiar el chatter de apertura y cierre en control a 30 Hz.
- Benchmark interno de normalización de acciones: permite comparar la normalización por paso frente a la normalización global previa en tareas de precisión milimétrica, como demuestra el cambio de receta de la v3.
- Integración en bucle cerrado con cinemática inversa: el modelo puede alimentar un controlador que reciba consignas absolutas de pose y las traduzca a articulaciones, útil para medir latencia extremo a extremo en un lazo de 30 Hz.
- Docencia y formación en robótica de manipulación: el repositorio incluye autocomprobación sin robot (`tools_selftest.py`) y código completo, lo que facilita reproducir la inferencia en laboratorio antes de tocar hardware.
- Estudio de despliegue con recursos modestos: con unos 3 GB de VRAM, es viable ejecutarlo en una GPU de gama media junto al resto del stack de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara una precisión paso a paso de la pinza de aproximadamente el 99 % sobre los datos de entrenamiento, sin métricas de éxito de tarea, MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB según la model card, con el checkpoint de 1,8 GB en punto flotante.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria, cualquier GPU con al menos 4-6 GB de VRAM libre es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090 o A100/H100 si se comparte con otros procesos.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o más; en 4 GB conviene verificar el consumo real del stack de control.
- Opciones de despliegue: el paquete propio `deploy/` del repositorio y la API Python `RokaePolicy.predict`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acciones.
- Latencia y throughput: no disponibles de forma explícita; el diseño asume ejecución a 30 Hz con 50 pasos predichos por llamada, de los cuales se ejecuta un subconjunto (`n_execute`).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurboVLA Rokae v3 (toothbrush) | VLA bimanual, tarea única | no disponible | prompt fijo | other (DINOv3 + Apache-2.0) | Hugging Face, 0 descargas |
| pi0.5 (referencia citada por el autor) | VLA generalista | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Versión previa TurboVLA Rokae | VLA bimanual | misma base | prompt fijo | other | repositorio anterior del autor |

La comparación cuantitativa con alternativas no está disponible: la model card solo menciona pi0.5 como inspiración para el aumento de datos y la versión anterior del propio modelo como línea base de los cambios de receta. No se aportan métricas de rendimiento que permitan un contraste objetivo.

## Limitaciones y advertencias

- Modelo de tarea única: solo ejecuta la instrucción del cepillo de dientes y la frase debe introducirse literalmente; cualquier variación puede degradar el comportamiento.
- Sin datos de sesgo, alucinación o robustez fuera de distribución; al ser un modelo de acciones, el riesgo principal es ejecutar movimientos incorrectos sobre hardware físico.
- El prompt está en inglés y no se declaran capacidades multilingües.
- La pinza se entrenó solo con valores 0 y 1; la salida es probabilística y requiere el filtro `GripperHysteresis` para evitar aperturas espurias por un único frame mal clasificado.
- El estado y las consignas se expresan en el sistema base de cada brazo, con posición en metros y cuaternión xyzw; un error de convención rompe la integración.
- La primera fila de la predicción no corresponde a la pose actual: las consignas van adelantadas 4-5 frames, lo que exige tenerlo en cuenta al sincronizar con el controlador.
- Licencia restrictiva: el backbone DINOv3 impone la DINOv3 License, por lo que el uso comercial requiere revisar `code/assets/dinov3-vitl16-pretrain-lvd1689m/LICENSE.md` y las licencias de terceros.
- Los datos de entrenamiento no se distribuyen con el repositorio, lo que limita la reproducibilidad del ajuste.
- El checkpoint publicado puede quedar obsoleto: el autor indica que se debe usar siempre el de mayor número de pasos (`turbovla_step_6000.pth` cuando esté disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noctis12138/turbovla-rokae-toothbrush
- Paquete de despliegue en el repositorio: `deploy/README.md`
- Notas de cambios de la versión: `code/FIX_1019.md`
- Licencia del backbone visual: `code/assets/dinov3-vitl16-pretrain-lvd1689m/LICENSE.md`
- Licencias de terceros: `code/third_party/licenses/`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
