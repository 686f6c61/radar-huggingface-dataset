# Sah1lMane/smolvla_so101_pick3_v1

## Resumen

smolvla_so101_pick3_v1 es un ajuste fino (fine-tuning) del modelo base SmolVLA de LeRobot, desarrollado por Sah1lMane durante el Physical AI Hackathon celebrado en el KIT (Karlsruhe Institute of Technology) el 28 de noviembre de 2026. Se trata de una política de control robótico de tipo visión-lenguaje-acción (VLA) entrenada para un brazo robótico SO-101 que debe mover un objeto seleccionado mediante una frase de tarea (caja naranja, caja negra o prensaestopas) desde una zona A a una zona B marcadas con cinta en la mesa.

El modelo resuelve el problema de la manipulación guiada por lenguaje en robótica de bajo coste: recibe como entrada seis posiciones articulares y dos imágenes de cámara de 640×480, y genera comandos de acción para el brazo. Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, es un modelo compacto pensado para ejecutarse en tiempo real (30 fps) sobre una GPU consumer.

Es relevante ahora porque demuestra el flujo completo de LeRobot 0.7.0 para fine-tuning de políticas VLA en hardware asequible, aunque el propio autor advierte que los resultados en el brazo real fueron deficientes (alcanzaba los objetos pero fallaba los agarres) y recomienda usar la versión posterior smolvla_so101_pick3 en su lugar. Esta ficha documenta el modelo como caso de comparación y referencia técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, base lerobot/smolvla_base) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (instrucciones de tarea en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una política VLA de la familia LeRobot que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones para producir comandos motores a partir de observaciones multimodales. La entrada consiste en seis posiciones articulares del brazo SO-101 y dos imágenes de cámara (cámara superior y cámara de muñeca, mapeadas a `camera1` y `camera2` respectivamente, que son los nombres que espera el modelo base).

El ajuste fino se realizó con LeRobot 0.7.0 sobre los primeros 44 episodios del dataset Sah1lMane/so101_pick_three, durante 3000 pasos con un tamaño de lote de 64. No se dispone de información sobre la composición completa del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; al tratarse de aprendizaje por imitación robótico, lo habitual es entrenamiento supervisado sobre demostraciones, pero este dato no está confirmado en la información proporcionada.

## Capacidades

- Control robótico guiado por lenguaje: genera acciones para el brazo SO-101 a partir de una frase de tarea que selecciona el objeto a manipular.
- Percepción visual multimodal: procesa dos flujos de imagen de 640×480 (cámara superior y cámara de muñeca).
- Entrada propioceptiva: consume las seis posiciones articulares del brazo como estado.
- Selección de objeto por instrucción: distingue entre caja naranja, caja negra y prensaestopas mediante la sentencia de tarea.
- Ejecución en tiempo real: el ejemplo de uso indica 30 fps sobre dispositivo CUDA.
- Integración con el ecosistema LeRobot: compatible con `lerobot-rollout` y el tipo de robot `so101_follower`.
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Manipulación pick-and-place guiada por lenguaje: el modelo recibe la instrucción "pick the orange box from zone A and place it in zone B" y genera las acciones articulares para ejecutar el movimiento, lo que permite seleccionar el objeto diana sin reentrenar la política.
- Investigación en políticas VLA de bajo coste: sirve como referencia para estudiar cómo se comporta un SmolVLA ajustado con pocos episodios (44) y pocos pasos (3000) en un brazo SO-101 asequible.
- Reproducción de experimentos de hackathon: el repositorio de GitHub del autor incluye scripts y vídeos de ensayos, lo que facilita replicar el pipeline completo con LeRobot 0.7.0.
- Base para comparación de variantes: al existir una versión posterior (smolvla_so101_pick3), este modelo permite analizar el efecto de cambios en datos o entrenamiento sobre el éxito de agarre.
- Docencia y formación en robótica: útil para demostrar el flujo de fine-tuning de una política VLA y el mapeo de cámaras en `lerobot-rollout`.
- Punto de partida para ajustes en nuevos entornos: el propio autor advierte que la política está ligada a su colocación de cámaras y zonas, por lo que sirve como inicialización para grabar episodios propios y reajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una evaluación cualitativa en el brazo real: el modelo alcanzaba los objetos, pero sacudía y fallaba los agarres ("reached the objects, shook and missed the grasps").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,9 GB en precisión de 16 bits, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: el ejemplo de uso emplea `--device=cuda`; por tamaño, cabría en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, con margen amplio para las dos cámaras de 640×480 y el estado articular.
- Opciones de despliegue: `lerobot-rollout` con el tipo de robot `so101_follower`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: el ejemplo fija `--fps=30`, lo que sugiere operación en tiempo real, pero no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_pick3_v1 | 450.046.176 | no disponible | Fallo de agarres en brazo real (cualitativo) | apache-2.0 | Hugging Face |
| smolvla_so101_pick3 | no disponible | no disponible | Recomendado por el autor frente a v1 | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Modelo base sin ajuste a SO-101 | no disponible | Hugging Face |

No se dispone de datos cuantitativos de benchmarks para establecer una comparación numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento deficiente en el brazo real: el autor indica explícitamente que el modelo alcanzaba los objetos pero sacudía y fallaba los agarres, y recomienda usar smolvla_so101_pick3 en su lugar.
- Fuerte dependencia del entorno: la política está ligada a la colocación de cámaras, la mesa y las zonas de cinta del autor; en otro montaje es necesario grabar episodios propios y reajustar.
- Mapeo de cámaras obligatorio: el modelo base espera `camera1` y `camera2`, por lo que hay que renombrar las observaciones superior y de muñeca con `--rename_map`; un mapeo incorrecto degrada el control.
- Dataset limitado: solo se usaron los primeros 44 episodios del dataset, lo que puede explicar la falta de precisión en los agarres.
- Idiomas: las sentencias de tarea están en inglés y no se documenta soporte multilingüe.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero sí existe riesgo de acciones erráticas ante observaciones fuera de distribución.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías de funcionamiento en producción.
- Sin métricas cuantitativas de éxito publicadas, lo que impide evaluar su idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sah1lMane/smolvla_so101_pick3_v1
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Versión recomendada por el autor: https://huggingface.co/Sah1lMane/smolvla_so101_pick3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sah1lMane/so101_pick_three
- Repositorio con scripts y vídeos de ensayos: https://github.com/SahilRMane/so101-smolvla-language-guided-manipulation
