# Xylolabs/Qwen3-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3-4B-Base-GGUF es una conversión a formato GGUF y cuantización del modelo Qwen/Qwen3-4B-Base, un transformer denso de 4.022.468.096 parámetros (aproximadamente 4.000 millones) desarrollado originalmente por el equipo Qwen (Alibaba). La versión publicada por Xylolabs está pensada para su ejecución con llama.cpp y llama-completion, e incluye pesos cuantizados en formato Q4_K_M que reducen el tamaño a 2,497 GB, permitiendo inferencia local en GPUs de 6 GB o superiores y en Macs con Apple Silicon.

A diferencia de las variantes instruct o chat de la familia Qwen3, este es un modelo base: no está ajustado con instrucciones ni con RLHF, por lo que su uso natural es la continuación de texto a partir de un prefijo, no el diálogo. El repositorio ocupa 2,5 GB, la licencia es Apache 2.0 y los idiomas declarados en los metadatos son inglés y coreano. El modelo original se publicó junto al informe técnico Qwen3 Technical Report (arXiv:2505.09388).

El interés actual de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo base Qwen3 de 4.000 millones en hardware de consumo, con métricas de fidelidad frente a la referencia BF16 (KL y top-1 en WikiText-2) publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, modelo base) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K con Q4_K_M según la model card (contexto nativo del modelo base no disponible en la información proporcionada) |
| Tipos de cuantizacion | GGUF cuantizado; se detalla Q4_K_M (2,497 GB). Otros niveles no disponibles |
| Idiomas soportados | Inglés (en) y coreano (ko) según metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-4B-Base, un transformer denso de aproximadamente 4.020 millones de parámetros. Xylolabs no ha entrenado el modelo desde cero: ha convertido los pesos originales en BF16 a formato GGUF y los ha cuantizado a Q4_K_M, manteniendo la licencia Apache 2.0. No se detallan en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), más allá de la referencia al informe técnico Qwen3 Technical Report.

La innovación destacable de esta publicación es la transparencia en la evaluación de la cuantización: el autor reporta métricas de divergencia KL y precisión top-1 frente a los pesos de referencia BF16 tanto en WikiText-2 como en un conjunto held-out, lo que permite valorar la pérdida de calidad introducida por la cuantización Q4_K_M.

## Capacidades

- Generación de texto mediante continuación de prefijo (modelo base, sin ajuste de instrucciones).
- Razonamiento y generación de código heredados del modelo base Qwen3-4B-Base, aunque sin modo instruct ni plantilla de chat.
- Capacidad multilingüe limitada a inglés y coreano según los metadatos declarados.
- Ejecución local con llama.cpp mediante `llama-completion` en modo no conversacional (`-no-cnv`).
- No se indica soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- No dispone de etiquetas think ni de plantilla de chat, al tratarse de un modelo base.

## Casos de uso

- Continuación de texto y generación de documentos: usar `llama-completion` con un prefijo en `prompt.txt` para completar párrafos, artículos o descripciones técnicas en inglés o coreano, aprovechando que el modelo es base y no requiere plantilla de chat.
- Prototipado de modelos de lenguaje en local: servir como referencia rápida para experimentar con un Qwen3 de 4B en GPUs de 6 GB o Macs Apple Silicon, sin depender de infraestructura en la nube.
- Fine-tuning posterior sobre tareas específicas: al ser un modelo base con licencia Apache 2.0, puede usarse como punto de partida para ajuste supervisado o LoRA en dominios concretos (clasificación, resumen, generación de código) antes de cuantizar de nuevo.
- Evaluación de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16, por lo que es útil como caso de estudio para comparar el impacto de Q4_K_M en tareas de lenguaje.
- Generación de texto en inglés y coreano para aplicaciones bilingües: escenarios como generación de descripciones de producto o textos auxiliares en coreano donde el modelo base ofrece cobertura de ambos idiomas.
- Investigación sobre decodificación y evaluación de modelos base: permite reproducir experimentos de perplejidad, KL y top-1 en WikiText-2 con pesos ligeros y reproducibles en hardware de consumo.
- Despliegue en entornos con recursos limitados: mediante llama.cpp en servidores sin GPU dedicada o con GPU de gama media, con un tamaño de 2,5 GB en disco y contexto de hasta 32K según la model card.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos de referencia BF16 en el propio repositorio:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 2,497 GB | 0,040775 | 90,588% | 0,036195 | 90,882% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para esta versión cuantizada ni para el modelo base de referencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para los pesos en Q4_K_M, más overhead de contexto KV; la model card indica que cabe en GPUs de 6 GB o superiores.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; también Macs con Apple Silicon. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: sí, en GPUs de 6 GB o superiores según la model card.
- Opciones de despliegue: llama.cpp (build concreta enlazada en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), mediante `llama-completion -m Qwen3-4B-Base-Q4_K_M.gguf -f prompt.txt -no-cnv`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Contexto: hasta 32K en Q4_K_M según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-GGUF | 4,02B | Hasta 32K (Q4_K_M) | Apache 2.0 | GGUF | Cuantizacion Q4_K_M de Qwen3-4B-Base, con metricas KL y top-1 |
| Qwen/Qwen3-4B-Base | 4,02B | No disponible en la informacion | Apache 2.0 | Pesos originales (BF16) | Modelo base de referencia; pesos BF16 |
| Otras cuantizaciones GGUF de Qwen3-4B-Base | 4,02B | No disponible | Apache 2.0 | GGUF | El autor menciona "rivals" en BENCHMARKS.md, pero no se detallan en la informacion proporcionada |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de tamaño similar (por ejemplo, familias Llama o Mistral); se indica como no disponible.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para seguir instrucciones ni para mantener conversaciones; requiere prompts de continuación y no incluye plantilla de chat.
- Riesgo de alucinación inherente a los modelos de lenguaje base, especialmente en generación libre sin contexto.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- La cuantización Q4_K_M introduce pérdida de calidad frente a BF16, cuantificada en KL de 0,040775 y top-1 de 90,588% en WikiText-2.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y citar el modelo original Qwen3-4B-Base y su informe técnico.
- No se documentan sesgos específicos en la información proporcionada.
- El contexto de 32K se declara para Q4_K_M en la model card; el contexto nativo del modelo base no se detalla en la información disponible.
- La build de llama.cpp recomendada es una versión concreta; versiones anteriores podrían no ser compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Base
- Informe técnico Qwen3: https://arxiv.org/abs/2505.09388
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-gguf/
- llama.cpp (build referenciada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
