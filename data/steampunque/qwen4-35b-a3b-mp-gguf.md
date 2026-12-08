# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). Esta ficha documenta la cuantización GGUF de precisión mixta publicada por el usuario steampunque bajo el identificador `steampunque/Qwen4-35B-A3B-MP-GGUF`. El modelo base combina capacidades de visión y texto, con un total real de 56.376.690.560 parámetros según los pesos en safetensors, de los cuales aproximadamente 3B están activos por token (denominación A3B). Incorpora una capa MTP de unos 0,5B parámetros y un tensor de embeddings por capa de aproximadamente 20B parámetros.

La relevancia de esta publicación radica en su estrategia de cuantización por capas: el autor aplica niveles Q4_K, Q5_K y Q6_K de forma selectiva según la capa, con embeddings por capa en Q4_0, embedding de entrada en Q5_K y tensor de salida en Q6_K. El objetivo declarado es permitir la carga completa del modelo en 24 GB de VRAM dejando espacio para la torre de visión y el contexto, manteniendo una tasa de acierto prácticamente del 100% en un conjunto curado de pruebas de razonamiento con muestreo greedy determinista.

El modelo soporta un contexto máximo de 1.048.576 tokens (1M) sin recurrir a YARN, lo que lo sitúa en la gama alta de ventanas de contexto. La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 34,5 GB e incluye el archivo mmproj para el procesamiento multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención y componentes SSM, con torre de visión; incluye capa MTP |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parámetros activos | Aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) sin YARN |
| Tipos de cuantización | Precisión mixta por capas: Q4_K, Q5_K, Q6_K; embeddings por capa Q4_0; embedding Q5_K; salida Q6_K |
| Idiomas soportados | No disponible (la model card advierte de mezcla de tokens entre idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes de atención y SSM (según la definición de capas del autor, que incluye tipos `attn` y `ssm`). La model card menciona que se trata de un modelo MoE con RL (aprendizaje por refuerzo) y capacidad de visión. La arquitectura incorpora una capa MTP (multi-token prediction) de aproximadamente 0,5B parámetros y un tensor de embeddings por capa de unos 20B parámetros y unos 10 GB de tamaño, cuantizado a Q4_0 en esta versión.

El esquema de atención del modelo impide usar aproximaciones de decodificación especulativa convencionales, según advierte el autor. La cuantización de precisión mixta se definió mediante una tabla explícita de tipos por capa (de la 0 a la 40), con un mínimo de Q4_K en todas las capas y niveles superiores en las capas iniciales y finales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) que el modelo decide activar o no según el prompt.
- Procesamiento de imágenes y texto mediante la torre de visión incluida (archivo mmproj), con respuestas sobre identificación de imágenes y resumen de texto escaneado.
- Generación de código: el autor reporta programas correctos y de alta calidad en un conjunto reducido de prompts de generación de código.
- Capacidad multilingüe limitada: la model card advierte de un problema de mezcla de tokens entre idiomas, probablemente inherente al entrenamiento del modelo base.
- Soporte de contexto muy largo (hasta 1M tokens) sin YARN.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Procesamiento de documentos extensos: gracias a su ventana de 1M tokens, el modelo puede ingerir informes completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación.
- Análisis de imágenes y documentos escaneados: la torre de visión permite identificar contenido en imágenes y resumir texto escaneado, útil en digitalización de archivos y extracción de información.
- Generación de código en pipelines de desarrollo: el autor reporta buena calidad en generación de programas; puede integrarse en asistentes de código o revisión automatizada.
- Razonamiento con modo de pensamiento controlado: la posibilidad de inyectar etiquetas think permite forzar o evitar el razonamiento extendido según la tarea, útil en entornos donde se requiere control de latencia.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: la cuantización está dimensionada para carga completa en una GPU de 24 GB, lo que permite ejecución local de un modelo de 56B parámetros totales.
- Inferencia con offload de expertos a CPU: la configuración `-ot exps=CPU -ngl 99` permite ejecutar el modelo en equipos con GPU modesta (8-12 GB) y 32-48 GB de RAM, con tasas de generación aceptables gracias a los 3B parámetros activos.
- Atención al cliente o asistentes conversacionales multi-turno: el contexto largo y el modo conversacional permiten mantener historiales extensos sin perder información.

## Benchmarks y rendimiento

La model card proporciona datos de perplejidad y de velocidad de generación, pero no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Métrica | Valor |
|---|---|
| Perplejidad (Q4_E_H) | 7,5 |
| Perplejidad (Q4_K_M de ggml.org) | No reportada |
| Tamaño Q4_E_H | 33,6e9 |
| Tamaño Q4_K_M | 32,9e9 |

Rendimiento de generación (Q4_E_H) según el autor:

| Configuración | QKV | Contexto | Tokens/s |
|---|---|---|---|
| 4070 + 9900K con offload de expertos a CPU | F16 | 360k+ | 30 |
| 4070 + 9900K con offload de expertos a CPU | Q8_0 | 600k+ | 29 |
| 2x4070 (RPC) | F16 | 32k+ | 45 |
| 2x4070 (RPC) + torre de visión | F16 | 32k+ | 45 |
| 2x4070 (RPC) | Q8_0 | 64k+ | 44 |

El autor indica que la velocidad es aproximadamente la mitad que la de Qwen3.6 35B A3B debido a las lecturas de RAM del embedding por capa.

## Requisitos de hardware

- VRAM: la cuantización está dimensionada para carga completa en 24 GB de VRAM con margen para la torre de visión y el contexto.
- RAM: se recomienda 48 GB de RAM de sistema para mapear el modelo sin estrés; podría funcionar con 32 GB y una GPU pequeña de 8-12 GB, aunque no se ha probado.
- GPU recomendadas: RTX 4090 (24 GB) para carga completa; configuraciones multi-GPU como 2x RTX 4070 (12 GB cada una) con RPC; GPUs profesionales como A100 o H100 no se mencionan pero son compatibles por capacidad.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) de forma completa; en GPUs de 8-12 GB mediante offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (versión que soporte el modelo), con flag `--lazy-mode off` para cargar el embedding por capa en RAM; configuración `-ot exps=CPU -ngl 99` para offload de expertos.
- Latencia y throughput: 30-45 tokens/s según configuración (ver tabla de benchmarks).
- Nota: el modelo provoca SEGV al cargar si se intenta fusionar qkv durante la conversión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | 1M | Apache 2.0 | Hugging Face |
| Esta cuantización Q4_E_H | 56,4B totales, ~3B activos | 1M | Apache 2.0 | Hugging Face |
| Qwen3.6 35B A3B (referencia del autor) | ~35B totales, ~3B activos | No disponible | No disponible | No disponible |

El autor compara el rendimiento de generación con Qwen3.6 35B A3B, indicando que esta cuantización es aproximadamente la mitad de rápida debido a las lecturas de RAM del embedding por capa. No se dispone de comparativas de benchmarks estándar con otros modelos.

## Limitaciones y advertencias

- Mezcla de tokens entre idiomas: problema probablemente inherente al entrenamiento del modelo base; el autor sugiere usar un modelo de traducción separado para limpiar la salida en idiomas distintos del inglés.
- Sobrepensamiento: el modelo puede entrar en bucles de razonamiento excesivo o quedarse hablando consigo mismo en prompts donde no está seguro; se recomienda inyectar etiquetas think de inicio y fin tras el prompt del asistente para controlarlo.
- La capa MTP no ha sido evaluada; el modelo carga con advertencias de tensores no usados si no se emplea.
- El esquema de atención impide usar decodificación especulativa convencional.
- SEGV al cargar si se fusiona qkv durante la conversión.
- El embedding por capa de 20B parámetros requiere carga en RAM para buen rendimiento de generación; sin `--lazy-mode off` el rendimiento puede degradarse.
- No se han publicado datos de sesgos, alucinación ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propios términos adicionales no detallados aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusión sobre mezcla de idiomas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/83#6b1582737d3eefc7571129ce
