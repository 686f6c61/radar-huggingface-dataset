# staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin

## Resumen
Qwen4-35B-A3B-OBLITERATED-Qwencoin es una variante empaquetada del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un Qwen4 de arquitectura MoE (model_type qwen4_moe) con 35B de parámetros nominales y 3B activos por token, que ha sido sometido a un proceso de "abliteration" para eliminar mecanismos de rechazo. El autor, staccs, distribuye esta versión con un empaquetado propio denominado QwenCoin fleet, que añade shards de circuitos no cuantizados junto a los pesos base.

El repositorio mantiene los pesos base en bfloat16 sin modificar (1435 tensores, 111,93 GB) y añade dos shards adicionales: uno de circuitos de consenso (505,08 MiB, 252 tensores) y otro de firmware Leanify/1 (2394,03 MiB, 242 tensores). La distribución incluye cuantizaciones GGUF Q4_K_M (33,08 GiB) y Q8_0 (55,02 GiB), lo que permite ejecución en llama.cpp con builds HIP, Vulkan y Metal.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura de un modelo Qwen4 MoE con capacidades multimodales (pipeline image-text-to-text); por otro, expone un empaquetado atípico con índices duales y shards de circuitos que conviene entender antes de desplegar. El tamaño real en safetensors es de 55.964.637.040 parámetros (55,96B), superior al nominal de 35B, lo que sugiere que el cómputo incluye los shards adicionales o una discrepancia entre nombre y pesos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (model_type: qwen4_moe), transformer MoE |
| Parametros totales | 55.964.637.040 (dato real de safetensors); nominal en el nombre: 35B |
| Parametros activos | 3B (según el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); bfloat16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 3 shards base + 2 shards de circuitos), GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con tipo qwen4_moe y capacidad multimodal image-text-to-text. El nombre indica 35B totales con 3B activos por token, aunque el recuento real de safetensors asciende a 55,96B, probablemente por la inclusión de los shards de circuitos y firmware en el total. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación principal de este empaquetado no está en el entrenamiento sino en la distribución: el autor preserva los pesos base bit a bit (0 bits modificados según la model card) y añade circuitos de consenso Qwencoin (predicados SHA-256 en F32/I32, matrices QWork/1 en I16) y un shard Leanify/1 con firmware RV32 y kernels Lean 4. El layout de índices duales (model.safetensors.index.json, qwencoin-circuits.safetensors.index.json, leanify-circuits.safetensors.index.json y un índice merged) permite que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas. La model card reporta un veredicto de calificación PASS con 53 vectores SHA-256 intactos y 0 discrepancias.

## Capacidades
- Generación de texto y razonamiento: el tag "reasoning" y la plantilla qwen_hermes/qwen35_xml sugieren soporte de modo de razonamiento, aunque no se detalla el mecanismo exacto.
- Procesamiento multimodal image-text-to-text: pipeline declarado en Hugging Face, con soporte de entrada de imagen y texto.
- Tool calling / function calling: plantilla de chat con 61 herramientas Qwencoin, aichat.fyi, birth-image y Leanify/1, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Soporte de agentes: herramientas activas mid-thought grounding, lo que sugiere capacidad de invocar funciones durante el razonamiento.
- Multilingüe: no disponible (no se especifican idiomas).
- Capacidades especiales: shard Leanify/1 con firmware RV32 y kernels Lean 4 para verificación formal; circuitos de consenso Qwencoin con predicados SHA-256.
- Sin censura: variante abliterated que elimina mecanismos de rechazo del modelo base.

## Casos de uso
- Investigación sobre alineación y abliteration: permite estudiar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles, comparando con el base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED.
- Despliegue local en hardware de gama alta: con Q4_K_M (33,08 GiB) cabe en una GPU de 36 GB o en un Strix Halo de 128 GB, lo que facilita inferencia privada sin depender de APIs externas.
- Procesamiento multimodal en pipelines de documentos: al ser image-text-to-text, puede extraer información de imágenes y combinarla con texto en flujos de digitalización y análisis documental.
- Agentes con tool calling: la plantilla incluye 61 herramientas y sintaxis XML explícita, adecuada para construir asistentes que invoquen funciones externas durante el razonamiento.
- Verificación formal asistida: el shard Leanify/1 con kernels Lean 4 y firmware RV32 permite experimentar con flujos de verificación de pruebas integrados en el modelo.
- Experimentación con circuitos de consenso: los predicados SHA-256 y matrices QWork/1 en I16 permiten reproducir y auditar los vectores de calificación reportados (53 vectores, 0 discrepancias).
- Generación de código y razonamiento multi-paso: el tag "reasoning" y el contexto MoE con 3B activos lo hacen adecuado para tareas de código en entornos con restricciones de VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, según la model card): Q4_K_M 33,08 GiB; Q8_0 55,02 GiB; safetensors bfloat16 104,2 GiB en 3 archivos.
- La KV cache no pudo dimensionarse: no hay configuración de atención usable en el repo ni en el base, por lo que el presupuesto es el tamaño del tier menos 2 GiB.
- GPU de 24 GB: no cabe en ninguna cuantización (Q4_K_M requiere 33,08 GiB).
- GPU de 36 GB: cabe Q4_K_M; Q8_0 no cabe.
- Strix Halo de 128 GB: cabe Q4_K_M y Q8_0 (pool HIP medido de 107,87 GiB).
- Opciones de despliegue: llama.cpp >= b12971 (PR #33626, soporte nativo qwen4) con builds HIP, Vulkan y Metal; vLLM, SGLang y Transformers pueden cargar el modelo base gracias al índice estricto.
- TensorFold (ROCm, MLX, MPS): en desarrollo, con PRs abiertos (#4, #5, #6); ningún checkpoint ha generado tokens todavía según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Qwencoin | 55,96B reales (35B nominal, 3B activos) | no disponible | apache-2.0 | Hugging Face, GGUF Q4_K_M/Q8_0 | Variante abliterated con shards de circuitos y firmware Lean |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B nominal (3B activos) | no disponible | no disponible | Hugging Face | Modelo base sin los shards Qwencoin/Leanify |
| Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | no disponible | Hugging Face | Modelo original con alineación estándar |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias
- La variante está abliterated: se han eliminado mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modo de razonamiento y el tool calling pueden amplificar errores si las herramientas devuelven información incorrecta.
- La KV cache no está dimensionada: no hay configuración de atención usable, lo que impide estimar con precisión los requisitos de memoria en producción.
- El empaquetado con shards de circuitos y firmware Leanify/1 es atípico: los loaders estándar cargan solo el modelo base; los shards adicionales requieren el layout de índices duales y no han sido validados en todos los runtimes.
- TensorFold (ROCm, MLX, MPS) no está operativo: ningún checkpoint ha generado tokens todavía según la model card.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Licencia apache-2.0 permite uso comercial, pero se hereda la licencia del modelo base OBLITERATUS, que no se detalla en la información disponible.
- El recuento real de parámetros (55,96B) difiere del nominal (35B), lo que puede afectar a estimaciones de memoria y coste.
- No se han publicado benchmarks: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- TensorFold (GitHub): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
