# rabbit4/ismek-llm-uygulamalari-dersi

## Resumen

`rabbit4/ismek-llm-uygulamalari-dersi` es un adaptador LoRA publicado en Hugging Face sobre el modelo base `ytu-ce-cosmos/turkish-gpt2`, un GPT-2 preentrenado en turco. Lo desarrolla el usuario `rabbit4`, que figura como autor del repositorio en el marco del curso "İSMEK LLM Uygulamaları Dersi" (curso de aplicaciones de modelos de lenguaje de İBB İSMEK, en Turquía), tal y como se describe en la model card.

El modelo no es un modelo completo, sino un adaptador PEFT de tipo LoRA que debe cargarse junto con el modelo base. Su objetivo declarado es adaptar el GPT-2 turco a una tarea de pregunta-respuesta sobre el contenido del propio curso, evitando reentrenar todos los parámetros del modelo base. El entrenamiento se realizó en Google Colab sobre CPU, con 14 ejemplos de pregunta-respuesta, 10 pasos de entrenamiento y `max_length` de 128, lo que lo sitúa en un contexto claramente formativo y experimental.

Su relevancia es limitada más allá del ámbito docente: se trata de un artefacto de demostración didáctica de fine-tuning con PEFT, con un volumen de descargas bajo (65) y sin likes ni benchmarks publicados. Resulta útil como referencia para reproducir un flujo mínimo de LoRA sobre un modelo GPT-2 turco, pero no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only causal) con adaptador LoRA; librería `peft`, tarea `CAUSAL_LM` |
| Parámetros totales | No disponible (el adaptador está sobre el modelo base `ytu-ce-cosmos/turkish-gpt2`; el número de parámetros del base no figura en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor oficial del adaptador; entrenamiento con `max_length` de 128 tokens |
| Tipos de cuantización | No disponible (el repo contiene `safetensors` del adaptador; la model card menciona cálculos teóricos de tamaño para FP32, FP16 e INT8) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptador LoRA PEFT) |
| Configuración LoRA | Rank `r` = 8, `lora_alpha` = 16, `lora_dropout` = 0.05, `target_modules` = `all-linear`, `bias` = `none`, `task_type` = `CAUSAL_LM` |
| Modelo base | `ytu-ce-cosmos/turkish-gpt2` |
| Librería | `peft` (con `transformers`) |
| Tamaño del repositorio | 0.3 GB |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El fine-tuning se aplica sobre un GPT-2 clásico (transformer causal con atención completa) preentrenado en turco por el equipo `ytu-ce-cosmos`. El adaptador LoRA se configura con rango 8, alpha 16, dropout 0.05 y todas las capas lineales (`all-linear`) como `target_modules`, usando `causal-modelling` como objetivo. La model card indica además que se compararon los parámetros entrenables usando `c_attn` frente a `all-linear`, aunque no se reportan las cifras concretas.

El entrenamiento es extremadamente reducido: 14 ejemplos de pregunta-respuesta, 10 pasos, batch size 4, learning rate 0.001 y longitud máxima de 128 tokens, ejecutado en Google Colab sobre CPU. El dataset son preguntas y respuestas sobre el propio curso (LLM, tokenización, fine-tuning, Hugging Face Hub, Google Colab y requisitos del curso). El formato de prompt empleado en inferencia es `### Selin:\n{pregunta}\n\n###Cevap:\n`, lo que indica que el conjunto de datos sigue ese esquema concreto de rol/consulta y etiqueta de respuesta. No se informa de RLHF, DPO ni de técnicas de decodificación especulativa. No se dispone de datos sobre el número de tokens del corpus base ni de la composición del preentrenamiento de `turkish-gpt2` más allá de lo indicado.

## Capacidades

- Generación de texto causal en turco, sobre prompts estructurados con el formato `### Selin:` / `###Cevap:`.
- Respuesta a preguntas concretas sobre el temario del curso (LLM, tokenización, fine-tuning, Hugging Face Hub, Google Colab).
- Adaptación de un modelo base sin reentrenar todos los parámetros, mediante LoRA.
- Carga ligera con `peft` sobre `transformers` en CPU o GPU.
- No es un asistente conversacional general; la model card indica explícitamente que su uso es educativo y experimental.
- No hay evidencia de soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se indica soporte multilingüe más allá del turco (`tr`).

## Casos de uso

- Reproducción didáctica de un flujo completo de fine-tuning: el adaptador sirve como punto de partida para que estudiantes carguen un modelo GPT-2 en turco, apliquen un adaptador LoRA y comparen las salidas del base frente al adaptador mediante el ejemplo de código de la model card.
- Comparación de parámetros entrenables: se puede usar el adaptador como referencia de configuración (r=8, alpha=16, `all-linear`) frente a `c_attn` para estudios de coste computacional en entornos académicos, ya que la model card documenta ambas comparaciones.
- Pruebas de carga y compatibilidad con PEFT y `transformers`: los 0.3 GB del repositorio y el uso de `safetensors` permiten integrarlo en pipelines de validación de adaptadores LoRA en Python sin necesidad de GPU.
- Ejemplo de despliegue de adaptadores en un Hub interno: el formato de repositorio (adaptador + base_id) permite a un equipo docente alojar versiones de ejercicios de alumnos bajo el mismo patrón, y recuperar el modelo base `ytu-ce-cosmos/turkish-gpt2` de forma centralizada.
- Demostración de tokenización y generación con `do_sample=False`: el ejemplo de la model card permite construir un cuaderno educativo de inferencia determinista en CPU, útil para enseñar `max_new_tokens`, `pad_token_id` y sesgo de longitud.
- Valoración de riesgos de sobreajuste con datasets mínimos: el modelo ilustra cómo un LoRA entrenado con 14 ejemplos y 10 pasos produce respuestas a menudo irrelevantes o incoherentes, lo que puede usarse en talleres sobre riesgos de alucinación y sobregeneralización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador puede cargarse en CPU, dado que la model card muestra entrenamiento en Google Colab sobre CPU y un ejemplo de inferencia compatible con `device = "cuda" if torch.cuda.is_available() else "cpu"`.
- VRAM estimada: no disponible explícitamente. La model card menciona cálculos teóricos de tamaño para FP32, FP16 e INT8 del modelo base y el adaptador, pero no se incluyen los valores numéricos. El tamaño del repositorio (0.3 GB) da una idea del peso del adaptador y de los artefactos asociados.
- GPU recomendadas: no disponibles. El modelo base y el adaptador son lo suficientemente pequeños para ejecutarse en GPUs de gama media; cualquier GPU con soporte CUDA debería ser suficiente para las tareas de demostración.
- Opciones de despliegue: carga directa con `transformers` y `peft` mediante `PeftModel.from_pretrained`. La model card no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `rabbit4/ismek-llm-uygulamalari-dersi` | Adaptador LoRA sobre GPT-2 turco | No disponible (repo 0.3 GB) | `max_length` 128 en entrenamiento | No disponible | Base `ytu-ce-cosmos/turkish-gpt2`; entrenamiento con 14 ejemplos y 10 pasos |
| `ytu-ce-cosmos/turkish-gpt2` | GPT-2 en turco (modelo base) | No disponible | No disponible | No disponible | Referencia obligatoria para cargar el adaptador |
| `MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi` | Repositorio de curso (adaptadores separados) | No disponible | No disponible | No disponible | Repositorio compartido del curso İSMEK |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | Modelo instructivo generalista | 135M parámetros | No disponible | No disponible | Mencionado en la model card para prácticas de chat template; no es un modelo turco específico |

## Limitaciones y advertencias

- La model card aclara que el trabajo tiene finalidad educativa y experimental: no es un asistente conversacional general.
- La calidad esperable es muy baja: 14 ejemplos de entrenamiento y 10 pasos sobre un modelo base no instructivo favorecen respuestas incoherentes o irrelevantes.
- Riesgo de alucinación alto: la model card advierte de que las respuestas no deben usarse sin verificación.
- El modelo está adaptado al formato exacto `### Selin:` / `###Cevap:`; otros formatos o prompts conversacionales producen casi con seguridad salidas no significativas.
- Cobertura lingüística limitada al turco (`tr`). No se indica soporte para castellano ni otros idiomas.
- La licencia no está disponible: no se puede garantizar el uso comercial ni la redistribución del adaptador ni del modelo base.
- No hay evidencia de evaluación con benchmarks, ni de RLHF/DPO, ni de un proceso de filtrado de datos.
- El adaptador requiere cargar el modelo base `ytu-ce-cosmos/turkish-gpt2`; no es un modelo autónomo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/rabbit4/ismek-llm-uygulamalari-dersi
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
- Repositorio compartido del curso İSMEK: https://huggingface.co/MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi
- Modelo usado en prácticas de chat template: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Documentación de PEFT: https://huggingface.co/docs/peft
