# Xylolabs/Qwen3.5-0.8B-EXL3-6.0bpw

## Resumen

Xylolabs/Qwen3.5-0.8B-EXL3-6.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo Qwen/Qwen3.5-0.8B, publicada por Xylolabs Inc. El modelo original es un modelo de generación de texto y conversación de 604,2 millones de parámetros desarrollado por Qwen, convertido aquí a pesos de 6,0 bits por peso (bpw) mediante las herramientas de cuantización de ExLlamaV3.

El checkpoint está pensado para ejecutarse con el backend ExLlamaV3, específicamente en TabbyAPI, y ocupa 1,2086 GB en `model.safetensors`, lo que reduce aproximadamente a la mitad el espacio del modelo base en BF16 y facilita su despliegue en GPU de gama media o consumer. La model card indica que las capas de visión elegibles usan 6 bpw, lo que sugiere que el modelo base incorpora componentes multimodales.

Su relevancia radica en que permite ejecutar un modelo de ~0,6B con buena fidelidad respecto a BF16 (KL media de 0,0028 y 96,89 % de acuerdo top-1 en los benchmarks del autor) en entornos con VRAM limitada, manteniendo la licencia Apache-2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; cuantizado en formato EXL3 de ExLlamaV3) |
| Parametros totales | 604.223.040 (metadatos del Hub) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6,0 bits por peso (EXL3); capas de visión elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el conjunto de datos de entrenamiento, el número de tokens vistos ni si el modelo base recibió fases de RLHF o DPO. Los metadatos indican que el modelo base es Qwen/Qwen3.5-0.8B (revisión `2fc0636471`), del que este checkpoint es una conversión cuantizada (`base_model_relation: quantized`).

La innovación técnica destacable es la cuantización EXL3 a 6,0 bpw usando ExLlamaV3 1.7.5, con evaluación en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out. El checkpoint resultante tiene 1,2086 GB frente al tamaño de BF16 del modelo base.

## Capacidades

- Generación de texto condicionada por prompt (pipeline `text-generation`).
- Conversación multi-turno (etiqueta `conversational`).
- Potencial multimodal en el modelo base: la model card menciona capas de visión cuantizadas a 6 bpw, aunque no se detalla el alcance ni las tareas visuales soportadas.
- Capacidades de razonamiento, código, matemáticas, tool calling y agentes: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modos especiales (thinking, audio, etc.): no disponibles.

## Casos de uso

- Despliegue local en GPU consumer: el checkpoint de 1,2 GB cabe en GPUs con 8 GB de VRAM o menos, permitiendo ejecutar un Qwen3.5-0.8B cuantizado vía TabbyAPI en estaciones de trabajo o portátiles con GPU.
- Backend de generación en prototipos: usar ExLlamaV3 en servidores con una sola GPU para servir peticiones de texto a baja latencia en entornos de desarrollo o pruebas internas.
- Chat conversacional ligero: la etiqueta `conversational` y el caso de uso de chat permiten integrar el modelo en asistentes de texto con requisitos mínimos de memoria.
- Servidor de API compatible con OpenAI: TabbyAPI expone una API compatible con OpenAI, por lo que este checkpoint puede sustituir a un modelo mayor en endpoints de pruebas end-to-end de aplicaciones cliente.
- Evaluación de cuantizaciones EXL3: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para comparar la fidelidad de distintas cuantizaciones antes de adoptar un checkpoint en producción.
- Experimentación en investigación: como checkpoint de ~0,6B con fidelidad medida frente a BF16 (KL media 0,0028, top-1 96,89 %), resulta adecuado para experimentos rápidos de prompting o ajuste ligero donde el coste de cómputo es crítico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del archivo | 1,208602 GB |
| WikiText-2 KL (vs BF16) | 0,002041837 |
| Chat KL (vs BF16) | 0,003327366 |
| Held-out KL (vs BF16) | 0,003086196 |
| Mean KL | 0,002818466 |
| Mean top-1 | 96,8913 % |

Medido con ExLlamaV3 1.7.5 en NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 1,2086 GB; con overhead de KV cache y activaciones, cabe cómodamente en GPUs con 4-8 GB de VRAM en función del contexto configurado.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de ExLlamaV3, desde consumer (RTX 3060/4070/4090) hasta datacenter (A100, H200, usada por el autor para la evaluación).
- Cabe en consumer GPU: sí, en tarjetas con 4-8 GB de VRAM (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 12 GB, etc.).
- Opciones de despliegue: TabbyAPI (recomendado por el autor), ExLlamaV3; no se documentan builds GGUF ni compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-EXL3-6.0bpw | 604 M | no disponible | Mean top-1 96,89 % vs BF16 (KL 0,0028) | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (BF16) | ~604 M | no disponible | baseline de referencia | Apache-2.0 |
| Otras cuantizaciones de Qwen3.5-0.8B | ~604 M | no disponible | no disponible | depende del autor |

## Limitaciones y advertencias

- Es una cuantización: introduce degradación respecto a BF16 (KL medio de 0,0028 y 96,89 % de acuerdo top-1), que puede ser más notable en tareas sensibles al detalle, como código o matemáticas.
- Requiere ExLlamaV3/TabbyAPI; no es directamente utilizable en runtimes basados en GGUF (llama.cpp, Ollama) ni en vLLM.
- Al ser un modelo de ~0,6B, su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor tamaño, con mayor riesgo de alucinación en dominios especializados.
- Idiomas soportados y longitud de contexto no documentados; no se debe asumir cobertura multilingüe amplia.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- El modelo base está identificado en la revisión `2fc0636471`; cambios en el modelo base no se propagan a este checkpoint.
- El checkpoint no ha recibido descargas ni likes en el Hub en el momento de la consulta; el autor (Xylolabs Inc.) no tiene historial documentado en la información disponible.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.5-0.8B-EXL3-6.0bpw](https://huggingface.co/Xylolabs/Qwen3.5-0.8B-EXL3-6.0bpw)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17)
- [TabbyAPI](https://github.com/theroyallab/tabbyAPI)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
