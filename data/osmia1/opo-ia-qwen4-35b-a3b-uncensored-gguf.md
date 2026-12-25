# OSMIA1/OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF es una redistribución en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario OSMIA1 a partir del trabajo original de AtomicChat. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration (eliminación de direcciones de rechazo en los pesos) y cuantización con tablas imatrix, orientada a ejecución local con llama.cpp y Atomic Chat. El modelo conserva la modalidad image-text-to-text del modelo base, por lo que admite entradas de texto e imagen.

El modelo está pensado para desarrolladores que necesitan un LLM de gran tamaño con capacidad multimodal ejecutable en hardware propio, sin las restricciones de moderación del modelo original. El repositorio ofrece cuantizaciones dinámicas (AD-IQ2_XXS hasta AD-IQ4_XS, entre otras) en dos versiones: v6 (actual) y v1.8 (original), esta última acompañada de una LoRA de reparación opcional. El tamaño total del repositorio es de 517,5 GB, lo que refleja la presencia de múltiples variantes y shards.

Su relevancia radica en que combina un modelo de 35B con arquitectura MoE (3B de parámetros activos según la nomenclatura A3B) y capacidades de visión, empaquetado para inferencia local en consumo mediante cuantizaciones agresivas. La licencia Apache 2.0 del modelo base permite uso comercial, aunque las implicaciones de la abliteración deben evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del modelo base Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS (formato GGUF dinámico con imatrix); también BF16, FP8 y NVFP4 en Safetensors (versión 1.8) y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (shards de 2 partes por cuantización) y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la convención de nomenclatura. Sobre ese modelo se aplicó un proceso de abliteration para reducir los comportamientos de rechazo, seguido de cuantización dinámica con tablas imatrix (AD = Atomic Dynamic) para conservar calidad en bits bajos. La versión v6 incorpora además una LoRA de reparación separada que, según el autor, reduce un 19,1% los tokens de salida y un 17,1% el tiempo total frente a la v1.8 en 2.400 ejecuciones emparejadas.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO en el modelo base o en el proceso de abliteration. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), aunque no se detalla el codificador visual ni la resolución de imagen admitida.

## Capacidades

- Generación de texto y razonamiento general (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generación de código y tareas técnicas (según capacidades esperadas del modelo base; sin benchmarks disponibles).
- Ejecución local mediante llama.cpp y Atomic Chat.
- Variante "uncensored" que elimina, mediante abliteration, parte de los mecanismos de rechazo del modelo original.
- Compatibilidad con cuantizaciones dinámicas de baja precisión (hasta IQ2_XXS).
- LoRA de reparación opcional (v6) para reducir verbosidad y latencia.
- No se dispone de información sobre tool calling, uso de agentes, modo de razonamiento explícito ni soporte multilingüe detallado.

## Casos de uso

- Inferencia local multimodal en estaciones de trabajo: el modelo admite entradas de imagen y texto, por lo que puede usarse para descripción de imágenes, extracción de información en capturas o documentos escaneados, ejecutando la cuantización IQ4_XS en GPU con memoria suficiente.
- Generación de código en entornos aislados: al ejecutarse con llama.cpp, puede integrarse en flujos de desarrollo sin conexión a servicios externos, útil cuando la política de la organización prohíbe enviar código a APIs.
- Investigación sobre alineación y refusal: la versión abliterada sirve para estudiar diferencias de comportamiento frente al modelo original en experimentos controlados.
- Prototipado de asistentes sin filtros de contenido: aplicaciones internas de redacción técnica o creativa donde los filtros del modelo base generan rechazos improcedentes.
- Experimentación con cuantizaciones mixtas: el repositorio ofrece múltiples formatos (IQ2 a IQ4, MLX 4-bit, FP8) que permiten evaluar el compromiso calidad/memoria en un mismo modelo.
- Evaluación comparativa de la LoRA de reparación: los usuarios pueden reproducir el experimento declarado por el autor (v6 + Repair frente a v1.8) para medir ahorro de tokens y tiempo en su propio hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo proporcionado por el autor es comparativo entre variantes internas del propio repositorio: en 2.400 ejecuciones emparejadas, la versión v6 con Repair LoRA usó un 19,1% menos de tokens de salida y tardó un 17,1% menos que la v1.8. No se ofrecen resultados de MMLU, HumanEval, GSM8K ni de evaluación multimodal.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El autor advierte que el recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño de los pesos. Como referencia orientativa, las etiquetas IQ2_XXS e IQ4_XS sugieren archivos de decenas de GB por shard, pero no hay cifras publicadas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado; dependerá de la cuantización elegida y de la longitud de contexto, dato no disponible.
- Opciones de despliegue: llama.cpp (recomendado por el autor), Atomic Chat; el repositorio incluye variantes Safetensors BF16/FP8/NVFP4 y MLX 4-bit para otros motores.
- Latencia y throughput: no disponibles, salvo la mejora relativa del 17,1% en tiempo de la v6 con Repair frente a la v1.8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | Hugging Face (GGUF, Safetensors, MLX) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (no verificado) | no disponible | no disponible en esta ficha | Hugging Face (referenciado como base) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (origen) | idénticos | no disponible | apache-2.0 | Hugging Face |
| Otras variantes abliteradas del mismo modelo | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y al repositorio de origen, ya que no se dispone de datos de rendimiento ni de otros modelos de la misma categoría. No se pueden establecer comparaciones cuantitativas con alternativas externas.

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo del modelo; puede aumentar la probabilidad de generar contenido sensible o inapropiado y de alucinar en dominios restringidos.
- No hay benchmarks publicados que permitan estimar la degradación de calidad respecto al modelo base tras la abliteration y la cuantización.
- El recuento de parámetros no está verificado por el autor; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir del nombre.
- El proceso es una redistribución (re-upload) de un trabajo de terceros (AtomicChat); el mantenimiento, soporte y actualizaciones no están garantizados por OSMIA1.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad del uso de una variante sin moderación recae en el desplegador; conviene revisar políticas internas antes de producción.
- La versión v6 requiere la LoRA de reparación para reproducir las métricas declaradas; usarla sin la LoRA puede dar resultados distintos.
- El tamaño del repositorio (517,5 GB) implica costes de descarga y almacenamiento elevados si se quieren múltiples cuantizaciones.
- No se dispone de información sobre contexto máximo, idiomas soportados ni rendimiento en tareas específicas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado)
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API de prueba: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord del autor: https://discord.gg/hKrYsatX9X
