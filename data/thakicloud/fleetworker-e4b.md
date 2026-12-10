# ThakiCloud/FleetWorker-E4B

## Resumen

FleetWorker-E4B es un modelo de clasificación especializado desarrollado por ThakiCloud, obtenido mediante un fine-tune LoRA del checkpoint base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16. Su tarea concreta es la triaje automático de elementos de un tablero de tareas: dado el título de un ítem, el modelo devuelve un objeto JSON compacto con una etiqueta de proyecto (work stream) y una sugerencia de prioridad. Está pensado para ejecutarse en dispositivo (on-device) y para integrarse en flujos de revisión humana, donde una persona confirma la etiqueta propuesta.

El modelo cuenta con 7.996.156.490 parámetros totales según los pesos safetensors publicados, con arquitectura derivada de la familia Gemma 4 (tag `gemma4`) y del linaje Nemotron Bolt E4B. Se distribuye en tres formatos: adaptador PEFT en `adapter/`, pesos fusionados en BF16 y tres ficheros GGUF, lo que facilita tanto el ajuste posterior como el despliegue en entornos con recursos limitados. Los idiomas declarados son inglés y coreano.

La relevancia actual del modelo radica en su enfoque acotado: en lugar de competir como modelo generalista, se posiciona como un componente especializado dentro de una familia de tres especialistas (MetisRCA-E4B, FleetWorker-E4B y KO-VoicePersona-E4B) que comparten base, licencia y estructura de ficheros. La etiqueta de proyecto es la salida útil; el campo de prioridad no es fiable y el propio autor advierte de que no debe mostrarse como urgencia ni escribirse automáticamente en el tablero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 / Nemotron Bolt E4B (fine-tune LoRA) |
| Parámetros totales | 7.996.156.490 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos fusionados) y tres ficheros GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT y BF16 fusionado), GGUF |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, un checkpoint de la familia Bolt E4B construido sobre arquitectura Gemma 4 según los tags del repositorio. Sobre esa base se aplicó un fine-tune mediante LoRA, cuyo adaptador se publica en el subdirectorio `adapter/`, junto con una versión fusionada en BF16 y tres ficheros GGUF. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Una decisión técnica destacable es que el modelo se entrenó con nombres descriptivos y genéricos de work streams en lugar de los nombres internos de proyecto del tablero original, de modo que ningún nombre interno queda en los pesos. El autor cuantifica el coste de esta sustitución en unos 3 puntos de precisión de proyecto frente al modelo con nombres internos. La taxonomía de salida son 25 etiquetas genéricas (por ejemplo `synthetic-data-pipeline`, `legal-decision-models`, `point-of-sale-app`), listadas en `inference_example.py`, y el modelo solo puede emitir etiquetas de esa lista, además de `other` y `unknown`. El prompt utiliza la plantilla de chat del checkpoint base con el modo de pensamiento desactivado (`enable_thinking=False`).

## Capacidades

- Clasificación de elementos de tablero de tareas: dado un título en inglés o coreano, emite una etiqueta de proyecto de una taxonomía cerrada de 25 nombres genéricos de work stream.
- Salida estructurada en JSON compacto con las claves `project` y `priority`, sin texto adicional.
- Abstención controlada: puede devolver `other` o `unknown` cuando el título no permite determinar el proyecto.
- Sugerencia de prioridad (P0–P3) incluida en la misma respuesta, aunque el autor la señala como no fiable.
- Soporte de coreano e inglés en la entrada, según los idiomas declarados.
- Capacidad de servir como punto de partida para un fine-tune propio sobre otra taxonomía de tablero.
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Triaje de bandeja de entrada de tareas: el modelo recibe el título de cada ítem nuevo y propone un work stream, de modo que el equipo puede preclasificar la bandeja antes de la revisión humana y reducir el tiempo de asignación manual.
- Sugerencia de etiqueta con confirmación humana: integrado en un formulario de creación de tareas, el modelo rellena el campo de proyecto y la persona lo valida o corrige; encaja porque su salida es un JSON de una sola etiqueta y el autor lo diseña explícitamente para revisión humana.
- Punto de partida para una taxonomía propia: al publicarse el adaptador PEFT, un equipo puede reentrenar sobre los nombres de proyecto de su propio tablero partiendo de este fine-tune en lugar de desde la base, aprovechando el formato de prompt y salida ya resuelto.
- Despliegue en dispositivo con GGUF: los tres ficheros GGUF permiten ejecutar el modelo en entornos locales o de borde con llama.cpp u Ollama, útil para clasificar tareas sin enviar títulos a un servicio externo.
- Enrutamiento interno de incidencias y peticiones: en un sistema de gestión de trabajo, el campo `project` puede alimentar reglas de asignación automática a colas o responsables, siempre con confirmación posterior.
- Investigación sobre especialización de modelos pequeños: sirve como referencia metodológica para estudiar cómo un fine-tune LoRA sobre una base de ~8B parámetros se especializa en una tarea de clasificación cerrada con abstención.
- Evaluación de robustez de clasificadores cerrados: el par de conjuntos held-out internos (206 y 594 ítems) permite reproducir y comparar el comportamiento del modelo en una taxonomía distinta de la original.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente):

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| Etiquetado de proyecto en tablero de tareas | Conjunto held-out independiente (206 ítems, interno), split `test_indep` | Project accuracy | 0,5291 |
| Etiquetado de proyecto en tablero de tareas | Conjunto held-out mayor (594 ítems, interno) | Project accuracy | 0,5892 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7.996.156.490 parámetros, los pesos en BF16 ocupan aproximadamente 16 GB, y las cuantizaciones GGUF publicadas reducen esa cifra (los tamaños exactos por fichero no se detallan).
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16 GB o más en BF16 (por ejemplo A100, H100 o RTX 4090) es el escenario natural, y las variantes GGUF permiten bajar de ese umbral.
- Cabe en GPU de consumo: previsiblemente sí con las cuantizaciones GGUF; el tamaño del repositorio es de 35,7 GB e incluye adaptador, BF16 fusionado y tres GGUF.
- Opciones de despliegue: transformers con PEFT para el adaptador, llama.cpp u Ollama para los ficheros GGUF; el autor no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Qué hace | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| FleetWorker-E4B (este modelo) | Título de ítem de tablero → etiqueta de work stream, con prioridad sugerida | en, ko | OpenMDW-1.1 | Hugging Face, adaptador PEFT, BF16 y GGUF |
| MetisRCA-E4B | Causa raíz de incidentes a partir de candidatos de runbook y observaciones, o abstención | en | OpenMDW-1.1 | Hugging Face, misma estructura de ficheros |
| KO-VoicePersona-E4B | Respuestas de persona hablada en coreano y tool calls (preview de investigación) | ko | OpenMDW-1.1 | Hugging Face, misma estructura de ficheros |

Los tres comparten la base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, la licencia OpenMDW-1.1 y el mismo diseño de ficheros (adaptador PEFT en `adapter/`, BF16 fusionado y tres GGUF). No se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El campo `priority` no es fiable: en ítems cuya prioridad nunca se fijó, el modelo responde P0 en 120 de 151 casos (aproximadamente 8 de cada 10). No debe mostrarse como urgencia ni escribirse automáticamente en el tablero.
- La precisión de proyecto es moderada: 0,5291 y 0,5892 en los dos conjuntos held-out internos, valores que reflejan el coste de sustituir los nombres internos por nombres genéricos (unos 3 puntos según el autor).
- La taxonomía está cerrada a 25 etiquetas genéricas más `other` y `unknown`; el modelo no puede emitir etiquetas fuera de esa lista, por lo que no es un sustituto directo para otra taxonomía sin reentrenamiento.
- Solo se declaran inglés y coreano; no hay soporte documentado de otros idiomas.
- Los conjuntos de evaluación son internos y los resultados no están verificados de forma independiente.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de un uso comercial, ya que la model card la etiqueta como `other` y enlaza al texto de la licencia.
- Riesgo de alucinación en el sentido de asignar una etiqueta plausible pero incorrecta cuando el título es ambiguo; el modelo mitiga parcialmente con `other` y `unknown`, pero no garantiza la abstención correcta.
- No se documentan sesgos conocidos ni el número de tokens de entrenamiento, lo que limita la evaluación de su comportamiento fuera de la distribución del tablero original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/FleetWorker-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Colección de la familia: https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0
- MetisRCA-E4B: https://huggingface.co/ThakiCloud/MetisRCA-E4B
- KO-VoicePersona-E4B: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/FleetWorker-E4B/blob/main/MODEL_CARD.ko.md
