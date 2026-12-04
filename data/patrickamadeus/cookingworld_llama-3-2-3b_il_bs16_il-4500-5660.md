# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.4500.5660

## Resumen

Este repositorio contiene un checkpoint reanudable de entrenamiento, no un modelo final. Se trata del paso 4.500 de un plan de 5.660 pasos de ajuste fino supervisado (SFT) sobre el modelo base meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el marco del proyecto "imagined-experience". El nombre codifica la configuración: tamaño de lote 16, variante C_IL y el rango de pasos 4.500-5.660.

El interés de este artefacto es reproducibility y continuidad del entrenamiento: incluye no solo los pesos en safetensors, sino también el estado completo del entrenador (optimizador, planificador, estados RNG, trainer_state.json y training_args.bin), junto con la configuración exacta de LlamaFactory y los metadatos del dataset. Esto permite reanudar el entrenamiento sin pérdida de estado, algo poco habitual en repositorios de modelos publicados.

Al estar basado en Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta con 3.212.749.824 parámetros. No obstante, al ser un checkpoint intermedio, sus capacidades no deben asumirse equivalentes a las del modelo base ni a las de un modelo finalizado. La licencia es llama3.2, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (mas estado del entrenador en .pt, .pth, .bin, .yaml, .json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador propio de Llama 3.2. Este checkpoint concreto corresponde al paso 4.500 de un plan de 5.660 pasos de SFT, con tamaño de lote 16 y la variante denominada C_IL dentro de la rama repro/baseline del repositorio github.com/patrickamadeus/imagined-experience. El entrenamiento se realizó con LlamaFactory, cuya configuración exacta se incluye en resume/train_config.yaml.

El dataset empleado es data/lf/twx/twx_expert.jsonl, con 45.278 filas y sha256 5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49, alojado en el repositorio de datasets patrickamadeus/cookingworld-expert-sft. El código corresponde al commit e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6. No se detalla en la información disponible la composición del dataset, el número total de tokens procesados ni si hubo fases de RLHF o DPO posteriores; el proceso documentado es SFT. La innovación técnica principal del artefacto no es arquitectónica, sino de ingeniería de entrenamiento: la preservación del estado completo del entrenador para permitir reanudación sin pérdida.

## Capacidades

- Al ser un checkpoint intermedio de SFT, sus capacidades no están validadas ni documentadas en la información disponible.
- Hereda potencialmente las capacidades del modelo base Llama-3.2-3B-Instruct (generación de texto, razonamiento básico, código y matemáticas), pero el ajuste en curso puede haber alterado su comportamiento.
- No se documenta soporte de tool calling ni function calling en este checkpoint.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles.
- No se documenta ningún modo especial (thinking mode, visión, audio).
- Capacidad principal documentada: reanudación del entrenamiento desde el paso 4.500 con estado completo del optimizador, planificador y RNG.

## Casos de uso

- Reproducción de experimentos: el checkpoint permite reanudar exactamente el entrenamiento desde el paso 4.500 con el mismo estado del optimizador y planificador, lo que facilita la verificación de resultados en entornos de investigación.
- Estudio de dinámicas de entrenamiento: al conservar trainer_state.json y los estados RNG, se pueden analizar curvas de pérdida y comportamiento del optimizador en un punto intermedio del SFT.
- Comparación de checkpoints intermedios: útil para evaluar cómo evoluciona el modelo a lo largo del plan de 5.660 pasos, comparando este paso 4.500 con otros puntos de control del mismo run.
- Desarrollo de pipelines de entrenamiento reanudable: sirve como ejemplo práctico de empaquetado de estado completo del entrenador junto con los pesos, aplicable a infraestructuras propias de formación.
- Auditoría de datasets y configuración: los metadatos (sha256 del dataset, filas, commit de código, versiones de paquetes) permiten reconstruir con precisión las condiciones del entrenamiento para auditoría o publicación académica.
- Base para continuar el ajuste: partiendo de este checkpoint se puede completar el SFT restante (1.160 pasos) o derivar experimentos con la misma configuración de LlamaFactory.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 3.200 millones de parámetros en fp16 requiere aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño, un modelo de 3B en cuantización de 8 o 4 bits podría caber en GPUs de consumo, pero no se documenta soporte de cuantización para este checkpoint.
- Opciones de despliegue: no disponible; el repositorio está orientado a reanudación de entrenamiento (script src/run.py hf_restore), no a inferencia.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 21,7 GB, incluyendo pesos y estado del entrenador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.4500.5660 | 3.212.749.824 | no disponible | llama3.2 | Checkpoint intermedio (paso 4.500/5.660) | Hugging Face, 18 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en la informacion proporcionada | llama3.2 | Modelo final instruido | Hugging Face, ampliamente disponible |
| meta-llama/Llama-3.2-1B-Instruct | no disponible en la informacion proporcionada | no disponible | llama3.2 | Modelo final instruido | Hugging Face |
| meta-llama/Llama-3.2-3B (base) | 3.212.749.824 | no disponible en la informacion proporcionada | llama3.2 | Modelo base sin instruir | Hugging Face |

La comparación relevante es con el modelo base del que deriva: comparten arquitectura y número de parámetros, pero este checkpoint no es un modelo finalizado y no debe evaluarse como tal. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo terminado: es el paso 4.500 de 5.660 de un plan de SFT, por lo que su calidad y comportamiento no están validados.
- Sesgos conocidos: no documentados en la información disponible; hereda potencialmente los del modelo base Llama-3.2-3B-Instruct.
- Riesgo de alucinación: no evaluado para este checkpoint.
- Limitaciones de contexto o idioma: no documentadas.
- Restricciones de licencia: licencia llama3.2, con las condiciones de uso de Meta aplicables al modelo base; conviene revisar los términos antes de cualquier uso comercial.
- El repositorio incluye estado del entrenador (optimizador, planificador, RNG) que no es necesario para inferencia y que incrementa el tamaño del artefacto a 21,7 GB.
- No se documenta pipeline de inferencia ni formato de cuantización, lo que dificulta su uso directo en producción.
- Para reanudar el entrenamiento es necesario usar el mismo NR_RUN y el script src/run.py del repositorio de código indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.4500.5660
- Dataset: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
