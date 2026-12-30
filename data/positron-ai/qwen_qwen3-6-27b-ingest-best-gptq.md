# positron-ai/Qwen_Qwen3.6-27B-ingest-best-gptq

## Resumen
`positron-ai/Qwen_Qwen3.6-27B-ingest-best-gptq` es una cuantización GPTQ de 4 bits del modelo Qwen/Qwen3.6-27B, publicada por Positron AI el 27 de octubre de 2026 y actualizada el 30 de diciembre de 2026. El problema que resuelve es el despliegue en GPU de un modelo de 27.000 millones de parámetros con menor requisito de memoria (repo de 46,4 GB, etiqueta `4-bit`), manteniendo una alta fidelidad respecto al bf16 original: 0,0317 nats/token de divergencia KL media, 0,168 en el percentil 95 y 96,0 % de acuerdo top-1 en 12.200 posiciones evaluadas.

La model card no describe arquitectura, contexto ni datos de entrenamiento del modelo base; estos datos se marcan como "no disponible" en la ficha. Los tags de Hugging Face incluyen `qwen3_5`, `image-text-to-text` y `text-generation`, y el pipeline declarado es `text-generation`. El artefacto usa la librería `transformers`, pesos en `safetensors`, licencia Apache 2.0 y cuantización simétrica de pesos de 4 bits con group size 64 y `desc_act` desactivado, calibrada con 512 muestras de un conjunto mixto multilingüe (árabe, chino, japonés, español e inglés) a longitud 8192.

Su relevancia práctica es que permite ejecutar Qwen3.6-27B en GPUs con menos memoria que el modelo bf16, a costa de una pequeña pérdida de fidelidad medida de forma explícita por el autor. Los enlaces encontrados en la búsqueda web no guardan relación con el modelo y se omiten.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tags: `qwen3_5`, `image-text-to-text`; pipeline `text-generation`) |
| Parámetros totales | 27B (según el nombre del repo; recuento sin verificar) |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (longitud de calibración: 8192 tokens) |
| Tipos de cuantización | GPTQ, 4 bits, group size 64, simétrica, `desc_act` desactivado, damp 0,05; activaciones sin cuantizar |
| Idiomas soportados | no disponibles en metadatos; la evaluación cubre inglés, árabe, chino, japonés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (GPTQ); librería `transformers` |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura del modelo base Qwen/Qwen3.6-27B en los datos proporcionados: ni tipo de transformer, ni número de tokens de entrenamiento, ni si hubo RLHF, DPO o instrucciones. Los tags de Hugging Face indican la familia `qwen3_5` y la capacidad `image-text-to-text`, lo que sugiere un modelo multimodal de entrada imagen-texto, pero la model card no lo detalla y no se puede confirmar.

Sobre el proceso de cuantización sí hay datos: Positron AI aplicó GPTQ con GPTQModel 7.6.0, transformers 5.15.0, torch 2.9.1 y CUDA 12.8. Se usaron 512 muestras de calibración de un conjunto mixto multisdominio a longitud 8192, pesos de 4 bits en grupos de 64 de forma simétrica y sin `desc_act`, y activaciones sin cuantizar. La evaluación de fidelidad se realizó en hardware FPGA de Positron con el runtime `tron` el 12 de diciembre de 2026, comparando 13 prompts fijos (código, inglés técnico y científico, chat multiturno, uso de herramientas, árabe, chino, japonés y español) y 12.200 posiciones de tokens greedy.

## Capacidades
- Generación de texto y conversación multiturno (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Posible soporte de entrada imagen-texto por la etiqueta `image-text-to-text`; no documentado en la model card (a confirmar).
- Uso de herramientas y llamadas a funciones: la evaluación incluye prompts de "tool use", aunque no se especifica el soporte formal de function calling.
- Capacidades multilingües: los prompts de evaluación incluyen árabe, chino, japonés y español, además de inglés.
- Etiqueta `endpoints_compatible`, que indica compatibilidad con los endpoints gestionados de Hugging Face.
- No se documentan capacidades de razonamiento con etiquetas think, visión, audio, ni modos especiales.

## Casos de uso
- Despliegue en GPU con VRAM limitada: usar esta versión GPTQ 4-bit en lugar del bf16 de 27B reduce la memoria de pesos y permite servirlo en una GPU de 24 GB o similar con una pérdida de fidelidad medida (KL 0,0317). Es apropiado cuando el presupuesto de memoria es la restricción principal.
- Chat multilingüe: la evaluación cubre árabe, chino, japonés y español, por lo que el modelo es una opción para asistentes conversacionales con usuarios en varios idiomas, verificando calidad por idioma antes de producción.
- Asistentes con uso de herramientas: la evaluación incluye prompts de tool use; sirve para prototipar agentes que llaman a APIs, siempre que se valide el formato de function calling del modelo base.
- Generación de código en pipelines de desarrollo: los prompts de evaluación incluyen código; puede integrarse en asistentes de IDE o revisiones automáticas, con pruebas de calidad sobre el código generado.
- Investigación sobre cuantización: el artefacto publica métricas KL y acuerdo top-1, por lo que es útil como referencia para comparar GPTQ 4-bit con otras cuantizaciones del mismo modelo base.
- Inferencia en hardware especializado: el autor validó el artefacto en FPGA de Positron con el runtime `tron`, por lo que encaja en despliegues compatibles con ese runtime.
- Evaluación de modelos: la build puede usarse para probar fidelidad respecto al bf16 en tareas propias antes de adoptarla.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Solo hay métricas de fidelidad respecto al modelo bf16 original:

| Métrica | Esta build | Descripción |
|---|---|---|
| Divergencia KL media vs. original (nats/token, menor mejor) | 0,0317 | KL(original \|\| build) sobre vocabulario completo, media por prompt y entre prompts |
| Divergencia KL percentil 95 | 0,168 | Media de los valores por prompt |
| Acuerdo top-1 con el original | 96,0 % | Sobre 12.200 posiciones greedy en 13 prompts |

El autor advierte que estas cifras miden acuerdo con el original, no precisión en tareas, y no son comparables con mediciones de KL en otros textos o promediadas de otra forma (como resultados de llama.cpp en WikiText).

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; el repo ocupa 46,4 GB. El aviso del recuento de parámetros indica no inferir tamaño de pesos ni VRAM a partir de él. Con cuantización de 4 bits y 27B de parámetros, la memoria de pesos teórica ronda los 13-15 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponibles. La única plataforma documentada es el hardware FPGA de Positron con el runtime `tron`.
- Compatibilidad con GPU de consumo: no confirmada; en principio una GPU de 24 GB podría ser suficiente con 4 bits, pero debe verificarse.
- Opciones de despliegue: la librería declarada es `transformers` (GPTQ); el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3.6-27B-ingest-best-gptq | 27B (recuento sin verificar) | no disponible | GPTQ 4-bit | Apache 2.0 | Hugging Face (56 descargas, 0 likes) |
| Qwen/Qwen3.6-27B (original bf16) | 27B (recuento sin verificar) | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.6-27B | 27B | no disponible | GGUF/AWQ/etc. (no documentado) | Apache 2.0 (heredada) | No documentadas en la información disponible |

La comparación con otras cuantizaciones del mismo base no se puede realizar con datos: solo se dispone de las métricas de fidelidad de esta build frente al original. No se dispone de modelos comparables de otros autores en los datos proporcionados.

## Limitaciones y advertencias
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas; hay que asumir los del modelo base Qwen/Qwen3.6-27B, no detallados aquí.
- Las métricas KL dependen del texto de evaluación y no son comparables con otras mediciones; no indican precisión en tareas.
- La cuantización de 4 bits introduce degradación: 96 % de acuerdo top-1 implica que alrededor de 1 de cada 25 tokens puede diferir del original; conviene validar tareas sensibles.
- Licencia Apache 2.0, pero el autor indica que las restricciones de uso del modelo original siguen aplicando; hay que revisar la licencia de Qwen/Qwen3.6-27B antes de uso comercial.
- No se documenta la arquitectura ni el contexto del modelo base; la etiqueta `image-text-to-text` sugiere capacidades multimodales no confirmadas.
- El soporte de tool calling y agentes no está confirmado formalmente; solo aparece en prompts de evaluación.
- Descargas muy bajas (56) y 0 likes: poca validación de la comunidad.
- La fidelidad se midió en FPGA de Positron con el runtime `tron`; el comportamiento en otras GPU con GPTQ estándar no está documentado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.6-27B-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-27B/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios ni demos en la búsqueda web (los resultados devueltos tratan sobre mercados NFT y no guardan relación con el modelo).
