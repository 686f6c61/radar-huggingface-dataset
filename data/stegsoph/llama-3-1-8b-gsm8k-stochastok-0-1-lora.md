# stegsoph/llama-3.1-8b-gsm8k-stochastok-0.1-lora

## Resumen

Adaptador LoRA publicado por el usuario `stegsoph` sobre el modelo base `meta-llama/Llama-3.1-8B`. Se trata de un ajuste fino orientado a la resolución de problemas matemáticos de primaria del conjunto GSM8K, entrenado durante 200 pasos de optimizador con tokenizaciones estocásticas StochasTok a un parámetro α = 0,1. El repositorio ocupa aproximadamente 0,1 GB y solo contiene los pesos del adaptador, no el modelo completo.

Su relevancia es experimental: forma parte del material reproducido en el artículo «Stochasticity in Tokenization Improves Robustness» (arXiv:2604.16037), cuyo planteamiento es inyectar aleatoriedad en la segmentación en tokens durante el entrenamiento para mejorar la robustez del modelo frente a variaciones de tokenización. No se trata de un modelo listo para producción, sino de un artefacto de investigación con un propósito acotado.

Las especificaciones del adaptador son mínimas: no se declaran idiomas soportados ni resultados de evaluación en la model card, y el repositorio cuenta con cero descargas y cero valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Llama 3.1 8B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.1 8B soporta 128 000 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga sobre `meta-llama/Llama-3.1-8B`, un transformer decoder-only con 8 000 millones de parámetros y 128 000 tokens de contexto en su versión original. El adaptador se ha entrenado durante 200 pasos de optimizador sobre el conjunto `openai/gsm8k`, aplicando tokenizaciones StochasTok con α = 0,1. La metodología completa se describe en el artículo arXiv:2604.16037, referenciado en los metadatos del repositorio.

La innovación técnica reside en la tokenización estocástica: en lugar de segmentar siempre el texto de la misma forma, el entrenamiento introduce variaciones aleatorias controladas por α en la división en tokens, con el objetivo de que el modelo aprenda representaciones más robustas ante tokenizaciones alternativas. No se dispone de información sobre la composición exacta del dataset, hiperparámetros de LoRA (rango, alpha, módulos objetivo), tasa de aprendizaje ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto condicionada a un formato de prompt concreto: `Question: <problema>\nAnswer:`.
- Resolución de problemas aritméticos de primaria del estilo GSM8K, con la respuesta final precedida de `####`.
- Razonamiento matemático de cadena de pensamiento implícito en el formato de entrenamiento, aunque no se documenta un modo de pensamiento explícito.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni multilingüismo específicas del adaptador.
- El modelo base subyacente (Llama 3.1 8B) aporta generación de texto, código y capacidades multilingües generales, pero el adaptador está especializado en el dominio GSM8K.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el adaptador sobre Llama 3.1 8B para replicar los resultados del artículo arXiv:2604.16037 sobre tokenización estocástica y robustez.
- Evaluación de robustez a tokenización: comparar el rendimiento en GSM8K de este adaptador frente a un LoRA entrenado con tokenización estándar para medir el efecto de StochasTok.
- Estudio de eficiencia de ajuste fino: analizar qué mejora se obtiene con solo 200 pasos de optimizador y un adaptador de ~0,1 GB.
- Base para ajustes posteriores: usar el adaptador como punto de partida para experimentos de fine-tuning en dominios matemáticos más amplios.
- Docencia e investigación sobre PEFT: ejemplo práctico de flujo completo LoRA + safetensors + datasets de Hugging Face para formar a estudiantes en técnicas de ajuste eficiente.
- Validación de pipelines de evaluación matemática: servir de modelo de prueba para pipelines que miden precisión en GSM8K con el formato `####`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión en GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para el modelo base en inferencia: ~16 GB en fp16 (8 000 millones de parámetros), ~8-10 GB en cuantización de 8 bits y ~5-6 GB en cuantización de 4 bits. El adaptador LoRA añade un coste mínimo (~0,1 GB).
- GPU recomendadas para fp16: A100 40 GB, H100, RTX 4090 24 GB. Para cuantización 4 bits cabría en RTX 3090 24 GB o incluso en GPUs de 8 GB con margen limitado para el contexto.
- Cabe en GPU de consumo: sí, en cuantización 4 u 8 bits, con modelos como RTX 4090, RTX 3090 o RTX 4060 Ti 16 GB.
- Opciones de despliegue: vLLM, TGI o llama.cpp para el modelo base; el adaptador se aplica mediante PEFT en el pipeline de vLLM o Transformers. Para llama.cpp, el adaptador debería convertirse previamente a GGUF, y no se documenta ese proceso en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stegsoph/llama-3.1-8b-gsm8k-stochastok-0.1-lora | Adaptador LoRA sobre 8B | No disponible | No publicado | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8B | 128 000 tokens | No disponible en esta ficha | llama3.1 | Hugging Face |
| Adaptadores LoRA convencionales entrenados en GSM8K | Adaptador sobre 7-8B | Según base | No disponible | Según base | Hugging Face |

No se dispone de números de benchmarks publicados para este adaptador ni de comparaciones cuantitativas con otros adaptadores LoRA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se publican métricas de evaluación: no hay evidencia cuantitativa del rendimiento final del adaptador en GSM8K.
- Entrenamiento muy corto (200 pasos): es probable que el ajuste no haya convergido del todo y que la mejora sobre el modelo base sea limitada.
- Formato de prompt rígido: solo se documenta el formato `Question: <problem>\nAnswer:` con la respuesta tras `####`; otros formatos pueden degradar la calidad de salida.
- Dominio estrecho: ajustado únicamente en GSM8K, con matemáticas de primaria; el comportamiento fuera de ese dominio no está caracterizado.
- Idiomas no declarados: la model card no especifica capacidades multilingües del adaptador.
- Riesgo de alucinación heredado del modelo base, no mitigado por este ajuste.
- Restricciones de licencia: licencia llama3.1, que impone condiciones específicas de uso (incluida la política de uso aceptable de Llama). Es necesario revisar los términos antes de un uso comercial.
- No se documentan sesgos conocidos ni limitaciones de seguridad del adaptador.
- Repositorio sin uso: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que valide los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stegsoph/llama-3.1-8b-gsm8k-stochastok-0.1-lora
- Artículo de referencia: https://arxiv.org/abs/2604.16037
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
