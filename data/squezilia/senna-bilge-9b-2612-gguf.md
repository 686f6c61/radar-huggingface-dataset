# Squezilia/Senna-Bilge-9B-2612-GGUF

## Resumen

Senna-Bilge-9B-2612-GGUF es el repositorio de cuantizaciones GGUF oficiales de Squezilia/Senna-Bilge-9B, un modelo de 9.031.693.312 parámetros (9,03B) orientado a turco como idioma principal y con capacidades bilingües turco-inglés. Desarrollado por el usuario Squezilia sobre la base de BILGEM-AI/Bilge-9B-base, está etiquetado como qwen3, lo que indica una arquitectura de la familia Qwen 3, con modo de razonamiento híbrido conmutable (etiquetas think activadas o desactivadas mediante `enable_thinking=True/False`) y soporte de tool calling bilingüe.

El modelo resuelve dos problemas concretos: la falta de modelos abiertos de calidad para turco en tareas de razonamiento y uso de herramientas, y la necesidad de ejecución local en hardware de consumo. Para ello se distribuyen cuatro cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K y Q8_0) compatibles con llama.cpp, Ollama y LM Studio, con tamaños que van de 5,15 GiB a 8,94 GiB. El repositorio ocupa 29,0 GB en total y se publicó el 20 de diciembre de 2026.

Es relevante ahora porque combina razonamiento conmutable, tool calling y despliegue local en un solo paquete, con una licencia comunitaria propia (bilge-community-1.0) que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3 (según etiqueta `qwen3`); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de despliegue usan `--ctx-size 32768` en llama-server y `num_ctx 16384` en Ollama |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,15 GiB), Q5_K_M (6,00 GiB), Q6_K (6,91 GiB), Q8_0 (8,94 GiB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (enlace: https://bilge.gov.tr/license) |
| Formato de pesos | GGUF (llama.cpp); los pesos BF16 completos están en Squezilia/Senna-Bilge-9B |
| Tokenizador | BPE de 144k tokens (según la model card) |
| Modelo base | Squezilia/Senna-Bilge-9B, construido sobre BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna más allá de la etiqueta `qwen3`, que sitúa al modelo en la familia Qwen 3 de transformadores densos con mecanismos de razonamiento. El modelo es de tipo denso (no se menciona mezcla de expertos) y emplea un tokenizador BPE de 144.000 tokens, un vocabulario amplio que la model card señala como causa de que valores de `repeat_penalty` superiores a 1.0 degraden el formato y la terminación de las etiquetas think.

En cuanto al entrenamiento, el autor publica dos conjuntos de datos: `Squezilia/senna-bilge-sft-datasets`, que incluye datos de SFT y RS-DPO (preferencia por puntuación de recompensa), y `Squezilia/senna-bilge-checkpoints` con checkpoints intermedios y scripts. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF adicional. La innovación técnica destacable es el modo de razonamiento híbrido conmutable en tiempo de inferencia, junto con el soporte de tool calling en turco e inglés.

## Capacidades

- Generación de texto conversacional en turco e inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento híbrido: modo de pensamiento activable o desactivable (`enable_thinking=True/False`), con etiquetas think compatibles con `--reasoning-format deepseek` en llama-server.
- Tool calling y function calling bilingüe (turco/inglés), con integración vía plantilla Jinja (`--jinja`).
- Capacidad de agentes y razonamiento multi-paso derivada del modo thinking y del tool calling.
- Multilingüismo limitado a turco e inglés.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente en turco: el modelo puede mantener conversaciones multi-turno en turco con hasta 16k-32k tokens de contexto en los ejemplos de despliegue, adecuado para soporte local sin depender de APIs externas.
- Asistentes con herramientas en entornos turcos: con tool calling bilingüe y plantilla Jinja, puede invocar funciones (consultas a bases de datos, APIs internas) en flujos de automatización empresarial donde el idioma principal es el turco.
- Razonamiento con coste controlado: el modo `enable_thinking=False` permite respuestas rápidas para tareas simples y `enable_thinking=True` para problemas complejos, ajustando latencia y calidad según la tarea.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (5,15 GiB) cabe en 8 GB de VRAM, lo que permite ejecutar el modelo en una RTX 4060/4070 o similar con llama.cpp u Ollama.
- Generación de documentación y contenido técnico bilingüe turco-inglés: útil para equipos que trabajan con documentación en ambos idiomas y necesitan traducción o redacción asistida local.
- Prototipado de agentes con razonamiento: los checkpoints y scripts publicados permiten reproducir el entrenamiento y adaptar el modelo a dominios específicos mediante SFT o DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página del modelo base (Squezilia/Senna-Bilge-9B) para consultar los benchmarks completos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 5,15 GiB de pesos, por lo que encaja en 8 GB de VRAM o 16 GB de RAM (recomendado por el autor); Q5_K_M, unos 6,00 GiB; Q6_K, unos 6,91 GiB; Q8_0, unos 8,94 GiB.
- GPU recomendadas: no se indican modelos concretos; por tamaño, las cuantizaciones Q4_K_M y Q5_K_M son aptas para GPU de consumo de 8-12 GB (RTX 4060, RTX 4070), mientras que Q6_K y Q8_0 requieren 10-16 GB (RTX 4080, RTX 4090 o GPU de datacenter como A100/H100 para mayor margen de contexto).
- Cabe en GPU de consumo: sí, al menos la cuantización Q4_K_M en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI, `--jinja`, `--reasoning-format deepseek`), Ollama (Modelfile con `num_ctx 16384`), LM Studio; el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles.
- Ajuste crítico de inferencia: `repeat_penalty = 1.0` obligatorio; valores superiores (por ejemplo 1.1) degradan el formato y la terminación de las etiquetas think. Parámetros recomendados: temperatura 0.6, top-p 0.95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Senna-Bilge-9B-2612-GGUF | 9,03B | No disponible (ejemplos con 32k) | tr, en | bilge-community-1.0 | GGUF |
| Qwen3-8B | ~8B | No disponible en la información | Multilingüe amplio | Apache 2.0 (según conocimiento general, no verificado en esta ficha) | Safetensors, GGUF |
| Llama 3.1 8B | 8B | No disponible en la información | Multilingüe | Llama Community License | Safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La diferencia principal de Senna-Bilge-9B frente a alternativas genéricas es su enfoque turco-first con razonamiento conmutable y su licencia comunitaria propia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado con datos SFT y RS-DPO propios, los sesgos dependen de la composición no publicada de esos datasets.
- Riesgo de alucinación: no cuantificado; el modo thinking puede mitigarlo en tareas de razonamiento, pero no hay evaluación publicada.
- Limitaciones de contexto e idioma: solo turco e inglés; el contexto máximo real no está especificado y los ejemplos usan 16k-32k tokens.
- Restricciones de licencia: la licencia bilge-community-1.0 es una licencia comunitaria propia con enlace a bilge.gov.tr; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Caveat de producción: `repeat_penalty` debe fijarse exactamente en 1.0; valores superiores rompen el formato y la terminación de las etiquetas think con el tokenizador BPE de 144k tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni informes de uso en producción.
- El repositorio GGUF ocupa 29,0 GB, por lo que conviene descargar solo el archivo de cuantización necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Squezilia/Senna-Bilge-9B-2612-GGUF
- Modelo base con pesos BF16 y benchmarks: https://huggingface.co/Squezilia/Senna-Bilge-9B
- Datasets SFT y RS-DPO: https://huggingface.co/datasets/Squezilia/senna-bilge-sft-datasets
- Checkpoints y scripts: https://huggingface.co/Squezilia/senna-bilge-checkpoints
- Licencia bilge-community-1.0: https://bilge.gov.tr/license
