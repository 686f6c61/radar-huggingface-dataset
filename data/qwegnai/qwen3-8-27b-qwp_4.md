# qwegnai/Qwen3.8-27B-QWP_4

## Resumen

Qwen3.8-27B-QWP_4 es un pack de pesos cuantizados del modelo Qwen3.8-27B de Qwen, empaquetado por el usuario qwegnai para el motor de inferencia Qwegn, un runtime escrito en Swift y Metal 4 orientado exclusivamente a Apple Silicon. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión del checkpoint original a un contenedor propietario denominado QWP1, con cuantización híbrida HQ4_G32_M5 más capas en BF16, lo que resulta en 5,69 bits por parámetro y un tamaño de repo de 18,40 GiB.

El modelo base es un transformer denso híbrido de 64 capas y 27.780 millones de parámetros, con 48 capas Gated-DeltaNet y 16 capas de atención completa, atención GQA de 24 cabezas de consulta y 4 de clave-valor, cabeza MTP y torre de visión. Su contexto nativo es de 262.144 tokens, ampliable en inferencia hasta cerca de 1M mediante YaRN y Latent Sparse Attention (LSA), una técnica incluida en este pack a través de un sidecar `model.qlsa`.

La relevancia de este pack es acotada y muy específica: demuestra que un modelo de 27B puede servirse en un Mac con memoria unificada a velocidades de prefill de 1.043 tok/s en 4K y decodificación especulativa de hasta 154 tok/s, con recuperación de aguja 3/3 hasta 1M de tokens. Para el resto de la comunidad, sin embargo, el formato QWP1 solo carga en Qwegn, lo que limita severamente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido de 64 capas: 48 Gated-DeltaNet + 16 full-attention, GQA 24Q/4KV, cabeza MTP, torre de visión |
| Parametros totales | 27,78 B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensión en inferencia probada cerca de 1M con YaRN + LSA |
| Tipos de cuantizacion | HQ4_G32_M5 + BF16 (5,69 bits/param); KV cache en q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina 48 capas Gated-DeltaNet (un mecanismo de estado recurrente con compuertas) con 16 capas de atención completa distribuidas en la pila. La atención usa GQA con 24 cabezas de consulta y 4 de clave-valor, con dimensión oculta de 5.120. Incorpora una cabeza MTP (multi-token prediction) que habilita decodificación especulativa nativa, y una torre de visión que en este pack se ejecuta en Metal FP16 con un tiempo de codificación de 812,2 ms.

Este pack concreto no aporta información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La contribución técnica del pack es la cuantización HQ4_G32_M5 (grupos de 32 con escala de 5 bits) y el sidecar LSA, que restringe cada consulta de atención completa a los tokens sumidero, los bloques de 4 tokens más similares (k = 2.048 tokens) y una ventana local de 512 tokens, reduciendo el coste cuadrático del prefill en contextos largos.

## Capacidades

- Generación de texto y conversación multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento y evaluación de API: 100% de capacidad y fidelidad, 86,4% de agilidad (76/88) y 100% en tareas de API (291/291) según `llmprobe --full`.
- Generación de código: 75/100 en Code-100, con 88% en HumanEval (44/50) y 31/50 en MBPP con razonamiento desactivado.
- Decodificación especulativa sin pérdida mediante drafters DSpine-b16 y DFlash2, con tasas de aceptación τ de hasta 10,58.
- Procesamiento de visión a través de la torre ViT nativa en Metal FP16.
- Recuperación en contexto largo: 3/3 agujas en pruebas de 64K a 1M de tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos en un Mac: con 262K tokens nativos y extensión a 1M, el modelo puede ingerir bases de código enteras y responder preguntas cruzadas entre ficheros, aprovechando el prefill de 831-914 tok/s en contextos de 10K a 1M.
- Asistentes de documentación técnica larga: resumen y extracción de información de manuales o normativas de cientos de miles de tokens, con recuperación de aguja verificada 3/3 a todas las longitudes probadas.
- Desarrollo asistido por código en local: los 75/100 en Code-100 y el 88% en HumanEval lo hacen viable para autocompletado y generación de tests en un flujo de trabajo sobre Apple Silicon, sin depender de la nube.
- Prototipado de agentes con decodificación rápida: los 148-154 tok/s en modo especulativo permiten iteraciones de agente multi-paso con latencia percibida baja en un M5 Max.
- Evaluación de modelos en hardware de consumo: útil para investigadores que quieran medir comportamiento de un 27B en memoria unificada de 128 GB con KV cache q4.
- Procesamiento de documentos con imagen: la torre de visión permite extracción de información de capturas, diagramas o páginas escaneadas en 812 ms por imagen.
- Servicio de inferencia personal: con TTFT en caliente de 6-29 ms y caché de prompt, adecuado para un asistente local de uso individual.

## Benchmarks y rendimiento

Rendimiento medido en Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), macOS 26+, `llmprobe v0.6.16-v0.6.17`, KV q4 y temperatura 0.

| Metrica | Resultado |
|---|---|
| Prefill 4K | 1.043 tok/s (993 mediana) |
| Prefill 10K | 850 tok/s |
| Prefill 64K (e-means) | 914 tok/s |
| Prefill 1M (e-means-4096) | 831 tok/s |
| TTFT en frío | 94-113 ms |
| TTFT con caché en caliente | 6-29 ms (2,23M-2,33M tok/s a 65,5K) |
| Decodificación serial estándar | 31,2-32,9 tok/s |
| Decodificación especulativa DSpine-b16 | 148,0 tok/s pico / 144,1 tok/s serve / 106,2 tok/s CLI (d=15, τ=10,58) |
| Decodificación especulativa DFlash2 | 154,2 tok/s serve / 109,9 tok/s CLI greedy (τ=6,37) / 96,2 tok/s GPU (T=1,0) |
| Decodificación a 1M tokens | 35,6 tok/s (e-means) / 36,5 tok/s (Ward-512) |
| Recuperación de aguja 64K-1M | 3/3 en todas las longitudes |
| Razonamiento / API / Código | 100% Cap, 100% Fid, 86,4% Ag, 291/291 API |
| Code-100 | 75/100 (44/50 HumanEval, 31/50 MBPP) |
| Codificación ViT en Metal FP16 | 812,2 ms (4,12× frente a 3.348,6 ms en AMX) |

Ganancia de LSA frente a atención densa en prefill: 1,36× a 64K, 1,94× a 160K, 2,55× a 262K, con ahorro de 41,8 s de TTFT a 524K y 40,5 s a 1M. Los resultados de contexto corto provienen de cargas de trabajo distintas y no constituyen una comparación controlada.

## Requisitos de hardware

- Memoria: el pack ocupa 18,40 GiB en disco; en ejecución requiere memoria unificada suficiente para pesos más KV cache q4. Con 128 GB se ejecuta con holgura; con 32-64 GB es probable pero no está confirmado en la información disponible.
- GPU: exclusivamente Apple Silicon con Metal 4 y macOS 26 o superior. El rendimiento reportado corresponde a un M5 Max de 40 núcleos de GPU; no hay datos para M1, M2, M3 o M4.
- GPU de consumo tipo NVIDIA: no compatible. El formato QWP1 no carga en CUDA ni en ROCm.
- Despliegue: únicamente el motor Qwegn (Swift + Metal 4, repositorio en GitHub). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Throughput y latencia: prefill de 831-1.043 tok/s, decodificación de 31-33 tok/s en serie y 148-154 tok/s con drafter especulativo, TTFT de 6-113 ms según caché.
- Drafters opcionales: `Qwen3.8-27B-DSpine-b16-QWP_4` y `Qwen3.8-27B-DFlash2-QWP_4`, ambos también en formato QWP1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-27B-QWP_4 (este pack) | 27,78 B | 262K nativo, ~1M extendido | QWP1 | Apache 2.0 | Solo Qwegn en Apple Silicon |
| Qwen/Qwen3.8-27B (upstream) | 27,78 B | 262.144 | safetensors | Apache 2.0 | vLLM, TGI, transformers, etc. |
| Qwen3.8-27B-DSpine-b16-QWP_4 | 27,78 B + drafter | 262K | QWP1 | Apache 2.0 | Solo Qwegn (drafter especulativo) |
| Qwen3.8-27B-DFlash2-QWP_4 | 27,78 B + drafter | 262K | QWP1 | Apache 2.0 | Solo Qwegn (drafter especulativo) |

No se dispone de datos de benchmarks del upstream Qwen3.8-27B en la información proporcionada, por lo que no es posible comparar rendimiento bruto entre el original y este pack más allá de las métricas de velocidad del motor Qwegn.

## Limitaciones y advertencias

- Portabilidad nula: el contenedor QWP1 solo carga en el motor Qwegn; no funciona en vLLM, llama.cpp, Ollama, TGI, MLX ni transformers. Cualquier uso fuera de Apple Silicon con Qwegn es inviable.
- Dependencia de un único mantenedor: el motor Qwegn y el pack los publica el mismo usuario (qwegnai), con 100 descargas y 0 likes, lo que implica un riesgo de mantenimiento y soporte elevado.
- La extensión a 1M de tokens es una técnica de inferencia (YaRN + LSA), no entrenamiento adicional; la calidad más allá de 262.144 tokens no está garantizada.
- El resultado 3/3 de recuperación de aguja corresponde a un único ejercicio de tres agujas y no constituye una garantía de precisión general en contexto largo.
- La decodificación especulativa variacional puede alterar la salida respecto a una decodificación greedy exacta.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni evaluación de seguridad del modelo base en la documentación disponible.
- Los benchmarks de código se realizaron con razonamiento desactivado y sobre 50 tareas de HumanEval y 50 de MBPP, una muestra reducida.
- El rendimiento medido depende de la carga de trabajo y de la temperatura del equipo; no se han publicado resultados en otros chips Apple.
- Licencia Apache 2.0 permite uso comercial, pero la práctica viabilidad comercial queda limitada por la dependencia del runtime propietario.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Drafter DSpine-b16: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4
- Drafter DFlash2: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
