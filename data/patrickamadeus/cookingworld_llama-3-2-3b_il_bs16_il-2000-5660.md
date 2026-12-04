# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.2000.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.2000.5660` es un checkpoint intermedio de entrenamiento, no un modelo terminado. Lo publica el usuario patrickamadeus dentro de su proyecto de investigación "imagined-experience", y corresponde al paso 2.000 de un plan de 5.660 pasos de ajuste fino supervisado (SFT) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta. El nombre codifica la configuración del experimento: variante C_IL (imagined learning), batch size 16, rama `repro/baseline`.

El repositorio incluye, además de los pesos en safetensors, el estado completo del entrenador (optimizador, scheduler, estados de RNG, `trainer_state.json` y argumentos de entrenamiento), de modo que el entrenamiento puede reanudarse sin pérdida desde este punto. El dataset empleado es `data/lf/twx/twx_expert.jsonl`, con 45.278 filas y hash sha256 documentado, registrado en el repositorio `patrickamadeus/cookingworld-expert-sft`.

Su relevancia es fundamentalmente reproducibilidad y estudio de dinámicas de entrenamiento: permite inspeccionar un punto intermedio de un SFT sobre Llama 3.2 3B Instruct y continuar la ejecución con el mismo código (commit `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`) y la misma configuración de LlamaFactory. No está pensado para inferencia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.212.749.824 (3,21 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors, mas estado del entrenador en `optimizer.pt`, `scheduler.pt`, `rng_state.pth`, `trainer_state.json` y `training_args.bin` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE y tokenizador BPE de Llama 3. El checkpoint no modifica la arquitectura; solo contiene pesos ajustados tras 2.000 pasos de SFT sobre el modelo base instruct.

El entrenamiento se realiza con LlamaFactory (según la configuración `resume/train_config.yaml`) con batch size 16, sobre un dataset de 45.278 filas (`twx_expert.jsonl`) con sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49`. El plan completo abarca 5.660 pasos, por lo que este checkpoint representa aproximadamente el 35 % del entrenamiento previsto. No se documentan en la información disponible detalles sobre composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas más allá del propio marco de "imagined experience" del proyecto. La publicación incluye estados de RNG y del optimizador, lo que permite una reanudación bit a bit reproducible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct, aunque degradados o incompletos por tratarse de un checkpoint intermedio.
- Capacidad de código y matemáticas básicas propia del modelo base, no evaluada en este checkpoint.
- Soporte de tool calling y function calling heredado del modelo base instruct (no verificado en este checkpoint).
- Capacidades multilingües heredadas del modelo base (no verificadas en este checkpoint).
- Uso principal: reanudación de entrenamiento, inspección de estados intermedios y experimentación sobre dinámicas de SFT.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Reanudación de entrenamiento: cargar el checkpoint con `python -I src/run.py hf_restore <repo>` usando el mismo `NR_RUN` y relanzar la etapa para continuar desde el paso 2.000 sin pérdida de estado.
- Reproducibilidad de experimentos: comparar el estado del optimizador y del scheduler con ejecuciones propias para validar la rama `repro/baseline`.
- Estudio de dinámicas de SFT: analizar cómo evolucionan los pesos y las métricas de pérdida en puntos intermedios del plan de 5.660 pasos.
- Auditoría de datasets: verificar el hash sha256 del dataset y las versiones de paquetes registradas en `resume/meta.json` para garantizar trazabilidad.
- Desarrollo de pipelines de entrenamiento: usar el repositorio como referencia de estructura de checkpoints reanudables en Hugging Face (pesos + estado del trainer + configuración).
- Docencia e investigación: ilustrar buenas prácticas de publicación de checkpoints intermedios con estado completo para experimentos de ajuste fino.
- Base para ablaciones: partir de este punto para comparar variantes de hiperparámetros sin repetir los primeros 2.000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/BF16, aproximadamente 6,5 GB solo para pesos (3,21 B × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 3,5 GB; en 4 bits, unos 2 GB (estimaciones, no verificadas para este checkpoint).
- GPU recomendadas para inferencia: RTX 4090, RTX 3090, A10, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y con 4-6 GB en cuantizaciones de 4/8 bits.
- Despliegue: vLLM, TGI, llama.cpp u Ollama, aunque al ser un checkpoint intermedio no se garantiza un comportamiento de inferencia estable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 3,21 B | no disponible | Intermedio (paso 2.000/5.660) | llama3.2 | Hugging Face (21 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 131.072 tokens (según model card oficial) | Final, listo para uso | llama3.2 | Hugging Face, ampliamente adoptado |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 131.072 tokens (según model card oficial) | Final | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según model card oficial) | Final | Apache 2.0 | Hugging Face |

El checkpoint solo es comparable en tamaño y arquitectura con Llama 3.2 3B Instruct, del que deriva; su interés no es el rendimiento final sino el estado de entrenamiento que contiene.

## Limitaciones y advertencias

- No es un modelo terminado: representa el 35 % de un plan de SFT y su calidad de generación no está validada.
- No se han publicado evaluaciones de sesgos, alucinación ni robustez para este checkpoint.
- No se documentan idiomas soportados ni límites de contexto específicos.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos completos antes de cualquier uso.
- El repositorio ocupa 21,7 GB por incluir estado del entrenador, no solo pesos; no es adecuado para despliegue ligero.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni pipeline declarado, lo que dificulta su uso directo en herramientas de inferencia.
- El dataset de entrenamiento no está descrito en detalle en la información disponible; su calidad y sesgos son desconocidos.
- Uso recomendado exclusivamente para investigación y reproducción de experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.2000.5660
- Dataset de SFT: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
