# TernaryNet/T-Qwen3.8-Flash-Next-GGUF

## Resumen

T-Qwen3.8-Flash-Next-GGUF es una cuantización ternaria del modelo Qwen3.8-Flash-Next (desarrollado por el equipo Qwen) publicada por TernaryNet para su uso con llama.cpp. El modelo emplea una arquitectura MoE (Mixture of Experts) y comprime los pesos del modelo original de aproximadamente 252 GB en BF16 hasta 37,81 GB de pesos principales, lo que corresponde a 2,41 bits por peso. El 96 % de esos pesos son de tres o cinco niveles.

La motivación principal es hacer viable la inferencia del modelo original en una única GPU de 48 GB manteniendo el contexto completo de 262.144 tokens. Según la model card, conserva el 98,9 % de la puntuación media del original en seis benchmarks de razonamiento, código y conocimiento, y decodifica entre 1,04 y 1,14 veces más rápido que la cuantización UD-IQ1_S de Unsloth en el mismo build.

El paquete incluye además la tabla n-gram de 28,8 GB (que puede residir en RAM del sistema), el codificador de visión original en BF16 sin cuantizar y la capa de predicción multi-token del original como modelo borrador para decodificación especulativa, que acelera la decodificación de una sola petición 1,36 veces.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; pesos de expertos enrutados en formato ternario y de cinco niveles empaquetado |
| Parametros totales | 125.743.752.064 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria y de cinco niveles (2,41 bits por peso), formatos empaquetados exactos; codificador de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (con archivo mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con arquitectura MoE. La versión de TernaryNet no reentrena el modelo: cuantiza los pesos de los expertos enrutados a formatos ternarios y de cinco niveles empaquetados, ejecutados mediante un fork de llama.cpp desarrollado por TernaryNet. Los pesos principales ocupan 37,81 GB, mientras que la tabla n-gram de 28,8 GB se mantiene separada y puede alojarse en la RAM del sistema.

El paquete conserva el codificador de visión original (torre de visión y proyector) convertido sin cuantización a BF16, con tensores idénticos byte a byte al archivo de codificador de Unsloth. También incluye la capa de predicción multi-token del original como modelo borrador para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activado durante los benchmarks.
- Razonamiento matemático: puntuaciones de 100,00 en AIME 2025 y 96,97 en HMMT February 2026.
- Generación de código: 87,14 en LiveCodeBench v6.
- Conocimiento general: 88,45 en MMLU-Pro (subconjunto de 1.203 preguntas) y 90,91 en GPQA Diamond.
- Seguimiento de instrucciones: 93,07 en IFEval (prompt-level strict).
- Capacidad multimodal de visión: lectura de imágenes PNG y JPEG mediante el codificador BF16 incluido; puntuación de 84,0 en RealWorldQA. Las imágenes WebP deben convertirse previamente.
- Contexto largo de 262.144 tokens, con soporte de tabla n-gram para decodificación acelerada.
- Decodificación especulativa mediante el modelo borrador de predicción multi-token incluido.
- Soporte de conversaciones multi-turno mediante plantilla de chat del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático de alta dificultad: el modelo mantiene puntuaciones cercanas al original en AIME 2025 (100,00) y HMMT February 2026 (96,97), por lo que es adecuado para resolución de problemas matemáticos complejos con verificación paso a paso y modo de pensamiento activado.
- Generación y revisión de código en producción: con 87,14 en LiveCodeBench v6 y contexto de 262.144 tokens, puede analizar repositorios completos y generar parches o revisiones de código en pipelines de CI/CD.
- Análisis de documentos extensos: la ventana de 262.144 tokens permite procesar informes, contratos o bases de código completas en una sola pasada, con la tabla n-gram en RAM para no penalizar la VRAM.
- Asistente multimodal con imágenes: el codificador de visión BF16 incluido permite responder preguntas sobre capturas, diagramas o fotografías en formato PNG y JPEG, con 84,0 en RealWorldQA.
- Despliegue en una única GPU de 48 GB: el modelo cabe con el contexto completo en 44,8 GB de VRAM (tabla n-gram en RAM), lo que lo hace adecuado para entornos con una sola RTX PRO 6000 o GPU equivalente.
- Servicio de inferencia con alta concurrencia: con 740,5 tokens/s en 16 peticiones simultáneas en una RTX PRO 6000, es viable para servicios de chat o generación de texto con múltiples usuarios concurrentes.
- Decodificación de baja latencia en una sola petición: el modelo borrador de predicción multi-token eleva la decodificación a 212 tokens/s en una petición, adecuado para asistentes interactivos.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron con llama-server sobre el fork de llama.cpp de TernaryNet, temperatura 1,0, top-p 0,95, top-k 20, min-p 0,05, semillas por respuesta, modo de pensamiento activado y plantilla de chat del original. El original se midió con pesos Q8_0 de Unsloth en el mismo entorno.

| Benchmark | Muestras | T-Qwen3.8 | UD-IQ1_S | Original |
|---|---|---|---|---|
| HMMT February 2026 | 8 | 96,97 | 96,21 | 98,48 |
| AIME 2025 | 8 | 100,00 | 99,17 | 99,58 |
| LiveCodeBench v6 | 2 | 87,14 | 82,86 | 89,71 |
| GPQA Diamond | 4 | 90,91 | 90,15 | 92,30 |
| MMLU-Pro (subconjunto de 1.203) | 2 | 88,45 | 88,15 | 89,11 |
| IFEval (prompt-level strict) | 2 | 93,07 | 93,16 | 93,44 |
| Media de los 6 | | 92,76 | 91,62 | 93,77 |

Rendimiento con distintos límites de salida (media de los seis benchmarks):

| Límite de salida | T-Qwen3.8 | UD-IQ1_S | Original |
|---|---|---|---|
| 262.144 tokens | 92,76 | 91,62 | 93,77 |
| 65.536 tokens | 86,97 | 86,33 | 88,95 |
| 32.768 tokens | 77,19 | 77,47 | 78,14 |

Visión:

| Benchmark | Muestras | T-Qwen3.8 | Original (model card) |
|---|---|---|---|
| RealWorldQA | 2 | 84,0 | 88,5 |

Velocidad en una NVIDIA RTX PRO 6000 (llama-batched-bench, 256 tokens generados por petición):

| Escenario | T-Qwen3.8 | UD-IQ1_S |
|---|---|---|
| Decodificación, 1 petición (prompt de 512 tokens) | 156,8 tokens/s | 146,8 tokens/s |
| Decodificación, 4 peticiones simultáneas | 404,5 tokens/s | 356,2 tokens/s |
| Decodificación, 16 peticiones simultáneas | 740,5 tokens/s | 665,3 tokens/s |
| Decodificación, 1 petición tras prompt de 131.072 tokens | 125,1 tokens/s | 120,5 tokens/s |
| Decodificación, 4 peticiones tras prompts de 131.072 tokens | 282,4 tokens/s | 262,2 tokens/s |
| Decodificación, 1 petición con modelo borrador | 212 tokens/s | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 44,8 GB con el contexto completo de 262.144 tokens, manteniendo la tabla n-gram de 28,8 GB en RAM del sistema. Los pesos principales ocupan 37,81 GB.
- GPU recomendadas: una única GPU de 48 GB, como NVIDIA RTX PRO 6000, es suficiente para el contexto completo. En GPUs de menor VRAM habría que reducir el contexto o mover parte de los pesos a RAM.
- Cabe en GPU de consumo: no disponible con confirmación en la información proporcionada; el requisito de 44,8 GB de VRAM supera la capacidad de las GPU de consumo habituales (RTX 4090 con 24 GB).
- Opciones de despliegue: llama.cpp (fork de TernaryNet, release t-qwen3.8-v2-4fa92f1) mediante llama-server y llama-batched-bench. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 156,8 tokens/s en una petición, 740,5 tokens/s en 16 peticiones simultáneas y 212 tokens/s con el modelo borrador, medidos en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Pesos principales | Bits por peso | Media de 6 benchmarks | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-Qwen3.8-Flash-Next | 37,81 GB | 2,41 | 92,76 (98,9 % del original) | 262.144 | qwen-community-1.0 | GGUF en Hugging Face |
| Unsloth UD-IQ1_S (Qwen3.8-Flash-Next) | 37,57 GB | no disponible | 91,62 (97,7 % del original) | 262.144 | no disponible | GGUF en Hugging Face |
| Qwen3.8-Flash-Next original (BF16) | ~252 GB | 16 | 93,77 | 262.144 | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next original (Q8_0) | no disponible | 8 | 93,77 (referencia del harness) | 262.144 | qwen-community-1.0 | GGUF de Unsloth |

## Limitaciones y advertencias

- Pérdida de precisión respecto al original: la media de los seis benchmarks cae 1,02 puntos (92,76 frente a 93,77), con mayor impacto en LiveCodeBench v6 (−2,57) y HMMT February 2026 (−1,52).
- En RealWorldQA la puntuación es 84,0 frente a 88,5 del original, aunque la comparación no es emparejada porque el original se midió con otro harness.
- Riesgo de alucinación: no se han publicado datos específicos sobre tasas de alucinación; al ser una cuantización agresiva a 2,41 bits por peso, la degradación en tareas abiertas puede ser mayor que en los benchmarks cerrados medidos.
- La cuantización requiere el fork de llama.cpp de TernaryNet; no funciona con el llama.cpp estándar ni con otros motores de inferencia.
- El servidor incluido en esta release solo lee imágenes PNG y JPEG; las imágenes WebP deben convertirse antes.
- La licencia qwen-community-1.0 puede imponer restricciones para uso comercial; debe revisarse el texto completo de la licencia antes de desplegar en producción.
- La tabla n-gram de 28,8 GB debe residir en RAM del sistema, lo que exige al menos esa cantidad de memoria adicional a la VRAM.
- Idiomas soportados no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes no confirmado en la información proporcionada.
- En los benchmarks, dos respuestas de este archivo y una de UD-IQ1_S quedaron sin finalizar en 262.144 tokens y se contabilizaron como incorrectas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es una publicación reciente sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TernaryNet/T-Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio y fork de llama.cpp de TernaryNet: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
