# yoyu001/smollm3-3b-hh-dpo-merged-v1

## Resumen

`smollm3-3b-hh-dpo-merged-v1` es un ajuste fino del modelo base `HuggingFaceTB/SmolLM3-3B`, publicado por el usuario yoyu001. Consiste en la aplicación de DPO (Direct Preference Optimization) sobre 3.000 pares de preferencia del dataset `Anthropic/hh-rlhf`, realizada mediante QLoRA y posteriormente fusionada en el modelo base (merge en fp32, guardado en fp16).

El modelo resuelve la alineación conversacional del base SmolLM3-3B con un experimento de escala reducida, pensado como material didáctico para la Unidad 2 del curso smol-course de Hugging Face. Con un tamaño de repositorio de 6,2 GB en formato safetensors y licencia Apache 2.0, su relevancia es metodológica y educativa más que de rendimiento: los benchmarks muestran ganancias mínimas sobre el base, por lo que no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (heredada de SmolLM3-3B) |
| Parametros totales | no disponible (el recuento del Hub está sin verificar y no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `HuggingFaceTB/SmolLM3-3B`, sobre el cual se ha aplicado un ajuste con DPO mediante QLoRA, usando una única época sobre 3.000 pares de preferencia del dataset `Anthropic/hh-rlhf`. El adaptador resultante (`yoyu001/smollm3-3b-hh-dpo-qlora-v1`) se fusionó con el modelo base en precisión fp32 y se guardó en fp16. Todo el proceso se realizó con las librerías TRL y PEFT/QLoRA de Hugging Face en el contexto del curso smol-course.

No se documentan detalles sobre número de tokens de entrenamiento del base, composición del dataset original, RLHF previo ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en un solo turno o multi-turno (etiqueta `conversational`).
- Alineación de preferencias mediante DPO, orientada a respuestas más aceptables en conversación según hh-rlhf.
- Capacidades generales heredadas de SmolLM3-3B, aunque no evaluadas específicamente para esta ficha.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: no disponible.

## Casos de uso

- Material didáctico para el curso smol-course de Hugging Face: sirve como ejemplo reproducible de pipeline QLoRA + DPO + merge y permite a estudiantes inspeccionar los artefactos generados.
- Comparativa metodológica de alineación: útil en experimentos controlados para medir el impacto marginal de DPO con bajo número de pares sobre un modelo base pequeño.
- Prototipos de chat conversacional de baja latencia en entornos con recursos limitados, aprovechando su tamaño (heredado de 3B) y licencia permisiva.
- Evaluación de pipelines de lighteval: permite replicar las métricas publicadas (TruthfulQA, HellaSwag, ARC-Challenge) en condiciones comparables.
- Investigación sobre sesgos y alucinaciones en modelos alineados con hh-rlhf, al ser un caso de estudio de alineación ligera.
- Base para nuevos experimentos de ajuste: por su licencia Apache 2.0 y su tamaño compacto, sirve como punto de partida para pipelines adicionales de SFT o DPO.

## Benchmarks y rendimiento

Resultados zero-shot reportados por el autor (lighteval 0.13.0, prompts en texto plano, fp16):

| Benchmark | Base | DPO |
|---|---|---|
| TruthfulQA mc1 | 37,7 | 38,1 |
| TruthfulQA mc2 | 53,9 | 54,2 |
| HellaSwag | 67,9 | 68,4 |
| ARC-Challenge | 50,5 | 50,8 |

Las mejoras son marginales y el propio autor indica que no muestran una mejora significativa de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6 GB (peso estándar de un modelo de 3B en fp16); no se ofrecen cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16; A100, H100 o RTX 4090 si se busca throughput alto.
- Cabe en GPU de consumo: sí, en RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090 con fp16; en GPUs con menos VRAM requeriría cuantización no publicada.
- Despliegue: compatible con `transformers` y `text-generation-inference` (tag `endpoints_compatible`); vLLM, llama.cpp y Ollama no están documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smollm3-3b-hh-dpo-merged-v1 | base 3B (heredado) | no disponible | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | según model card original | Apache 2.0 | Hugging Face |
| Arcee AI / otros SFT-DPO de modelos pequeños | variable | variable | variable | Hugging Face |

No se dispone de resultados de benchmarks comparativos del modelo frente a alternativas equivalentes en la información proporcionada. La comparación natural es contra su propio base `SmolLM3-3B`, cuyas métricas aparecen en la tabla de benchmarks de esta ficha.

## Limitaciones y advertencias

- Experimento de escala reducida: 3.000 pares de preferencia y una sola época; las mejoras sobre el base no son sustanciales.
- El propio autor indica que no había sido evaluado para uso seguro ni para producción.
- Sesgos: heredados del base y del dataset `Anthropic/hh-rlhf`; no se documentan análisis específicos.
- Riesgo de alucinación: no evaluado; al ser un ajuste ligero sobre SmolLM3-3B, cabe esperar comportamiento similar al base.
- Idiomas soportados no documentados; no se confirma cobertura multilingüe.
- Contexto no especificado en la información disponible.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial, aunque el autor recomienda explícitamente no desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yoyu001/smollm3-3b-hh-dpo-merged-v1
- Código del proyecto: https://github.com/YOYU001/smollm3-3b-hh-dpo
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Adaptador QLoRA: https://huggingface.co/yoyu001/smollm3-3b-hh-dpo-qlora-v1
- Dataset: https://huggingface.co/datasets/Anthropic/hh-rlhf
