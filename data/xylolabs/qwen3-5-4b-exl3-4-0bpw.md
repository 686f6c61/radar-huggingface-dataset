# Xylolabs/Qwen3.5-4B-EXL3-4.0bpw

## Resumen

Xylolabs/Qwen3.5-4B-EXL3-4.0bpw es una cuantización a 4 bits por peso (4.0 bpw) del modelo base Qwen/Qwen3.5-4B, producida por Xylolabs en formato EXL3 compatible con ExLlamaV3 y con la librería exllamav3 de Hugging Face. El objetivo es reducir el peso en disco desde el checkpoint original en BF16 hasta unos 4.01 GB manteniendo la mayor fidelidad posible respecto al modelo original, medida en divergencia KL y coincidencia top-1 sobre ventanas de evaluación.

El checkpoint conserva la plantilla de chat original del modelo base y se publica bajo licencia Apache-2.0, lo que permite su uso comercial sin restricciones adicionales más allá de las obligaciones de atribución. Está pensado para despliegue local o en servidor con TabbyAPI u otros runners basados en ExLlamaV3, no para cuantizaciones estándar tipo GGUF o GPTQ.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo consumo de VRAM para un modelo de la familia Qwen 3.5 con sólo 2.006.412.288 parámetros efectivos declarados en los metadatos del Hub, manteniendo un coste de cuantización medido y documentado por el autor (KL media de 0.0312 y coincidencia top-1 del 92.04% frente a BF16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B); arquitectura detallada no disponible en la información proporcionada |
| Parámetros totales | 2.006.412.288 |
| Parámetros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 4.0 bits por peso (bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, compatible con exllamav3) |

Datos adicionales del repositorio: tamaño del repo 4.0 GB, archivo principal `model.safetensors` de 4.013066 GB, checkpoint base fijado al commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B, librería `exllamav3`, pipeline `text-generation`, tags `exl3`, `exl3-4.0bpw`, `quantized`, `region:us`.

## Arquitectura y entrenamiento

La ficha describe una cuantización, no un entrenamiento desde cero. El modelo subyacente es Qwen/Qwen3.5-4B, del cual no se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineamiento. La arquitectura concreta (transformer denso o variantes híbridas) tampoco se especifica en la model card; sólo se indica la relación `base_model_relation: quantized`.

La innovación técnica destacable es el esquema de cuantización EXL3 a 4.0 bpw, evaluado por el autor con ExLlamaV3 1.7.5 sobre NVIDIA H200 usando 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out. Los resultados publicados son:

| Métrica | Valor |
|---|---|
| Tamaño del archivo | 4.013066 GB |
| WikiText-2 KL | 0.023264272 |
| Chat KL | 0.046714758 |
| Held-out KL | 0.023726211 |
| Mean KL | 0.031235080 |
| Mean top-1 | 92.0377% |

## Capacidades

- Generación de texto en modo conversacional, con la plantilla de chat original del modelo base incluida en el checkpoint.
- Generación de texto autoregresiva estándar (pipeline `text-generation`).
- Soporte de cuantización EXL3 a 4.0 bpw con degradación medida frente a BF16 (KL media 0.0312, top-1 92.04%).
- Despliegue mediante TabbyAPI y otros runners basados en ExLlamaV3.
- Capacidades concretas de razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada para este checkpoint.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: al ocupar aproximadamente 4.01 GB en disco y pesos EXL3 de 4.0 bpw, el modelo cabe en GPUs con 8-12 GB de VRAM, lo que permite ejecutar un asistente conversacional en estaciones de trabajo personales.
- Servidor de chat con TabbyAPI: la model card documenta el flujo de descarga y arranque con `start.sh --model-name Qwen3.5-4B-EXL3-4.0bpw`, por lo que es directamente utilizable como backend de una API compatible con OpenAI en entornos de prototipado.
- Evaluación de fidelidad de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16 sobre WikiText-2, chat y held-out, lo que permite usar el checkpoint como referencia reproducible en estudios de compresión de modelos.
- Experimentación académica con modelos de ~2.000 millones de parámetros: el reducido tamaño de pesos facilita ejecutar barridos de prompts, ablaciones y comparativas en una sola GPU sin necesidad de infraestructura de clúster.
- Integración en pipelines de generación de texto en producción con requisitos de licencia permisiva: al ser Apache-2.0, puede incorporarse a productos comerciales siempre que se cumplan las obligaciones de atribución y se incluya el aviso de licencia.
- Base para ajuste fino ligero (LoRA/QLoRA) sobre el modelo cuantizado o sobre el base: el checkpoint conserva la plantilla de chat, lo que simplifica la reutilización de conversaciones ya formateadas en el base Qwen/Qwen3.5-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sólo reporta métricas de fidelidad de cuantización frente a BF16 con ExLlamaV3 1.7.5 sobre NVIDIA H200:

| Modelo | Archivo | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4.0 bpw | `model.safetensors` | 4.013066 GB | 0.023264272 | 0.046714758 | 0.023726211 | 0.031235080 | 92.0377% |

No se dispone de comparativas con otras cuantizaciones del mismo modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 4.013066 GB; con overhead de contexto y KV cache, se recomienda un mínimo de 8 GB de VRAM para secuencias cortas y 12 GB o más para contextos largos. La longitud de contexto del modelo base no está disponible en la información proporcionada, por lo que el cálculo exacto de KV cache no puede realizarse aquí.
- GPU recomendadas: el autor ha validado el checkpoint con ExLlamaV3 1.7.5 sobre NVIDIA H200. Por tamaño de pesos, también es adecuado para RTX 3090, RTX 4090, RTX 4080 y GPUs con 12-24 GB de VRAM. No hay datos de rendimiento en A100 o H100 en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs con 8-12 GB o más de VRAM, siempre que el runner (ExLlamaV3) soporte el formato EXL3.
- Opciones de despliegue: TabbyAPI (documentado en la model card), ExLlamaV3 y cualquier servidor compatible con `exllamav3`. No se mencionan soporte para llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-EXL3-4.0bpw | 2.006.412.288 (pesos cuantizados a 4.0 bpw, archivo 4.01 GB) | No disponible | KL media 0.0312, top-1 92.04% frente a BF16 (evaluación propia del autor) | Apache-2.0 | Hugging Face, formato EXL3 |
| Qwen/Qwen3.5-4B (base) | ~4B (según el nombre del modelo; el total exacto no está disponible en la información proporcionada) | No disponible | Referencia BF16 | No disponible en la información proporcionada | Hugging Face |
| Otras cuantizaciones de Qwen3.5-4B (GPTQ, AWQ, GGUF) | No disponible | No disponible | No disponible | No disponible | No disponible |

Sólo se dispone de datos del propio checkpoint y de la referencia al modelo base Qwen/Qwen3.5-4B; no hay información en la model card sobre alternativas de la misma categoría.

## Limitaciones y advertencias

- La información proporcionada no detalla sesgos conocidos del modelo base Qwen/Qwen3.5-4B; deben consultarse la model card original y los informes de Qwen para evaluar sesgos sociales, de género o culturales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha publicado una evaluación específica de tasas de alucinación para este checkpoint.
- La cuantización introduce una degradación medible frente a BF16: Mean KL de 0.0312 y coincidencia top-1 del 92.04% en las ventanas evaluadas. En tareas sensibles a precisión (código, matemáticas, extracción estructurada) conviene validar frente al modelo base.
- Contexto e idiomas: la model card no especifica la longitud de contexto soportada ni los idiomas cubiertos; no asumir soporte multilingüe amplio sin validación.
- Licencia: Apache-2.0, permisiva y compatible con uso comercial; se deben cumplir las obligaciones de atribución y conservar `LICENSE` y `NOTICE` (copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- Compatibilidad de formato: los pesos son EXL3, por lo que no son directamente cargables por runners estándar como llama.cpp, Ollama o TGI; el despliegue requiere ExLlamaV3 o TabbyAPI.
- Rendimiento en producción: no se han publicado cifras de latencia ni throughput; deben medirse en el hardware objetivo antes de fijar acuerdos de nivel de servicio.
- El repositorio se creó y actualizó en la fecha indicada en los metadatos (2027-01-01) y no presenta descargas ni likes en el momento de la consulta; el ecosistema de terceros y las integraciones pueden no estar maduradas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- TabbyAPI (runner recomendado): https://github.com/theroyallab/tabbyAPI
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks mencionados en la model card: `BENCHMARKS.md` y `accuracy-by-size.csv` dentro del repositorio de Hugging Face
