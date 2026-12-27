# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16 es un empaquetado cuantizado del modelo abierto Qwen4-35B-A3B de Qwen, preparado por el usuario Youssofal para ejecutarse localmente en Macs con Apple Silicon (series M1 y M2) mediante el motor MTPLX. El modelo original es un Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos por token, una ventana de contexto de 1 millón de tokens y capacidades de visión, orientado a código, razonamiento y agentes.

El pack que nos ocupa ocupa 52,22 GB e incluye una cuantización de 8 bits en grupos de 64 para todos los expertos, la atención, la tabla de embeddings y la cabeza de salida, mientras que la torre de visión (333 tensores) se conserva en FP16. Incluye además una tabla de n-gramas de 20.000 millones de parámetros en 4 bits (12,80 GB), una cabeza de borrador propia y decodificación especulativa con verificación exacta por regla de rechazo.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con contexto de 1M y visión en hardware de consumo Apple Silicon con 64 GB o más de memoria unificada, sin recurrir a GPUs dedicadas ni a servidores en la nube, manteniendo una divergencia KL media de 0,0211 frente al original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4 MoE) con tabla de n-gramas y cabeza de borrador para decodificación especulativa (multi-token prediction) |
| Parametros totales | 35.000 millones (modelo original); tabla de n-gramas adicional de 20.000 millones |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 8 bits en grupos de 64 para expertos, atención, embeddings y salida; 4 bits para la tabla de n-gramas; torre de visión en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, diseñado por Qwen para tareas de código, razonamiento y procesamiento de imágenes. Incluye una tabla de n-gramas de 20.000 millones de parámetros que almacena secuencias de palabras y una cabeza de borrador propia para predicción multi-token.

MTPLX explota esa cabeza de borrador para decodificación especulativa: propone varios tokens por paso y cada token propuesto se verifica con el modelo completo mediante la regla de rechazo exacta, de modo que una propuesta incorrecta se descarta con un pequeño coste temporal y la distribución de salida del modelo se mantiene intacta.

La cuantización de este pack no emplea rotación de Hadamard ni GPTQ (el autor indica que a 8 bits no son necesarias). El KV cache, la atención y las activaciones se mantienen en 16 bits por defecto; solo se cuantizan si se activa el modo S-Mode. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni sobre un proceso de RLHF o DPO aplicado al modelo base en la información proporcionada.

## Capacidades

- Generación de texto y chat multi-turno con prompts de hasta 1.000.000 de tokens de contexto.
- Razonamiento y resolución de problemas, incluidos matemáticas y código.
- Comprensión de imágenes mediante la torre de visión (pipeline image-text-to-text).
- Tool calling y function calling, según los tags de la model card.
- Flujos de agentes y razonamiento multi-paso; la model card menciona compatibilidad directa con Claude Code, Codex, OpenCode, Pi y Hermes.
- Generación de código asistida con decodificación especulativa.
- Ejecución local en macOS 14 o superior sobre Apple Silicon (M1 y M2), con APIs compatibles con OpenAI y Anthropic expuestas por el servidor MTPLX en 127.0.0.1:8000.
- Modo de cuantización opcional S-Mode (cuantización del KV cache y activaciones a 8 bits) para reducir el consumo de memoria.

## Casos de uso

- Asistente de programación local en MacBook Pro: integrar el modelo mediante `mtplx start claude-code` o el servidor OpenAI/Anthropic para autocompletar y revisar código sin salir del equipo ni enviar datos a servicios externos.
- Agentes autónomos de desarrollo: usar el soporte de tool calling y multi-paso con Codex u OpenCode para tareas de refactorización, creación de tests y corrección de errores sobre repositorios locales.
- Análisis de documentos extensos: aprovechar la ventana de 1M tokens para resumir, buscar información o razonar sobre manuales, expedientes o libros completos en una misma conversación.
- Atención al cliente automatizada: gestionar conversaciones multi-turno con historial largo gracias a la ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncado.
- Procesamiento de imágenes con texto: describir capturas, diagramas o documentación escaneada mediante la torre de visión FP16 en un pipeline image-text-to-text.
- Inferencia sensible a la privacidad: ejecutar el modelo completamente en local en Mac Studio o MacBook Pro con 64 GB o más, evitando el envío de datos a la nube.
- Evaluación de calidad de modelos cuantizados: usar este pack como referencia de 8 bits con divergencia KL medida (0,0211) frente al BF16 original para comparar estrategias de cuantización.

## Benchmarks y rendimiento

Métricas de calidad frente al original de Qwen en BF16 (textos de 12.000 tokens o más; media de divergencia KL y tasa de coincidencia top-1):

| Pack | Descarga | Expertos | Divergencia KL media | Coincidencia top-1 | KL media en chats de código |
|---|---|---|---|---|---|
| Bare Speed FP16 | 35,72 GB | 4 bits | 0,0379 | 93,4 % | 0,0182 |
| Optimized Speed FP16 | 38,32 GB | 4 bits, 19 capas en 8 bits | 0,0328 | 93,8 % | 0,0158 |
| Optimized Quality FP16 | 52,22 GB | 8 bits | 0,0211 | 95,2 % | 0,0094 |

Rendimiento de Optimized Speed FP16 en un M5 Max siguiendo la ruta de código de un M1 Max (ya caliente, una ejecución por prueba, medido el 26 de diciembre de 2026):

| Prueba | MTPLX 3.1.0 | MTPLX 3.2.0 |
|---|---|---|
| Escritura en chat (tokens/s) | 62 | 90 |
| Escritura de código corto (tokens/s) | 92 | 144 |
| Lectura de prompt de 30.000 tokens (tokens/s) | 746 | 1.035 |
| Primera palabra tras ese prompt (s) | 40,9 | 29,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni mediciones en un M1 o M2 reales en la información disponible.

## Requisitos de hardware

- Memoria unificada: al menos 64 GB en Apple Silicon; el pack ocupa unos 40 GiB en memoria según el autor. El tamaño del repositorio es de 52,22 GB en disco.
- Tabla de n-gramas: 12,80 GB; permanece en SSD con equipos de hasta 128 GB de memoria y pasa a memoria a partir de 192 GB.
- GPU: Apple Silicon M1 o M2; la model card recomienda este pack FP16 para M1/M2 con 96 GB o más y la variante Optimized Speed FP16 para M1/M2 con 48 a 95 GB. En M3, M4 o M5 con 96 GB o más se recomienda Optimized Quality (sin FP16 en el nombre).
- No está previsto su uso en GPUs NVIDIA ni AMD; es exclusivo de macOS 14 o superior y Apple Silicon. No cabe en tarjetas de consumo con 24 GB ni en Apple Silicon de 32 GB (el autor remite a modelos más pequeños como Inkling 2 Mini).
- Despliegue: MTPLX 3.0 o superior (`brew install youssofal/mtplx/mtplx` o `pip install mtplx`), con servidor compatible con las APIs de OpenAI y Anthropic en 127.0.0.1:8000, o la aplicación MTPLX. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no hay mediciones sobre este pack FP16 en concreto; los datos disponibles corresponden a Optimized Speed FP16 en un M5 Max (entre 90 y 144 tokens/s de generación y entre 29,5 y 40,9 s de tiempo hasta la primera palabra tras un prompt de 30.000 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Divergencia KL vs BF16 | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Optimized Quality FP16 (este) | 35B totales / 3B activos | 1M tokens | 8 bits (4 bits n-gramas) | 0,0211 | Apache 2.0 | Apple Silicon M1/M2 con 96 GB o más |
| Optimized Speed FP16 | 35B totales / 3B activos | 1M tokens | 4 bits (19 capas en 8 bits) | 0,0328 | Apache 2.0 | Apple Silicon M1/M2 con 48 a 95 GB |
| Bare Speed FP16 | 35B totales / 3B activos | 1M tokens | 4 bits | 0,0379 | Apache 2.0 | Apple Silicon M1/M2 con 48 a 95 GB (estimado por la tabla de memoria) |
| Qwen4-35B-A3B original | 35B totales / 3B activos | 1M tokens | BF16 | referencia | Apache 2.0 | Requiere hardware con capacidad para BF16 |

No se dispone de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado mediciones reales en un M1 o M2; todos los datos de velocidad son extrapolaciones desde un M5 Max ejecutando la ruta de código de M1 Max y no deben tomarse como rendimiento garantizado.
- El pack requiere macOS 14 o superior, MTPLX 3.0 o superior y hardware Apple Silicon; no es portable a otros sistemas.
- La cuantización introduce divergencia respecto al modelo original: 0,0211 de KL media y 95,2 % de coincidencia top-1, lo que implica diferencias en la distribución de salida.
- La tabla de n-gramas de 12,80 GB queda en SSD en equipos con 128 GB o menos, lo que puede penalizar la latencia respecto a tenerla en memoria.
- El modo S-Mode (KV cache y activaciones a 8 bits) reduce el consumo de memoria a costa de más divergencia; el comportamiento por defecto mantiene 16 bits.
- Riesgo de alucinación inherente a un modelo generativo; no se han publicado evaluaciones de sesgo ni de robustez en la información disponible.
- Idiomas soportados no disponibles: el modelo está orientado a código, razonamiento y visión, pero no se detallan coberturas multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir además las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La model card se refiere a una familia de packs con nombres similares (Optimized Quality, Optimized Speed, Bare Speed, con y sin FP16); es necesario seleccionar el que corresponde a la generación del chip (M1/M2 frente a M3/M4/M5) para no incurrir en problemas de memoria.
- El autor indica que las pruebas de chats de código de Bare Speed se realizaron antes de cambiar tres de sus capas de 4 a 8 bits, por lo que las cifras no son estrictamente comparables entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del motor MTPLX: https://mtplx.com
- Variante Optimized Quality (M3/M4/M5): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Variante Inkling 2 Mini FP16 (para equipos de 32 GB): https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
