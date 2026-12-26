# Xylolabs/Qwen3.5-4B-NVFP4

## Resumen

Xylolabs/Qwen3.5-4B-NVFP4 es una cuantización NVFP4 (bloques de 4 bits para pesos, escalas FP8) del modelo de visión-lenguaje Qwen/Qwen3.5-4B, publicada por Xylolabs. El modelo original combina una arquitectura híbrida de Gated DeltaNet (atención lineal) y atención con puerta sobre un transformer de 4B de parámetros, con fusión temprana de tokens multimodales y 262.144 tokens de contexto nativo.

La ficha se orienta a desarrolladores que quieren desplegar el modelo en vLLM con memoria reducida (pesos de 4,19 GB frente a BF16) manteniendo una fidelidad alta frente al original: KL media de 0,02987 y 92,10 % de acuerdo top-1 sobre 159 ventanas de 512 tokens. La versión cuantizada solo redondea los pesos (W4A16), por lo que la mayor parte de la pérdida de calidad frente a BF16 es marginal en perplejidad (14,6 frente a 14,0 en WikiText-2).

Es relevante ahora porque Qwen3.5 introduce cobertura de 201 idiomas y capacidades de agente y visión, y esta variante permite servir el modelo completo en hardware con poca VRAM (incluida una NVIDIA DGX Spark) sin sacrificar el pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con encoder de visión y fusión temprana |
| Parametros totales | 4B (modelo base); tamaño del repo cuantizado: 4,2 GB |
| Parametros activos | no disponible (no se indica si es MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 |
| Tipos de cuantizacion | NVFP4 (W4A16) con escalas FP8 y tooling ModelOpt |
| Idiomas soportados | 201 idiomas y dialectos según la model card del base (no verificado en la variante) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un LM causal con encoder de visión entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su bloque híbrido alterna tres capas de Gated DeltaNet (atención lineal con 32 cabezas V y 16 QK, dimensión de cabeza 128) por cada capa de Gated Attention (16 cabezas Q y 4 KV, dimensión 256, RoPE de 64), con un FFN de dimensión intermedia 9216 y dimensión oculta de 2560. El embedding y la salida comparten los mismos 248.320 tokens (padded). Incorpora predicción multi-token (MTP) entrenada con varios pasos. La fusión temprana de tokens multimodales permite el entrenamiento conjunto de texto e imagen con una eficiencia cercana al 100 % respecto al entrenamiento solo de texto.

La model card del base menciona RL escalado a entornos con millones de agentes y distribuciones de tareas crecientes; no se detallan volúmenes de tokens de pre-entrenamiento ni la composición del dataset. La variante de Xylolabs no reentrena: solo aplica cuantización NVFP4 con ModelOpt, redondeando los pesos y compartiendo escala entre capas que vLLM fusiona. En la actualización del 2026-12-23 se corrigieron configuración y pesos por ese motivo.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas en el base Qwen3.5-4B.
- Comprensión de imagen: pipeline image-text-to-text con prompt de varias modalidades.
- Tool calling / function calling y uso como agente multi-paso (la card del base menciona entrenamiento con RL de agentes).
- Capacidades multilingües amplias: 201 idiomas y dialectos declarados por Qwen.
- Extensibilidad de contexto hasta 1.010.000 tokens mediante ajustes de RoPE/ventana del served model.
- Modo thinking heredado del base Qwen3.5 (etiquetas think) que el usuario puede activar o desactivar según el chat template.
- Decodificación especulativa mediante MTP (multi-token prediction) en vLLM cuando se configura con la cabeza correspondiente.

## Casos de uso

- Atención al cliente multimodal: con 262.144 tokens de contexto, el modelo puede mantener conversaciones largas e incluir capturas de pantalla o fotos del usuario para diagnóstico de incidencias.
- Agente de automatización de tareas: encadenar tool calls de búsqueda, ejecución y scraping con contexto de sesión grande y latencia reducida gracias a la arquitectura híbrida.
- Generación y revisión de código en producción: integración en pipelines de CI/CD mediante vLLM y function calling para consultar tests y proponer parches con visión del diff.
- Procesamiento de documentos técnicos largos (manuales, contratos, informes): servir a 128k o más tokens y consultar tablas o figuras mediante el encoder visual.
- Asistencia en dispositivos con poca VRAM: al ocupar 4,19 GB en NVFP4, cabe en tarjetas consumer de 8 GB y en estaciones como NVIDIA DGX Spark.
- Extracción estructurada de datos desde imágenes y PDF escaneados: detección de campos, OCR asistido y salida JSON validada con function calling.
- Evaluación offline de modelos Qwen3.5-4B en una GPU: sustituir BF16 por NVFP4 para reducir memoria y coste con una pérdida mínima medida en perplejidad.
- Chat multilingüe en regiones con idiomas de baja representación: aprovecha las 201 lenguas declaradas y el bajo coste por token del 4B cuantizado.

## Benchmarks y rendimiento

Resultados de fidelidad frente a BF16 reportados por Xylolabs (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens, con escalas aplicadas por vLLM):

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamaño de pesos | 4,19 GB | no disponible |
| WikiText-2 KL | 0,02678 | referencia |
| Chat KL | 0,02914 | referencia |
| Held-out KL | 0,03368 | referencia |
| KL media | 0,02987 | referencia |
| Top-1 agreement | 92,10 % | referencia |
| Respuestas correctas | 6/7 | 5/7 |
| Perplejidad WikiText-2 | 14,6 | 14,0 |
| Perplejidad held-out | 18,8 | 18,3 |

Nota: con activaciones también en 4 bits (W4A4) la perplejidad empeora a 15,3 y 19,8; esta release mantiene activaciones en 16 bits.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para la variante cuantizada; la card original de Qwen3.5-4B enlaza una figura de scores pero sin valores numéricos accesibles.

## Requisitos de hardware

- VRAM mínima estimada: 4,19 GB solo de pesos + activaciones KV; con `contexto 32.768` y batch pequeño suele requerirse un mínimo práctico de 6-8 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, GB10/DGX Spark) para NVFP4 nativo; en Hopper/Ada las capas FP4 se ejecutan mediante fallback y pueden sufrir penalización de rendimiento.
- Cabe en consumer GPU: RTX 4060 Ti / 4070 / 4090 (8, 12 y 24 GB) con contextos moderados si el backend soporta NVFP4; en Ampere y anteriores se recomienda reconsiderar la cuantización (mejor GGUF Q4_K_M).
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), SGLang y KTransformers según la card del base; llama.cpp/Ollama solo si dispones de conversión GGUF propia (no publicada con esta release).
- Ejemplo de comando: `vllm serve Xylolabs/Qwen3.5-4B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`.
- Latencia y throughput: no disponibles; la card reporta que el comando arranca en vLLM 0.35.0rc1.dev499 sobre una única NVIDIA DGX Spark, pero sin cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-NVFP4 | 4B | 262.144 (ext. 1,01M) | NVFP4 W4A16, 4,19 GB | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 | BF16 | Apache-2.0 | Hugging Face |
| Qwen3-VL (variante comparable) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen3-4B (generación previa) | 4B | 128k (aprox.) | BF16, GGUF, AWQ | Apache-2.0 | Hugging Face |

La diferencia clave frente al base BF16 es el tamaño en disco y en VRAM (4,19 GB frente a los ~8 GB típicos de un 4B en BF16) con una KL media de 0,03 respecto al BF16 servido. Frente a Qwen3-4B, Qwen3.5 añade fusión temprana de visión, 201 idiomas y contexto nativo de 262k. Las cifras de Qwen3-VL y Qwen3-4B no están presentes en la información proporcionada; se indican como referencia de categoría.

## Limitaciones y advertencias

- Alucinaciones: como todo LM de 4B, puede inventar hechos y citas; la cuantización NVFP4 añade una pérdida medible (KL ≈ 0,03, top-1 92,1 %), pequeña pero no nula.
- Compatibilidad hardware: NVFP4 requiere GPU Blackwell para máximo rendimiento; en Ampere/Ada se ejecuta con fallback y peor throughput. Verifica soporte en tu versión de vLLM (el autor probó 0.35.0rc1.dev499).
- Cuantización solo de pesos: la precisión declarada (KL, top-1) se midió con activaciones en 16 bits; si aplicas 4 bits en activaciones, la perplejidad empeora a 15,3/19,8.
- Idiomas: los 201 idiomas son declaración del modelo base; la variante cuantizada no publica evaluación por idioma. Idiomas de baja representación pueden degradarse más con 4 bits.
- Licencia Apache-2.0 sin restricción comercial aparente, pero revisa las notas de terceros (Qwen y ModelOpt) heredadas del base.
- Repo con 330 descargas y 1 like: comunidad aún pequeña; la actualización del 23 de diciembre de 2026 indica que las versiones anteriores podrían tener bugs de configuración.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) específicos para esta cuantización.
- La model card menciona etiquetas think; recuerda filtrarlas en la salida si no las quieres exponer al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4/blob/main/accuracy-by-size.csv
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de tooling (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
