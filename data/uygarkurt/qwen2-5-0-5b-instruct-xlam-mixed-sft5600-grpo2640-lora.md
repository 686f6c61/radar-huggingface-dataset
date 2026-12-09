# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo2640-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen/Qwen2.5-0.5B-Instruct en tool calling estructurado. El adaptador se entrena en dos fases: primero con 5.600 actualizaciones de supervised fine-tuning (SFT) y despues con 2.640 actualizaciones de Group Relative Policy Optimization (GRPO), partiendo del adaptador SFT resultante de la primera fase. El objetivo declarado es ensenar al modelo a emitir llamadas a herramientas en formato estructurado y a abstenerse correctamente cuando las herramientas ofrecidas son irrelevantes.

El modelo base es un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5, con licencia Apache 2.0 (aunque la licencia del adaptador no se especifica en la informacion disponible). El adaptador es relevante en el contexto de la investigacion sobre post-entrenamiento eficiente: el autor documenta en un articulo asociado (Research Square, DOI 10.21203/rs.3.rs-11540864/v1) el entrenamiento completo en una GPU de consumo en 2,4 horas, lo que lo convierte en un caso de estudio util para quienes quieren reproducir pipelines de SFT + GRPO en modelos pequenos.

La propuesta es deliberadamente limitada en alcance: no compite en capacidad general, sino que mide el efecto del GRPO sobre la precision de llamadas a herramientas y sobre la calibracion de la abtencion. Los resultados publicados muestran mejoras marginales en exact tool-call accuracy (de 77,61% a 79,23%) y en la tasa de irrelevancia correctamente gestionada (de 49,46% a 56,51%), a costa de un ligero descenso en MMLU (39,42% a 38,97%) y MATH-500 (18,00% a 17,00%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible para el adaptador; el modelo base Qwen2.5-0.5B-Instruct es Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El entrenamiento se realizo con la libreria PEFT y el framework Post-Training Lab del autor. La primera fase consistio en 5.600 actualizaciones de SFT sobre el dataset uygarkurt/xlam-tool-calling-mixed, que combina ejemplos de tool calling con casos de abtencion (herramientas irrelevantes). La segunda fase continuo ese adaptador SFT con 2.640 actualizaciones de GRPO, una variante de RL sin modelo critico que optimiza recompensas relativas dentro de un grupo de muestras.

El tiempo total de entrenamiento fue de 2,4 horas (0,9 h para SFT y 1,5 h para GRPO), excluyendo carga de modelo, preparacion de datos y evaluacion externa. El autor no detalla en la model card la composicion exacta del dataset, el numero de tokens de entrenamiento ni los hiperparametros de GRPO (tamano de grupo, funcion de recompensa, coeficiente KL). La innovacion principal es metodologica: demostrar que un pipeline SFT + GRPO para tool calling cabe en una GPU de consumo y produce mejoras medibles en abtencion y precision de llamadas, aunque con trade-offs en capacidades generales.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato JSON con nombre de funcion y argumentos.
- Abtencion calibrada: el modelo ha sido entrenado explicitamente para no invocar herramientas cuando las ofrecidas no son relevantes.
- Razonamiento multi-turno basico heredado del modelo base Instruct.
- Capacidades limitadas de matematicas y conocimiento general, coherentes con un modelo de 0,5B parametros.
- No se documenta soporte de vision, audio, thinking mode ni capacidades multimodales.
- No se documenta soporte de agentes multi-paso mas alla del tool calling de un solo turno.

## Casos de uso

- Clasificacion de intenciones con enrutamiento a herramientas: el adaptador puede decidir si una consulta de usuario requiere invocar una API concreta o si debe responderse en lenguaje natural, gracias al entrenamiento explicito en relevancia e irrelevancia de herramientas.
- Prototipado de asistentes con function calling en entornos con GPU de consumo: al ser un adaptador LoRA sobre 0,5B, se puede desplegar en una unica GPU consumer para validar flujos de tool calling antes de escalar a modelos mayores.
- Filtrado de consultas en pipelines de atencion al cliente: el modelo puede actuar como primer eslabon que determina si una peticion debe derivarse a una herramienta interna (consulta de pedido, cambio de direccion) o a un agente humano.
- Investigacion sobre post-entrenamiento eficiente: sirve como referencia reproducible para estudiar el efecto de GRPO sobre la calibracion de abtencion en modelos pequenos, con puntos de comparacion SFT vs SFT+GRPO publicados.
- Generacion de datos sinteticos de tool calling: el modelo puede producir ejemplos etiquetados de llamadas a funciones y de abtencion para aumentar datasets de entrenamiento de modelos mayores.
- Evaluacion de robustez de esquemas de herramientas: permite probar como reacciona un modelo pequeno ante esquemas JSON mal definidos o solapados, util para disenar validadores y guardrails en produccion.
- Docencia y demos de RLHF/GRPO: el pipeline completo (SFT + GRPO en 2,4 horas) es adecuado para talleres practicos sobre post-entrenamiento en hardware limitado.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el adaptador SFT inicial y la segunda el adaptador SFT + GRPO final):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 5.600 | 39,42% | 18,00% | 31,24% | 77,61% | 97,46% | 53,04% | 83,33% | 49,46% |
| SFT + GRPO 2.640 | 38,97% | 17,00% | 31,05% | 79,23% | 97,46% | 56,06% | 83,33% | 56,51% |

Notas del autor: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, evaluados sobre un holdout calls-only de 2.287 ejemplos (700 omitidos). BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab, por lo que los agregados son especificos del estudio y no directamente comparables con tablas oficiales de los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 0,5B en fp16 se situa en torno a 1-2 GB, y en cuantizaciones de 4 bits por debajo de 1 GB, aunque estos valores no los confirma el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por el tamano del modelo base; el autor entreno el pipeline completo en una GPU de consumo.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 0,5B parametros.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga con transformers + peft sobre el modelo base; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI, aunque al ser un adaptador estandar podria convertirse a GGUF o fusionarse con el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA SFT/GRPO) | 0,5B | No disponible | Si (especializado) | No disponible | Hugging Face (41 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (segun modelo base) | Parcial (heredado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun modelo base) | Parcial (heredado) | Apache 2.0 | Hugging Face |
| Modelos xLAM de Salesforce | Variable (1B-8B) | No disponible | Si (especializado) | No disponible | Hugging Face |

La comparativa se limita a caracteristicas estructurales porque no hay resultados de benchmarks oficiales comparables en la informacion proporcionada. El adaptador no supera en capacidad general a Qwen2.5-1.5B-Instruct, pero ofrece un punto de partida especializado en tool calling y abtencion con un coste de entrenamiento documentado de 2,4 horas en GPU de consumo.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: capacidad de razonamiento, conocimiento factual y matematicas muy limitadas (MMLU 38,97%, MATH-500 17,00%); no apto para tareas que requieran conocimiento general amplio.
- Solo ingles: el adaptador esta entrenado y evaluado unicamente en ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Licencia del adaptador no disponible: antes de uso comercial es necesario verificar los terminos del repositorio y la licencia Apache 2.0 del modelo base Qwen2.5-0.5B-Instruct.
- Riesgo de alucinacion en argumentos de herramientas: aunque la function-name accuracy es alta (97,46%), la exact tool-call accuracy es del 79,23%, lo que implica que aproximadamente una de cada cinco llamadas contiene errores en los argumentos.
- Abtencion imperfecta: la tasa de irrelevancia correctamente gestionada es del 56,51%, por lo que en cerca de la mitad de los casos con herramientas irrelevantes el modelo podria invocar una herramienta de forma indebida.
- Evaluaciones no estandarizadas: los resultados xLAM, BFCL y de relevancia usan scripts y agregados propios del autor, lo que dificulta la comparacion directa con tablas oficiales.
- Dataset de entrenamiento pequeno y especifico: el rendimiento puede degradarse fuera de la distribucion de uygarkurt/xlam-tool-calling-mixed.
- Sin soporte documentado de agentes multi-paso, vision ni thinking mode.
- Repositorio con 0 likes y 41 descargas: ecosistema de validacion muy limitado; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo2640-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Articulo asociado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
