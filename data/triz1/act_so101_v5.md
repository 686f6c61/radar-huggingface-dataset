# Triz1/act_so101_v5

## Resumen

ACT SO-101 v5 es una política de imitación basada en el algoritmo Action Chunking with Transformers (ACT) de LeRobot, entrenada por el autor Triz1 para controlar un brazo robótico SO-101 en una tarea de manipulación concreta: coger un bloque amarillo y depositarlo dentro de una caja de cartón. El modelo recibe dos flujos de cámara y un vector de 6 dimensiones de ángulos articulares, y emite bloques de 100 acciones. Con 51,6 millones de parámetros y un peso de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real (unos 28 ms por chunk, 30 Hz efectivos).

Su interés no reside en capacidades generales de lenguaje o visión, sino en el proceso de curación de datos: el autor documenta tres iteraciones (v3, v4, v5) con recolección DAgger dirigida, alcanzando un l1_loss de 0,124 sobre 182 episodios y 88.126 fotogramas. La model card incluye además una comparación controlada frente a SmolVLA (450M) sobre el mismo dataset, que sugiere que el cuello de botella de la tarea está en la consistencia de las demostraciones y no en el tamaño del modelo.

Es relevante ahora como ejemplo reproducible de flujo de trabajo en robótica de imitación de bajo coste: entrenamiento en 3,0 GB de VRAM, inferencia en torno a 1 GB, licencia Apache 2.0 y artefactos auxiliares publicados (calibración e Isaac Sim). No es un modelo de propósito general ni sustituye a un VLA multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación de LeRobot |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada ni salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (dos cámaras más 6 dimensiones de estado articular) a un chunk de 100 acciones, con chunk_size y n_action_steps ambos en 100. El entrenamiento parte de un calentamiento desde la versión v4 y se ejecuta durante 12.000 pasos con batch 4 y acumulación de gradiente 8 (equivalente a 32), learning rate 1e-5 y una pérdida L1 final de 0,124. El dataset Triz1/so101_v5 contiene 182 episodios y 88.126 fotogramas.

La innovación metodológica está en la construcción del dataset en tres rondas. La v3 (120 episodios: 80 en posición fija y 40 en cinco posiciones) obtuvo l1_loss 0,147; la v4 añadió 28 correcciones DAgger aleatorias (148 episodios, 0,133); la v5 sumó 34 correcciones dirigidas al segmento descendencia-cierre-elevación (182 episodios, 0,124). Las correcciones se recogieron con una herramienta DAgger propia que realiza traspaso de par entre brazos maestro y esclavo, bloqueo de la pose objetivo y reanudación de la política desde la pose actual sin rehome. El autor señala que la consistencia de las demostraciones es el factor limitante: la desviación típica de la pose de agarre es de 18-30°, equivalente a 8-14 cm de error en el efector final para un objeto de 3 cm, y el 88% de la varianza de la pose de agarre no se explica por la posición del objeto.

## Capacidades

- Control robótico de manipulación: ejecuta una tarea de pick-and-place (bloque amarillo a caja) a partir de dos cámaras y estado articular de 6 dimensiones.
- Generación de acciones en bloque: emite chunks de 100 acciones, lo que amortigua la latencia de inferencia (28 ms por chunk, 30 Hz efectivos).
- Aprendizaje por imitación con corrección humana: pipeline DAgger documentado y reproducible.
- Entrada multimodal limitada a visión (dos cámaras) y propiocepción; no procesa lenguaje ni audio.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingües: no hay entrada ni salida de texto.
- Integración con LeRobot (`ACTPolicy.from_pretrained`) y artefactos auxiliares de calibración y simulación Isaac.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia descender, cerrar pinza y elevar con un chunk de 100 acciones, adecuado para bancos de prueba con un SO-101 y dos cámaras fijas.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para estudiar el efecto de la curación de datos (v3 a v5) frente al escalado de modelo, con métricas de pérdida y éxito documentadas.
- Docencia y prototipado en robótica de bajo coste: entrenamiento en 3,0 GB de VRAM e inferencia en torno a 1 GB permiten reproducir el pipeline en una GPU de consumo.
- Evaluación comparativa de políticas: la comparación con SmolVLA sobre el mismo dataset permite medir el coste de latencia (28 ms frente a 209 ms) a igualdad de tarea.
- Simulación y transferencia: el escenario Isaac Sim publicado (Triz1/so101_isaac_env) permite validar la política antes de desplegarla en hardware.
- Recolección de datos asistida: la herramienta DAgger descrita (traspaso de par, bloqueo de pose, reanudación sin rehome) es reutilizable para ampliar el dataset con correcciones dirigidas.

## Benchmarks y rendimiento

| Metrica | v4 | v5 |
|---|---|---|
| Episodios de entrenamiento | 148 | 182 |
| l1_loss final | 0,133 | 0,124 |
| Agarre exitoso (bloque despega de la mesa), n=10 | 0/10 | aproximadamente 5/10 |
| Colocación completa exitosa, n=10 | no medido | pendiente de medición formal |
| Latencia de inferencia | no disponible | aproximadamente 28 ms por chunk (30 Hz efectivos) |
| VRAM de entrenamiento | no disponible | 3,0 GB |
| VRAM de inferencia | no disponible | aproximadamente 1 GB |

Observación del autor: la observación en pista sugiere aproximadamente 8/10 colocaciones completas, pero la herramienta de evaluación automática falló por cambios de iluminación en el umbral de color; los números definitivos quedan pendientes de remedición formal. Comparación con SmolVLA (450M, flow matching, mismo dataset): inferencia de 209 ms, 0,96 GB de VRAM, chunk de 50; ambas políticas fallan en la misma fase, lo que apunta a la consistencia de datos como cuello de botella.

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 1 GB según la model card.
- VRAM de entrenamiento: 3,0 GB, viable en GPU de consumo de gama media.
- GPU recomendadas: cualquier GPU con al menos 4 GB para entrenamiento; para inferencia en tiempo real se recomienda una GPU dedicada con latencia estable, aunque el requisito de memoria es bajo.
- Cabe en GPU de consumo: sí, con margen amplio (por ejemplo, RTX 3060 en adelante).
- Despliegue: librería LeRobot mediante `ACTPolicy.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: aproximadamente 28 ms por chunk con cola de chunks a 30 Hz; el autor no publica throughput agregado ni latencia por paso individual.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Latencia de inferencia | VRAM de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACT SO-101 v5 (este) | 51,6M | ACT, chunk de 100 acciones | aproximadamente 28 ms | aproximadamente 1 GB | Apache 2.0 | Hugging Face (Triz1/act_so101_v5) |
| SmolVLA (mismo dataset) | 450M | VLA con flow matching, chunk de 50 | 209 ms | 0,96 GB | no disponible en la información | Referenciado en la model card |
| Otras políticas ACT de LeRobot | variable | ACT | no disponible | no disponible | variable | Ecosistema LeRobot |

La comparación directa disponible es la de SmolVLA sobre el mismo dataset: ACT ofrece una latencia siete veces menor con una política mucho más pequeña, a costa de no disponer de entrada de lenguaje. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad a la consistencia de las demostraciones: la desviación de 18-30° en la pose de agarre implica errores de 8-14 cm sobre un objeto de 3 cm; el 88% de esa varianza no depende de la posición del objeto.
- Sensibilidad al layout de la escena: los cambios en la posición de la caja afectan de forma significativa a la fase de colocación.
- Métricas de éxito incompletas: el 5/10 de agarre es aproximado y la colocación completa está pendiente de medición formal; no deben tomarse como cifras de producción.
- Dependencia de hardware y calibración: los números de cámara pueden intercambiarse tras reiniciar; se recomienda el mapeo estable `/dev/v4l/by-path` y el fichero de calibración Triz1/so101_calibration.
- Alcance restringido: una única tarea y un único robot; no generaliza a otras tareas sin reentrenamiento.
- Sin capacidades de lenguaje, razonamiento simbólico ni tool calling; no es adecuado como componente de agentes conversacionales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantías de robustez ni validación fuera del banco de pruebas.
- Riesgo de sobreajuste al entorno de captura: la evaluación automática falló por cambios de iluminación, lo que sugiere fragilidad ante variaciones visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Triz1/act_so101_v5
- Dataset de entrenamiento: https://huggingface.co/datasets/Triz1/so101_v5
- Ficheros de calibración: https://huggingface.co/Triz1/so101_calibration
- Escenario Isaac Sim: https://huggingface.co/Triz1/so101_isaac_env
- Librería LeRobot (referencia de ACTPolicy): no disponible en la información proporcionada
