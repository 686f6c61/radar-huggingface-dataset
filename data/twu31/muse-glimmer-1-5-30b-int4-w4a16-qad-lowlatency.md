# Twu31/Muse-Glimmer-1.5-30B-INT4-W4A16-QAD-LowLatency

## Resumen

Muse-Glimmer-1.5-30B-INT4-W4A16-QAD-LowLatency es una cuantización INT4 (W4A16) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Twu31. El checkpoint reduce el peso de los 416 proyectores de texto y de la cabeza de salida a INT4, mientras que la pila de visión y los embeddings de entrada permanecen en BF16. Con 20,83 GB (19,40 GiB) en 12 shards de safetensors, el modelo es un 65 % más pequeño que el original en BF16 (59,55 GB).

El objetivo declarado es la baja latencia en chat multimodal interactivo y extracción rápida de JSON sobre vLLM. La cuantización emplea destilación consciente de cuantización (QAD) dispersa y una cabeza GPTQ INT4 que evalúa las 202.048 entradas del vocabulario en 0,834 ms por paso de decodificación, frente a 3,029 ms en BF16. El modelo base soporta contexto largo, tool calling y entrada de imagen y texto, con idiomas inglés y chino.

La relevancia actual reside en que demuestra que una cuantización agresiva W4A16 con QAD puede mantener fidelidad cercana a BF16 (99,41 % de retención Top-5 en vLLM) mientras mejora el throughput de decodificación un 10,1 % y reduce el tiempo hasta el primer token un 19,2 % a 32K mediante el kernel Humming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K en modo solo texto con cargador tileado; 6.144 tokens en el perfil estándar de servicio |
| Tipos de cuantizacion | INT4 W4A16 (AWQ-format), GPTQ INT4 en la cabeza de salida, QAD (quantization-aware distillation) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 20,83 GB) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un transformer multimodal conversacional con soporte de visión y texto. Esta versión cuantizada aplica INT4 W4A16 a las 416 proyecciones de texto y a la cabeza de salida completa, manteniendo la pila de visión y los embeddings de entrada en BF16. La cabeza de salida usa GPTQ INT4 con 202.048 entradas de vocabulario y ocupa 725 MB frente a 2,69 GB en BF16.

El entrenamiento de la cuantización emplea destilación consciente de cuantización (QAD) dispersa, que alinea las salidas del modelo cuantizado con las del BF16 original. Según la model card, el modelo coincide con la primera elección de BF16 en el 89,08 % de 29.953 posiciones de prefijo fijo en prosa, chat, escritura y código en inglés y chino, y mantiene una retención Top-5 del 99,41 % en vLLM. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text); el perfil estándar acepta una imagen y desactiva vídeo.
- Tool calling y function calling con selección automática de herramientas; la model card reporta 300/300 llamadas exactas y 60/60 respuestas correctas sin herramienta en una prueba sintética bilingüe.
- Razonamiento con etiquetas think y esfuerzo de razonamiento configurable (low reasoning effort en el cliente de texto directo).
- Contexto largo de hasta 128K tokens en modo solo texto mediante cargador tileado opcional.
- Extracción estructurada de JSON: 32/32 cadenas JSON exactas en generación directa sobre 32 órdenes de trabajo sintéticas en chino.
- Decodificación de baja latencia con kernels Marlin y Humming en vLLM.

## Casos de uso

- Atención al cliente multimodal: el modelo gestiona conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) gracias a su pipeline image-text-to-text y a la ventana de contexto configurable, con baja latencia de primer token para respuestas interactivas.
- Extracción de JSON en pipelines de datos: la cabeza INT4 y el modo de respuesta directa permiten convertir texto o imágenes en JSON estructurado (por ejemplo, órdenes de trabajo) con alta fidelidad respecto a BF16, adecuado para ETL y validación automática.
- Agentes con tool calling: la selección automática de herramientas y el soporte de razonamiento multi-paso permiten integrar el modelo en agentes que consultan APIs o bases de datos, con 300/300 llamadas exactas reportadas en pruebas sintéticas.
- Asistente de código bilingüe: el modelo mantiene fidelidad en código en inglés y chino, por lo que puede usarse para generación y revisión de código en entornos con usuarios de ambos idiomas.
- Procesamiento de documentos largos: con 128K tokens en modo solo texto y el cargador tileado, es adecuado para resumir o consultar documentos extensos dentro de un presupuesto de memoria de 24 GiB.
- Despliegue en GPU de gama media: al ocupar 20,83 GB en INT4, el checkpoint cabe en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090) para inferencia interactiva con un solo stream, reduciendo costes frente al BF16 de 59,55 GB.
- Chat multimodal de bajo presupuesto de latencia: el perfil de servicio con 6.144 tokens de contexto, cuatro slots de secuencia y 3 GiB de KV cache está pensado para aplicaciones interactivas donde el tiempo hasta el primer token es crítico.

## Benchmarks y rendimiento

| Metrica | BF16 head | GPTQ INT4 head | Mejora |
|---|---:|---:|---:|
| Cabeza de salida por paso (GPU) | 3,029 ms | 0,834 ms | 72,5 % menor |
| Paso de decodificación completo | 23,826 ms | 21,649 ms | 9,1 % menor |
| Throughput de decodificación | 41,97 tokens/s | 46,19 tokens/s | 10,1 % mayor |

Otros resultados reportados en la model card:

| Prueba | Resultado |
|---|---|
| Tiempo hasta primer token a 32K (Marlin vs Humming) | 17,54 s vs 14,16 s (19,2 % menor con Humming) |
| Recuperación de códigos sintéticos 4K-32K (en/zh) | 48/48 en ambos kernels |
| Tool calling sintético bilingüe | 300/300 llamadas exactas; 60/60 respuestas sin herramienta |
| Retención Top-5 en vLLM | 99,41 % |
| Coincidencia con primera elección BF16 | 89,08 % en 29.953 posiciones |
| JSON en 32 órdenes de trabajo en chino | 555/555 posiciones coincidentes; 32/32 cadenas exactas |
| Comparación con stelterlab W4A16-AWQ (single-stream, sin speculative decoding) | 7,6 % más rápido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 20,83 GB (19,40 GiB) en disco; se necesita memoria adicional para conversión de layout durante la carga, procesamiento de visión, CUDA graphs y KV cache. El perfil estándar requiere margen extra al arranque; existe un perfil pequeño para entornos ajustados.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El entorno verificado usa CUDA 13.2 y vLLM 0.35.0rc1.dev354 con kernels Marlin y Humming.
- Cabe en consumer GPU: con 20,83 GB de pesos, encaja en GPUs de 24 GB (por ejemplo, RTX 4090) usando el perfil pequeño; el perfil estándar necesita más margen.
- Opciones de despliegue: vLLM (verificado con la versión fijada), con kernels Marlin y Humming; el launcher incluido sirve en 127.0.0.1:8000 con 6.144 tokens de contexto, cuatro slots de secuencia, 3 GiB de KV budget, activaciones BF16, decode CUDA graphs y prefix caching desactivado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 46,19 tokens/s de decodificación en single-stream con la cabeza INT4; 0,834 ms por paso en la cabeza de salida; 14,16 s de mediana hasta primer token a 32K con Humming.
- Presupuesto de memoria: una petición de 131.072 tokens en modo solo texto (visión desactivada) cabía en un presupuesto simulado de 24 GiB de memoria libre con Marlin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-W4A16-QAD-LowLatency | 30B (sin verificar) | 128K solo texto (6.144 en perfil estándar) | INT4 W4A16, GPTQ head, QAD | Apache 2.0 | Hugging Face (Twu31) |
| Muse-Glimmer-1.5-30B (BF16 original) | 30B | no disponible | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| stelterlab W4A16-AWQ | no disponible | no disponible | W4A16 AWQ | no disponible | no disponible |

El modelo cuantizado es un 65 % más pequeño que el BF16 original (20,83 GB frente a 59,55 GB) y decodifica un 7,6 % más rápido que la variante W4A16-AWQ de stelterlab en single-stream sin decodificación especulativa. No se dispone de más datos de comparativas con modelos de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- La cuantización INT4 introduce pérdida de fidelidad: el modelo coincide con la primera elección de BF16 en el 89,08 % de las posiciones evaluadas, no en el 100 %.
- El perfil de servicio estándar limita el contexto a 6.144 tokens y acepta una sola imagen con vídeo desactivado; el contexto de 128K requiere el cargador tileado y modo solo texto.
- El entorno verificado depende de versiones fijadas (Python 3.12, CUDA 13.2, vLLM 0.35.0rc1.dev354, Transformers 5.25.1); una instalación pública sin caché no está probada según la model card.
- El perfil estándar necesita margen de memoria adicional al arranque; en entornos ajustados debe usarse el perfil pequeño.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Meta y se recomienda revisar la licencia del modelo base enlazada.
- El recuento de parámetros de 30B procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la evaluación de capacidades generales queda pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Muse-Glimmer-1.5-30B-INT4-W4A16-QAD-LowLatency
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/LICENSE
- Reproducción: REPRODUCE.md (referenciado en la model card, sin URL directa disponible)
