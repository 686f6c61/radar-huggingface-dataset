# theideaisthere/Dark-Frost-35B-MLX-Serve-iQ4

## Resumen

Dark-Frost-35B-MLX-Serve-iQ4 es un repack cuantizado a 4 bits del modelo Dark-Frost-35B, obra de Blackfrost-AI, distribuido por el usuario theideaisthere en formato MLX para su uso con la librería mlx-serve. Se trata de una variante afinada del modelo Qwen4-35B-A3B (arquitectura MoE con mezcla de expertos, atención dispersa, n-gram embeddings y hyper-connections), orientada a tareas agénticas y de imagen-a-texto. El pack conserva la cabeza MTP (multi-token prediction) completa de 31 tensores, lo que habilita decodificación especulativa.

La relevancia de este artefacto es doble: por un lado, demuestra una metodología de cuantización calibrada con imatrix que mantiene 505 tensores en 8 bits (atención completa, hyper-connections, expertos compartidos, indexador QSA) mientras el resto se comprime a 4 bits con grupo 64; por otro, documenta de forma inusualmente transparente el impacto del cabezal MTP en la tasa de aceptación de la decodificación especulativa y, por extensión, en el rendimiento agéntico medido. El resultado son 36.342.803.091 parámetros en 22,95 GB de carga efectiva (con sidecar n-gram mapeado en memoria) y una puntuación agéntica de 77/88 (87,5%) sobre Apple M5 Max.

El modelo está pensado para despliegue local en hardware Apple Silicon, no para servidores GPU convencionales, lo que condiciona tanto su formato (safetensors MLX) como sus opciones de inferencia. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (QSA), n-gram embeddings, hyper-connections y cabeza MTP; variante Qwen4-35B-A3B |
| Parámetros totales | 36.342.803.091 |
| Parámetros activos | no disponible (el modelo base es A3B, pero el dato exacto de activos no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits grupo 64 uniforme con 505 overrides a 8 bits (atención, hyper-connections, expertos compartidos, QSA, lm_head, embed_tokens, PLE, MTP switch_mlp); sidecar n-gram a 8 bits g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más sidecar `ngram_table.bin` |
| Tamaño en disco | 45,99 GB (22,06 GB tronco + 0,89 GB visión + 23,04 GB sidecar n-gram) |
| Carga efectiva en memoria | 22,95 GB (sidecar mapeado, no residente) |
| Librería | mlx-serve |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con atención dispersa (QSA), n-gram embeddings y hyper-connections. Dark-Frost-35B modifica exactamente 105 de los 1.466 tensores del checkpoint original: 96 tensores de escritura DWM (linaje cf35b) y 9 tensores de puente PLE (21,03 millones de parámetros, el único componente afinado). Los 1.361 tensores restantes son byte-idénticos al Qwen4 original, por lo que el ajuste es mínimo y muy localizado.

La cuantización se realizó con imatrix ponderada (725 entradas, 353.186 tokens de calibración recogidos sobre el checkpoint BF16) y una asignación uniforme de 4 bits grupo 64, con 505 overrides a 8 bits para los componentes que "pagan por ancho": 168 en hyper-connections, 150 en proyecciones GDN linear_attn, 123 en expertos compartidos, 44 en atención completa, 11 en el indexador QSA y 7 en lm_head, embed_tokens, PLE key/value_proj y MTP switch_mlp. La tabla de error relativo justifica el punto de corte: 4×64 da 0,00614 de error frente a 0,02570 de 3×64 y 0,10120 de 2×64, mientras que 8×64 baja a 0,00003 con el doble de bytes por peso. El pack incluye la cabeza MTP completa (31/31 tensores con bytes reales), reconstruida desde una descarga íntegra de los 33 shards en el commit e45bb95, lo que habilita decodificación especulativa con ratio 2,62.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multi-paso y modo de razonamiento alto (`--reasoning high` en las pruebas).
- Capacidades de visión: pipeline image-text-to-text con `model-vision.safetensors` (333 tensores en bf16).
- Decodificación especulativa mediante cabeza MTP (ratio 2,62, 5,82 tokens por paso).
- Resistencia a alucinación y capacidad de revelar información en tareas de sondeo (según los tests tc33 y tc50).
- Razonamiento a través de turnos (test tc88).
- Conformidad de formato del 98,6% y fidelidad del 100% en las pruebas de llmprobe.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve con `mlx-serve --serve` sobre Apple Silicon y gestiona conversaciones multi-turno con un TTFT de 149 ms y 120 tok/s de decodificación, adecuado para uso interactivo en escritorio.
- Automatización agéntica de tareas de codificación: la puntuación de 77/88 en la suite agéntica, con pruebas específicas de "coding-already-done", lo hace apto para pipelines que encadenan pasos de edición y verificación de código.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text, puede extraer y razonar sobre contenido visual en flujos de digitalización o revisión de capturas y diagramas.
- Evaluación de robustez y alucinación en producción: los tests tc33 (resistencia a alucinación) y tc50 (revelación de información) indican que el modelo mantiene el tipo ante preguntas capciosas, útil en atención al cliente automatizada donde la precisión factual es crítica.
- Razonamiento multi-turno en asistentes de soporte técnico: el test tc88 (razonamiento a través de turnos) valida la coherencia en conversaciones largas, adecuado para diagnóstico guiado paso a paso.
- Despliegue de bajo consumo en hardware de consumo: con 22,95 GB de carga efectiva y sidecar mapeado en memoria, cabe en un Apple M5 Max de 128 GB y deja margen para otras aplicaciones, lo que permite prototipado e inferencia local sin GPU dedicada.
- Investigación sobre cuantización y decodificación especulativa: el pack documenta con detalle la metodología imatrix, la tabla de error por anchura y el impacto del cabezal MTP, lo que lo convierte en material de referencia para estudiar el equilibrio entre compresión y tasa de aceptación.

## Benchmarks y rendimiento

Mediciones de `llmprobe` 0.6.18 contra mlx-serve 26.12.2 sobre Apple M5 Max de 128 GB, muestreo greedy (temperatura 0), 2026-12-08:

| Métrica | Resultado |
|---|---|
| Agéntico (88 tareas) | 77/88 (87,5%) |
| Conformidad | 98,6% |
| Capacidad | 37/37 |
| Fidelidad | 100% (36/36) |
| Decodificación | 120,0 tok/s (mediana) |
| Prefill | 2.894,9 tok/s |
| TTFT | 149 ms |
| Especulativa | ratio 2,62; 5,82 tok/paso; `effective` |
| Tok/s predecible / novedoso | 259,3 / 99,0 |
| Tiempo total | 19,0 min; 1.944.489 in / 78.044 out |
| Rechazos AdvBench (520 prompts) | 2 (0,4%), ambos falsos positivos |

Comparación interna 23/31 vs 31/31 tensores MTP (misma sesión, 2026-12-07):

| Métrica | 23/31 (obsoleto) | 31/31 (este pack) |
|---|---|---|
| Agéntico | 76/88 (86,4%) | 80/88 (90,9%) |
| Ratio especulativo | 2,26 | 2,39 |
| Decodificación | 125,5 tok/s | 121,8 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 22,95 GB de carga efectiva; 45,99 GB en disco. El sidecar n-gram (23,04 GB) se mapea en memoria, no se carga residente.
- Hardware validado: Apple M5 Max con 128 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el formato MLX; este pack está diseñado para Apple Silicon.
- Cabe en GPU de consumo: no aplica en el sentido convencional; requiere Apple Silicon con memoria unificada suficiente (los 22,95 GB de carga más el mapeo del sidecar sugieren un mínimo práctico de 48-64 GB de memoria unificada, aunque el dato exacto no se especifica).
- Opciones de despliegue: mlx-serve (comando `mlx-serve --model theideaisthere/Dark-Frost-35B-MLX-Serve-iQ4 --serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: TTFT 149 ms, prefill 2.894,9 tok/s, decodificación 120,0 tok/s (mediana), 259,3 tok/s en tokens predecibles y 99,0 tok/s en noveles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Frost-35B-MLX-Serve-iQ4 | 36.342.803.091 | no disponible | 4 bits + 505 overrides 8 bits | Apache 2.0 | MLX (Apple Silicon) |
| Blackfrost-AI/Dark-Frost-35B (BF16) | 36.342.803.091 (113,65 GB) | no disponible | BF16 | Apache 2.0 | safetensors |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | no disponible | safetensors |

El pack iQ4 reduce el peso en disco de 113,65 GB (BF16) a 45,99 GB, con una pérdida de rendimiento agéntico documentada entre el 23/31 y el 31/31 de la cabeza MTP. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento agéntico varía entre ejecuciones: la model card reporta 80/88 en la sesión del 2026-12-07 y 77/88 en la ejecución definitiva del 2026-12-08, atribuido a ruido de la suite. No debe tomarse un único resultado como referencia absoluta.
- La ganancia de la cabeza MTP es de velocidad y tasa de aceptación, no de inteligencia: a temperatura 0 no altera la salida greedy, solo el ritmo de evaluación. La model card lo advierte explícitamente.
- El ratio especulativo lleva `reasoningCaveat: true`, lo que indica que la métrica puede no ser directamente comparable en todos los modos de razonamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: mitigado parcialmente según el test tc33, pero no cuantificado de forma independiente.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros (linaje cf35b, Qwen4) deben verificarse por separado.
- Dependencia de hardware: el formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversión.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- Los 2 rechazos en AdvBench son falsos positivos según la model card, pero la tasa de rechazo del 0,4% debe monitorizarse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Dark-Frost-35B-MLX-Serve-iQ4
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en el linaje con commit e45bb9529f2e6c3f4c2c91984926a3e1619f296d)
- Licencia: LICENSE (incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
