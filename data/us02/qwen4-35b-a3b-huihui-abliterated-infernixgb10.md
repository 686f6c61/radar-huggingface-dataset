# US02/Qwen4-35B-A3B-huihui-abliterated-InfernixGB10

## Resumen

Qwen4-35B-A3B-huihui-abliterated-InfernixGB10 es una conversión de pesos de un modelo derivado de la familia Qwen4, en concreto una variante "abliterated" (con los mecanismos de rechazo suprimidos) publicada por huihui-ai y posteriormente empaquetada por el usuario US02 para el fork de Infernix orientado al hardware GB10 de NVIDIA (DGX Spark, arquitectura sm_121a). El modelo de partida es un Mixture-of-Experts de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, lo que lo sitúa en la categoría de modelos grandes pero eficientes en cómputo por token.

La relevancia de esta ficha es doble: por un lado documenta un modelo sin censura orientado a investigación sobre alineamiento y comportamiento de modelos; por otro, ilustra un formato de despliegue muy específico (receta híbrida con expertos en NVFP4 y proyecciones densas en Q8) pensado para hardware de escritorio de gama alta con acelerador GB10. No es un modelo pensado para uso general en producción estándar, sino para entornos experimentales con el stack Infernix.

La información pública disponible es muy escasa: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card se limita a describir el proceso de conversión y el comando de servicio. Muchos datos técnicos (idiomas, benchmarks, composición del dataset) no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4; receta de cuantización híbrida qwen4_35b_a3b_dense8 |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | ~3B (según nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Híbrida: expertos en NVFP4, proyecciones densas en Q8; drafter companion en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del stack Infernix), más fichero `.ngram` de volumen n-gram |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture-of-Experts de la familia Qwen4, con 35B parámetros totales y unos 3B activos por token. Sobre esa base, huihui-ai aplicó una técnica de "abliteration", que consiste en identificar y suprimir la dirección de activación asociada al rechazo en el espacio latente, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se dispone de detalles sobre el dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO.

La conversión de US02 aplica la receta `qwen4_35b_a3b_dense8`, que mantiene los expertos en NVFP4 (formato de 4 bits de NVIDIA) y cuantiza las proyecciones densas a Q8. Además incluye cabezas "proposal + screened", volumen n-gram y un drafter companion DFlash2 (decodificación especulativa) convertido desde RadixArk/Qwen4-35B-A3B-Dflash2 con receta qwen3_8_flash_next_dflash2 en Q8. El resultado es un paquete optimizado para el fork de Infernix sobre GB10 (sm_121a), con decodificación especulativa y n-gram volume para acelerar la generación.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4.
- Modo sin censura (abliterated): responde a peticiones que el modelo original rechazaría.
- Decodificación especulativa mediante drafter DFlash2, con `--draft-tokens auto` y `--lm-head-draft`.
- Aceleración por volumen n-gram (`--ngram-volume`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta una versión sin mecanismos de rechazo frente a la original, comparando respuestas en conjuntos de prompts sensibles en entornos controlados.
- Despliegue en DGX Spark / GB10: el paquete está específicamente convertido para sm_121a, por lo que sirve para probar el stack Infernix en hardware de escritorio con acelerador GB10.
- Evaluación de cuantización híbrida NVFP4/Q8: útil para medir la pérdida de calidad al mantener expertos en 4 bits y proyecciones densas en 8 bits frente al modelo en precisión completa.
- Benchmarking de decodificación especulativa: el drafter DFlash2 y el n-gram volume permiten estudiar ganancias de throughput en generación autoregresiva sobre GB10.
- Generación de texto creativo sin restricciones: para proyectos donde se requiere un modelo que no aplique filtros de contenido, con la debida supervisión.
- Prototipado de pipelines de inferencia con formato `.infernix`: sirve como referencia para convertir otros modelos MoE al formato y receta dense8.
- Estudio de la técnica de abliteration: comparar activaciones y respuestas con el modelo base huihui-ai para analizar qué direcciones latentes se suprimen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,4 GB, lo que da una idea del tamaño en disco de los pesos cuantizados; la VRAM necesaria para inferencia será similar o algo superior, no disponible con precisión.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, sm_121a) es el objetivo explícito del paquete; otras GPU no están documentadas.
- ¿Cabe en GPU consumer? No disponible; el formato `.infernix` está atado al fork de Infernix para GB10, por lo que no es directamente portable a RTX 4090 u otras consumer sin reconversión.
- Opciones de despliegue: `infernix-serve` con los argumentos indicados en la model card (`--ngram-volume`, `--spec dflash2`, `--draft-model`, `--draft-tokens auto`, `--lm-head-draft`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-huihui-abliterated-InfernixGB10 | 35B | ~3B | no disponible | Apache 2.0 | HF, formato `.infernix` |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (base) | 35B | ~3B | no disponible | Apache 2.0 | HF, safetensors |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | HF |

La comparativa con alternativas de la misma categoría (otros MoE de ~35B con ~3B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha suprimido el mecanismo de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado; requiere supervisión humana y filtros externos en cualquier uso real.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks, y la cuantización agresiva (NVFP4 en expertos) puede degradar la calidad frente al modelo original.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe adecuado.
- Licencia Apache 2.0 permite uso comercial, pero el carácter abliterated y la falta de garantías hacen desaconsejable su uso en producción orientada al usuario final sin auditoría.
- Formato `.infernix` propietario: no es portable a otros runners; requiere el fork Infernix-dgx-spark-gb10 en un commit concreto (`fe66f34b`).
- Dependencia de hardware muy específica (GB10, sm_121a): no hay soporte documentado para otras GPU.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de calidad.
- El drafter DFlash2 y el n-gram volume añaden complejidad operativa y posibles inconsistencias entre modelo principal y borrador.

## Enlaces

- Hugging Face: https://huggingface.co/US02/Qwen4-35B-A3B-huihui-abliterated-InfernixGB10
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fork Infernix para GB10: eugene-kamenev/Infernix-dgx-spark-gb10 (commit @fe66f34b)
