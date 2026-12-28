# nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-4bit es una cuantización en 4 bits del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep labs, publicada en formato MLX para su ejecución en Macs con Apple Silicon. Se trata de una variante "uncensored" de un modelo Mixture-of-Experts (MoE) derivado de la familia Qwen4, con procesador multimodal (`Qwen4Processor`) que permite entrada de imagen y texto (pipeline `image-text-to-text`). El modelo cuenta con una rama de pesos principales en 7 ficheros safetensors más un fichero adicional (`model-mtp.safetensors`, ~486 MiB) que sugiere soporte de multi-token prediction.

La ficha destaca por su orientación práctica: el autor declara una huella verificada de 24 ficheros con un total de 30,45 GiB de pesos en 4 bits, destinada a equipos con 48 GB o más de memoria unificada. Frente al checkpoint BF16 original, esta versión reduce drásticamente los requisitos de memoria a cambio de una posible pérdida de precisión en tareas sensibles. Su relevancia actual reside en la combinación de cuantización MLX nativa, capacidades multimodales y una política de licencia Apache-2.0 con NOTICE que permite uso comercial, algo poco común en modelos "uncensored".

La advertencia más importante es explícita en la model card: el modelo sigue instrucciones dañinas sin rechazos de seguridad por capas, por lo que requiere moderación externa antes de exponerse a usuarios finales o conectarse a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), multimodal imagen-texto (`Qwen4Processor`) |
| Parametros totales | No disponible de forma verificada; el nombre indica 35B totales, el autor advierte que el recuento no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él |
| Parametros activos | Aproximadamente 3B según la nomenclatura A3B; no verificado de forma independiente |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX-4bit, cuantización de pesos) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe; verificación en vivo en inglés, alemán y ruso (3/3) |
| Licencia | Apache-2.0 (con obligación de conservar NOTICE según §4(d)); atribución de cortesía solicitada para APIs alojadas |
| Formato de pesos | Safetensors (7 shards principales + `model-mtp.safetensors`), indexados con `model.safetensors.index.json`; librería MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) identificada con los tags `qwen4_moe` y `moe`, derivada de la familia Qwen4. El pipeline declarado es `image-text-to-text`, y el repositorio incluye `preprocessor_config.json` y `video_preprocessor_config.json`, lo que indica soporte multimodal de imagen (y potencialmente vídeo) mediante el procesador `Qwen4Processor`, que el autor confirma intacto en sus pruebas con `mlx-vlm`. La presencia de `model-mtp.safetensors` (~486 MiB) apunta a una cabeza de multi-token prediction, técnica habitualmente empleada para decodificación especulativa y aceleración de inferencia.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otros métodos de alineación. El autor describe el step de cuantización como una conversión completa e independiente a partir de los pesos BF16 verificados de `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0), con verificación en vivo de generación mediante `mlx-vlm` y sumas SHA-256 publicadas para los 24 ficheros del repositorio. El entrenamiento original del modelo base, su proceso de "unbounding" (eliminación de refusals) y cualquier otra innovación técnica no están documentados en la información disponible.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, chino y otros idiomas (verificado en alemán y ruso con `mlx-vlm`).
- Entrada multimodal imagen-texto mediante el procesador `Qwen4Processor`, con soporte declarado en el pipeline `image-text-to-text`.
- Posible soporte de vídeo, a tenor de `video_preprocessor_config.json` incluido en el repositorio.
- Multi-token prediction (fichero `model-mtp.safetensors`), orientado a acelerar la generación.
- Respuesta directa a instrucciones sensibles o dañinas sin rechazos de seguridad por capas (característica declarada del modelo "uncensored").
- Capacidad de razonamiento multi-paso, tool calling y function calling: no documentada en la información disponible.
- Capacidades de agente, thinking mode, audio y visión avanzada: no disponibles en la información proporcionada.

## Casos de uso

- Generación creativa sin filtros editoriales: el modelo está diseñado para responder a prompts literarios, narrativos o de ficción sin rechazos, lo que encaja en flujos de escritura creativa donde los modelos alineados suelen interrumpir con negativas. La cuantización 4 bits permite ejecutarlo en un Mac de 48 GB o más.
- Procesamiento de documentos con imágenes en escritorio local: gracias al pipeline `image-text-to-text` y al procesador multimodal intacto, puede analizar capturas, diagramas o páginas escaneadas en un entorno Apple Silicon sin depender de una API externa.
- Investigación sobre alineación y jailbreaks: al ser una variante explícitamente "uncensored", sirve como objeto de estudio para medir comportamientos de rechazo, sesgo o seguridad en comparación con el modelo Qwen4 base.
- Prototipado rápido en Mac con `mlx-vlm`: instalación mediante `pip install -U mlx-vlm` y generación con `python -m mlx_vlm.generate`, útil para evaluar respuestas multimodales antes de invertir en infraestructura GPU.
- Traducción y conversación multilingüe (en, zh, de, ru): la verificación en vivo en tres idiomas avala su uso en conversaciones multi-turno, aunque el autor no publica tablas de rendimiento por idioma en esta card (remite a la card BF16).
- Experimentación con multi-token prediction: el fichero `model-mtp.safetensors` permite a investigadores probar técnicas de decodificación especulativa con pesos públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización MLX-4bit. El autor remite explícitamente a la model card del modelo BF16 (`nokeepai/Qwen4-35B-A3B-Unbound`) para "16 benchmarks de BF16 emparejados", tablas de chat en 10 idiomas, el desglose por categorías de `unboundBench v3` y notas sobre trade-offs dentro del ruido de medición. La verificación en vivo solo reporta 3/3 aciertos en sondas de inglés, alemán y ruso con `mlx-vlm`, sin cifras de calidad.

## Requisitos de hardware

- Memoria unificada: el autor indica explícitamente que la versión MLX-4bit (30,45 GiB de pesos) está pensada para Macs con 48 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon con 48 GB o más (Series M con memoria unificada suficiente); no se documentan GPUs NVIDIA porque el formato MLX es específico de Apple Silicon.
- Cabida en GPU consumer: solo en Apple Silicon de gama alta con 48 GB+ de memoria unificada; no disponible para GPUs NVIDIA consumer en este formato (requeriría otra cuantización GGUF o similar, no publicada aquí).
- Opciones de despliegue: `mlx-vlm` (verificado en vivo por el autor), con ejemplo de comando en la propia card. Los ficheros safetensors y el indexado son compatibles con la librería MLX; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput estimados: no disponibles.
- Espacio en disco: repositorio de 165,9 GB según Hugging Face, de los cuales los ficheros de pesos verificados suman 30,45 GiB; el resto incluye ficheros auxiliares y duplicados del tokenizador en `tokenizer-compat/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-4bit (este) | ~35B MoE / ~3B activos (no verificado) | No disponible | Safetensors MLX-4bit | Apache-2.0 + NOTICE | HF `nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit` |
| Qwen4-35B-A3B-Unbound (BF16) | ~35B MoE / ~3B activos (no verificado) | No disponible | Safetensors BF16 | Apache-2.0 + NOTICE | HF `nokeepai/Qwen4-35B-A3B-Unbound` |
| Qwen4-35B-A3B (base, sin "Unbound") | ~35B MoE / ~3B activos (no verificado) | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada. La comparación entre la versión MLX-4bit y la BF16 del mismo autor solo puede establecerse por tamaño de pesos (30,45 GiB frente a un tamaño BF16 no indicado) y por la advertencia de posibles trade-offs de calidad dentro del ruido.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo no incluye capas de rechazo de seguridad, lo que puede amplificar sesgos o respuestas dañinas.
- Riesgo de alucinación: no evaluado en la información disponible; las cuantizaciones de 4 bits suelen introducir degradación adicional en tareas de razonamiento y matemáticas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución, pero obliga a conservar el fichero `NOTICE` (§4(d)); para APIs alojadas el autor agradece (no exige) atribución a "Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)".
- Seguridad en producción: el modelo "sigue instrucciones dañinas" sin rechazos por capas; el autor exige moderación independiente y controles de aprobación antes de exponerlo a usuarios finales o conectar herramientas.
- Contexto e idiomas: la longitud de contexto no está publicada; el soporte multilingüe se limita a lo declarado (en, zh, multilingüe) con pruebas puntuales en de y ru, sin tablas de calidad.
- Especificidad de plataforma: el formato MLX-4bit está restringido a Apple Silicon; no se publican cuantizaciones GGUF ni pesos para GPUs NVIDIA en esta versión.
- Recuento de parámetros: la propia ficha advierte que el conteo no está verificado y no debe usarse para deducir VRAM; el tamaño del repositorio (165,9 GB) no refleja el tamaño real de los pesos (30,45 GiB).
- Estado del modelo: versión v2.0 cuantizada; puede haber desactualizaciones o incompatibilidades con futuras versiones de `mlx-vlm` no documentadas.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Hugging Face (modelo base BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Perfil del autor en Hugging Face: https://huggingface.co/nokeepai
- Cheatsheet SHA-256 de ficheros: `SHA256SUMS.txt` en el repositorio de Hugging Face
- Web del autor: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API alojada (Qwen4 Unbound v1.4, pago por token): https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- X del autor: https://x.com/nokeepai
- X del autor principal: https://x.com/nikshepsvn
- X de miembro del equipo: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
