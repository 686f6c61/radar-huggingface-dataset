# Tonic/halo-ws-f-sft-gptoss20b

## Resumen

`Tonic/halo-ws-f-sft-gptoss20b` es un adaptador LoRA (PEFT) entrenado mediante fine-tuning supervisado (SFT) sobre el modelo base `openai/gpt-oss-20b`. Lo publica el usuario Tonic como contribución a la White Circle Halo Competition (track `ft-hf`, fecha límite 10 de diciembre de 2026), con el equipo liderado por @Josephrp. El adaptador se entrenó con el framework Halo (`scripts/training/sft.py`) sobre 36 000 filas verificadas del dataset `Tonic/halo-ws-data-ws4/train.jsonl`.

El adaptador usa rango LoRA r=64, tasa de aprendizaje 1e-4 y 1,0 época sobre el modelo base cuantizado en 4 bits NF4, y se entrenó en una RTX 4090 en la plataforma Daytona. Su relevancia es acotada: se trata de un artefacto de competición con 0 descargas y 1 like en el momento de la consulta, no de un modelo de propósito general listo para producción. El tamaño del repositorio (0,8 GB) corresponde al de los pesos del adaptador, no al del modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer `openai/gpt-oss-20b` |
| Parametros totales | No disponible para el adaptador; el modelo base `gpt-oss-20b` tiene aproximadamente 20 000 millones de parametros |
| Parametros activos | No disponible (el modelo base gpt-oss-20b es MoE, pero no se detalla el reparto en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 acoplado al modelo base `openai/gpt-oss-20b`. El entrenamiento se realizó con el script `scripts/training/sft.py` del framework Halo, con tasa de aprendizaje 1e-4, 1,0 época y el modelo base cargado en cuantización 4-bit NF4. El conjunto de entrenamiento son 36 000 filas verificadas de `Tonic/halo-ws-data-ws4/train.jsonl`. No se especifica en la información disponible si hubo RLHF, DPO u otras fases posteriores al SFT, ni la composición detallada del dataset.

La etiqueta `weight-space` sugiere que el adaptador se enmarca en una línea de trabajo de edición o entrenamiento en el espacio de pesos, aunque la model card no detalla técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento. El entrenamiento se ejecutó en una única RTX 4090 en Daytona, lo que es coherente con el uso de cuantización NF4 para reducir el consumo de VRAM.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `openai/gpt-oss-20b` (no se documentan capacidades específicas del adaptador).
- Fine-tuning supervisado sobre 36 000 filas verificadas, orientado presumiblemente a la tarea del dataset `halo-ws-data-ws4` (composición no detallada).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Evaluación comparativa en competición: el adaptador está pensado para la White Circle Halo Competition (track `ft-hf`), por lo que su uso principal es medir el efecto del SFT con Halo sobre `gpt-oss-20b` frente a otros participantes.
- Reproducción de experimentos de SFT con LoRA: sirve como referencia reproducible (r=64, lr 1e-4, 1 época, NF4) para investigadores que quieran replicar el pipeline `scripts/training/sft.py` de Halo.
- Estudio de edición en el espacio de pesos: la etiqueta `weight-space` lo hace útil para analizar cómo un adaptador de bajo rango modifica el comportamiento de un modelo MoE de 20B.
- Punto de partida para fine-tuning adicional: al ser un adaptador PEFT de 0,8 GB, puede cargarse sobre el modelo base y combinarse con otros adaptadores o continuar el entrenamiento con datos propios.
- Docencia y experimentación con PEFT: su tamaño reducido permite demostrar el flujo completo de carga de un adaptador LoRA sobre un modelo base cuantizado en 4-bit NF4 en una GPU de consumo.
- Auditoría de datasets de competición: permite inspeccionar el efecto de `Tonic/halo-ws-data-ws4/train.jsonl` sobre el modelo base comparando respuestas antes y después de aplicar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 0,8 GB en disco; en memoria, el adaptador LoRA r=64 sobre un modelo de 20B ocupa del orden de cientos de MB adicionales sobre el modelo base.
- VRAM del modelo base: no disponible en la información proporcionada; el entrenamiento se realizó con cuantización 4-bit NF4 en una RTX 4090 (24 GB), lo que indica que el pipeline cabe en una GPU de consumo de gama alta en ese modo.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento); para inferencia en precisión completa se requerirían GPUs de datacenter (A100/H100), aunque no se documenta.
- Despliegue: al ser un adaptador PEFT, requiere cargar `openai/gpt-oss-20b` y aplicar el adaptador; no se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tonic/halo-ws-f-sft-gptoss20b | Adaptador LoRA sobre gpt-oss-20b (~20B) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base) | ~20B (MoE) | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores de la White Circle Halo Competition | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre este adaptador y alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de competición: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación en producción.
- No se documentan benchmarks, evaluación de sesgos ni análisis de alucinación.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingües.
- El adaptador requiere el modelo base `openai/gpt-oss-20b`; su licencia Apache 2.0 no exime de verificar la licencia y condiciones del modelo base.
- El entrenamiento se hizo con el base en 4-bit NF4; el comportamiento en precisión completa puede diferir y no está documentado.
- La composición del dataset de entrenamiento (`halo-ws-data-ws4`) no se detalla, por lo que no se puede evaluar el riesgo de sobreajuste a la tarea de la competición.
- No se documentan opciones de cuantización del adaptador ni compatibilidad con motores de inferencia concretos.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft-gptoss20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-ws-data-ws4
- Resultados de búsqueda web no relacionados con el modelo (Tonic App, Eau tonique, ToNIC, Etonic): no relevantes para esta ficha.
