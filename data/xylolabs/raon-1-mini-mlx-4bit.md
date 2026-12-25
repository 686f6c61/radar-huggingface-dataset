# Xylolabs/Raon-1-mini-MLX-4bit

## Resumen

Raon-1-mini-MLX-4bit es una cuantización en 4 bits para MLX del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs. Se trata de un modelo de generación de texto con arquitectura Mixture of Experts (MoE) convertido al formato MLX para ejecutarse de forma nativa en el ecosistema de Apple Silicon mediante la librería mlx-lm. El modelo base es obra de KRAFTON y esta versión cuantizada la distribuye Xylolabs con licencia Apache 2.0.

La relevancia de esta versión reside en que reduce el peso del repositorio a 19,9 GB en pesos de 4 bits, lo que permite ejecutar un modelo MoE de gran tamaño en equipos con memoria unificada de Apple (Mac con chip M-series) sin necesidad de GPU dedicada. Según la model card, el modelo "piensa" por defecto gracias a etiquetas think, y se puede desactivar ese razonamiento mediante configuración de la plantilla de chat.

La ficha se centra en los datos disponibles en la información proporcionada: cuantización MLX 4-bit, idiomas coreano e inglés, licencia Apache 2.0 y métricas de fidelidad frente a los pesos MXFP8 de referencia. No se han publicado detalles de arquitectura interna, número de parámetros ni contexto en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según etiqueta del repositorio; detalles internos no disponibles |
| Parámetros totales | No disponible (el autor advierte que el recuento de parámetros no es fiable y no debe usarse para inferir tamaño) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX); existe también una versión MLX 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), librería `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de KRAFTON/Raon-1-mini y está etiquetado como MoE (Mixture of Experts). No se detallan en la ficha el número de expertos, la dimensión de los mismos, el número de capas ni la longitud de contexto. El proceso de conversión realizado por Xylolabs transforma los pesos originales MXFP8 a una cuantización MLX de 4 bits; el archivo de definición del modelo (`raon_mlx_model.py`) es de KRAFTON y se conservan los avisos en el archivo `NOTICE`.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá del modo de razonamiento activado por defecto mediante etiquetas think, que puede desactivarse con `enable_thinking: false` en la plantilla de chat. La fidelidad de la cuantización se evalúa mediante divergencia KL frente a los pesos MXFP8 de referencia dequantizados a BF16, con resultados Reportados más abajo.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo de razonamiento activado por defecto mediante etiquetas think; puede desactivarse para respuestas directas.
- Soporte de chat multi-turno mediante plantilla de chat en `mlx-lm`.
- Ejecución nativa en Apple Silicon a través de MLX y `mlx-lm`.
- Cuantización 4-bit que reduce el peso a 19,9 GB.
- Capacidades de agente: la model card incluye una plantilla de prompt para que agentes de programación ejecuten el modelo en `mlx-lm`.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en equipos Apple Silicon con memoria unificada suficiente, ofreciendo un chat privado sin conexión a la nube con un peso de 19,9 GB en 4 bits.
- Generación de texto en coreano e inglés: adecuado para aplicaciones bilingües ko/en, como atención al cliente o generación de contenidos, aprovechando el soporte declarado de ambos idiomas.
- Razonamiento con modo think en local: para tareas que requieren cadena de razonamiento, se puede mantener el modo por defecto; para respuestas rápidas y directas, se desactiva con `enable_thinking: false`.
- Integración en pipelines de agentes de código: la model card propone un prompt para que un agente de programación ejecute el modelo en `mlx-lm`, lo que permite automatizar pruebas y generación de código en entornos de desarrollo locales.
- Prototipado e investigación de modelos MoE cuantizados: útil para estudiar el impacto de la cuantización 4-bit en la fidelidad de un MoE comparando las métricas KL y top-1 frente a la versión 8-bit del mismo autor.
- Despliegue sin GPU dedicada: al estar en formato MLX, se puede servir en portátiles y equipos de sobremesa Apple sin CUDA, reduciendo costes de infraestructura para demo y uso personal.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 en WikiText-2, Chat y Held-out permiten comparar esta versión 4-bit con la 8-bit y justificar la elección según el equilibrio tamaño/fidelidad.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización: divergencia KL y top-1 frente a los pesos MXFP8 de referencia dequantizados a BF16. No se proporcionan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 19,90 GB | 0,044341 | 91,51 % | 0,014744 | 94,24 % | 0,013776 | 93,90 % |
| Xylolabs MLX 8-bit | 30,599 GB | 0,009532 | 95,420 % | 0,004958 | 96,550 % | 0,003637 | 96,470 % |

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,9 GB de pesos en 4 bits; se requiere memoria adicional para KV cache y activaciones, no cuantificada en la información disponible. En Apple Silicon con memoria unificada se recomienda disponer de margen por encima de los 20 GB (por ejemplo, equipos de 24 GB o 32 GB).
- GPU recomendadas: entorno Apple Silicon (chips M-series) por el uso de MLX. No se especifican modelos de GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con memoria unificada de 24 GB o superior; no aplica a GPU de consumo NVIDIA con 8/12/16 GB por el tamaño de pesos.
- Opciones de despliegue: `mlx-lm` (generación y chat), con dependencias indicadas `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`. Otros motores (vLLM, llama.cpp, Ollama, TGI) no se documentan para este formato MLX en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Cuantización | Licencia | Métrica de fidelidad (WikiText-2 KL) |
|---|---|---:|---|---|---:|
| Xylolabs Raon-1-mini MLX 4-bit | MoE | 19,90 GB | 4-bit MLX | Apache 2.0 | 0,044341 |
| Xylolabs Raon-1-mini MLX 8-bit | MoE | 30,599 GB | 8-bit MLX | Apache 2.0 | 0,009532 |
| KRAFTON/Raon-1-mini (base, MXFP8) | MoE | No disponible | MXFP8 | Apache 2.0 (según base_model) | Referencia |

No se dispone de información sobre modelos alternativos comparables de igual tamaño o tarea en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una degradación medible frente a la referencia: KL de 0,044341 en WikiText-2 y top-1 del 91,51 %, frente a 0,009532 y 95,420 % en la versión 8-bit. Para aplicaciones sensibles a la precisión, conviene evaluar la versión 8-bit.
- Solo se declara soporte para coreano e inglés; otros idiomas no están garantizados.
- No se documenta la longitud de contexto, por lo que conversaciones o documentos largos pueden verse limitados de forma no especificada.
- El número de parámetros totales y activos del MoE no está disponible y el autor advierte explícitamente que el recuento de parámetros del repositorio no es fiable; no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo requiere el ecosistema MLX (Apple Silicon); no está pensado para despliegue en GPU NVIDIA ni servidores x86 convencionales sin adaptación.
- El modo de razonamiento está activado por defecto (etiquetas think), lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- No se aportan datos sobre alineación, sesgos, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el archivo de definición del modelo `raon_mlx_model.py` es de KRAFTON y puede tener avisos adicionales recogidos en `NOTICE` que conviene revisar antes de producción.
- El repositorio fue actualizado el 2026-12-02 con pesos reemplazados; verificar la versión de pesos usada en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Versión 8-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Run guide (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-mini-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del pipeline de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks extendidos: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo
