# tedja19/pubmedqa-reinforce-qwen05b

## Resumen

`tedja19/pubmedqa-reinforce-qwen05b` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct para la tarea de respuesta a preguntas de investigación biomédica de PubMedQA. El adaptador clasifica una pregunta junto con su resumen (abstract) en una de tres etiquetas: `yes`, `no` o `maybe`, siguiendo el formato estándar de PubMedQA. Lo publica el usuario de Hugging Face `tedja19` como artefacto de investigación educativa, con licencia Apache 2.0.

El entrenamiento emplea REINFORCE (policy gradient) con una recompensa binaria de coincidencia exacta (*exact-match*) y LoRA de rango 8, partiendo de 1.000 ejemplos etiquetados de PubMedQA con partición estratificada 70/15/15 (semilla 42). El modelo seleccionado por precisión de validación alcanza un 68,24 % en validación (101/148) y un 63,40 % en test reservado (97/153). Se trata de un experimento pequeño y reproducible más que de un sistema listo para producción clínica.

Su relevancia radica en mostrar un flujo completo de ajuste fino con aprendizaje por refuerzo sobre un modelo de 0,5B parámetros, lo que permite ejecutarlo en hardware muy modesto y sirve como referencia didáctica para tareas de clasificación de evidencia médica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA acoplado |
| Parametros totales | no disponible (modelo base Qwen2.5-0.5B-Instruct: ~0,5B; rango LoRA 8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multilingue, pero no se declara en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5B parámetros. El ajuste se realiza con LoRA de rango 8, lo que congela los pesos del modelo base y entrena únicamente matrices de baja dimensión, reduciendo drásticamente los requisitos de memoria y cómputo.

El método de optimización es REINFORCE con una recompensa binaria de coincidencia exacta entre la etiqueta predicha y la etiqueta de referencia (`yes`/`no`/`maybe`). Se usaron 1.000 ejemplos etiquetados de PubMedQA con una partición estratificada determinista 70/15/15 (semilla 42). La tasa de aprendizaje seleccionada fue 5e-5, elegida por precisión de validación. No se reporta número de tokens de entrenamiento, composición detallada del dataset ni uso de DPO/RLHF adicional.

## Capacidades

- Clasificación de preguntas de investigación biomédica en tres etiquetas: `yes`, `no`, `maybe`, a partir de una pregunta y su resumen.
- Generación de texto condicionada al formato de pregunta-respuesta de PubMedQA.
- Razonamiento limitado sobre evidencia textual contenida en abstracts médicos.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no declaradas en la ficha (el modelo base Qwen2.5 es multilingüe, pero el adaptador no especifica idiomas).
- No se declara modo de razonamiento (*thinking*), visión ni audio.

## Casos de uso

- Clasificación de evidencia en revisiones sistemáticas: el adaptador puede preetiquetar abstracts de PubMed como `yes`/`no`/`maybe` para triaje inicial antes de revisión humana, acelerando el filtrado de candidatos.
- Prototipado educativo de RLHF/REINFORCE: sirve como ejemplo reproducible de ajuste fino con policy gradient sobre un modelo pequeño, útil en cursos y tutoriales de aprendizaje por refuerzo aplicado a NLP.
- Experimentos de bajo coste en hardware consumer: al ser un LoRA de rango 8 sobre 0,5B, puede ejecutarse en GPU de gama media o incluso CPU para validar pipelines de evaluación.
- Investigación sobre recompensas binarias: permite estudiar el efecto de recompensas exact-match en tareas de clasificación médica de tres clases.
- Generación de datasets sintéticos de etiquetas: puede usarse para etiquetar preliminarmente abstracts no anotados y luego revisar manualmente las predicciones de mayor confianza.
- Benchmarking de adaptadores PEFT: como referencia base para comparar otros adaptadores LoRA sobre el mismo modelo y tarea.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision de validacion | 101/148 (68,24 %) |
| Precision de test reservado | 97/153 (63,40 %) |
| Tamano del dataset | 1.000 ejemplos etiquetados de PubMedQA |
| Particion | 70/15/15 estratificada, semilla 42 |
| Metodo | REINFORCE con recompensa binaria exact-match + LoRA rango 8 |
| Learning rate | 5e-5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precisión completa ocupa aproximadamente 1 GB; en cuantización de 4 bits puede bajar a ~0,3-0,5 GB. El adaptador LoRA añade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `PeftModel.from_pretrained` sobre Qwen2.5-0.5B-Instruct; compatible con transformers, vLLM (con soporte LoRA), llama.cpp (tras fusión y conversión a GGUF) y Ollama (tras fusión).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PubMedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tedja19/pubmedqa-reinforce-qwen05b | ~0,5B + LoRA r8 | no disponible | 63,40 % test (97/153) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | ~0,5B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores PubMedQA sobre modelos pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas equivalentes.

## Limitaciones y advertencias

- Es un artefacto de investigación educativa entrenado con solo 1.000 ejemplos; la precisión en test (63,40 %) es modesta y puede degradarse fuera de la distribución de PubMedQA.
- No debe usarse para diagnóstico, tratamiento ni decisiones clínicas; el propio autor lo advierte explícitamente.
- Riesgo de alucinación y de predicciones incorrectas en preguntas ambiguas o con evidencia contradictoria.
- Sesgos conocidos: no se documentan, pero al derivar del modelo base Qwen2.5 y de PubMedQA, puede heredar sesgos del corpus y del modelo preentrenado.
- Limitaciones de contexto e idioma: no declaradas en la ficha; el adaptador está orientado a inglés médico por el dataset de origen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat para producción: el adaptador requiere cargar el modelo base por separado; no es un modelo autónomo y no se ha validado en entornos clínicos reales.

## Enlaces

- Hugging Face: https://huggingface.co/tedja19/pubmedqa-reinforce-qwen05b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset PubMedQA (referencia): https://huggingface.co/datasets/qiaojin/PubMedQA
