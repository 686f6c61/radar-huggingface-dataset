# sari-abdan/vial-sort-isaac05-ws212-5cam-expert-26000

## Resumen

`vial-sort-isaac05-ws212-5cam-expert-26000` es un checkpoint de investigación para robótica de manipulación, publicado por el usuario sari-abdan como copia de seguridad de solo pesos. Se trata de un fine-tune del modelo base `PerceptronAI/Isaac-0.5-SO100_101` (Perceptron AI) sobre un conjunto de demostraciones locales de clasificación de viales ("vial-sort") ejecutadas con un brazo robótico SO-101. El autor lo describe explícitamente como un checkpoint de investigación y no como un producto.

El modelo sigue la receta "expert-only": únicamente se entrena el módulo experto de acciones (`expert.safetensors`, 579.186.496 parámetros en float32), mientras que el resto de tensores corresponden al modelo base público convertidos a bfloat16 sin modificar. El entrenamiento usó las cinco cámaras del montaje, 212 de las 220 demostraciones disponibles (con ocho episodios reservados: 7, 34, 61, 88, 115, 142, 169 y 196), batch de 12 y 26.000 pasos entre el 27 y el 29 de noviembre de 2026.

Es relevante ahora porque documenta una práctica poco habitual en robótica open source: publicar un backup reproducible de solo pesos con scripts de reconstrucción, verificación bit a bit de los 1.616 tensores y trazabilidad completa del entorno de entrenamiento. No se ha evaluado ni offline ni sobre el brazo físico a fecha de 3 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica `perceptron_isaac` (Perceptron AI Isaac 0.5), basada en el stack LeRobot; experto de acciones entrenado sobre base congelada |
| Parametros totales | 579.186.496 parámetros en el experto de acciones (float32); el paquete base completo ocupa ~143 GB |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos del experto en float32, resto del base en bfloat16 |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`expert.safetensors`), paquete LeRobot con `pretrained_model/` y `base_package/` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de política robótica sobre Isaac 0.5 de Perceptron AI, dentro del ecosistema LeRobot (librería `lerobot`, pipeline `robotics`). La innovación del checkpoint es la separación estricta entre el experto de acciones entrenado y el resto de la red, que se conserva idéntica al base público en bfloat16. El entrenamiento partió de `~/isaac/ckpt/Isaac-0.5-SO100_101_5cam/recorded_policy`, con batch 12 y 26.000 pasos, usando las cinco cámaras del montaje sobre 212 demostraciones de clasificación de viales.

La receta es idéntica a la del checkpoint hermano `sari-abdan/vial-sort-isaac05-ws212-expert-21000` (2 cámaras), salvo por el conjunto de cámaras. Antes de la subida se verificó que base más exportación coincide con el checkpoint original en los 1.616 tensores, bit a bit. No se incluye `training_state/` (optimizador, scheduler, RNG), por lo que el modelo puede ejecutarse y arrancar un nuevo fine-tune, pero no reanudar el entrenamiento original. El repo incluye `expert_export.py` para reconstruir el checkpoint completo (unos 68 GB) y `make_cam_package.py` para regenerar el paquete de cámaras.

## Capacidades

- Control de un brazo robótico SO-101 para tareas de clasificación de viales a partir de observaciones de cinco cámaras.
- Ejecución de políticas de imitación entrenadas sobre demostraciones teleoperadas.
- Reconstrucción y verificación reproducible del checkpoint mediante scripts incluidos.
- Punto de partida para nuevos fine-tunes sobre el mismo montaje de cinco cámaras.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo; es un modelo exclusivamente de robótica.
- No se documenta ningún modo especial (thinking, audio, etc.).

## Casos de uso

- Investigación en imitación robótica: servir como referencia de receta "expert-only" con cinco cámaras para comparar frente a variantes de dos cámaras como el checkpoint de 21.000 pasos.
- Reproducibilidad de experimentos: los scripts `expert_export.py` y `make_cam_package.py` permiten reconstruir el checkpoint completo y auditar la equivalencia bit a bit con el original.
- Base para nuevos fine-tunes: el paquete `base_package/` permite arrancar entrenamientos con el mismo conjunto de cámaras restaurándolo con enlaces duros a los shards del base.
- Clasificación de viales en laboratorio simulado: evaluar la política sobre el brazo SO-101 en un entorno controlado antes de cualquier despliegue real.
- Estudio de robustez multi-cámara: comparar el rendimiento de cinco cámaras frente a dos en la misma tarea y mismo dataset.
- Docencia y formación: ejemplo práctico de pipeline LeRobot con trazabilidad completa de entorno, datos y verificación de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el checkpoint no se ha evaluado ni offline ni sobre el brazo físico a fecha de 3 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: el experto de acciones tiene 579.186.496 parámetros en float32, lo que supone aproximadamente 2,3 GB solo para esos pesos; el checkpoint reconstruido completo ocupa unos 68 GB en disco y el paquete base público ~143 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del experto, una GPU consumer con 8-16 GB podría alojar los pesos del experto, pero no se documenta ningún requisito oficial.
- ¿Cabe en GPU consumer? No confirmado; el experto en float32 (~2,3 GB) es compatible en términos de memoria con GPUs de 8 GB o más, pero el resto del paquete base condiciona el requisito real.
- Opciones de despliegue: stack LeRobot (librería `lerobot`), con reconstrucción previa mediante `expert_export.py`; el autor menciona servir con el mismo conjunto de cámaras restaurando `base_package/`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vial-sort-isaac05-ws212-5cam-expert-26000 | 579.186.496 (experto) | no disponible | no evaluado | apache-2.0 | Hugging Face |
| sari-abdan/vial-sort-isaac05-ws212-expert-21000 | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| PerceptronAI/Isaac-0.5-SO100_101 (base) | ~143 GB de pesos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros comparables de los modelos alternativos en la información proporcionada; la comparación se limita a la relación de fine-tune y linaje.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el propio autor lo califica así y no lo ha evaluado todavía.
- Sin evaluación offline ni sobre el brazo físico a fecha de 3 de diciembre de 2026; no hay evidencia publicada de su rendimiento real.
- No incluye `training_state/`: no se puede reanudar el entrenamiento, solo iniciar uno nuevo.
- Entrenado con 212 de 220 demostraciones; los episodios 7, 34, 61, 88, 115, 142, 169 y 196 quedaron fuera y podrían usarse para evaluación, pero no se ha hecho.
- Específico de un montaje concreto (brazo SO-101, cinco cámaras, tarea de clasificación de viales); no es generalizable a otras tareas sin nuevo fine-tune.
- Sin datos de sesgos, alucinación o cobertura idiomática: no aplica como modelo de lenguaje, pero tampoco se documentan sesgos de política robótica.
- Licencia apache-2.0 declarada, aunque el modelo base `PerceptronAI/Isaac-0.5-SO100_101` puede tener condiciones propias que conviene revisar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes; sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-5cam-expert-26000
- Modelo base: https://huggingface.co/PerceptronAI/Isaac-0.5-SO100_101
- Revisión del base citada: https://huggingface.co/PerceptronAI/Isaac-0.5-SO100_101/tree/4626bb822c5803dbb35d10de9ed37a0881dcbb5b
- Checkpoint hermano (2 cámaras): https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-21000
- LeRobot (librería): https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
