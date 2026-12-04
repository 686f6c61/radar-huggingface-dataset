# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.3500.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.3500.5660` es un checkpoint intermedio de entrenamiento, no un modelo finalizado, publicado por el usuario patrickamadeus sobre la base de `meta-llama/Llama-3.2-3B-Instruct`. Corresponde al paso 3.500 de un programa de 5.660 pasos del brazo `C_IL` (run `NR_RUN=twx`, rama `repro/baseline`) del repositorio github.com/patrickamadeus/imagined-experience, un proyecto de investigación sobre "experiencia imaginada" (imagined experience) aplicada al ajuste supervisado de modelos de lenguaje.

El artefacto incluye no solo los pesos en safetensors sino también el estado completo del entrenador (optimizador, planificador, estados RNG, `trainer_state.json`, `training_args.bin`) y los ficheros de reanudación (`resume/train_config.yaml`, `resume/dataset_info.json`, `resume/meta.json`), lo que permite continuar el entrenamiento sin pérdida respecto al punto de corte. El dataset empleado es `data/lf/twx/twx_expert.jsonl`, con 45.278 filas y hash sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49`, alojado en el repositorio de datasets `patrickamadeus/cookingworld-expert-sft`.

Su relevancia es fundamentalmente metodológica: sirve como evidencia reproducible de un pipeline de ajuste fino con LlamaFactory sobre Llama 3.2 3B Instruct, con trazabilidad de commit de código (`e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`), versiones de paquetes y estado del entrenador. No debe emplearse como modelo listo para producción: es un punto intermedio de una curva de entrenamiento y su calidad final no está garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.212.749.824 (dato real de safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (+ estado del entrenador en .pt/.pth/.bin/.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y tokenizador BPE de Llama 3. El checkpoint conserva la inicialización del modelo base y ha sido ajustado mediante SFT con LlamaFactory, según se desprende de la presencia de `resume/train_config.yaml` y `training_args.bin`.

El entrenamiento se ejecuta sobre el dataset `twx_expert.jsonl` (45.278 filas) con batch size 16 (indicado en el nombre `bs16`), dentro de un programa de 5.660 pasos del que este artefacto representa el paso 3.500. La rama de código es `repro/baseline` del proyecto imagined-experience, orientado a estudiar "early experience" e "imagined experience". No se especifican en la información disponible el número total de tokens vistos, la composición del dataset, ni si hubo fases de RLHF o DPO posteriores. La innovación técnica destacable no está en la arquitectura sino en el formato de publicación: checkpoint reanudable con estado completo del entrenador para reproducibilidad exacta.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct, sujetos a la degradación propia de un checkpoint intermedio.
- Ajuste supervisado específico sobre el dataset `cookingworld-expert-sft`, orientado presumiblemente a tareas de dominio "cooking" (no se detalla la naturaleza exacta del dataset).
- Soporte de tool calling y function calling: no confirmado en esta ficha; el modelo base lo soporta, pero el ajuste fino puede haber alterado este comportamiento.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base es multilingüe, pero no se documenta el efecto del ajuste.
- Modo thinking, visión o audio: no disponibles.
- Reanudación de entrenamiento sin pérdida desde el paso 3.500 mediante `python -I src/run.py hf_restore <repo>` con el mismo `NR_RUN`.

## Casos de uso

- Reproducción de experimentos de investigación: restaurar el checkpoint con `hf_restore` y continuar el entrenamiento hasta el paso 5.660 para comparar curvas de pérdida y métricas frente a otras ramas del proyecto imagined-experience.
- Auditoría de pipelines de ajuste fino: inspeccionar `resume/train_config.yaml`, `dataset_info.json` y `meta.json` para verificar hiperparámetros, hashes de dataset y versiones de paquetes en un estudio de reproducibilidad.
- Estudio de "imagined experience": analizar cómo evoluciona el comportamiento del modelo entre el paso 3.500 y el final del programa, comparando checkpoints intermedios sobre el mismo dataset.
- Punto de partida para ajustes posteriores: usar los pesos como inicialización de un SFT adicional sobre un dataset distinto, aprovechando que ya han visto 45.278 ejemplos del corpus `twx_expert`.
- Docencia y formación: ilustrar en un curso de ML el formato de un checkpoint reanudable con estado de optimizador, planificador y RNG, y las prácticas de trazabilidad asociadas.
- Validación de infraestructura de entrenamiento: probar flujos de subida/descarga de checkpoints grandes (21,7 GB) y la lógica de restauración en entornos con LlamaFactory y PyTorch.
- No recomendado para inferencia en producción: al ser un checkpoint intermedio, la calidad de generación no está validada y no se han publicado evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 6,4 GB solo para pesos (3.212.749.824 × 2 bytes), más overhead de activaciones y caché KV; en la práctica, 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: ~3,2 GB de pesos; en 4 bits: ~1,6 GB de pesos. No se publican GGUF oficiales, por lo que habría que generarlos con llama.cpp a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para entrenamiento y reanudación; RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores para inferencia en cuantización; en BF16 completo conviene al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con PyTorch. Para reanudar el entrenamiento, LlamaFactory con el config de `resume/train_config.yaml`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 3,21 B | no disponible | llama3.2 | Checkpoint intermedio (paso 3.500/5.660) | Hugging Face, 20 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 131.072 tokens (según model card oficial) | llama3.2 | Modelo finalizado con RLHF | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 tokens (128K en variantes) | Apache 2.0 | Modelo finalizado | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Modelo finalizado | Hugging Face |

La comparación relevante es frente al modelo base: este artefacto no pretende superarlo en capacidades generales, sino documentar un punto intermedio de un ajuste específico. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia clave es la licencia (llama3.2 frente a Apache 2.0/MIT) y el estado de finalización (checkpoint frente a modelo listo para uso).

## Limitaciones y advertencias

- No es un modelo terminado: es el paso 3.500 de 5.660, por lo que su calidad de generación puede ser inferior a la del modelo base y no está evaluada.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct y los del dataset `twx_expert.jsonl`, cuya composición no se detalla.
- Riesgo de alucinación: no cuantificado; al ser un checkpoint intermedio, el riesgo puede ser mayor que en el modelo final.
- Limitaciones de contexto e idioma: no disponibles; no se confirma que el ajuste preserve la ventana de 131K tokens ni el multilingüismo del base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, atribución "Built with Llama" y restricciones para empresas con más de 700 millones de usuarios mensuales; revisar el texto completo antes de cualquier despliegue.
- El repositorio incluye `optimizer.pt`, `scheduler.pt` y `rng_state.pth`, que ocupan la mayor parte de los 21,7 GB; no son necesarios para inferencia y pueden eliminarse para reducir el tamaño.
- No se han publicado evaluaciones, demos ni pipeline declarado; la ausencia de `pipeline_tag` y de idiomas limita la integración automática en herramientas que dependan de esos metadatos.
- El dataset de entrenamiento se referencia por hash y repositorio, pero no se describe su contenido; cualquier uso en producción requiere auditoría previa de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.3500.5660
- Dataset de ajuste: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
