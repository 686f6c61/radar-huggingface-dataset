# SORI-dataset/SORI

## Resumen

SORI es un repositorio de checkpoints publicado bajo el identificador `SORI-dataset/SORI`, asociado a un artículo del que se derivan dos tipos de artefactos: dos modelos de localización y detección de eventos sonoros (SELD) que transforman una señal de micrófono Ambisonics de primer orden (FOA) en «slots» sonoros (clase y dirección), y todas las políticas vision-language-action (VLA) evaluadas en el artículo, entre ellas SORI v2 y distintas formas alternativas de aportar información sonora a una política, entrenadas sobre tres backbones (pi0.5, SmolVLA y GR00T N1.7).

No es un modelo lingüístico al uso, sino un paquete de pesos para robótica con entrada multimodal (visión, audio espacial y lenguaje/instrucciones). Los checkpoints SELD parten de un modelo FOA SELD de 8 clases afinado para dos entornos: simulador (AVLABench) y robot real, con puntuaciones de validación de 0,60336 (paso 4000) y 0,64621 (paso 4500) respectivamente.

Su relevancia radica en que el repositorio publica tanto el modelo base SORI v2 como una batería de ablaciones y comparativas (representaciones alternativas de audio, «no audio», variantes sin mapa de «what», BEATs, características SELD, etc.) y tres semillas por configuración en el simulador, lo que facilita la reproducibilidad de experimentos de políticas VLA condicionadas por audio. El tamaño del repositorio es de 458,3 GB, coherente con la inclusión de múltiples backbones, semillas y pasos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SELD: modelo FOA SELD de 8 clases (fine-tuning). VLA: políticas pi0.5 (LoRA, encoder visual congelado), SmolVLA y GR00T N1.7 |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors para VLA y .pt para SELD y GR00T) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (pi0.5, SmolVLA), `best.pt` y `weights.pt` (SELD y GR00T N1.7) |

## Arquitectura y entrenamiento

Los dos modelos SELD (`seld/simulator/otf_fsd8_ft_vlabench_exvla/` y `seld/real_robot/otf_fsd8_ft_robot_exvla/`) son fine-tunings del mismo modelo FOA SELD de 8 clases, entrenados excluyendo los episodios de los conjuntos de entrenamiento de las políticas VLA. El mejor paso registrado es 4000 para el de simulador, con una puntuación de validación de 0,60336, y 4500 para el de robot real, con 0,64621. El archivo `best.pt` almacena el diccionario de estado (`model`), la configuración, el paso, las métricas y el historial.

Las políticas VLA se organizan en tres familias: pi0.5, con adaptadores LoRA sobre un encoder visual congelado y tres semillas (42, 1, 2) por configuración; SmolVLA, con tres semillas por configuración en el simulador; y GR00T N1.7, con checkpoints en el paso 20000 y tres semillas. Cada checkpoint corresponde al último paso de entrenamiento (20 000). Los conjuntos de entrenamiento están en el repositorio de datasets homónimo (`datasets/SORI-dataset/SORI`): el conjunto de simulador, denominado Place-Sounding, cubre 8 tareas x 200 episodios con slots derivados del SELD de simulador; el de robot real cubre 6 tareas x 200 episodios con slots del SELD de robot real. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada de los datasets ni si hubo RLHF o DPO.

## Capacidades

- Localización y detección de eventos sonoros (SELD) sobre señales FOA: devuelve slots con clase y dirección sonora.
- Condicionamiento de políticas robóticas VLA por audio espacial, visión e instrucciones.
- Aprendizaje imitación / policy learning sobre episodios de manipulación en simulador y en robot real.
- Variantes que codifican el audio de formas distintas: slots SORI v2, colores de slot («textmarkdot»), pista textual («text_cue»/textazel), estilo S2A2, estilo MuseVLA, características SELD, tokens BEATs (4 tokens) y condición «no audio» de control.
- Ablaciones del propio método: SORI v2 sin mapa de «what» y otras variantes (la lista completa de directorios de pi0.5 queda truncada en la información proporcionada).
- Multi-seed para estimar varianza en el simulador (3 ejecuciones por configuración).
- Reproducción de experimentos: cada checkpoint incluye `source.json` / `run_config.json` con la config de entrenamiento, la ejecución y el conjunto de entrenamiento; los checkpoints VLA incluyen `norm_stats.json` por conjunto local.
- Soporte de tool calling, agentes o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de representaciones de audio para políticas VLA: el repositorio cubre pi0.5 con LoRA y encoder visual congelado en simulador con 3 semillas por variante, lo que permite comparar de forma controlada SORI v2 frente a S2A2, MuseVLA, BEATs, características SELD, «no audio» y «text markdot/text cue».
- Investigación en robótica auditiva en simulador: usar los checkpoints `pi05/simulator/sori_v2/seed42|1|2/` para reproducir los resultados de SORI v2 en la tarea Place-Sounding (8 tareas x 200 episodios).
- Control de robot real con retroalimentación sonora: emplear `seld/real_robot/otf_fsd8_ft_robot_exvla/` para extraer slots (clase y dirección) de un micrófono FOA y alimentar una política entrenada sobre el conjunto de robot real (6 tareas x 200 episodios).
- Ablación del canal de audio en una política VLA: comparar una configuración SORI v2 con su control `no_audio` para cuantificar la contribución real de la señal sonora al éxito de la tarea.
- Ablación de la representación de «qué suena»: comparar `sori_v2` con `ablation_sori_v2_wo_what_map` para aislar el efecto del mapa de clases en el rendimiento de la política.
- Integración en pipelines de aprendizaje imitación sobre GR00T N1.7: usar `groot_n1.7/simulator/<model>/step_20000/weights.pt` junto con `run_config.json` y `norm_stats.json` para arrancar un fine-tuning propio sobre el mismo conjunto de datos.
- Validación de sensibilidad entre semillas: entrenar/evaluar con `seed42`, `seed1` y `seed2` para reportar intervalos de variabilidad en experimentos de robo-óptica auditiva.

## Benchmarks y rendimiento

| Modelo | Mejor paso | Puntuación de validación |
|---|---|---|
| SELD simulador (AVLABench), `otf_fsd8_ft_vlabench_exvla` | 4000 | 0,60336 |
| SELD robot real, `otf_fsd8_ft_robot_exvla` | 4500 | 0,64621 |
| Políticas VLA (pi0.5, SmolVLA, GR00T N1.7) | 20 000 (último paso) | no disponible |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, tasas de éxito en tareas VLA, etc.) en la información disponible aparte de los dos valores de validación SELD citados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 458,3 GB, pero no se indica la huella de cada checkpoint individualmente; los pesos VLA con safetensors de pi0.5/SmolVLA y los `weights.pt` de GR00T N1.7 se distribuyen en directorios separados por backbone, semilla y modelo, lo que hace inviable asumir un único requisito.
- GPU recomendadas: no disponible.
- Cabeza en GPU de consumo: no disponible en la información proporcionada; al tratarse de políticas VLA con encoder visual y backbone tipo pi0.5/SmolVLA/GR00T N1.7, el despliegue en GPU de consumo no está documentado.
- Opciones de despliegue: no se documentan frameworks concretos en la información disponible (solo `library_name: pytorch` y pesos en safetensors/.pt).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SORI v2 (pi0.5, LoRA) | Policy VLA con audio | no disponible | no disponible | no disponible | MIT | Hugging Face (`SORI-dataset/SORI`) |
| S2A2-style (pi0.5) | Policy VLA con audio | no disponible | no disponible | no disponible | MIT | Incluido en el mismo repo |
| MuseVLA-style (pi0.5) | Policy VLA con audio | no disponible | no disponible | no disponible | MIT | Incluido en el mismo repo |
| Control no_audio (pi0.5) | Policy VLA sin audio | no disponible | no disponible | no disponible | MIT | Incluido en el mismo repo |

La comparativa se limita a las variantes internas del propio repositorio, ya que no se aportan datos de modelos externos comparables en la información disponible.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo, idiomas soportados ni cobertura lingüística.
- Riesgo de alucinación y fiabilidad en producción: no evaluable en esta ficha; los checkpoints VLA son el último paso de un entrenamiento en simulador o robot real y no incluyen resultados de seguridad o robustez.
- Los checkpoints SELD están entrenados excluyendo los episodios de los conjuntos de entrenamiento VLA, por lo que los slots son «out-of-distribution» respecto a las políticas; su rendimiento fuera de esos entornos (otras salas, otro hardware FOA, otras clases acústicas) no está documentado.
- El repositorio es muy grande (458,3 GB) y agrupa decenas de variantes; seleccionar un checkpoint concreto requiere revisar `source.json` o `run_config.json`.
- La lista de directorios de pi0.5 aparece truncada en la información proporcionada (`ablation_sori_v2_`), así que pueden existir más ablationes no listadas.
- Licencia MIT, permisiva para uso comercial; sin embargo, las condiciones o licencias de los pesos base de los backbones (pi0.5, SmolVLA, GR00T N1.7) no se detallan en la información disponible y habría que verificarlas por separado antes de un uso comercial.
- Ausencia de métricas de latencia, throughput y requisitos de VRAM: no se puede planificar un despliegue en producción sin medirlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SORI-dataset/SORI
- Repositorio de datasets de entrenamiento: `datasets/SORI-dataset/SORI` (en Hugging Face)
- Artículo (SORI paper): no disponible como enlace en la información proporcionada
- Código o demo: no disponibles
- Otras referencias: no disponibles
