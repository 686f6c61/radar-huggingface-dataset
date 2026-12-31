# positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq

## Resumen

`positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq` es una cuantización GPTQ de 4 bits del modelo base Qwen/Qwen3.5-4B, publicada por Positron AI. No es un modelo nuevo: es un artefacto derivado que conserva la arquitectura, los pesos y la licencia Apache 2.0 del original, reempaquetados para el runtime `tron` de Positron sobre infraestructura FPGA.

Su relevancia es acotada y muy específica. El propio autor indica que el artefacto está optimizado para la ruta de ingest-serving de Positron, donde prima la fidelidad del runtime y el despliegue en FPGA frente a la portabilidad general en GPU. Para inferencia convencional en GPU, la model card recomienda explícitamente comparar con el modelo original y con otros formatos cuantizados antes de desplegar.

La ficha que sigue describe el artefacto tal como está documentado. Los datos de arquitectura, entrenamiento, capacidades y benchmarks del modelo base Qwen3.5-4B no aparecen en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B; la model card no la detalla) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit, grupo de tamaño 64, simétrica, `desc_act` desactivado, `act_group_aware` activado, `static_groups` desactivado, damp percent 0.05 |
| Idiomas soportados | no disponible (la evaluación cubre inglés técnico y científico, chat multiturno, árabe, chino, japonés y español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; formato de cuantización gptq) |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Modelo base | Qwen/Qwen3.5-4B |
| Runtime objetivo | tron |
| Hardware objetivo | FPGA |
| Precisión de pesos | 4-bit |
| Precisión de activaciones | no cuantizada |
| Dataset de calibración | calib-qwen-reasoning-multiturn-2048 |
| Muestras de calibración | 1861 |
| Longitud de secuencia de calibración | 8192 |
| Herramientas | GPTQModel 7.12.2, transformers 5.12.1, torch 2.10.0, CUDA 12.8 |
| Tamaño del repo | 12.9 GB |
| Fecha de publicación | 2026-12-20 |
| Descargas | 112 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento. Lo único documentado es el procedimiento de cuantización: se aplicó GPTQ de 4 bits con grupo de 64 y cuantización simétrica sobre Qwen/Qwen3.5-4B, con `desc_act` desactivado y `act_group_aware` activado. La calibración se realizó sobre 1861 muestras de un dataset llamado `calib-qwen-reasoning-multiturn-2048`, renderizadas con la plantilla de chat y con longitud de secuencia de 8192 tokens.

No se indica el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas del original. La única métrica de calidad publicada es la divergencia KL frente al modelo en bf16, medida sobre los propios pesos en hardware FPGA con el runtime tron.

## Capacidades

- Generación de texto y conversación multiturno, según la evaluación publicada sobre chat multiturno.
- Razonamiento y contenido técnico y científico en inglés, según las categorías de prompt empleadas en la evaluación.
- Generación de código, incluida en los 12 prompts fijos de la evaluación.
- Capacidades multilingües parciales: la evaluación incluye árabe, chino, japonés y español, aunque no se documenta el nivel de competencia en cada idioma.
- El tag del repositorio incluye `image-text-to-text`, lo que sugiere soporte multimodal, pero la model card no lo describe ni lo confirma.
- Soporte de tool calling, function calling y agentes: no disponible.
- Modo de razonamiento o etiquetas think: no disponible en la documentación del artefacto.

## Casos de uso

- Despliegue en infraestructura FPGA de Positron: es el caso de uso para el que el artefacto está explícitamente diseñado, con el runtime tron y la ruta de ingest-serving como destino.
- Evaluación de fidelidad de cuantización: útil para medir la deriva de un build GPTQ 4-bit frente al bf16 original mediante KL divergence y acuerdo top-1, con las métricas ya publicadas como referencia.
- Servicio de chat multiturno en inglés técnico: la calibración se hizo sobre un dataset de razonamiento multiturno y la evaluación cubre chat multiturno, lo que lo hace adecuado para asistentes conversacionales en ese dominio.
- Generación de código en entornos con restricciones de precisión: el modelo base se evalúa en prompts de código y el build reduce el peso a 4 bits, aunque el autor recomienda comparar con otros formatos antes de usar en producción.
- Procesamiento multilingüe ligero: la evaluación cubre árabe, chino, japonés y español, por lo que puede servir para tareas de generación en esos idiomas, sin garantías documentadas de calidad.
- Prototipado y pruebas de integración con transformers: al estar en formato safetensors y librería transformers, permite cargar el artefacto en pipelines estándar para validar comportamiento antes de migrar a FPGA.
- Benchmark interno de cuantización: los datos de calibración y las métricas KL permiten reproducir el procedimiento y comparar futuros builds del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evaluación publicada mide la fidelidad del build cuantizado frente al modelo original en bf16:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente al original (nats por token, menor es mejor) | 0.0322 |
| Divergencia KL percentil 95 (media de los valores por prompt) | 0.142 |
| Acuerdo top-1 de token con el original | 94.2% |

La medición se realizó sobre estos pesos exactos, en hardware FPGA de Positron con el runtime tron, el 2026-12-08. El original en bf16 generó una respuesta greedy a cada uno de 12 prompts fijos que cubren código, inglés técnico y científico, chat multiturno, árabe, chino, japonés y español. El build puntuó los mismos tokens, 12.000 posiciones en total. La KL se calcula como KL(original || este build) sobre el vocabulario completo, promediada dentro de cada prompt y luego entre prompts.

El autor advierte de que estas cifras describen el acuerdo con el modelo original, no la precisión en una tarea, y que dependen del texto: no deben compararse con KL medidas sobre otros textos ni con promedios calculados de otra forma, como los resultados de llama.cpp sobre WikiText.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 12.9 GB, pero el autor advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. El hardware objetivo declarado es FPGA, no GPU.
- Compatibilidad con GPU de consumo: no documentada. El autor indica que para inferencia general en GPU se compare con el modelo original y con otros formatos cuantizados antes de desplegar.
- Opciones de despliegue: runtime tron sobre FPGA de Positron es el destino declarado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq | no disponible | no disponible | GPTQ 4-bit | Apache 2.0 | Hugging Face, 112 descargas |
| Qwen/Qwen3.5-4B (original bf16) | no disponible | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otros builds cuantizados de Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

La comparación con alternativas de la misma categoría no está documentada en la información proporcionada. El único punto de referencia explícito es el modelo base en bf16, frente al cual este build presenta una KL media de 0.0322 y un acuerdo top-1 del 94.2%.

## Limitaciones y advertencias

- El artefacto está optimizado para el runtime tron y hardware FPGA de Positron; no está pensado para portabilidad general en GPU.
- El autor recomienda comparar con el modelo original y con otros formatos cuantizados antes de usar en producción en GPU.
- Las métricas de fidelidad dependen del texto de evaluación y no son comparables con KL medidas sobre otros corpus o con otros promedios.
- La cuantización GPTQ de 4 bits introduce deriva respecto al bf16 original: KL media de 0.0322 y acuerdo top-1 del 94.2%, con un percentil 95 de 0.142.
- No hay benchmarks de tareas publicados, por lo que no se puede evaluar el rendimiento en MMLU, HumanEval, GSM8K u otros.
- La arquitectura, el contexto, los idiomas soportados y los parámetros del modelo base no están documentados en esta ficha.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El tag `image-text-to-text` sugiere capacidades multimodales, pero no están confirmadas en la model card.
- La licencia Apache 2.0 del original se mantiene, pero las restricciones de uso del modelo base siguen aplicando.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.5-4B-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
