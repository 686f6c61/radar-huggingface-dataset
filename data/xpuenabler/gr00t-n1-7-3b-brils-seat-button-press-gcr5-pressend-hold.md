# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold es un modelo de vision-lenguaje-accion (VLA) para robotica, publicado por el usuario xpuenabler en Hugging Face, que consiste en un ajuste fino continuado del checkpoint geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5. El modelo parte de la familia NVIDIA Isaac GR00T N1.7, de 3.144.016.000 parametros, y esta especializado en una tarea concreta: pulsar un boton de asiento (seat button press) con un brazo GCR5, manteniendo la pulsacion durante 2 segundos tras el fin de la accion de presion.

El ajuste se realizo sobre el dataset geonmin-kim/brils-seat-button-press-gcr5-pressend-hold (revision 552caf0), compuesto por 125 episodios y 36.585 frames recortados al final de la pulsacion, con la retencion extendida a 2 s. Durante esa retencion la accion iguala al estado, de modo que la politica aprende a permanecer sobre el control despues de pulsarlo. El modelo se distribuye en formato safetensors con la libreria lerobot y el pipeline robotics, bajo la NVIDIA Open Model License.

Su relevancia es acotada: se trata de un fine-tune de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para evaluar el comportamiento de retencion en una tarea manipulativa especifica y no como un modelo generalista. La arquitectura subyacente es un backbone de vision-lenguaje (Cosmos-Reason2-2B, con alternativa publica Qwen3-VL-2B-Instruct) acoplado a una cabeza de accion de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con backbone Cosmos-Reason2-2B y cabeza de accion de difusion |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repo | 35,3 GB |
| Modelo base | geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5 |
| Dataset de ajuste | geonmin-kim/brils-seat-button-press-gcr5-pressend-hold (rev. 552caf0) |
| Checkpoints incluidos | checkpoint-2500, checkpoint-5000, checkpoint-7500, checkpoint-10000 |

## Arquitectura y entrenamiento

El modelo sigue el diseno de NVIDIA Isaac GR00T N1.7: un backbone de vision-lenguaje que procesa observaciones visuales y de estado, y una cabeza de accion de difusion que genera chunks de acciones. En este fine-tune se congelan el LLM y el encoder de vision, y solo se ajustan el proyector y la cabeza de accion de difusion. La configuracion de backbone es nvidia/Cosmos-Reason2-2B (gated); si no se dispone de acceso, el autor indica que se puede apuntar model_name en config.json y processor_config.json a una copia local de Qwen/Qwen3-VL-2B-Instruct, ya que todos los pesos del backbone estan almacenados en el checkpoint.

El entrenamiento parte del checkpoint geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5 (20.000 pasos sobre episodios completos) y se continua durante 10.000 pasos con batch global de 64, learning rate 1e-4 con warmup del 5% y decaimiento coseno, weight decay 1e-5, y data augmentation de color jitter (brillo 0,3, contraste 0,4, saturacion 0,5, hue 0,08). Se emplea la etiqueta de embodiment NEW_EMBODIMENT con la configuracion de modalidad brils_gcr5_config.py y modality.json. Las camaras son top y wrist (frame actual); el estado y la accion son 6 posiciones articulares en radianes, y la accion es un chunk de 16 pasos relativo al estado actual. Las estadisticas se recalcularon sobre el dataset de press-end + hold (statistics.json). El entrenamiento se ejecuto en 1x RTX PRO 6000 de 96 GB con el codigo NVIDIA/Isaac-GR00T main (commit 83485ee, gr00t/experiment/launch_finetune.py). No se incluyen estados del optimizador.

## Capacidades

- Generacion de acciones roboticas: produce chunks de 16 pasos de 6 posiciones articulares en radianes, relativos al estado actual.
- Control multimodal: consume imagenes de dos camaras (top y wrist) junto con el estado articular.
- Aprendizaje de retencion: la politica aprende a mantener la posicion sobre el control durante 2 s tras la pulsacion, ya que durante la retencion la accion iguala al estado.
- Soporte de embodiment: etiqueta NEW_EMBODIMENT con configuracion de modalidad especifica para el brazo GCR5.
- Integracion con lerobot y con la libreria Gr00tPolicy de Isaac-GR00T.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni multilingue; el modelo es especifico de robotica.

## Casos de uso

- Pulsacion de boton con retencion en entorno de laboratorio: el modelo ejecuta la secuencia de aproximacion, pulsacion y mantenimiento de 2 s sobre el control del asiento, adecuado porque fue ajustado exactamente sobre esa tarea y esa distribucion de episodios.
- Evaluacion de politicas VLA en tareas de contacto: sirve para comparar el comportamiento de retencion frente al modelo hermano sin retencion larga (xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend), ya que ambos comparten datos de press-end y difieren en la duracion del hold.
- Benchmark de fine-tuning de cabezas de difusion: al congelar LLM y encoder de vision y ajustar solo proyector y cabeza de accion, es un caso de estudio reproducible para medir el efecto del ajuste de la cabeza en una tarea de contacto.
- Integracion en pipelines de robotica con lerobot: el checkpoint se carga con Gr00tPolicy y EmbodimentTag.NEW_EMBODIMENT, lo que permite incorporarlo a un bucle de control en Python sobre GPU CUDA.
- Analisis de datos de demostracion: los checkpoints intermedios (2500, 5000, 7500, 10000) permiten estudiar la curva de aprendizaje y la estabilidad de la retencion a lo largo del entrenamiento.
- Prototipado de tareas de pulsacion en bancos de pruebas con brazo GCR5: el modelo puede servir como punto de partida para fine-tunes adicionales sobre tareas de botoneria o controles similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 35,3 GB e incluye cuatro checkpoints, por lo que un unico checkpoint en safetensors ronda los 6-9 GB en funcion de la precision, mas el backbone y la cabeza de difusion.
- GPU de entrenamiento utilizada: 1x RTX PRO 6000 de 96 GB.
- GPU recomendadas: no disponibles; por el tamano del modelo (3,14 B de parametros) es plausible su ejecucion en GPU de gama alta con al menos 16-24 GB de VRAM, aunque el autor no lo confirma.
- Cabe en GPU de consumo: no disponible; no se especifican modelos concretos como RTX 4090.
- Opciones de despliegue: libreria lerobot con Gr00tPolicy (device="cuda"); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold | 3.144.016.000 | no disponible | Pulsacion con retencion de 2 s | NVIDIA Open Model License | Publico en HF |
| xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend | no disponible | no disponible | Pulsacion sin retencion larga | no disponible | Publico en HF |
| geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5 | no disponible | no disponible | Pulsacion sobre episodios completos | no disponible | Publico en HF |
| nvidia/GR00T-N1.7-3B | no disponible | no disponible | VLA generalista de robotica | NVIDIA Open Model License | Publico en HF (modelo base de la familia) |

## Limitaciones y advertencias

- Modelo de nicho: ajustado para una unica tarea (pulsacion de boton de asiento con brazo GCR5) y un unico embodiment (NEW_EMBODIMENT); no se espera generalizacion a otras tareas o robots.
- Dependencia de la configuracion del backbone: la configuracion por defecto apunta a nvidia/Cosmos-Reason2-2B, que es gated; sin acceso hay que redirigir model_name a una copia local de Qwen/Qwen3-VL-2B-Instruct, lo que anade un paso de configuracion manual.
- Riesgo de sobreajuste a la distribucion del dataset: 125 episodios y 36.585 frames son un volumen reducido; el comportamiento fuera de esa distribucion (iluminacion, posicion inicial, variaciones del boton) no esta validado.
- Sin datos de benchmarks ni de latencia: no hay evidencia publicada de rendimiento en tareas distintas de la entrenada.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar los terminos para uso comercial y para redistribucion, ya que la licencia es "other" y no una licencia permisiva estandar.
- Aviso de confidencialidad en la model card: aparece una nota de "CONFIDENTIAL AND PROPRIETARY (c) 2026 Nota Inc." en el pie de la model card, que conviene aclarar antes de cualquier uso o redistribucion.
- Sin estados del optimizador: los checkpoints no incluyen optimizer states, por lo que reanudar el entrenamiento exactamente desde estos puntos no es posible sin reconstruirlos.
- Idiomas y contexto no documentados: no hay informacion sobre soporte multilingue ni longitud de contexto, lo que limita su evaluacion fuera del ambito robotico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold
- Modelo base: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5
- Dataset de ajuste: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend-hold
- Modelo hermano (sin retencion larga): https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend
- Modelo de la familia: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone (gated): https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Backbone alternativo publico: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Codigo de entrenamiento: https://github.com/NVIDIA/Isaac-GR00T (commit 83485ee, gr00t/experiment/launch_finetune.py)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
