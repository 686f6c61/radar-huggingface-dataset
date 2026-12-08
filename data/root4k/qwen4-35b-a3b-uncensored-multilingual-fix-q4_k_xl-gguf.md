# root4k/Qwen4-35B-A3B-Uncensored-Multilingual-Fix-Q4_K_XL-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Multilingual-Fix-Q4_K_XL-GGUF es una cuantización comunitaria en formato GGUF del checkpoint Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 publicado por Alibaba. Esta build concreta, mantenida por el usuario root4k, parte del checkpoint BF16 "uncensored" de AtomicChat, aplica la cuantización UD-Q4_K_XL de Unsloth y fusiona el adaptador Multilingual-Fix v3.2 de LPFchan para reducir los cambios de idioma no deseados en la salida.

El modelo conserva la arquitectura MoE del original, con 55.518.065.792 parámetros totales según los safetensors de referencia y, presumiblemente, unos 3.000 millones de parámetros activos por token (la nomenclatura A3B así lo indica). El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen a través de un proyector de visión BF16 separado (mmproj-BF16.gguf) que debe cargarse junto al modelo.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo base: eliminación de restricciones de rechazo (abliteration), corrección multilingüe mediante LoRA fusionada en la proyección de salida y cuantización de 4 bits con matriz de importancia. El resultado es un GGUF de 36,5 GB pensado para ejecutarse en runtimes compatibles con esta arquitectura, como Splash, y que omite el bloque opcional de predicción multi-token (MTP).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia Qwen4 |
| Parámetros totales | 55.518.065.792 |
| Parámetros activos | aproximadamente 3.000 millones (denominación A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_XL (tipos por tensor tomados de Unsloth UD-Q4_K_XL); filas del lm_head en Q6_K |
| Idiomas soportados | multilingüe (sin listado explícito en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal) + mmproj-BF16.gguf para visión |
| Tamaño del repositorio | 36,5 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4 con 55.518.065.792 parámetros totales y, según la nomenclatura A3B, del orden de 3.000 millones activos por token. Esta build concreta no entrena desde cero: parte del checkpoint BF16 de AtomicChat, que a su vez deriva de Qwen4-35B-A3B, y aplica una cadena de transformaciones comunitarias. Primero se convirtieron los pesos BF16 omitiendo el bloque MTP (predicción multi-token) y después se cuantizaron con llama-quantize usando la matriz de importancia de Unsloth y un mapa de tipos por tensor copiado de la release UD-Q4_K_XL de Unsloth.

La innovación principal de esta distribución es la fusión del adaptador Multilingual-Fix v3.2 de LPFchan. Dicho adaptador tiene rango y alpha de 37 (escala de fusión 1) y actúa exclusivamente sobre la proyección de salida (`lm_head`, almacenada como `output.weight` en GGUF). El delta del adaptador se sumó a las filas BF16 de origen en FP32 y las filas afectadas se recuantizaron a Q6_K, de modo que la corrección multilingüe queda incorporada en el propio GGUF. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con el pipeline declarado como image-text-to-text.
- Entrada de imagen: requiere cargar el proyector de visión BF16 (mmproj-BF16.gguf) junto al modelo principal.
- Capacidades multilingües reforzadas por el adaptador Multilingual-Fix v3.2, orientado a reducir cambios de idioma no deseados en la salida.
- Comportamiento "uncensored" o abliterated: el checkpoint de AtomicChat elimina parte de los rechazos del modelo original.
- Razonamiento y generación de código: presumibles por herencia de la familia Qwen4, aunque no se detallan en la información disponible.
- Decodificación especulativa: soportada en Splash mediante un modelo borrador externo (Qwen4 DFlash2), ya que el bloque MTP se ha omitido en esta distribución.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el GGUF Q4_K_XL de 36,5 GB permite ejecutar un MoE de 55.000 millones de parámetros totales con unos 3.000 millones activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.
- Procesamiento de documentos con imágenes: al admitir entrada image-text-to-text mediante el proyector mmproj-BF16, puede emplearse para extraer información de capturas, formularios escaneados o diagramas en pipelines de digitalización.
- Asistentes conversacionales multilingües: la fusión del adaptador Multilingual-Fix v3.2 está pensada para escenarios donde el modelo alternaba idiomas de forma no deseada, útil en atención al cliente con usuarios de distintas lenguas.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos y comparar respuestas frente al checkpoint original.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o material editorial donde los rechazos del modelo base resultan un obstáculo, con la advertencia de revisión humana posterior.
- Prototipado con decodificación especulativa: usando el borrador Qwen4 DFlash2 en Splash mediante `--draft-model`, se puede acelerar la inferencia en entornos de desarrollo que ya integren ese runtime.
- Experimentación académica con cuantización: la build documenta con precisión el mapa de tipos por tensor y la fusión del adaptador, lo que la hace útil como referencia reproducible de pipelines de cuantización con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_XL ocupa aproximadamente 36,5 GB, por lo que la inferencia completa requiere del orden de 38-42 GB de VRAM o memoria unificada, según el runtime y el contexto configurado.
- GPU recomendadas: A100 80 GB, H100, RTX 6000 Ada (48 GB) o configuraciones multi-GPU. En GPUs de consumo de 24 GB no cabe el modelo completo sin offloading a RAM del sistema.
- Memoria unificada: equipos Apple Silicon con 64 GB o más pueden ejecutar el GGUF mediante llama.cpp u Ollama, con rendimiento dependiente del ancho de banda de memoria.
- Opciones de despliegue: el autor indica Splash como runtime compatible con esta arquitectura; llama.cpp y Ollama son opciones habituales para GGUF, aunque la compatibilidad con esta arquitectura concreta no está confirmada en la información disponible.
- Visión: para entrada de imagen es necesario cargar además el proyector mmproj-BF16.gguf, lo que añade unos pocos GB de memoria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| root4k/Qwen4-35B-A3B-Uncensored-Multilingual-Fix-Q4_K_XL-GGUF | 55.518 M totales, ~3.000 M activos | no disponible | Apache 2.0 | GGUF Q4_K_XL | Build comunitaria con abliteration y LoRA multilingüe fusionada |
| unsloth/Qwen4-35B-A3B-GGUF | mismos que el base | no disponible | Apache 2.0 | GGUF UD-Q4_K_XL | Cuantización de referencia sin modificaciones de comportamiento |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | mismos que el base | no disponible | Apache 2.0 | GGUF / BF16 | Checkpoint abliterated sin corrección multilingüe |
| Qwen/Qwen4-35B-A3B | 55.518 M totales | no disponible | Apache 2.0 | safetensors | Modelo original de Alibaba |

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos implica que puede generar contenido que el modelo original bloquearía; requiere filtros y revisión humana en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la modificación de la proyección de salida no corrige este comportamiento.
- Fusión del adaptador limitada al lm_head: la corrección multilingüe solo actúa sobre la proyección de salida, por lo que pueden persistir problemas de idioma en capas internas.
- Contexto no documentado: se desconoce la longitud de contexto soportada en esta build, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Bloque MTP omitido: no hay decodificación especulativa integrada; es necesario descargar el borrador DFlash2 por separado y usar un runtime que lo soporte.
- Compatibilidad de runtime restringida: el autor menciona Splash como runtime de referencia; otros motores GGUF pueden no soportar esta arquitectura.
- Idiomas no listados: la model card no enumera los idiomas cubiertos, pese a la etiqueta multilingual.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantización ni de la abliteration sobre la calidad.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo Qwen original y del adaptador antes de un uso comercial.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/root4k/Qwen4-35B-A3B-Uncensored-Multilingual-Fix-Q4_K_XL-GGUF)
- [Qwen4-35B-A3B original](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8)
- [Cuantización de Unsloth](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q4_K_XL)
- [Checkpoint BF16 de AtomicChat](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/cb97aa6be37ff09aab4cbb231e0af001b27f2e98/bf16)
- [Adaptador Multilingual-Fix v3.2 de LPFchan](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67)
- [Model card del adaptador](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/blob/b34eb577a3a488f593a992c8f7a2f82cbf940a67/README.md)
- [Licencia de Qwen](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE)
- [Borrador Qwen4 DFlash2 para decodificación especulativa](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
