# NoemaAI-labs/Qwen3.5-2B-Base-QuantReady-GGUF

## Resumen

Qwen3.5-2B-Base-QuantReady-GGUF es una redistribución cuantizada del modelo base Qwen3.5-2B-Base de Qwen, publicada por NoemaAI-labs bajo el método propietario QuantReady. No se trata de un modelo nuevo: los pesos subyacentes son los del Qwen3.5-2B-Base original, pero han sido procesados mediante una técnica que el autor denomina zero-drift format-randomized distillation (ZD-FRD), cuyo objetivo es que el modelo resultante sea más robusto frente a la cuantización posterior. En precisión completa computa la misma función que el original.

El modelo cuenta con 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y se distribuye exclusivamente en formato GGUF, con cuatro variantes de cuantización: Q8_0, Q5_K_M, Q4_K_M y Q3_K_M. Según la model card, al cuantizar el checkpoint preparado la divergencia KL respecto al modelo original es entre un 15 % y un 20 % menor que la que se obtiene al cuantizar el modelo original directamente, y es más cercana en 29 de 30 exportadores evaluados.

Su relevancia práctica radica en que ofrece una vía para desplegar un modelo de ~2B parámetros en hardware modesto (CPU, GPUs de consumo) minimizando la degradación introducida por la cuantización, con licencia Apache 2.0 y compatibilidad directa con llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B-Base; la model card no detalla la arquitectura) |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (2,01 GB), Q5_K_M (1,41 GB), Q4_K_M (1,27 GB), Q3_K_M (1,10 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-2B-Base en la documentación proporcionada; la model card de esta redistribución se centra en el proceso de preparación para cuantización, no en la arquitectura del transformer subyacente. Tampoco se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es el método QuantReady (ZD-FRD), descrito en el informe técnico *One Checkpoint for Every Quantizer: Format Lock-In and Zero-Drift Preparation of Open-Weight Releases* (Stamate y Aronow, NoemaAI, 2026). El proceso parte del checkpoint original y produce un modelo que, en precisión completa, computa la misma función, pero cuya degradación al cuantizar es menor. La model card reporta que, sobre 30 exportadores reales, el resultado cuantizado queda más cerca del original en 29 de 30 casos, con una divergencia KL geométricamente media 1,15× menor. Por variante, la mejora es de 1,15× en Q8_0, 1,17× en Q5_K_M, 1,18× en Q4_K_M y 1,20× en Q3_K_M. Cabe señalar que estos ficheros contienen únicamente el modelo de lenguaje; el codificador de visión no se ha modificado respecto al original y la evaluación se realizó solo sobre uso de texto.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` indica uso previsto para diálogo, aunque al ser un modelo *base* no incorpora por sí mismo un formato de chat ajustado.
- Compatibilidad con llama.cpp y Ollama mediante los comandos documentados (`llama-cli -hf ...` y `ollama run hf.co/...`).
- Endpoints compatibles: la etiqueta `endpoints_compatible` sugiere integración con infraestructuras de inferencia estándar.
- Cuantización robusta: mantiene mayor fidelidad al modelo original tras cuantizar que el checkpoint sin preparar.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Visión: el modelo base incluye codificador de visión, pero no se ha evaluado ni se garantiza su comportamiento en esta redistribución.

## Casos de uso

- Despliegue en CPU y hardware de gama baja: con Q3_K_M (1,10 GB) o Q4_K_M (1,27 GB) el modelo cabe en equipos sin GPU dedicada, lo que permite ejecutar generación de texto local con llama.cpp en portátiles convencionales.
- Prototipado rápido de aplicaciones conversacionales: gracias a la integración con Ollama (`ollama run hf.co/...`), se puede levantar un endpoint de chat en minutos para validar flujos de producto antes de invertir en modelos mayores.
- Evaluación de pipelines de cuantización: el repositorio incluye una herramienta en GitHub que reconstruye la release y la compara con estos pesos, útil para equipos que quieran verificar la fidelidad de sus propias cuantizaciones.
- Generación de texto en entornos con memoria limitada: la variante Q8_0 (2,01 GB) ofrece la mayor fidelidad dentro de esta release para tareas que requieran calidad cercana al original sin salir de un presupuesto de memoria reducido.
- Filtrado y clasificación de texto a escala: un modelo de ~1,9 B parámetros puede procesar grandes volúmenes de documentos en modo batch con coste computacional bajo, aprovechando la menor degradación de la cuantización para mantener la coherencia de las salidas.
- Base para fine-tuning o experimentación académica: al estar bajo Apache 2.0 y derivar de un modelo base, sirve como punto de partida para investigación sobre efectos de la cuantización en modelos pequeños.
- Inferencia en el borde (edge): el tamaño de los ficheros Q3_K_M y Q4_K_M permite considerar despliegues en dispositivos con recursos restringidos donde un modelo de 7B o superior no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de divergencia KL respecto al modelo original (1,15× a 1,20× menor según la cuantización), no resultados en tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con Q3_K_M, 1,3 GB con Q4_K_M, 1,5 GB con Q5_K_M y 2,1 GB con Q8_0, más el overhead del runtime (KV cache y contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las variantes Q4_K_M y Q3_K_M; para Q8_0 se recomienda 6 GB o más. No se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, así como en iGPUs con memoria compartida suficiente; no se aportan datos oficiales de compatibilidad.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en servidores de inferencia estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-QuantReady-GGUF (este) | ~1,88 B | no disponible | GGUF (Q8_0 a Q3_K_M) | Apache 2.0 | Preparado con ZD-FRD para menor divergencia al cuantizar |
| Qwen/Qwen3.5-2B-Base (original) | ~1,88 B | no disponible | safetensors | Apache 2.0 | Checkpoint sin preparar; al cuantizarlo la divergencia KL es mayor |
| NoemaAI-labs/Qwen3.5-2B-Base-QuantReady | ~1,88 B | no disponible | safetensors | Apache 2.0 | Versión en precisión completa del mismo proceso, con resultados de otros exportadores |

No se dispone de datos de rendimiento en benchmarks para establecer una comparación cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Es un modelo *base*: no está ajustado para seguir instrucciones ni para formato de chat, por lo que su uso conversacional directo puede requerir plantillas o fine-tuning adicional.
- La evaluación de la model card se limita a texto; el codificador de visión no se ha evaluado y su comportamiento en esta release no está garantizado.
- Los beneficios de fidelidad reportados (1,15×–1,20× menor KL) provienen del propio autor y del informe técnico asociado; no se han verificado de forma independiente en la información disponible.
- Riesgo de alucinación: no cuantificado en la documentación; es esperable en modelos de este tamaño, especialmente con cuantizaciones agresivas como Q3_K_M.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original y del método QuantReady en el informe técnico antes de un despliegue en producción.
- El repositorio ocupa 5,8 GB, por lo que la descarga completa incluye las cuatro variantes; para producción conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/NoemaAI-labs/Qwen3.5-2B-Base-QuantReady-GGUF
- Modelo en precisión completa: https://huggingface.co/NoemaAI-labs/Qwen3.5-2B-Base-QuantReady
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24665150
- Repositorio de evaluación y verificación: https://github.com/noemaai-labs/quantready
