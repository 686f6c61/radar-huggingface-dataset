# Tonic/halo-kernel-w-sft-gemma4e2b

## Resumen

`halo-kernel-w-sft-gemma4e2b` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `google/gemma-4-E2B-it`. Lo desarrolla el usuario Tonic en el contexto de la White Circle Halo Competition (pista `ft-hf`, con fecha de corte el 10 de diciembre de 2026), con el objetivo de especializar el modelo base en la escritura de kernels, presumiblemente para tareas de generación de código de bajo nivel. El equipo está liderado por @Josephrp y el entrenamiento se realizó en una RTX 4090 alojada en Daytona.

El adaptador se entrenó con el framework Halo (`scripts/training/sft.py`) usando r=64, learning rate 1e-4, 1.0 epoch y base en bf16, sobre 1955 filas verificadas del dataset `Tonic/halo-kernel-traj-v2/sft.jsonl`. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0. Se trata de un artefacto de competición, no de un modelo listo para producción: la model card indica que el entrenamiento y la evaluación siguen en curso y que los resultados se publicarán automáticamente.

La relevancia es acotada: sirve como referencia para quienes investigan el ajuste fino de Gemma 4 E2B en dominios de generación de kernels y como ejemplo de pipeline LoRA reproducible con Halo. No hay datos publicados de rendimiento ni de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (el adaptador LoRA tiene r=64; el modelo base es Gemma 4 E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en bf16; el base puede cuantizarse, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 aplicado sobre `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B. El entrenamiento consistió en un SFT de 1.0 epoch con learning rate 1e-4 sobre el modelo base en bf16, ejecutado con el script `scripts/training/sft.py` del framework Halo. El dataset de entrenamiento son 1955 filas verificadas de `Tonic/halo-kernel-traj-v2/sft.jsonl`, orientadas a la escritura de kernels (kernel-writer). No se documentan detalles sobre la composición del dataset, el número de tokens vistos, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se especifican innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de kernels: el adaptador está especializado en la escritura de kernels (kernel-writer), presumiblemente código de bajo nivel para GPU u otros aceleradores, según el nombre del modelo y el dataset de entrenamiento.
- Generación de texto y código: hereda las capacidades generales del modelo base Gemma 4 E2B, aunque el ajuste está orientado al dominio de kernels.
- Tool calling y function calling: no documentado explícitamente; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado; el dataset de trayectorias (`halo-kernel-traj-v2`) sugiere entrenamiento sobre trayectorias, pero no se detalla.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no documentadas para este adaptador.

## Casos de uso

- Generación de kernels en pipelines de compilación: el adaptador puede emplearse para proponer implementaciones de kernels que luego se validan y compilan en un pipeline de CI, reduciendo el tiempo de escritura manual en tareas repetitivas.
- Ajuste fino reproducible como referencia: sirve como ejemplo práctico de SFT con LoRA r=64 sobre Gemma 4 E2B usando Halo, útil para equipos que quieran replicar el pipeline con sus propios datasets.
- Investigación en competiciones de ajuste: al ser un artefacto de la White Circle Halo Competition, es útil para estudiar estrategias de entrenamiento y comparar resultados dentro de la pista `ft-hf`.
- Prototipado de asistentes de código especializados: puede integrarse en un entorno de desarrollo para sugerir kernels en tareas acotadas, con validación humana posterior.
- Evaluación de adaptadores de bajo rango: permite analizar el impacto de un LoRA r=64 con 1 epoch sobre un modelo base pequeño en una tarea de dominio específico.
- Docencia y experimentación: como ejemplo de entrenamiento en una sola RTX 4090, es adecuado para demostrar flujos de SFT con PEFT en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el entrenamiento y la evaluación están en curso y que los resultados se actualizarán automáticamente en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Gemma 4 E2B y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090, lo que sugiere que el adaptador y el modelo base caben en una GPU de consumo de 24 GB en bf16 o cuantizado.
- ¿Cabe en GPU de consumo? Sí, según el hardware de entrenamiento documentado (RTX 4090).
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), potencialmente vLLM, llama.cpp u Ollama si el modelo base está soportado, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-gemma4e2b | Adaptador LoRA r=64 sobre Gemma 4 E2B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | Gemma 4 E2B | No disponible | No disponible | No disponible en la información | Hugging Face |
| Otros adaptadores de la White Circle Halo Competition | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de competición: el modelo se produjo para la White Circle Halo Competition y no está validado para uso en producción.
- Resultados pendientes: no hay benchmarks publicados; el rendimiento real es desconocido.
- Sesgos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en Gemma 4 E2B.
- Riesgo de alucinación: no evaluado; en generación de código de bajo nivel, los kernels propuestos pueden ser incorrectos o no compilar.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 E2B, que pueden imponer restricciones adicionales.
- Dataset pequeño: 1955 filas y 1 epoch pueden limitar la generalización fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gemma4e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de la competición: https://huggingface.co/Tonic/halo-demo-v1
