# yuntokki/chatif-mixrl

## Resumen

chatif-mixrl es un modelo de generación de texto de 4.022 millones de parámetros desarrollado por el usuario yuntokki como parte del estudio *chatif* (calidad conversacional x cumplimiento de instrucciones, noviembre de 2026). Se trata de una variante de Qwen3-4B-Instruct-2507 afinada mediante aprendizaje por refuerzo con el algoritmo GRPO, sin una fase intermedia de SFT. El modelo es uno de los 16 checkpoints del estudio que se diferencian únicamente en la función de recompensa; esta versión concreta corresponde a la fila "multi-task" de la tabla experimental y al paso de entrenamiento 200.

El problema que aborda es el estudio del diseño de recompensas en el ajuste fino por RL: cómo distintas formulaciones del reward afectan al equilibrio entre calidad de respuesta y satisfacción estricta de restricciones. En esta variante, la recompensa se aplica de forma condicional al tipo de prompt (puntuación de restricciones para instrucciones y prompts mixtos, recompensa Skywork para prompts conversacionales), comparando siempre las 8 respuestas de cada prompt entre sí mediante ventajas relativas de grupo.

Es relevante ahora porque documenta de forma transparente el efecto del diseño de recompensa sobre el comportamiento del modelo, incluyendo métricas de longitud de respuesta que revelan cómo algunas recompensas desplazan al modelo principalmente a lo largo del eje de longitud. No obstante, se trata de un artefacto de investigación, entrenado solo con prompts en inglés de un único turno y sin entrenamiento de seguridad adicional más allá del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo; el entrenamiento usó prompts de hasta 1.024 tokens y respuestas de hasta 4.096 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; al ser arquitectura Qwen3 es compatible con cuantizaciones habituales del ecosistema, aunque no se documentan en la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo único de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros, sin fase de SFT intermedia. El ajuste se realizó con GRPO mediante verl 0.9.1 (`verl.trainer.main_ppo`), usando ventajas relativas de grupo: cada prompt genera 8 respuestas que se comparan solo entre sí, de modo que las dos escalas de recompensa (puntuación de restricciones V y recompensa Skywork Q) nunca se mezclan dentro de un mismo grupo. El lote fue de 48 prompts x 8 respuestas por paso (384 respuestas), con mini-lote PPO de 24, 200 pasos totales, tasa de aprendizaje 1e-6, sin penalización KL y coeficiente de entropía 0.

Los datos de entrenamiento provienen de `train_30k.parquet` del repositorio `yuntokki/chatif-data`. El muestreo durante el entrenamiento usó temperatura 1.0, top_p 1.0, máximo de 4.096 tokens de respuesta y máximo de 1.024 tokens de prompt (2.048 para las ejecuciones con auto-evaluación). El entrenamiento se ejecutó en 6 GPU A100-80GB para la política (FSDP), 1 GPU para el servidor de recompensa Skywork y 1 GPU para RewardAnything cuando se usó. El checkpoint publicado corresponde al paso 200 y finalizó el 4 de noviembre de 2026 (job 618869).

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat del modelo Instruct-2507 (sin modo de razonamiento ni etiquetas think).
- Seguimiento de instrucciones con restricciones estrictas: el modelo fue entrenado explícitamente para satisfacer todas las restricciones de un prompt (formato, longitud, prohibición de caracteres, etc.).
- Razonamiento multi-turno limitado: el entrenamiento se realizó solo con prompts de un único turno, aunque la arquitectura base soporta conversaciones multi-turno.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generación, razonamiento y código), si bien el ajuste RL se centró en calidad conversacional y cumplimiento de instrucciones.
- No se documenta soporte de tool calling ni function calling específico en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés según la model card.
- No dispone de visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre diseño de recompensas en RL: el modelo sirve como checkpoint de referencia para estudiar cómo distintas formulaciones de reward afectan al equilibrio calidad-restricciones, comparándolo con los otros 15 checkpoints del estudio chatif.
- Evaluación de seguimiento de instrucciones estrictas: útil para probar pipelines que verifican el cumplimiento de restricciones complejas (formato, longitud, vocabulario prohibido) en respuestas generadas, gracias a su entrenamiento específico en IFBench e IFEval.
- Generación de respuestas conversacionales controladas en longitud: la reducción de la longitud mediana de respuesta (de 2.386 a 1.224 caracteres en los prompts Arena+IFBench) lo hace adecuado para escenarios donde se requiere concisión sin perder calidad.
- Baseline en experimentos de alineación: como variante RL sin SFT intermedio, permite aislar el efecto del RL puro frente a pipelines con SFT previo.
- Prototipado de asistentes conversacionales en inglés: con 4.000 millones de parámetros puede desplegarse en hardware moderado para pruebas de concepto de chat con restricciones de formato.
- Evaluación comparativa de jueces automáticos: los prompts Arena+IFBench con restricciones añadidas y las métricas conjuntas con jueces (Qwen3-32B thinking, Mistral-Small-3.2-24B) permiten validar sistemas de evaluación automática.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base Qwen3-4B-Instruct-2507. Todas las generaciones a temperatura 1.0.

| Métrica | Qwen3-4B-Instruct-2507 (base) | chatif-mixrl (multi-task) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | 48,8 / 62,9 |
| IFBench (precisión estricta a nivel de prompt, %) | 30,0 | 39,7 |
| IFEval (precisión estricta a nivel de prompt, %) | 82,9 | 85,2 |
| IHEval alineado / en conflicto (precisión estricta %, con pista) | 73,1 / 17,1 | 68,4 / 19,1 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 24,9 / 29,6 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 60,1 / 72,5 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 1.224 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB para contexto moderado.
- GPU recomendadas: A100-80GB o H100 para despliegue a escala y entrenamiento; para inferencia, GPU con 16 GB o más (RTX 4090, RTX 4080, L40S, A10G).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16, y en GPUs de 8-12 GB si se aplican cuantizaciones (no documentadas oficialmente en la model card).
- Opciones de despliegue: transformers (probado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el repo), endpoints compatibles, y herramientas del ecosistema Qwen3 como llama.cpp u Ollama si se generan cuantizaciones GGUF.
- Advertencia importante de compatibilidad: los archivos de `verl_saved/` escritos con transformers 5.9 hacen que instalaciones de transformers 4.x lean mal el campo `rope_parameters` y caigan silenciosamente a `rope_theta = 10000` cuando el modelo necesita 5.000.000. Deben usarse los archivos de nivel superior salvo que se ejecute transformers ≥ 5.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| chatif-mixrl | 4.022 M | no disponible | Apache-2.0 | Variante RL del estudio chatif; solo inglés; artefacto de investigación |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Apache-2.0 | Modelo base; mejor IHEval en conflicto y mayor longitud de respuesta; disponible en Hugging Face |
| chatif-mixw | 4B (según búsqueda) | no disponible | no disponible | Otro checkpoint del mismo estudio chatif con distinta recompensa; disponible en Hugging Face |
| chatif-mix3 | 4B (según búsqueda) | no disponible | no disponible | Otro checkpoint del estudio; disponible en Hugging Face |

No se dispone de datos de benchmarks de los checkpoints hermanos (mixw, mix3) en la información proporcionada, por lo que la comparación cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: diseñado para estudiar el diseño de recompensas, no para uso en producción sin evaluación adicional.
- Entrenado solo con prompts en inglés de un único turno; el rendimiento en otros idiomas y en conversaciones multi-turno no está garantizado.
- Sin entrenamiento de seguridad adicional más allá del modelo base. Además, el 13,7 % de la porción IF_multi de los prompts de entrenamiento son peticiones dañinas con restricciones adjuntas, y la recompensa no penalizó el cumplimiento; deben tratarse las salidas con cautela.
- Riesgo de alucinación inherente a los modelos de 4.000 millones de parámetros; no se documentan mitigaciones específicas.
- El modelo puede mostrar sesgos heredados del modelo base y de los datos de entrenamiento; no se documentan análisis de sesgo.
- La reducción de longitud de respuesta (de 2.386 a 1.224 caracteres) puede implicar menor detalle en respuestas complejas; la model card advierte que varias recompensas desplazan al modelo principalmente a lo largo del eje de longitud.
- IHEval en conflicto solo mejora ligeramente (17,1 a 19,1) y IHEval alineado empeora (73,1 a 68,4), lo que indica que el manejo de jerarquías de instrucciones sigue siendo limitado.
- Compatibilidad: instalaciones de transformers 4.x pueden cargar mal el parámetro `rope_theta` si se usan los archivos de `verl_saved/`; usar los archivos de nivel superior o transformers ≥ 5.
- Licencia Apache-2.0 permite uso comercial, pero al ser un artefacto de investigación sin garantías de calidad, se recomienda validación exhaustiva antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-mixrl
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código del estudio (privado según la model card): https://github.com/chaeyoon-jang/chatif
- Checkpoint hermano chatif-mixw: https://huggingface.co/yuntokki/chatif-mixw
- Checkpoint hermano chatif-mix3: https://huggingface.co/yuntokki/chatif-mix3/tree/main
- Estadísticas de descargas: https://openmodelstats.com/models/yuntokki/chatif-mixrl
- Endpoint de inferencia en FriendliAI: https://friendli.ai/models/yuntokki/chatif-mixrl
