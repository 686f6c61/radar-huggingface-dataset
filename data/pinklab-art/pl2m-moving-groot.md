# pinklab-art/pl2m-moving-groot

## Resumen

pl2m-moving-groot es una política visión-lenguaje-acción (VLA) obtenida por ajuste fino de nvidia/GR00T-N1.7-3B, el modelo fundacional de robótica de NVIDIA. Lo desarrolla pinklab-art para controlar PL-2 M, un robot bimanual móvil de PinkLab equipado con dos brazos OpenArm v2 de 7 grados de libertad. La tarea es concreta: coger cajas de medicamentos de una cesta, pasarlas por un escáner de códigos de barras y depositarlas en otra cesta, usando una señal visual dibujada en la imagen de la cámara superior que indica la ranura de origen y la de destino.

El modelo parte de una arquitectura de 3.144 millones de parámetros (backbone visual-lenguaje Cosmos-Reason2-2B más una cabeza de acción de difusión) y consume tres cámaras RGB, el estado de 16 articulaciones y una instrucción de lenguaje. Devuelve directamente 40 pasos de consignas articulares absolutas a 30 Hz. Es relevante porque demuestra el flujo completo de especialización de un VLA fundacional a una celda robótica real con datos teleoperados, incluyendo el preprocesado de imagen obligatorio (máscara de observación y señal de clasificación) sin el cual la política falla en silencio.

El repositorio es pequeño (34 descargas, 12,6 GB) y está pensado como artefacto de investigación reproducible: incluye el enmascarador YOLO11, la geometría de la señal, las estadísticas de normalización y un script de predicción autónomo. No es una política general ni un modelo de propósito amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7: backbone vision-lenguaje Cosmos-Reason2-2B + cabeza de acción de difusión |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (instruccion de lenguaje unica: `"v1"`) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (bf16, 3 shards) |

## Arquitectura y entrenamiento

El modelo hereda el diseño de GR00T N1.7: un backbone visión-lenguaje Cosmos-Reason2-2B que procesa las imágenes de cámara y la instrucción, y una cabeza de acción de difusión que genera un chunk de 40 pasos × 16 dimensiones de consignas articulares. El ajuste fino congela el codificador visual y el LLM, y entrena únicamente el proyector, la cabeza de acción de difusión y las capas de normalización del bloque visión-lenguaje. El embodiment se registra como `new_embodiment` y el layout de articulaciones corresponde a `robot_profile.json` (brazo derecho 7 + pinza derecha 1 + brazo izquierdo 7 + pinza izquierda 1).

Los datos provienen del dataset pinklab-art/pl2m-moving-masked: 2.026 episodios y 1.361.886 fotogramas a 30 fps, compuestos por 1.000 demostraciones teleoperadas y 342 segmentos de toma de control humana durante rollouts de la política, repetidos tres veces. El entrenamiento se ejecutó durante 220.000 pasos con batch global de 96, learning rate 1e-4 (5 % de warmup) y weight decay 1e-5, en una NVIDIA H200 durante aproximadamente 23 horas (2 al 3 de noviembre de 2026). Las imágenes de entrenamiento están preprocesadas: una máscara de segmentación YOLO11 pinta de negro todo lo que no son objetos, cestas, brazos, pinzas y escáner, y la cámara superior lleva dibujada la señal de ranura de recogida y de depósito.

## Capacidades

- Generación de acciones robóticas: produce chunks de 40 pasos × 16 articulaciones absolutas a 30 Hz a partir de tres cámaras y el estado articular.
- Control bimanual coordinado de dos brazos de 7 grados de libertad con pinzas de un grado de libertad.
- Condicionamiento por lenguaje, limitado a una única tarea codificada como `"v1"`.
- Percepción visual de escena en mesa: localiza cajas de medicamentos, cestas y escáner a través de las cámaras `top`, `right_gripper` y `left_gripper`.
- Interpretación de la señal visual de clasificación dibujada sobre la imagen superior para seleccionar ranura de origen y destino.
- Predicción estocástica: el chunk se muestrea desde ruido, por lo que la salida varía ligeramente entre ejecuciones.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico; es una política de control, no un asistente.

## Casos de uso

- Clasificación de cajas de medicamentos en almacén farmacéutico: el modelo ejecuta el ciclo completo de recogida, escaneo y depósito sobre una mesa con dos cestas, sustituyendo la teleoperación en una celda fija.
- Automatización de línea de escaneo: integrado en un nodo de inferencia que aplica la máscara y la señal antes de cada petición, permite leer códigos de barras de forma repetitiva sin intervención humana.
- Base para ajuste fino en tareas de pick-and-place bimanual: al ser un fine-tune de GR00T N1.7 con configuración de entrenamiento publicada (`experiment_cfg/`), sirve como punto de partida reproducible para otras celdas con dos brazos.
- Investigación en políticas VLA: el repositorio incluye enmascarador, estadísticas de normalización y script de predicción, lo que facilita experimentos controlados sobre preprocesado de imagen y sensibilidad a la máscara.
- Validación en hardware embebido: el autor reporta inferencia en bf16 sobre Jetson AGX Thor, lo que permite desplegar el modelo en el propio robot sin servidor externo.
- Recogida de datos con toma de control humana: el dataset mezcla demostraciones teleoperadas y segmentos de takeover, un patrón reutilizable para entrenar políticas con corrección humana en producción.
- Pruebas de robustez de preprocesado: al fallar en silencio con fotogramas sin procesar, es útil como caso de estudio de dependencias ocultas entre percepción y política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor reporta una métrica de error de predicción sobre el dataset enmascarado, medida en Jetson AGX Thor con bf16:

| Metrica | Valor |
|---|---|
| Error medio absoluto en brazos (40 pasos) | 0,0254 rad (0,0196 rad en una segunda ejecucion) |
| Error medio absoluto en pinzas (40 pasos) | 0,0010 |
| Tamano de chunk | 40 × 16 a 30 Hz |
| Hardware de medida | Jetson AGX Thor, bf16 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,3 GB solo para pesos (3.144 millones de parámetros × 2 bytes), más overhead de activaciones y del backbone Cosmos-Reason2-2B; el autor no publica la cifra exacta.
- GPU recomendadas: NVIDIA H200 para entrenamiento (reportado); para inferencia, el autor valida en Jetson AGX Thor, lo que sugiere que cabe en plataformas embebidas de NVIDIA con memoria unificada.
- GPU de consumo: no confirmado por el autor; por tamaño de pesos, una RTX 4090 (24 GB) debería alojar el modelo en bf16, pero no hay medición publicada.
- Opciones de despliegue: `lerobot[groot]==0.6.0` con transformers 5.5.x, más `predict.py` del propio repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; solo se reporta la frecuencia de salida de 30 Hz del chunk y el error de predicción, no el tiempo de inferencia por chunk.
- Requisito adicional: acceso autenticado a Hugging Face, ya que el backbone nvidia/Cosmos-Reason2-2B está restringido (gated).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl2m-moving-groot | 3.144 M | no disponible | VLA bimanual, tarea unica | NVIDIA Open Model License | Hugging Face, 34 descargas |
| nvidia/GR00T-N1.7-3B | 3.000 M aprox. | no disponible | VLA fundacional general | NVIDIA Open Model License | Hugging Face, modelo base |
| Alternativas VLA de proposito general (p. ej. familias OpenVLA o pi0) | no disponible en la informacion | no disponible | VLA general | no disponible | no disponible |

La comparacion cuantitativa con otras politicas VLA no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base, del que este fine-tune hereda arquitectura y licencia.

## Limitaciones y advertencias

- Entrenado para un unico robot (PL-2 M), una unica disposicion de mesa y una unica tarea; no es una politica general y no se espera que generalice a otras celdas.
- Falla en silencio si los fotogramas no llevan la mascara de observacion y la senal de clasificacion: la politica actua mal sin lanzar error. Es obligatorio aplicar `best.pt` + `masker.json` y `cue.json` antes de cada peticion.
- El orden de las articulaciones es brazo derecho primero; intercambiar los brazos no provoca error pero acciona un brazo con el movimiento del otro.
- El comportamiento en robot real depende del bucle de servicio (timing del chunk, chunking en tiempo real); el repositorio solo cubre la prediccion.
- Salida estocastica: el chunk se muestrea desde ruido, con variacion medible entre ejecuciones (0,0254 frente a 0,0196 rad de error en brazos).
- Licencia NVIDIA Open Model License aplicada a los pesos; `predict.py` es Apache-2.0. Es necesario revisar los terminos de la licencia para uso comercial y redistribucion, ya que el backbone Cosmos-Reason2-2B esta ademas restringido en Hugging Face.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas o no alineadas con la tarea; no hay evaluacion publicada de tasa de fallo en robot real.
- Idiomas: solo se documenta la instruccion `"v1"`; no hay soporte multilingue declarado.
- Sin datos publicados de sesgos, robustez ante cambios de iluminacion o generalizacion a objetos no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinklab-art/pl2m-moving-groot
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/pinklab-art/pl2m-moving-masked
- Codigo de entrenamiento: https://huggingface.co/pinklab-art/pl2m-training
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
