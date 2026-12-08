# zk0bot/study001-specialist-block-stack

## Resumen

`zk0bot/study001-specialist-block-stack` es una política robótica especialista de una sola tarea construida sobre SmolVLA (Small Vision-Language-Action) y publicada por el usuario zk0bot. Concretamente, es un ajuste fino completo del modelo base `lerobot/smolvla_base` entrenado durante 3.000 pasos sobre la tarea `block_stack` (apilar un bloque) del benchmark ArmnetBench, usando tan solo 50 demostraciones humanas. El modelo tiene 450.046.176 parámetros y se distribuye en formato safetensors dentro del ecosistema LeRobot.

El propósito de este checkpoint no es el despliegue productivo, sino servir como artefacto de investigación. Según la propia model card, representa el "techo de referencia" (reference ceiling) de la familia zk0: el rendimiento máximo alcanzable cuando un modelo solo debe aprender una tarea, contra el que se miden los modelos multi-tarea y federados del Study 001 (noviembre de 2026). El modelo enviado oficialmente (shipped model) es otro distinto, `ivelin/zk0-smolvla-fl`, que este repositorio no modifica.

Se trata, por tanto, de una copia de seguridad de un checkpoint significativo, alojada en Hugging Face para evitar puntos únicos de fallo. Su relevancia es metodológica: permite reproducir la comparación entre aprendizaje especialista, centralizado y federado dentro del estudio zk0, y ofrece a investigadores en robótica un ejemplo concreto de ajuste fino de un VLA sobre un dataset reducido de demostraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (Vision-Language-Action), ajuste fino completo sobre `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta variantes GGUF/cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) |
| Libreria | lerobot |
| Tamano del repo | 0.9 GB |
| Tarea | `block_stack` (ArmnetBench), politica de robot de una sola tarea |
| Pasos de entrenamiento | 3.000 |
| Demostraciones de entrenamiento | 50 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del checkpoint `lerobot/smolvla_base`, que pertenece a la familia SmolVLA de LeRobot: políticas visión-lenguaje-acción pensadas para control robótico a partir de instrucciones en lenguaje natural e imágenes. El repositorio incluye `model.safetensors` con los pesos, `config.json` y `train_config.json` con las configuraciones de modelo y entrenamiento, y el empaquetado de política de LeRobot (`tokenizer/` y ficheros de procesador).

El entrenamiento se realizó durante 3.000 pasos sobre la tarea `block_stack` de ArmnetBench, con 50 demostraciones humanas. La model card no detalla la composición del dataset, el número de tokens, ni si hubo etapas de RLHF o DPO; al tratarse de una política de imitación robótica, lo esperable es aprendizaje por imitación supervisada a partir de las demostraciones, aunque este extremo no se confirma en la información disponible. El checkpoint se generó en una máquina DGX Spark (ruta local documentada) y se subió a Hugging Face el 22 de noviembre de 2026; el hash sha256 del fichero de pesos previo a la subida es `40dbe86783e805cf6b5f9885d7b450ba49a7dc1d8247081704052d0ad55e12f2`.

## Capacidades

- Ejecución de una única tarea robótica: apilar un bloque (`block_stack`) a partir de observaciones visuales e instrucción.
- Política visión-lenguaje-acción: combina percepción visual, comprensión de la instrucción y generación de acciones motoras.
- Aprendizaje por imitación a partir de demostraciones humanas (50 episodios en el ajuste).
- Integración con el ecosistema LeRobot para carga, evaluación y despliegue de políticas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, generación de texto general ni procesamiento multilingüe.
- No se documentan modos especiales (thinking, audio, visión general más allá del uso robótico).

## Casos de uso

- Referencia de rendimiento especialista en investigación: sirve como "techo" contra el que comparar modelos multi-tarea y federados del Study 001, permitiendo cuantificar la pérdida de rendimiento al compartir un modelo entre tareas.
- Reproducción de experimentos de aprendizaje federado: al estar emparejado con `zk0bot/study001-centralized-cexp` y `zk0bot/study001-fl-round30`, permite reconstruir la comparación completa entre las tres ramas del estudio.
- Baseline para ajuste fino con pocas demostraciones: con solo 50 episodios y 3.000 pasos, es un ejemplo práctico de cuánto se puede conseguir con datos limitados en manipulación robótica.
- Evaluación de políticas VLA en entornos simulados o de laboratorio: la tarea de apilar bloques es un caso canónico de manipulación que se puede reproducir en bancos de pruebas estándar.
- Punto de partida para experimentos de destilación o compresión: al ser un especialista de 450 M de parámetros, es un candidato razonable para estudiar cuánto se puede reducir el modelo manteniendo la tarea.
- Auditoría y trazabilidad de checkpoints: el repositorio documenta hash, tamaño y ruta de origen, lo que facilita la verificación de integridad en pipelines de investigación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M de parámetros en precisión completa (fp32) se necesitan aproximadamente 1,8 GB solo para los pesos; en fp16/bf16, unos 0,9 GB; en cuantizaciones de 8 bits, alrededor de 0,45 GB. A esto hay que sumar la memoria del codificador visual y del procesador de la política.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para inferencia en fp16; para entrenamiento o ajuste fino se recomienda una GPU de datacenter (A100, H100) o una DGX Spark, que es el hardware documentado en la model card.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: el ecosistema LeRobot es la vía natural de carga y ejecución de la política; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a políticas VLA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/study001-specialist-block-stack` | 450 M | no disponible | Especialista `block_stack` | apache-2.0 | Hugging Face |
| `lerobot/smolvla_base` | no disponible | no disponible | Base VLA multi-tarea | no disponible en la informacion | Hugging Face |
| `zk0bot/study001-centralized-cexp` | no disponible | no disponible | Estudio 001, rama centralizada | no disponible en la informacion | Hugging Face |
| `zk0bot/study001-fl-round30` | no disponible | no disponible | Estudio 001, rama federada (ronda 30) | no disponible en la informacion | Hugging Face |

La comparación relevante es interna al Study 001: este especialista es el techo de referencia frente a las ramas centralizada y federada. No se dispone de datos de benchmarks que permitan comparar numéricamente con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de estudio y una copia de seguridad de checkpoint, no el modelo enviado de zk0; no debe usarse como sustituto de `ivelin/zk0-smolvla-fl`.
- Solo sabe realizar una tarea (`block_stack`); no generaliza a otras tareas de manipulación.
- Entrenado con 50 demostraciones y 3.000 pasos, lo que limita la robustez ante variaciones de entorno, iluminación u objetos distintos a los del dataset.
- No se documentan sesgos, pero al derivar de un dataset reducido de demostraciones humanas puede heredar sesgos de las trayectorias y del entorno de recogida.
- Riesgo de alucinación no evaluado en el contexto de políticas robóticas; el fallo se manifestaría como acciones incorrectas o inseguras, no como texto inventado.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no es de propósito lingüístico general.
- Licencia apache-2.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- Para producción robótica sería imprescindible validar el modelo en el entorno real y añadir capas de seguridad; la model card no documenta evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/study001-specialist-block-stack
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Rama centralizada del estudio: https://huggingface.co/zk0bot/study001-centralized-cexp
- Rama federada del estudio: https://huggingface.co/zk0bot/study001-fl-round30
- Modelo enviado de zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
