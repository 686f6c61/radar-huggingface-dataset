# solojoy/Qwen4-35B-A3B-Uncensored-Q8_0

## Resumen

Qwen4-35B-A3B-Uncensored-Q8_0 es una cuantización GGUF en formato Q8_0 de un modelo multimodal de la familia Qwen4, publicada por el usuario solojoy como espejo (mirror) del repositorio AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. El modelo es de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, y se distribuye en tres ficheros: dos shards de pesos cuantizados y una proyección visual en F16. La nomenclatura "35B-A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token, aunque el recuento real de parámetros en safetensors del repositorio asciende a 56.376.690.560.

El interés de esta ficha radica en que es una de las pocas distribuciones públicas verificables de un modelo Qwen4 multimodal en GGUF Q8_0 con proyección visual separada, lista para desplegarse con llama.cpp. El autor declara que los pesos coinciden por SHA-256 con el upstream, lo que facilita la trazabilidad, y la licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

No obstante, la información disponible es escasa: la model card está mayoritariamente en chino, no incluye resultados de benchmarks, no detalla la composición del dataset de entrenamiento ni los idiomas soportados, y el repositorio registra cero descargas y cero likes en el momento de la consulta. Todo lo que no consta se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); familia Qwen4, según la nomenclatura del nombre |
| Parámetros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B |
| Parámetros activos | Aproximadamente 3B por token, según la nomenclatura "A3B" (no confirmado en la model card) |
| Longitud de contexto | No disponible; la guía de despliegue sugiere una configuración inicial de 8.192 tokens en modo texto |
| Tipos de cuantización | Q8_0 para los pesos de texto; F16 para la proyección visual |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards de pesos + mmproj F16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de las etiquetas y del pipeline image-text-to-text. Por la nomenclatura del nombre ("35B-A3B") se infiere una arquitectura MoE con unos 35 mil millones de parámetros totales y unos 3 mil millones activos, pero el recuento real de safetensors (56,38 mil millones) no coincide con esa cifra, lo que sugiere que el nombre comercial puede referirse a una variante o que el recuento incluye componentes adicionales (por ejemplo, el encoder visual o tablas de embeddings). Esta discrepancia no está aclarada en la información disponible.

Respecto al entrenamiento, no se especifican el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. La etiqueta "uncensored" indica que el autor declara la ausencia de filtros de rechazo en las respuestas, pero no se documenta cómo se logró. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La única información operativa relevante es la separación de la proyección visual en un fichero mmproj F16, compatible con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational".
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con proyección visual F16 separada.
- Modo "uncensored": el autor declara ausencia de rechazos por contenido, sin documentación adicional.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integración con servicios de inferencia tipo API.
- Soporte de cuantización imatrix (etiqueta "imatrix"), orientado a preservar calidad en la cuantización.
- Tool calling, function calling, razonamiento multi-paso, matemáticas o código: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card está en chino pero no se declaran idiomas.

## Casos de uso

- Despliegue local de un modelo multimodal con llama.cpp: los tres ficheros (dos shards Q8_0 y un mmproj F16) permiten arrancar una instancia con `-m` y `--mmproj` en una sola máquina, útil para pruebas de concepto sin depender de APIs externas.
- Procesamiento de documentos con imagen y texto: al aceptar image-text-to-text, puede emplearse para extraer información de capturas, formularios escaneados o gráficos combinados con instrucciones textuales.
- Asistente conversacional sin filtros para investigación: la variante "uncensored" resulta adecuada para estudiar comportamiento de modelos sin rechazos, siempre en entornos controlados y con revisión humana.
- Evaluación comparativa de cuantizaciones: al ser un espejo Q8_0 verificable por SHA-256, sirve para medir la pérdida de calidad frente al F16 original en tareas de texto e imagen.
- Integración en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere su uso detrás de servidores de inferencia que expongan una API compatible, por ejemplo para prototipos de asistentes con visión.
- Pruebas de robustez y seguridad: al carecer de filtros declarados, es un candidato para auditorías de sesgos y alucinaciones en modelos multimodales, comparando respuestas con variantes alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la guía de despliegue para probar el modelo con ejemplos, pero no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación multimodal.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 suman aproximadamente 60 GB (38,23 GB + 21,76 GB), más 0,9 GB de proyección visual F16; se necesita del orden de 61-65 GB de VRAM o memoria unificada para cargar todo el modelo, más el espacio de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer, no cabe en una sola RTX 4090 (24 GB) sin offloading a RAM.
- Cabe en consumer GPU: no de forma completa; requeriría partición entre VRAM y RAM del sistema, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp (con soporte CUDA, según la guía del autor), y por extensión servidores compatibles con GGUF y mmproj; vLLM, TGI u Ollama no están confirmados para este formato multimodal concreto.
- Latencia y throughput: no disponibles; la guía propone una configuración inicial de 8.192 tokens de contexto y concurrencia 1, sin cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma familia o categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card está mayoritariamente en chino y no documenta idiomas soportados, dataset ni proceso de alineación.
- Discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parámetros (56,38 mil millones); conviene verificar la arquitectura antes de planificar el despliegue.
- La etiqueta "uncensored" implica ausencia declarada de filtros de rechazo: riesgo elevado de generar contenido inapropiado, sesgado o dañino; requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado: sin benchmarks ni evaluaciones publicadas, no hay evidencia de fiabilidad en tareas factuales.
- El repositorio registra cero descargas y cero likes, y el autor es un mirror no oficial; la trazabilidad depende de la verificación SHA-256 indicada, no de una organización reconocida.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado por una variante sin filtros puede incumplir normativas sectoriales; la responsabilidad recae en el desplegador.
- El tamaño Q8_0 (~61 GB) limita el despliegue a hardware de gama alta o configuraciones con offloading, con impacto en latencia.
- No se confirma soporte en vLLM, TGI u Ollama para la parte multimodal; la vía documentada es llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/solojoy/Qwen4-35B-A3B-Uncensored-Q8_0
- Modelo base (upstream): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Versión concreta del upstream: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/f1b1e0298dcd581a42a7c82878a447ac0750cea4
- Guía de despliegue del autor: https://huggingface.co/solojoy/Qwen4-35B-A3B-Uncensored-Q8_0/blob/main/%E9%83%A8%E7%BD%B2%E6%8C%87%E5%8D%97.md
- Shard 1 de pesos: https://huggingface.co/solojoy/Qwen4-35B-A3B-Uncensored-Q8_0/blob/main/Qwen4-35B-A3B-Uncensored-Q8_0-00001-of-00002.gguf
- Shard 2 de pesos: https://huggingface.co/solojoy/Qwen4-35B-A3B-Uncensored-Q8_0/blob/main/Qwen4-35B-A3B-Uncensored-Q8_0-00002-of-00002.gguf
- Proyección visual F16: https://huggingface.co/solojoy/Qwen4-35B-A3B-Uncensored-Q8_0/blob/main/mmproj-Qwen4-35B-A3B-F16.gguf
