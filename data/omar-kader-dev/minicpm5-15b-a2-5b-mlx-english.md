# OmAr-Kader-DeV/MiniCPM5-15B-A2.5B-MLX-English

## Resumen

MiniCPM5-15B-A2.5B-MLX-English es una variante derivada del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario OmAr-Kader-DeV. Se trata de un checkpoint MLX cuantizado en 4 bits (afín, group size 128) cuyo único cambio respecto al modelo base es la poda del vocabulario del tokenizador, reducido de 130.560 a 90.795 tokens, con la eliminación de las filas correspondientes en las matrices de embedding y de la cabeza de lenguaje. No es un fine-tune ni una destilación: la arquitectura, pesos y capacidades se conservan intactos.

El modelo base es un transformer causal con arquitectura Mixture of Experts (MiniCPM5MoEForCausalLM), con aproximadamente 15B parámetros totales y 2.5B activos por token, una ventana de contexto configurada de 524.288 tokens y 28 capas. La variante está orientada a inglés y código, y su propósito es la inferencia local en Apple Silicon mediante MLX-VLM, reduciendo ligeramente el peso del checkpoint (unos 310,7 MiB menos) para despliegues en dispositivo.

Es relevante porque demuestra una técnica sencilla de optimización de checkpoints para entornos con memoria limitada, manteniendo las capacidades de razonamiento, tool calling y contexto largo del modelo original, y porque ofrece un servidor compatible con la API de OpenAI listo para usar en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (transformer causal con Mixture of Experts) |
| Parametros totales | Aproximadamente 15B |
| Parametros activos | Aproximadamente 2.5B |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | MLX affine 4-bit, group size 128 |
| Idiomas soportados | Inglés (optimizado); vocabulario podado, con fallback a nivel de byte para otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (checkpoint cuantizado en 4 bits) |

Datos adicionales de arquitectura: hidden size 2.048; 32 query heads y 2 key-value heads con head dimension 128; capa 0 con MLP denso de tamaño intermedio 8.192; capas 1 a 27 con MoE de 160 expertos enrutados por capa, 16 expertos enrutados más 1 compartido activos por token y tamaño intermedio de experto 512; tamaño de vocabulario 90.795.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con atención multi-cabeza agrupada (32 cabezas de consulta y 2 de clave-valor, dimensión 128) y capas de alimentación hacia delante con Mixture of Experts en las capas 1 a 27. Cada capa MoE contiene 160 expertos enrutados, de los cuales se activan 16 más un experto compartido por token, con tamaño intermedio de 512 por experto. La primera capa usa un MLP denso de 8.192. El modelo tiene 28 capas y un tamaño oculto de 2.048.

Esta variante no ha recibido entrenamiento adicional: es una conversión de vocabulario del checkpoint openbmb/MiniCPM5-15B-A2.5B-MLX. Se eliminaron los tokens multilingües del tokenizador y las filas correspondientes de embedding y lm_head, conservando el vocabulario de inglés, código, símbolos técnicos y las piezas a nivel de byte necesarias para el tokenizador. La cuantización afín de 4 bits original se mantiene sin cambios. No se ha modificado el enrutamiento de expertos, la atención, la estructura de tokens de pensamiento ni el mecanismo de tool calling. Los detalles de entrenamiento del modelo base se documentan en el informe técnico de MiniCPM5 (arXiv:2506.07900), no incluido en la información disponible.

## Capacidades

- Generación de texto en inglés con razonamiento y cadena de pensamiento (tokens de pensamiento configurables, desactivables mediante `enable_thinking`).
- Generación de código en múltiples lenguajes, con vocabulario optimizado para código y símbolos técnicos.
- Tool calling y function calling, conservando la estructura de tokens del modelo original.
- Flujos agénticos y razonamiento multi-paso.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Conversación multi-turno.
- Inferencia local en Apple Silicon mediante MLX-VLM, con servidor compatible con la API de OpenAI.
- Capacidad multilingüe limitada: el vocabulario está podado a inglés y código; el fallback a nivel de byte permite codificar texto no inglés, pero sin el vocabulario multilingüe original.

## Casos de uso

- Asistente de código local en Apple Silicon: el modelo puede generar funciones, explicar conceptos (por ejemplo, ownership en Rust) y completar tareas de programación mediante MLX-VLM, aprovechando la cuantización de 4 bits para ejecutarse en memoria unificada de un Mac.
- Servidor local compatible con OpenAI: mediante `mlx_vlm.server` se expone un endpoint `/v1/chat/completions` que permite integrar el modelo en herramientas existentes (clientes de chat, frameworks de agentes) sin infraestructura en la nube.
- Procesamiento de documentos largos en local: la ventana de 524.288 tokens permite analizar repositorios, contratos o libros completos en una sola pasada, con la ventaja de privacidad del despliegue en dispositivo.
- Agentes con tool calling: la estructura de tokens de tool calling conservada permite construir asistentes que invocan funciones locales o APIs, con razonamiento multi-paso entre llamadas.
- Automatización de tareas de desarrollo: generación de tests, refactorización y revisión de código en pipelines locales, con latencia baja al evitar la red.
- Prototipado de aplicaciones de IA en macOS: el checkpoint sirve como base para experimentar con MoE de 15B/2.5B activos en entornos de desarrollo sin GPU dedicada.
- Chat conversacional en inglés con contexto extenso: atención al cliente o soporte técnico en inglés con historiales largos, ejecutado íntegramente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el payload de pesos es de aproximadamente 8,28 GiB (frente a 8,59 GiB del original), más overhead de tokenizador, KV cache y runtime. El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de pesos.
- GPU recomendadas: Apple Silicon (arm64) con memoria unificada suficiente para alojar el checkpoint y la caché KV; el runtime principal es MLX-VLM. No se proporcionan recomendaciones para GPU NVIDIA.
- Cabe en consumer GPU: el modelo está orientado a Apple Silicon; no hay datos sobre compatibilidad con GPU de consumo NVIDIA en la información disponible.
- Opciones de despliegue: MLX-VLM (generación y servidor compatible con OpenAI en el puerto 8080 por defecto). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-MLX-English | ~15B totales / ~2.5B activos | 524.288 | MLX 4-bit afín | Apache 2.0 | Hugging Face (MLX) |
| openbmb/MiniCPM5-15B-A2.5B-MLX | ~15B totales / ~2.5B activos | 524.288 | MLX 4-bit afín | Apache 2.0 | Hugging Face (MLX) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única diferencia verificable entre la variante y el modelo base es el vocabulario (90.795 frente a 130.560 tokens) y el tamaño del payload (unos 310,7 MiB menor); el resto de la arquitectura y pesos es idéntico.

## Limitaciones y advertencias

- Vocabulario podado: el modelo está optimizado para inglés y código; el rendimiento en otros idiomas puede degradarse respecto al modelo base, y el fallback a nivel de byte no restaura el vocabulario multilingüe eliminado.
- No es un fine-tune: no se ha realizado entrenamiento adicional, por lo que no hay garantía de mejora en ninguna tarea concreta respecto al base.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad; como modelo generativo causal, puede producir contenido incorrecto.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- El recuento de parámetros no está verificado; no debe usarse para estimar VRAM ni tamaño de pesos.
- Dependencia de runtime: requiere una revisión de MLX-VLM con soporte para MiniCPM5 MoE (el README apunta a un fork de Neywa-Labs) y Python 3.11 o superior en Apple Silicon.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OmAr-Kader-DeV/MiniCPM5-15B-A2.5B-MLX-English
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Informe técnico MiniCPM5: https://arxiv.org/pdf/2506.07900
- Guía de despliegue MLX-VLM: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/mlx.md
- Fork de MLX-VLM con soporte MiniCPM5 MoE: https://github.com/Neywa-Labs/mlx-vlm
