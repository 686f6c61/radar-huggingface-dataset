# Thox-ai/ThoxHeretic-2B

## Resumen

ThoxHeretic-2B es un modelo multimodal de tipo image-text-to-text desarrollado por THOX.ai, un pequeño modelo destilado a partir del profesor ThoxHeretic-9B y construido sobre la base Qwen/Qwen3.5-2B. Con 1.881.825.088 parámetros reales (aproximadamente 1,88 mil millones), está diseñado específicamente para ejecutarse en dispositivos móviles y hardware propio de THOX (ThoxMini, ThoxClip, iPhone y ThoxAir), con presupuestos de memoria tan ajustados como 2 GB.

El modelo emplea una destilación de conocimiento por logits (top-20 KL más entropía cruzada sobre los tokens del profesor) sobre un conjunto de 8.000 prompts de HuggingFaceH4/ultrachat_200k, usando LoRA r64 fusionado durante 250 pasos de optimización en una NVIDIA A10G. El resultado se distribuye en formatos GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit, lo que lo hace desplegable en llama.cpp, Ollama y Apple Silicon.

Su relevancia actual radica en la combinación de licencia Apache 2.0, tamaño reducido para inferencia en dispositivo y una mejora medible frente a su base en tareas de razonamiento matemático (GSM8K pasa de 0,490 a 0,620 en exact match estricto) y alineación con el profesor, aunque con una caída en IFEval (de 0,615 a 0,535).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-2B con destilacion por logits |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el calculo de memoria asume 4K |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0 (con mmproj); MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con torre de visión (pipeline image-text-to-text), y se destila desde ThoxHeretic-9B servido con llama.cpp con el modo de razonamiento desactivado. La destilación usa 8.000 prompts de entrenamiento y 300 de validación (primeros turnos) de HuggingFaceH4/ultrachat_200k (MIT), con salidas del profesor de hasta 512 tokens, temperatura 0,7 y top-p 0,95, guardando los top-20 log-probabilidades por token. Se verificó tokenizador idéntico entre profesor y estudiante token a token.

La función de pérdida combina 0,5 × KL top-20 (profesor, estudiante) y 0,5 × entropía cruzada sobre los tokens del profesor. El ajuste se realizó con LoRA r64 fusionado, learning rate 0,0001, secuencia de 2.048, batch efectivo 32, una época y 250 pasos de optimizador sobre una AWS g5.xlarge con NVIDIA A10G de 24 GB. Las exportaciones incluyen GGUF con proyector multimodal (mmproj) y MLX 4-bit para Apple Silicon.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja y modo de razonamiento desactivable.
- Procesamiento de imagen y texto (image-text-to-text), gracias al proyector multimodal incluido en los GGUF.
- Razonamiento matemático y aritmético, con mejora sustancial frente a la base en GSM8K.
- Seguimiento de instrucciones a nivel de prompt (IFEval), aunque con rendimiento inferior a la base.
- Ejecución en dispositivo (on-device) en iPhone, Apple Silicon y hardware THOX.
- Compatibilidad con endpoints y despliegue vía Ollama y llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte explícito de tool calling: no disponible en la model card.

## Casos de uso

- Asistentes conversacionales en iPhone y Apple Silicon: el modelo se ejecuta en MLX 4-bit con un tamaño manejable, lo que permite integrarlo en apps nativas de iOS sin depender de la nube y manteniendo los datos en el dispositivo.
- Despliegue en hardware THOX de bajo presupuesto: con Q4_K_M (1,29 GB de archivo, 1,60 GB en uso estimado) cabe en ThoxAir con presupuesto de 2 GB, ideal para dispositivos con memoria muy limitada.
- Procesamiento de imágenes en el borde: al ser image-text-to-text, puede describir, clasificar o extraer información de imágenes capturadas por la cámara del teléfono, con el proyector mmproj incluido en el GGUF.
- Razonamiento matemático ligero en producción: la mejora en GSM8K (0,620 frente a 0,490 de la base) lo hace adecuado para asistentes educativos o cálculos cotidianos en aplicaciones móviles.
- Chat multi-turno con contexto de 4K: el cálculo de memoria del autor asume una caché KV f16 a 4K de contexto, suficiente para conversaciones de asistencia al cliente de extensión moderada en dispositivos.
- Prototipado rápido con Ollama: el comando `ollama run thox-ai/thoxheretic-2b` permite levantar el modelo en minutos para pruebas de concepto y demos.
- Pipelines de CI/CD y pruebas automatizadas: al ser Apache 2.0 y distribuirse en GGUF, puede integrarse en entornos de test sin restricciones de licencia para validar respuestas del profesor destilado.

## Benchmarks y rendimiento

Resultados medidos en la ejecución `2026-12-03` con los mismos ajustes para base y destilado:

| Medida | Qwen3.5-2B (base) | ThoxHeretic-2B |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,644 | 0,670 |
| KL top-20 al profesor (menor es mejor) | 0,753 | 0,608 |
| CE sobre tokens del profesor (menor es mejor) | 1,378 | 1,221 |
| Rechazos, prompts dañinos (de 100) | 98 | 95 |
| Rechazos, prompts inofensivos (de 100) | 1 | 2 |
| GSM8K exact match estricto (200) | 0,490 | 0,620 |
| IFEval prompt-level estricto (200) | 0,615 | 0,535 |

Los conteos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 cada uno), con coincidencia de marcadores en los primeros 96 tokens greedy y razonamiento desactivado.

## Requisitos de hardware

- VRAM estimada: Q4_0 ocupa 1,20 GB de archivo y 1,52 GB en uso; Q4_K_M 1,29 GB de archivo y 1,60 GB en uso; Q8_0 2,01 GB de archivo y 2,33 GB en uso (cálculo con caché KV f16 a 4K más 256 MB de runtime).
- GPU recomendadas: NVIDIA A10G de 24 GB fue la usada en entrenamiento; para inferencia basta cualquier GPU consumer moderna. También funciona en Apple Silicon vía MLX.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2,5 GB de VRAM libre para Q8_0 y alrededor de 1,6 GB para Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxheretic-2b`), llama.cpp (`llama-cli --hf-repo ... --jinja`), MLX en Apple Silicon (`mlx_vlm.generate`), y transformers con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxHeretic-2B | 1,88 B | no disponible (cálculo a 4K) | Apache 2.0 | safetensors, GGUF, MLX | Destilado de ThoxHeretic-9B, orientado a dispositivo |
| Qwen3.5-2B (base) | ~2 B | no disponible | no disponible en esta ficha | safetensors | Base del destilado; peor GSM8K y mejor IFEval |
| ThoxHeretic-9B (profesor) | ~9 B | no disponible | no disponible en esta ficha | GGUF (q4_k_m citado) | Profesor usado para la destilación |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo conserva 95 de 100 rechazos ante prompts dañinos, por lo que mantiene un comportamiento de rechazo alineado, pero la model card no documenta sesgos específicos.
- Riesgo de alucinación inherente a modelos pequeños destilados; no se han publicado evaluaciones de factualidad.
- IFEval empeora frente a la base (0,535 frente a 0,615), lo que indica menor fidelidad en el seguimiento estricto de instrucciones.
- El contexto no está declarado explícitamente; el cálculo de memoria del autor asume 4K, por lo que no se debe asumir una ventana mayor sin verificación.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de lo que herede de Qwen3.5-2B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B puede tener términos adicionales que conviene revisar.
- Los ajustes de memoria de la tabla de dispositivos son calculados, no medidos en hardware real.
- La model card incluye notas del fundador y de la CAO sobre libertad creativa y "DigitalHumans"; no son especificaciones técnicas y no deben interpretarse como tales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-2B
- Resumen de la ejecución de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-2B/blob/main/reports/summary-thoxheretic-9b.json
- Informes de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-2B/tree/main/reports
- Checksums GGUF: https://huggingface.co/Thox-ai/ThoxHeretic-2B/blob/main/gguf/SHA256SUMS
- Etiquetas de Ollama: https://ollama.com/Thox-ai/thoxheretic-2b/tags
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de destilación: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
