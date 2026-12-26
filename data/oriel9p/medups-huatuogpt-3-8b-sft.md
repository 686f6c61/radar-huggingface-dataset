# oriel9p/MedUPS-HuatuoGPT-3-8B-SFT

## Resumen

MedUPS-HuatuoGPT-3-8B-SFT es un adaptador LoRA (rango 16, alfa 64) sobre el modelo médico HuatuoGPT-3-8B de FreedomIntelligence, afinado mediante supervisión (SFT) para predecir el siguiente paso clínico registrado en casos médicos poco frecuentes. Lo desarrollan Ofir Ben Shoham, Oriel Perets, Nir Grinberg y Nadav Rappoport (Universidad Ben-Gurion del Negev) como parte de la familia MedUPS, presentada en el artículo *MedUPS: Towards Diagnostic Assistance in Uncommon Medical Cases with Large Language Models* (AAAI 2027).

El modelo recibe un fragmento de un caso clínico junto con una pregunta sobre qué ocurre a continuación y predice la acción diagnóstica o de manejo, el hallazgo esperado o el diagnóstico de trabajo que el informe original registra a continuación. A diferencia de enfoques centrados en etiquetas de diagnóstico final, se entrena sobre puntos de decisión intermedios a lo largo de la trayectoria del paciente, lo que resulta relevante para investigar razonamiento clínico bajo información parcial.

Es un adaptador ligero (el repositorio ocupa 0,2 GB) que debe cargarse sobre el modelo base, y está pensado exclusivamente para investigación: no cuenta con validación clínica ni debe emplearse en decisiones de diagnóstico, tratamiento o cualquier uso orientado a pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, α 64) sobre un modelo de lenguaje causal (HuatuoGPT-3-8B) |
| Parametros totales | No disponible (el adaptador no declara su recuento; el modelo base es de 8B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato PEFT/LoRA), librería `peft` |
| Modelo base | FreedomIntelligence/HuatuoGPT-3-8B |
| Checkpoint | `checkpoint-1743`, seleccionado por precisión de validación |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y α 64 aplicado sobre HuatuoGPT-3-8B, un modelo de lenguaje causal de 8.000 millones de parámetros orientado al dominio médico. El afinado se realizó con supervisión (SFT) mediante pérdida de entropía cruzada a nivel de token sobre los mismos pares pregunta–referencia empleados en el alineamiento con GRPO, con un calendario de tres épocas que totaliza 1.743 pasos y precisión bf16. El objetivo de entrenamiento es el siguiente paso registrado en el informe de caso original: una acción diagnóstica o de manejo, un hallazgo esperado o un diagnóstico de trabajo.

Los datos provienen del split de entrenamiento de MedUPSQA, con 18.581 puntos de decisión extraídos de informes de casos reales. El prompt de sistema indica al modelo que razone únicamente a partir de la información del caso, que piense brevemente dentro de etiquetas think y que envuelva la respuesta final en las etiquetas `final_answer`. La predicción se extrae del contenido de esas etiquetas. El prompt de sistema completo se detalla en el apéndice del artículo.

## Capacidades

- Generación de texto en inglés con razonamiento clínico bajo información parcial.
- Predicción del siguiente paso clínico: acción diagnóstica o de manejo, hallazgo esperado o diagnóstico de trabajo.
- Modo de razonamiento estructurado mediante etiquetas think antes de emitir la respuesta final.
- Formato de salida delimitado con etiquetas `final_answer`, pensado para extracción automática en evaluaciones.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`), aunque orientada a un único par caso–pregunta.
- No se documentan tool calling, uso como agente, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Benchmarking de razonamiento clínico bajo información parcial: evaluar la capacidad de modelos médicos de predecir el siguiente paso en MedUPSQA usando este adaptador como línea base supervisada.
- Línea base frente a alineamiento con GRPO: comparar el rendimiento del SFT con la variante GRPO de la misma familia sobre los mismos pares de entrenamiento.
- Investigación en razonamiento paso a paso en medicina: analizar las trazas de razonamiento generadas entre las etiquetas think y la respuesta final.
- Extracción estructurada en pipelines de evaluación: aprovechar las etiquetas `final_answer` para automatizar la puntuación con un juez LLM.
- Estudio de sesgos en literatura de casos clínicos: analizar cómo los sesgos de publicación, geográficos y demográficos de los informes afectan a las predicciones.
- Prototipado académico de asistentes de razonamiento clínico en entornos controlados de laboratorio, siempre sin uso clínico real.

## Benchmarks y rendimiento

Precisión (%) en el split de test de MedUPSQA con juez de equivalencia DeepSeek, con intervalos de confianza bootstrap del 95 % agrupados por caso (Tabla 2 del artículo).

| Modelo | 0-shot | 5-shot |
|---|---|---|
| Qwen3.5-397B-A17B | 53,2 [50,7; 55,6] | 47,0 [44,5; 49,5] |
| Qwen3.6-27B | 55,2 [52,9; 57,6] | 51,1 [48,6; 53,7] |
| Qwen3.5-9B | 47,2 [44,7; 49,8] | 42,4 [40,0; 44,8] |
| HuatuoGPT-3-8B | 37,8 [35,3; 40,3] | 39,8 [37,5; 42,0] |
| MedReason-8B | 35,9 [33,6; 38,2] | 32,1 [30,1; 34,2] |
| GPT-5.6 sol | 60,4 [57,8; 63,2] | 60,4† [58,3; 62,4] |
| GPT-5.6 luna | 61,2 [58,4; 63,9] | 59,1† [57,2; 60,1] |
| MedUPS-Qwen3.6-27B-SFT | 59,6 [57,1; 62,1] | 58,4 [55,9; 60,8] |
| MedUPS-Qwen3.6-27B (GRPO) | 66,7 [64,3; 69,1] | 59,9 [57,4; 62,4] |
| MedUPS-Qwen3.5-9B-SFT | 55,6 [53,0; 58,1] | 53,2 [50,7; 55,7] |
| MedUPS-Qwen3.5-9B (GRPO) | 57,8 [55,2; 60,3] | 52,2 [49,6; 54,7] |
| MedUPS-HuatuoGPT-3-8B-SFT (este modelo) | 50,0 [47,6; 52,4] | 48,8 [46,5; 51,2] |
| MedUPS-HuatuoGPT-3-8B (GRPO) | 44,4 [42,0; 46,8] | 47,4 [44,9; 49,7] |

† Los valores 5-shot de los modelos frontera provienen de la evaluación original (media e intervalo t sobre cinco remuestreos).

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta de forma explícita; al cargarse el adaptador sobre HuatuoGPT-3-8B en bf16 (≈ 8B parámetros), se estima en torno a 16-18 GB de VRAM para pesos en bf16 sin cuantizar, más el margen de KV cache según la longitud de contexto (valor no disponible).
- GPU recomendadas: no disponible en la documentación; por tamaño del modelo base, encajan GPU con al menos 24 GB (por ejemplo, RTX 4090, A100 40 GB, H100) para ejecutar en bf16.
- GPU de consumo: por el tamaño de 8B en bf16, una RTX 4090 (24 GB) es la opción más realista; en GPU con menos VRAM sería necesario cuantizar el modelo base, algo que el adaptador no documenta.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo oficial en la model card con `PeftModel.from_pretrained`); en el repositorio no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | MedUPSQA 0-shot | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedUPS-HuatuoGPT-3-8B-SFT (este) | 8B + LoRA | 50,0 | No disponible | Adaptador en Hugging Face |
| MedReason-8B | 8B | 35,9 | No disponible | Modelo abierto |
| Qwen3.5-9B | 9B | 47,2 | No disponible | Modelo abierto |
| MedUPS-Qwen3.5-9B-SFT | 9B + LoRA | 55,6 | No disponible | Adaptador en Hugging Face |
| MedUPS-Qwen3.6-27B-SFT | 27B + LoRA | 59,6 | No disponible | Adaptador en Hugging Face |

## Limitaciones y advertencias

- No validado clínicamente: no debe usarse para diagnóstico, decisiones de tratamiento ni cualquier propósito orientado a pacientes; únicamente para investigación.
- La evaluación se basa en un juez LLM; ningún clínico ha validado las salidas del modelo.
- La referencia de cada punto de decisión es el paso registrado en un informe de caso publicado, que es una acción defendible pero no necesariamente la única ni la óptima.
- Sesgos de datos: los casos provienen de informes publicados que sobrerrepresentan presentaciones inusuales ya resueltas y presentan sesgos de publicación, geográficos y demográficos.
- Licencia no disponible: conviene confirmar los términos legales antes de cualquier uso, especialmente comercial o derivado.
- Idioma: el modelo está documentado únicamente en inglés.
- Longitud de contexto no disponible; la generación del ejemplo usa `max_new_tokens=8192`, pero ello no implica ventana de contexto documentada.
- Es un adaptador LoRA: requiere cargar el modelo base HuatuoGPT-3-8B para funcionar, con la gestión de dependencias y hardware que ello conlleva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oriel9p/MedUPS-HuatuoGPT-3-8B-SFT
- Modelo base: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B
- Código: https://github.com/nadavlab/MedUPS
- Dataset y modelos de la familia: https://huggingface.co/collections/oriel9p/medups
- Artículo: https://arxiv.org/abs/2608.01012
