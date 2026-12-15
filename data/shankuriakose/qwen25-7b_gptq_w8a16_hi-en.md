# shankuriakose/qwen25-7b_gptq_w8a16_hi-en

## Resumen

`shankuriakose/qwen25-7b_gptq_w8a16_hi-en` es una cuantizacion GPTQ en esquema W8A16 (pesos en 8 bits, activaciones en 16 bits) del modelo base `Qwen/Qwen2.5-7B-Instruct`, desarrollada por el usuario shankuriakose. Se trata de un artefacto de investigacion cuyo objetivo es estudiar si la cuantizacion afecta de forma distinta a entradas con code-switching hindi-ingles que a hindi monolingue. La calibracion se realizo con texto general de dominio en una mezcla 50/50 de hindi e ingles.

El modelo conserva la arquitectura Qwen2 y la licencia Apache 2.0 del modelo original, y se distribuye en formato safetensors compatible con transformers y con el motor compressed-tensors. El repositorio ocupa 8,8 GB y esta pensado para cargarse con vLLM o transformers; el autor indica explicitamente que no ha sido ajustado ni evaluado para uso en produccion.

Por su naturaleza de celda de una rejilla experimental, su interes practico es acotado: sirve como referencia para medir el impacto de la cuantizacion W8A16 sobre idiomas de bajos recursos y sobre fenomenos de alternancia de codigo, no como sustituto general del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-7B-Instruct) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-7B-Instruct, no confirmada) |
| Tipos de cuantizacion | GPTQ weight-only W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (calibrado con hindi e ingles 50/50) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Libreria | transformers |
| Modificador de cuantizacion | GPTQModifier (llm-compressor oneshot) |
| Objetivos / ignorados | Linear / `['lm_head']` |
| Muestras de calibracion | 512 x hasta 2048 tokens |
| Condicion de calibracion | `hi_en` (hindi-ingles) |
| Dtype de carga | torch.bfloat16 |
| Tamano del repo | 8,8 GB |

Versiones de librerias declaradas por el autor: python 3.10.22, llmcompressor 0.14.0.1, compressed-tensors 0.19.0, transformers 5.17.0, torch 2.13.0, datasets 5.2.0, accelerate 1.15.0.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de la familia Qwen2. Sobre ese checkpoint se aplica unicamente cuantizacion post-entrenamiento con el modificador `GPTQModifier` de llm-compressor en modo `oneshot`. El esquema es W8A16: los pesos de las capas lineales se cuantizan a 8 bits y las activaciones permanecen en 16 bits, con `lm_head` excluido del proceso de cuantizacion.

La calibracion se realizo con 512 muestras de hasta 2048 tokens cada una, extraidas de texto general de dominio en hindi e ingles a partes iguales (condicion `hi_en`). No se indica el dataset concreto empleado para la calibracion. El checkpoint se carga en `torch.bfloat16`. No se describe ningun proceso de entrenamiento adicional, RLHF, DPO ni ajuste fino: las capacidades del modelo son las heredadas del base Instruct.

## Capacidades

- Generacion de texto conversacional en el estilo del modelo Instruct original.
- Razonamiento y matematicas (heredados de Qwen2.5-7B-Instruct; sin evaluacion especifica en esta cuantizacion).
- Generacion de codigo (heredada del base; sin evaluacion especifica).
- Soporte de tool calling y function calling (heredado del base Instruct; no verificado tras la cuantizacion).
- Capacidades multilingues del base, con enfasis experimental en hindi e ingles y en alternancia de codigo.
- Modo de razonamiento con etiquetas think: no consta en la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre cuantizacion y code-switching: el modelo actua como celda experimental para comparar el rendimiento de W8A16 frente al base FP16/BF16 en entradas hindi-ingles frente a hindi monolingue, que es el proposito declarado del artefacto.
- Evaluacion de degradacion por cuantizacion en idiomas de bajos recursos: permite medir si la calibracion bilingue mitiga la perdida de calidad en hindi respecto a una calibracion solo en ingles.
- Pruebas de pipelines de compresion con llm-compressor y compressed-tensors: sirve como ejemplo reproducible de una receta `oneshot` con GPTQModifier, objetivos Linear e `lm_head` ignorado.
- Validacion de carga en vLLM: el autor incluye un ejemplo minimo de carga con `vllm.LLM(model=...)`, util para comprobar compatibilidad de motores de inferencia con checkpoints W8A16.
- Experimentos academicos de alternancia de codigo en conversacion: el modelo puede generar respuestas en hindi, ingles o mezcla, aunque sin garantias de calidad evaluada.
- Referencia para comparativas de cuantizacion: al compartir base y receta con otras celdas de la misma rejilla, permite aislar el efecto de la condicion de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor no publica cifras y el recuento de parametros del Hub no esta verificado; no se infiere a partir del tamano del repo (8,8 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (ejemplo incluido en la model card), transformers con compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dtype de carga indicado: torch.bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shankuriakose/qwen25-7b_gptq_w8a16_hi-en | no disponible | no disponible | GPTQ W8A16 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct | no disponible en esta ficha | no disponible en esta ficha | BF16 (original) | apache-2.0 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones W8A16 de Qwen2.5-7B-Instruct | no disponible | no disponible | GPTQ W8A16 | apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no esta ajustado ni evaluado para uso en produccion.
- Sin benchmarks publicados: no hay evidencia de calidad tras la cuantizacion ni comparacion con el base.
- Calibracion restringida: 512 muestras de hasta 2048 tokens en hindi-ingles; el comportamiento fuera de ese dominio o en otros idiomas no esta caracterizado.
- Idiomas soportados no declarados en el Hub; la cobertura multilingue es la heredada del base y no esta verificada.
- Riesgo de alucinacion inherente al modelo base Instruct, no cuantificado tras la cuantizacion.
- Contexto maximo no documentado en la model card; no debe asumirse el del base sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio sin descargas ni likes: ausencia de validacion comunitaria.
- Dependencias de versiones muy concretas (transformers 5.17.0, torch 2.13.0, compressed-tensors 0.19.0) que pueden condicionar la compatibilidad con entornos actuales.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_gptq_w8a16_hi-en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
