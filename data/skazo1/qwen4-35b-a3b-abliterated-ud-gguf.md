# Skazo1/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una versión "abliterated" (censura eliminada mediante intervención sobre las proyecciones de escritura del flujo residual) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario Skazo1 (etiquetado internamente como SC117 en la model card). El modelo base es un Mixture-of-Experts (MoE) de 35B parámetros totales con 3B activos, desarrollado por Qwen, al que se le añaden 20,5B parámetros de n-gram PLE por capa, capacidades de visión y Multi-Token Prediction (MTP).

El trabajo de Skazo1 consiste en un "tensor transplant" dinámico: se abliteran exactamente 78 proyecciones de escritura del flujo residual en las capas intermedias L8–L33 (26 capas × 3 escritores) partiendo de BF16 sin pérdida, y se recuantizan con la imatrix oficial de Unsloth a los mismos tipos GGML por capa del original. El resto de tensores (834 de 912) permanecen byte-idénticos al modelo oficial, con auditoría blake2b que reporta cero errores y un delta de tamaño de ±0 B.

Es relevante para la comunidad de red-teaming y despliegue local: ofrece una variante sin censura en formato GGUF cuantizado dinámicamente, con sincronización a la actualización oficial de pesos MTP de Qwen4 (commit `e45bb952`), pensada para ejecutarse en llama.cpp y para investigación de robustez y alineación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con Vision y Multi-Token Prediction (MTP); abliteración selectiva de proyecciones residuales |
| Parámetros totales | 34.531.328 (según safetensors; la model card indica 35B MoE + 20,5B PLE por capa) |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF dinámica (UD, Unsloth Dynamic) con 9 tiers; tipos GGML por capa idénticos al original |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama-cpp); repo de 272,4 GB con múltiples shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, al que se incorporan 20,5B parámetros de n-gram PLE por capa, un módulo de visión (pipeline image-text-to-text) y Multi-Token Prediction (MTP) para decodificación especulativa. La variante de Skazo1 aplica abliteración sobre 78 proyecciones de escritura del flujo residual en las capas L8–L33, partiendo de pesos BF16 sin pérdida y recuantizando con la imatrix oficial de Unsloth a los tipos GGML originales por capa.

El proceso preserva la integridad del resto del modelo: 834 de 912 tensores quedan byte-idénticos al oficial, con auditoría blake2b sin errores y delta de tamaño nulo. Los 9 shards GGUF del Shard-1 se sincronizaron a la actualización oficial de pesos MTP de Qwen4 (commit `e45bb952`) mediante injerto in-place exacto de `blk.40.*` (30/30 MTP emparejados, ±0 B), manteniendo byte-idénticos los 78 tensores abliterados y los 882 tensores no-MTP. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de visión.
- Razonamiento multi-paso y modo de razonamiento (el modelo base incluye capacidades de reasoning; la model card no detalla etiquetas think concretas).
- Decodificación especulativa mediante Multi-Token Prediction (MTP).
- Cuantización dinámica Unsloth (UD) con 9 tiers para distintos presupuestos de memoria.
- Variante "abliterated" orientada a red-teaming y generación sin censura.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de alineación: la abliteración selectiva de 78 proyecciones residuales permite estudiar cómo se comporta el modelo sin los mecanismos de rechazo, comparándolo con el original byte-idéntico en el resto de tensores para aislar el efecto de la intervención.
- Despliegue local en llama.cpp: los 9 tiers GGUF dinámicos permiten elegir el nivel de cuantización según la VRAM disponible, desde configuraciones ajustadas hasta alta fidelidad.
- Investigación de robustez ante jailbreaks: al eliminar la censura, sirve como línea base para medir la eficacia de filtros externos y clasificadores de seguridad en pipelines de producción.
- Procesamiento multimodal de documentos: el módulo de visión permite extraer y razonar sobre contenido image-text en flujos de digitalización y análisis documental.
- Generación de código y razonamiento técnico: el modelo base Qwen4 está orientado a tareas de razonamiento y código; la variante GGUF facilita su integración en entornos de desarrollo con llama-cpp.
- Experimentación con decodificación especulativa: el soporte MTP permite medir ganancias de throughput en inferencia local frente a decodificación autoregresiva estándar.
- Investigación multilingüe en inglés y chino: útil para estudiar el comportamiento del modelo en ambos idiomas tras la abliteración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 272,4 GB e incluye 9 tiers GGUF, por lo que el requisito depende del tier elegido.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no confirmada; depende del tier GGUF seleccionado.
- Opciones de despliegue: llama.cpp (librería declarada `gguf`/`llama-cpp`); otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Skazo1/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (MoE) | 3B | no disponible | apache-2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B (MoE) | 3B | no disponible | apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B (MoE) | 3B | no disponible | apache-2.0 | safetensors |

La comparativa se limita al linaje directo del modelo; no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas de otras familias.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base, por lo que puede generar contenido dañino, sesgado o inapropiado sin filtros; no es apta para producción orientada al usuario final sin salvaguardas externas.
- Riesgo de alucinación inherente al modelo base; la intervención no lo mitiga y puede alterar el comportamiento en tareas de razonamiento.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica en la información disponible.
- Aunque la licencia es apache-2.0, el uso comercial de una variante abliterated conlleva riesgos legales y reputacionales por la posible generación de contenido no filtrado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- El tamaño del repo (272,4 GB) y la multiplicidad de tiers exigen planificación de almacenamiento y ancho de banda considerables.
- La sincronización con la actualización MTP oficial está documentada, pero no se aportan métricas de calidad tras la abliteración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skazo1/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
