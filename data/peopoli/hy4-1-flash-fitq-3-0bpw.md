# peopoli/Hy4.1-flash-FITQ-3.0bpw

## Resumen

Hy4.1-flash-FITQ-3.0bpw es una cuantización del modelo multimodal Tencent Hy4.1-flash, desarrollada por el usuario peopoli mediante el cuantizador FITQ 2.0 de Morrowmake. El modelo original es un MoE multimodal de 42 capas por 512 expertos y 26.401.840.750 parámetros de pesos completos, capaz de procesar entrada de imagen y texto (pipeline image-text-to-text).

La versión publicada comprime los pesos a aproximadamente 3 bits por peso de media usando un cuantizador trellis con redondeo Fisher bilateral (H_in + H_out) y retroalimentación de error por bloques LDLQ. Conserva la entrada de imagen, el drafter MTP integrado y las tablas de búsqueda en RAM del sistema, lo que permite ejecutar el modelo con tensor parallelism nativo en TP=1.

Su relevancia radica en que reduce el peso total en GPU de un MoE multimodal de gran tamaño a 57,33 GB (55,35 GB de pesos de texto, 0,39 GB de visión y 1,59 GB de drafter MTP), más 30,74 GB de tablas en host, con un tamaño total en disco de 88,12 GB. Esto lo hace desplegable en configuraciones de una sola GPU de gama alta o en nodos con memoria de sistema amplia, algo inviable con los pesos originales sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Hy v4 flash), 42 capas x 512 expertos, con drafter MTP integrado |
| Parametros totales | 26.401.840.750 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 trellis, media ~3,00 bpw; códigos mixtos de 0,50 a 8,00 bpw; activaciones en A8 dinámico por bloques de 128 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (derivada de Apache 2.0 con términos comerciales adicionales para servicios Model-as-a-Service a gran escala) |
| Formato de pesos | FITQ 2.0 (safetensors, 26 shards) + tablas de host en formato exact y packedrow (fq4) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 42 capas con 512 expertos por capa, según indica la model card, e incluye un drafter MTP (multi-token prediction) integrado para decodificación especulativa. La versión cuantizada conserva tanto la torre de visión (0,39 GB) como el drafter MTP (1,59 GB), por lo que mantiene las capacidades multimodales y de decodificación acelerada del original.

La cuantización emplea el cuantizador trellis FITQ 2.0 con redondeo Fisher bilateral (considerando H_in y H_out) y retroalimentación de error por bloques LDLQ. La calibración usa el paquete integrado de 7 dominios de FITQ: agentic, code, chat, multilingual, raw_anchor, stem y structured. Los pesos se distribuyen en 16 códigos de precisión variable: el 30,1% de los pesos usa fq3p5 (3,50 bpw), el 17,1% fq4 (4,00 bpw), el 11,7% fq3 (3,00 bpw) y el 9,3% fq2 (2,00 bpw), con fracciones menores en códigos de 0,50 a 8,00 bpw. Las activaciones se cuantizan a A8 dinámico con bloques de 128. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text, tag conversational).
- Comprensión de imágenes: la torre de visión se conserva en la cuantización (0,39 GB).
- Razonamiento y procesamiento de instrucciones complejas, según la calibración en dominios agentic, code, chat, multilingual y stem.
- Generación y comprensión de código, con calibración específica en el dominio code.
- Capacidades multilingües, con calibración en el dominio multilingual (idiomas concretos no disponibles).
- Decodificación especulativa mediante el drafter MTP integrado (1,59 GB).
- Arquitectura MoE con 512 expertos por capa, orientada a eficiencia computacional.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la calibración incluye el dominio agentic.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia multimodal en una sola GPU: el modelo cabe en 57,33 GB de pesos en GPU con TP=1, por lo que puede desplegarse en una GPU de 80 GB (A100/H100) para tareas de visión y lenguaje sin necesidad de tensor parallelism.
- Atención al cliente con entrada de imagen: clientes que envían capturas o fotos de productos y reciben respuestas conversacionales; el pipeline image-text-to-text y la naturaleza conversacional del modelo lo hacen adecuado para este flujo.
- Asistentes de código con contexto visual: revisión de diagramas de arquitectura, capturas de errores o interfaces junto con código fuente, aprovechando la calibración en el dominio code y la torre de visión.
- Despliegue en estaciones de trabajo con memoria de sistema amplia: las tablas de host (30,74 GB) se cargan en RAM del sistema, permitiendo ejecutar el modelo en configuraciones con una GPU de gama alta y 64 GB o más de RAM.
- Evaluación e investigación de cuantización: el repositorio incluye manifiesto con digests SHA-256 por tensor y un verificador (`fitq verify .`), útil para estudios de reproducibilidad de cuantización trellis en MoE.
- Decodificación acelerada en producción: el drafter MTP integrado permite decodificación especulativa para reducir latencia en generación autoregresiva, siempre que el runtime FITQ lo soporte.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre texto e imágenes combinados en un único modelo, reduciendo la necesidad de pipelines separados de OCR y LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 57,33 GB de pesos en GPU (55,35 GB de texto + 0,39 GB de visión + 1,59 GB de drafter MTP), más overhead de activaciones A8 dinámicas y KV cache no cuantificado en la información disponible.
- Memoria de sistema: 30,74 GB adicionales de tablas de host (formato exact y packedrow fq4).
- GPU recomendadas: A100 80 GB o H100 80 GB en configuración TP=1; el modelo no cabe en GPUs de 48 GB o menos sin offloading adicional.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de 32 GB; requeriría offloading extensivo a RAM del sistema no documentado.
- Opciones de despliegue: runtime FITQ (librería `fitq`, según la model card y el repositorio Morrowmake/fitq). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.
- Verificación de integridad: `fitq verify .` comprueba hashes SHA-256 por tensor, finitud de escalas y decodificaciones de muestra mediante `fitq_manifest.json` y `fitq_manifest.json.sha256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-FITQ-3.0bpw (este) | 26,40 B (pesos completos) | no disponible | tencent-hy-license | FITQ 2.0 (~3,00 bpw), 57,33 GB en GPU + 30,74 GB en host | Hugging Face, 0 descargas |
| tencent/Hy4.1-flash (base) | 26,40 B | no disponible | tencent-hy-license | safetensors sin cuantizar | Hugging Face |
| Otras cuantizaciones de Hy4.1-flash | no disponible | no disponible | tencent-hy-license | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización agresiva (~3,00 bpw de media): se espera degradación de calidad respecto al modelo base, aunque no se han publicado evaluaciones que la cuantifiquen.
- Requiere el runtime FITQ específico; no hay confirmación de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La licencia tencent-hy-license deriva de Apache 2.0 pero añade términos comerciales para ofertas Model-as-a-Service a gran escala; revisar antes de uso comercial en producción.
- Los idiomas soportados no están documentados; la calibración incluye un dominio multilingual pero sin lista de idiomas.
- La longitud de contexto no está disponible; no asumir ventanas largas sin verificar en la documentación del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos publicados de mitigación específica.
- Sesgos conocidos: no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repo (94,6 GB) y la necesidad de 30,74 GB de RAM adicional limitan el despliegue a hardware específico.

## Enlaces

- Hugging Face: https://huggingface.co/peopoli/Hy4.1-flash-FITQ-3.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Demo Space: https://huggingface.co/spaces/peopoli/README
