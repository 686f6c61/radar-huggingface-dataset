# positron-ai/Qwen_Qwen3.5-27B-ingest-best-gptq

## Resumen

`positron-ai/Qwen_Qwen3.5-27B-ingest-best-gptq` es una compilación cuantizada en 4 bits mediante GPTQ del modelo base `Qwen/Qwen3.5-27B`, publicada por Positron AI. No es un modelo entrenado desde cero, sino un artefacto de despliegue derivado: el modelo original se ha comprimido a 4 bits con el objetivo de ejecutarse en la infraestructura de serving sobre FPGA de Positron, mediante su runtime propietario `tron`.

El artefacto está pensado para la ruta de ingestión y serving de Positron, donde se prioriza la fidelidad del runtime y la desplegabilidad en FPGA por encima de la portabilidad general a GPU. La model card advierte explícitamente de que, para inferencia general en GPU, conviene comparar con el modelo original y con otros formatos cuantizados antes de desplegar.

La relevancia de esta ficha es acotada: se trata de un build especializado, con 67 descargas y sin likes en el momento de la consulta, cuya utilidad principal es servir como referencia de cuantización GPTQ 4-bit de Qwen3.5-27B y como ejemplo de evaluación de fidelidad frente al modelo bf16 original mediante divergencia KL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la información proporcionada; el modelo base es Qwen/Qwen3.5-27B) |
| Parámetros totales | no disponible (el nombre del modelo base indica 27B, pero no se confirma en la información proporcionada) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ 4-bit, group size 64, simétrica, `desc_act` desactivado, damp percent 0.05, activaciones sin cuantizar |
| Idiomas soportados | no disponible (la evaluación de fidelidad cubre inglés técnico y científico, chat multi-turno, árabe, chino, japonés y español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers), formato de cuantización GPTQ |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. El único dato estructural disponible es que el pipeline declarado es `text-generation` y que la etiqueta de pipeline en Hugging Face es `image-text-to-text`, lo que sugiere capacidades multimodales en el modelo base, aunque no se detalla su alcance.

La innovación técnica documentada de este artefacto es el proceso de cuantización: GPTQ 4-bit con group size 64, cuantización simétrica, `desc_act` desactivado y damp percent 0.05, calibrado con un conjunto mixto de dominio universal de 512 muestras y longitud de secuencia 8192. El toolchain empleado fue GPTQModel 7.3.4, transformers 5.11.0, torch 2.9.1 y CUDA 12.8. El artefacto está dirigido al runtime `tron` sobre hardware FPGA de Positron, con fecha de release 2026-10-26.

## Capacidades

- Generación de texto conversacional y de tipo chat, según el pipeline declarado (`text-generation`, `conversational`).
- Procesamiento de imagen y texto, según la etiqueta de pipeline `image-text-to-text` del modelo base; el alcance exacto no está documentado.
- Cobertura multilingüe parcial evidenciada en la evaluación de fidelidad: inglés técnico y científico, chat multi-turno, árabe, chino, japonés y español.
- Capacidad de razonamiento y código inferida del conjunto de prompts de evaluación (código, inglés técnico y científico), aunque no se publican resultados de tareas concretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think), visión, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Serving de Qwen3.5-27B en infraestructura FPGA de Positron: el artefacto está optimizado para la ruta de ingestión y serving de Positron con el runtime `tron`, por lo que su uso principal es desplegar el modelo en esa plataforma con un footprint de pesos reducido a 4 bits.
- Evaluación de fidelidad de cuantización: el build publica métricas de divergencia KL frente al modelo bf16 original (KL media 0.0197 nats por token, percentil 95 de 0.101, acuerdo top-1 del 96.2% sobre 12.000 posiciones), lo que permite usarlo como referencia para validar pipelines de cuantización GPTQ.
- Despliegue con restricciones de memoria: al estar cuantizado a 4 bits con group size 64, reduce el espacio de pesos respecto al bf16 y puede encajar en entornos con presupuesto de memoria ajustado, siempre que el runtime soporte el formato GPTQ.
- Procesamiento multimodal de imagen y texto: la etiqueta `image-text-to-text` del modelo base habilita escenarios de descripción de imágenes o preguntas sobre imágenes, aunque el artefacto no documenta evaluación específica en estas tareas.
- Chat multi-turno multilingüe: la evaluación cubre conversaciones multi-turno y varios idiomas (árabe, chino, japonés, español), lo que respalda su uso en asistentes conversacionales con cobertura lingüística amplia.
- Generación de código y texto técnico: los prompts de evaluación incluyen código e inglés técnico y científico, por lo que el modelo es apto para asistencia de programación y redacción técnica, sujeto a la fidelidad del 96.2% en top-1 frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evaluación publicada mide fidelidad frente al modelo bf16 original:

| Métrica | Este build |
|---|---|
| Divergencia KL media respecto al original (nats por token, menor es mejor) | 0.0197 |
| Percentil 95 de divergencia KL (media de los valores por prompt) | 0.101 |
| Acuerdo top-1 de token con el original | 96,2 % |

La medición se realizó sobre los pesos exactos de este artefacto, en hardware FPGA de Positron con el runtime `tron`, el 2026-12-07. El modelo original en bf16 generó una respuesta greedy a cada uno de 12 prompts fijos que cubren código, inglés técnico y científico, chat multi-turno, árabe, chino, japonés y español; este build puntuó los mismos tokens, 12.000 posiciones en total. La divergencia KL es KL(original || este build) sobre el vocabulario completo, promediada dentro de cada prompt y después entre prompts. La propia model card advierte de que estas cifras describen el acuerdo con el modelo original, no la precisión en una tarea, y no deben compararse con KL medida sobre otros textos o promediada de otra forma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La información proporcionada no incluye el tamaño real de los pesos ni una estimación de VRAM; además, el recuento de parámetros está marcado como no verificado y se indica explícitamente que no debe inferirse tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible. El artefacto está dirigido a hardware FPGA de Positron con el runtime `tron`, no a GPU genéricas.
- Compatibilidad con GPU consumer: no disponible; la model card recomienda comparar con el modelo original y otros formatos cuantizados antes de desplegar en GPU.
- Opciones de despliegue: runtime `tron` sobre FPGA de Positron (objetivo principal); para GPU, la librería declarada es `transformers` con pesos safetensors en formato GPTQ. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3.5-27B-ingest-best-gptq | no disponible (base 27B según nombre) | no disponible | KL 0.0197, top-1 96,2 % frente al bf16 | Apache 2.0 | Hugging Face, 67 descargas |
| Qwen/Qwen3.5-27B (original bf16) | no disponible (base 27B según nombre) | no disponible | Referencia de fidelidad | Apache 2.0 | Hugging Face |
| Otros builds cuantizados de Qwen3.5-27B | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada solo permite comparar este build con su modelo base en términos de fidelidad de cuantización.

## Limitaciones y advertencias

- Artefacto especializado: está optimizado para el runtime `tron` sobre FPGA de Positron; la model card recomienda explícitamente comparar con el modelo original y otros formatos cuantizados antes de usarlo en inferencia general en GPU.
- Las métricas de fidelidad (KL 0.0197, top-1 96,2 %) miden acuerdo con el modelo original, no precisión en tareas; dependen del texto evaluado y no son comparables con mediciones de KL sobre otros corpus o con otros promedios.
- Pérdida de fidelidad inherente a la cuantización 4-bit: un 3,8 % de desacuerdo top-1 y un percentil 95 de KL de 0.101 implican que una fracción no trivial de tokens diverge del modelo bf16.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; aplican las limitaciones del modelo base.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; la evaluación multilingüe cubre árabe, chino, japonés y español, pero no se detalla la calidad por idioma.
- Restricciones de licencia: Apache 2.0, con la indicación de que las restricciones de uso y licencia del modelo original siguen aplicando.
- Estado del artefacto: 67 descargas y 0 likes en el momento de la consulta; el recuento de parámetros está marcado como no verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El tamaño del repositorio es de 59,1 GB, dato relevante para planificar el almacenamiento y la descarga del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.5-27B-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
