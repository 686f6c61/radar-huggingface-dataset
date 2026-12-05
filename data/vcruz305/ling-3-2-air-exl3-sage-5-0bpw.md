# vcruz305/Ling-3.2-air-EXL3-SAGE-5.0bpw

## Resumen

Ling-3.2-air-EXL3-SAGE-5.0bpw es un empaquetado cuantizado del modelo multimodal nativo inclusionAI/Ling-3.2-air, publicado por el usuario vcruz305. Se trata de una cuantización EXL3/REXL3 a 5,01 bits por peso (5,07 bpw efectivos en GPU) generada con SAGE, un método de cuantización de precisión mixta propio del autor cuyo funcionamiento no se ha publicado. El objetivo del pack es hacer viable el despliegue del modelo original de 127,92B parámetros totales en una única GPU de 96 GB o en dispositivos con 128 GB de memoria unificada, manteniendo el contexto completo de 262.144 tokens.

El modelo base pertenece a la familia Ling de inclusionAI y emplea la arquitectura BailingMoeV3VLForConditionalGeneration, un transformer MoE multimodal con 42 capas de tronco (35 KDA y 7 Gated MLA), 512 expertos enrutados más uno compartido, una torre de visión qwen3_moe_vit de 27 capas y una capa MTP NextN en la posición L42. Está orientado a automatización de flujos de trabajo, razonamiento sobre documentos profesionales, análisis cuantitativo y tareas de terminal, con soporte nativo de texto e imagen.

Es relevante ahora porque demuestra que un modelo MoE multimodal de gran tamaño y contexto muy largo puede ejecutarse en hardware de una sola máquina con pérdida de fidelidad medida y acotada: un 96,80% de acuerdo top-1 y una KLD media de 0,0101 frente al checkpoint sin cuantizar en predicciones de turno de asistente con vocabulario completo. La licencia MIT del modelo base facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration (MoE multimodal: 42 capas de tronco, 35 KDA + 7 Gated MLA, 512 expertos enrutados + 1 compartido, torre de vision qwen3_moe_vit de 27 capas, capa MTP NextN en L42) |
| Parametros totales | 127,92B en el modelo base; 40.910.733.264 tensores reales en el pack safetensors |
| Parametros activos | ~5,5B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3/REXL3 con valores K mixtos por tensor (5,01 bpw; 5,07 bpw efectivos) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT (modelo base y pack) |
| Formato de pesos | safetensors EXL3/REXL3, 17 shards; requiere cargador compatible con EXL3/REXL3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida: 35 capas KDA (atención lineal con estado recurrente) y 7 capas Gated MLA (atención latente con compuerta), lo que combina eficiencia de cómputo en contexto largo con capacidad de atención completa en puntos clave de la red. El MoE cuenta con 512 expertos enrutados y uno compartido, con unos 5,5B parámetros activos por token. La multimodalidad es nativa: una torre de visión qwen3_moe_vit de 27 capas procesa imágenes y las integra en el mismo espacio de tokens que el texto. Incluye además una capa MTP (multi-token prediction) NextN en la posición L42, que puede aprovecharse para decodificación especulativa.

El pack de vcruz305 no reentrena ni modifica el modelo: solo altera la precisión numérica de los tensores de pesos mediante SAGE, un método de cuantización de precisión mixta para EXL3 no publicado. Los tensores usan valores K mixtos que el cargador lee directamente de cada tensor trellis en tiempo de carga. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal nativo (texto e imagen) en una sola arquitectura.
- Razonamiento sobre documentos profesionales, con mejoras notables frente al predecesor en GDP.pdf y AA-Briefcase.
- Automatización de flujos de trabajo: AutomationBench-AA pasa del 15,7% al 61% respecto al modelo anterior.
- Ejecución de tareas de terminal: Terminal-Bench 4.0 con una tasa de éxito del 27% (antes 0%).
- Análisis cuantitativo de datos y trabajo legal: 87,7% de criterios superados en Harvey LAB-AA v1.1.
- Soporte de contexto muy largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües en ingles, chino y otros idiomas.
- Capa MTP NextN que habilita decodificación especulativa para acelerar la generación.
- No se especifica en la información disponible soporte explícito de tool calling ni de modo thinking.

## Casos de uso

- Automatización de flujos de trabajo administrativos: el modelo puede encadenar pasos sobre formularios, correos y documentos gracias a su puntuación de 61% en AutomationBench-AA, lo que lo hace adecuado para orquestar tareas repetitivas con supervisión humana.
- Análisis de documentos profesionales extensos: con 262.144 tokens de contexto puede ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos sin truncar, apoyándose en su rendimiento en GDP.pdf y AA-Briefcase.
- Asistencia legal y revisión de contratos: su 87,7% de criterios superados en Harvey LAB-AA v1.1 lo sitúa como candidato para triaje y extracción de cláusulas, siempre con revisión humana por el riesgo de alucinación material.
- Análisis cuantitativo de datos: puede interpretar tablas, gráficos e imágenes de dashboards junto con texto para generar resúmenes y explicaciones de resultados financieros o científicos.
- Automatización de operaciones en terminal: con un 27% de éxito en Terminal-Bench 4.0 puede emplearse como agente de soporte para tareas de shell acotadas y bien definidas, no para operaciones críticas sin validación.
- Procesamiento de documentos escaneados y facturas: la torre de visión permite extraer información de imágenes y PDFs maquetados, integrándose en pipelines de digitalización.
- Despliegue en una sola GPU de 96 GB: al ocupar 75,45 GiB residentes, encaja en estaciones de trabajo con RTX PRO 6000 o en dispositivos de memoria unificada de 128 GB, lo que facilita prototipos y entornos de investigación sin clúster.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al modelo sin cuantizar (comparación teacher-forced con vocabulario completo de 157.184 tokens en float64):

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 | 96,80% |
| KLD media | 0,0101 |

Resultados del modelo base sin cuantizar reportados en la model card upstream:

| Benchmark | Resultado |
|---|---:|
| AutomationBench-AA | 61% (antes 15,7%) |
| GDP.pdf all-pass | 16% (antes 8,4%) |
| AA-Briefcase v1.1 | Elo 1340 (antes 987) |
| Terminal-Bench 4.0 | 27% (antes 0%) |
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 (all-pass antes de control de alucinacion) | 8,3% |
| Harvey LAB-AA v1.1 (all-pass tras control de alucinacion) | 0,8% |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM residente para pesos: 75,45 GiB (81.017.268.472 bytes) en GPU, incluyendo torre de visión y capa MTP.
- Espacio en disco: 76,23 GiB (81,85 GB) en 17 shards safetensors.
- GPU recomendada: una RTX PRO 6000 Blackwell de 96 GB permite contexto completo de 262K con unos 81,1 GiB de VRAM total y ~14,5 GiB de margen para caché KV y estados recurrentes.
- Dispositivos de memoria unificada de 128 GB (por ejemplo DGX Spark) también soportan el contexto completo con margen para caché KV y prefix-cache.
- Configuraciones multi-GPU: 2× 48 GB o 4× 24 GB con tensor parallelism soportan el contexto completo.
- No cabe en GPUs de consumo de 24 GB o menos sin offloading, dado el footprint de 75,45 GiB.
- Despliegue: requiere un cargador compatible con EXL3/REXL3 (librería exllamav3); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-EXL3-SAGE-5.0bpw | 127,92B | ~5,5B | 262.144 | MIT | Cuantización EXL3 5,01 bpw, multimodal, 75,45 GiB residentes |
| inclusionAI/Ling-3.2-air (sin cuantizar) | 127,92B | ~5,5B | 262.144 | MIT | Referencia de fidelidad; mayor huella de VRAM |
| Ling-3.0-Flash-VL | no disponible | no disponible | no disponible | no disponible | Predecesor con la misma arquitectura multimodal nativa; peor en AutomationBench-AA (15,7%) |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible: 96,80% de acuerdo top-1 y KLD media de 0,0101 frente al modelo original; en tareas sensibles puede degradarse más que la media.
- El método SAGE no está publicado, por lo que no es posible auditar ni reproducir el proceso de cuantización.
- Riesgo de alucinación material relevante: en Harvey LAB-AA v1.1 la tasa all-pass cae del 8,3% al 0,8% tras el control de alucinaciones, lo que exige verificación humana en dominios legales o financieros.
- El repositorio está gated con aprobación manual; el acceso requiere aceptar la licencia MIT y facilitar nombre, correo y afiliación.
- El modelo base solo declara soporte para ingles, chino y multilingüe; el rendimiento en castellano no está evaluado.
- Requiere hardware específico (96 GB en una GPU o 128 GB de memoria unificada) y un cargador EXL3/REXL3; no es desplegable en stacks estándar de transformers sin soporte de dicha cuantización.
- Los benchmarks reportados corresponden al checkpoint sin cuantizar, no al pack cuantizado.
- No se especifica soporte de tool calling ni de agentes multi-paso en la información disponible.

## Enlaces

- Pack cuantizado: https://huggingface.co/vcruz305/Ling-3.2-air-EXL3-SAGE-5.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Modelo base en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Modelo predecesor: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
