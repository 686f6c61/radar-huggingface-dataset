# Sah1lMane/smolvla_so101_pick3

## Resumen

smolvla_so101_pick3 es un ajuste fino (fine-tuning) del modelo base SmolVLA de LeRobot, desarrollado por Sah1lMane durante el Physical AI Hackathon celebrado en el KIT el 28 de noviembre de 2026. Se trata de una política visuomotora (vision-language-action, VLA) especializada en una tarea concreta de manipulación robótica: un brazo SO-101 debe recoger una caja naranja, una caja negra o un prensaestopas de una zona A delimitada con cinta y depositarlo en una zona B, seleccionando el objeto mediante una frase de tarea en lenguaje natural.

El modelo resuelve el problema de controlar un robot de bajo coste a partir de observaciones visuales y una instrucción textual. Recibe como entrada seis posiciones articulares y dos imágenes de 640x480 (cámara cenital y cámara de muñeca) y genera acciones motrices. Con 450 millones de parámetros y un peso de repositorio de 0,9 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware de consumo.

Su relevancia es principalmente demostrativa: muestra cómo un modelo VLA de código abierto puede adaptarse con un conjunto de datos pequeño (93 episodios) y un entrenamiento corto (5000 pasos) a una tarea física concreta. La licencia Apache 2.0 y el ecosistema LeRobot facilitan su reproducción, aunque su generalización fuera del entorno de captura es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA de LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las frases de tarea del entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de lerobot/smolvla_base, una política VLA de la familia SmolVLA que combina un codificador visual, un codificador de lenguaje y un cabezal de acciones que predice comandos motrices. La entrada son seis posiciones articulares del brazo SO-101 junto con dos imágenes de 640x480; la salida es la acción a ejecutar. El ajuste fino se realizó con LeRobot 0.7.0.

El entrenamiento utilizó los 93 episodios completos del conjunto de datos Sah1lMane/so101_pick_three, con 5000 pasos y tamaño de lote de 64. No se documentan detalles sobre composición del dataset más allá del número de episodios, ni sobre uso de RLHF, DPO u otras técnicas de alineación. La model card no describe innovaciones técnicas adicionales más allá del propio pipeline de SmolVLA.

## Capacidades

- Manipulación robótica guiada por lenguaje: selecciona el objeto a recoger (caja naranja, caja negra o prensaestopas) según la frase de tarea.
- Control visuomotor a partir de dos cámaras y seis posiciones articulares.
- Ejecución de una secuencia pick-and-place entre dos zonas delimitadas.
- Integración con el ecosistema LeRobot mediante la herramienta lerobot-rollout.
- Soporte de mapeo de nombres de cámara (camera1, camera2) para adaptar la configuración física.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Demostración educativa de VLA: reproducir el flujo completo de captura de datos, entrenamiento y despliegue con LeRobot en un brazo SO-101 de bajo coste.
- Pick-and-place en laboratorio: recoger objetos de una zona A y colocarlos en una zona B bajo instrucción textual, útil para prácticas de robótica.
- Base para nuevos ajustes finos: partir de este modelo y reentrenar con episodios propios para otras tareas de manipulación.
- Evaluación de pipelines de imitación: comparar el rendimiento de SmolVLA frente a otras políticas en tareas de agarre simples.
- Prototipado de interfaces lenguaje-acción: probar cómo una frase de tarea condiciona la selección de objeto en un robot real.
- Docencia en IA física: usar el repositorio de scripts y vídeos como material de referencia para cursos de robótica y aprendizaje por imitación.

## Benchmarks y rendimiento

| Escenario | Resultado reportado |
|---|---|
| Caja naranja (brazo real) | 3 de 3 recogidas en una ejecución de 34 s |
| Prensaestopas | no confirmado |
| Caja negra | no registrado |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en precisión completa el peso ronda 1,8 GB, y en fp16 aproximadamente 0,9 GB, por lo que debería caber en GPUs de consumo.
- GPU recomendadas: la model card indica ejecución con `--device=cuda` sin especificar modelo; una RTX 4090 o superior es holgada, y GPUs de gama media como RTX 3060 o 4070 deberían ser suficientes.
- Cabe en GPU de consumo: sí, por el tamaño del modelo.
- Opciones de despliegue: lerobot-rollout (comando documentado), ecosistema LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: la ejecución de referencia se realizó a 30 fps durante 30 s; no se publican cifras de latencia por acción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_pick3 | 450 M | no disponible | Pick-and-place SO-101 guiado por lenguaje | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista base | no disponible | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulación por imitación | no disponible | Ecosistema LeRobot |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La política está ligada a la colocación de cámaras, la mesa y las zonas del entorno de captura; en otro montaje es necesario grabar episodios propios y reentrenar.
- El rendimiento reportado es muy limitado: solo se confirma la caja naranja (3 de 3); el prensaestopas no se confirmó y la caja negra no se registró.
- El conjunto de entrenamiento es pequeño (93 episodios) y el entrenamiento corto (5000 pasos), lo que limita la robustez.
- Las frases de tarea están en inglés y limitadas a tres objetos concretos.
- Riesgo de alucinación motriz y de fallos ante cambios de iluminación, posición de objetos o variaciones del entorno.
- No se documentan sesgos ni evaluaciones de seguridad; el uso en producción requiere validación física y medidas de seguridad en el robot.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación rigurosa desaconseja su despliegue sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sah1lMane/smolvla_so101_pick3
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Conjunto de datos: https://huggingface.co/datasets/Sah1lMane/so101_pick_three
- Repositorio con scripts y vídeos: https://github.com/SahilRMane/so101-smolvla-language-guided-manipulation
