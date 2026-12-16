# SZLHOLDINGS/willay-r1

## Resumen

Willay r1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado a generación de texto conversacional. El nombre "Willay" procede del quechua (avisar, informar, anunciar) y forma parte de la línea D de la familia Willay de esta organización. El repositorio se distribuye con licencia Apache 2.0 y se presenta como un "governed-contract adapter" medido el 8 de septiembre de 2026.

El modelo hereda del base Qwen2.5-0.5B-Instruct la arquitectura transformer decoder-only de 0,5 mil millones de parámetros, con pesos publicados en formato safetensors y librería peft. El tamaño del repositorio es de 2,0 GB, aunque la model card no desglosa cuánto corresponde al adaptador frente a artefactos adicionales (gráficos, recibos, banners). No se declaran idiomas soportados ni datos de entrenamiento detallados.

Su relevancia es limitada y muy específica: se trata de un adaptador pequeño, con 321 descargas y 1 like en el momento de la consulta, cuya documentación se centra en "recibos" de entrenamiento y evaluación internos de la organización más que en capacidades verificables del modelo. Es útil como ejemplo de adaptador LoRA sobre un modelo de 0,5B para despliegue en entornos con recursos muy restringidos, pero la información pública disponible es insuficiente para evaluar su calidad de forma rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct); adaptador PEFT/LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Qwen2.5-0.5B-Instruct soporta hasta 32K tokens, pero la card no lo declara) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería peft) |
| Tamaño del repositorio | 2,0 GB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Pipeline | text-generation |
| Librería | peft |

## Arquitectura y entrenamiento

Willay r1 es un adaptador PEFT (LoRA) montado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros con atención completa estándar. El repositorio se marca como "MERGED" en la sección Model Overview, lo que sugiere que el adaptador se ha fusionado con el base, aunque la librería declarada sigue siendo peft.

La model card referencia un recibo de entrenamiento (`adapter-unsloth/training_receipt.json`) con esquema `szl.training_receipt.v2` y un currículo denominado `SZLHOLDINGS/szl-1-doctrine-sft`, lo que indica un ajuste supervisado (SFT) sobre datos propios de la organización. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Los recibos de entrenamiento y fusión (`training_args.json`, `merge_receipt.json`, `status.json`) están enlazados en el repositorio, pero sus valores no se detallan en la información disponible.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones simples, limitado por el tamaño de 0,5B parámetros.
- Generación de código y matemáticas elementales, con fiabilidad reducida por la escala del modelo.
- Soporte de tool calling y function calling: no documentado en la información proporcionada (el base Qwen2.5 sí lo soporta, pero la card no lo confirma para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Ajuste específico "governed-contract": la card menciona un adaptador de contrato gobernado, pero no describe en qué consiste ni qué comportamiento modifica respecto al base.

## Casos de uso

- Prototipado de asistentes conversacionales en entornos con recursos muy limitados: el modelo, al partir de un base de 0,5B parámetros, puede ejecutarse en CPU o en GPU de gama baja, lo que permite validar flujos conversacionales antes de escalar a modelos mayores.
- Clasificación y extracción de información en texto: con instrucciones adecuadas, un modelo instruct de 0,5B puede etiquetar documentos cortos o extraer campos estructurados en pipelines de bajo coste.
- Generación de respuestas en aplicaciones de chat embebidas: su tamaño reducido permite integrarlo en dispositivos edge o en servicios con presupuesto de memoria muy ajustado.
- Filtrado y moderación previa de contenido: como primera etapa de un pipeline de dos niveles, el modelo puede descartar o marcar entradas antes de pasarlas a un modelo mayor.
- Evaluación de adaptadores LoRA sobre Qwen2.5-0.5B-Instruct: el repositorio sirve como referencia para reproducir el flujo de entrenamiento y fusión documentado en los recibos.
- Experimentación académica con ajuste SFT de bajo coste: investigadores pueden estudiar el efecto de currículos SFT propios sobre un base pequeño sin requerir infraestructura de GPU significativa.
- Generación de borradores de texto corto en aplicaciones internas: resúmenes de una o dos frases, respuestas a preguntas frecuentes o plantillas de correo, siempre con revisión humana.

## Benchmarks y rendimiento

La model card incluye resultados de evaluaciones internas de la organización, no comparables con benchmarks estándar de la comunidad:

| Evaluación | Resultado | Estado | Modelo/carril | Currículo |
|---|---|---|---|---|
| governed_contract_eval_2026-09-08.json | 0,25 | LOCAL_MEASURED | No disponible | No disponible |
| mass-battery-willay_r1_v2_trained.json | 3/6 | MEASURED | SZLHOLDINGS/willay-r1-v2-trained | SZLHOLDINGS/verticals-sft-v1 |
| mass-battery-willay_v2_trained.json | 3/6 | MEASURED | SZLHOLDINGS/willay-v2-trained | SZLHOLDINGS/verticals-sft-v1 |

Nota: los repositorios `SZLHOLDINGS/willay-r1-v2-trained` y `SZLHOLDINGS/willay-v2-trained` citados en la tabla fueron eliminados del Hub el 25 de noviembre de 2026; los recibos enlazados siguen disponibles. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base Qwen2.5-0.5B-Instruct, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM, y en cuantización de 4 bits puede bajar de 1 GB, pero la card no confirma estos valores para el adaptador.
- GPU recomendadas: no especificadas. Por el tamaño del base (0,5B), cabría en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no está confirmado en la documentación.
- Opciones de despliegue: no documentadas en la card. Al ser un adaptador PEFT sobre Qwen2.5, sería compatible con las herramientas habituales para modelos Qwen (transformers, vLLM, llama.cpp, Ollama), pero la información proporcionada no lo confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Willay r1 (SZLHOLDINGS) | 0,5B (base) + adaptador PEFT | No disponible | Apache 2.0 | Hugging Face, 321 descargas | Adaptador SFT sobre Qwen2.5-0.5B-Instruct; documentación centrada en recibos internos |
| Qwen2.5-0.5B-Instruct | 0,5B | Hasta 32K tokens (según documentación del base) | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base oficial; benchmarks públicos disponibles |
| SmolLM2-360M-Instruct | 0,36B | Hasta 8K tokens (según documentación del modelo) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar de Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | Hasta 128K tokens (según documentación del modelo) | Llama 3.2 Community License | Hugging Face | Algo mayor; requiere aceptar licencia de Meta |

La comparativa se basa en datos públicos de los modelos alternativos; para Willay r1 no hay benchmarks estándar publicados que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Tamaño reducido (0,5B parámetros): capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas muy limitadas en comparación con modelos de mayor escala.
- Riesgo elevado de alucinación: los modelos de 0,5B tienden a inventar datos con frecuencia; no es adecuado para tareas que requieran precisión factual sin verificación.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento multilingüe; el nombre quechua del modelo no implica soporte de ese idioma.
- Longitud de contexto no declarada en la card: aunque el base soporta hasta 32K tokens, el adaptador podría no haber sido entrenado para aprovechar esa ventana.
- Documentación centrada en recibos internos: la card prioriza artefactos de la organización (gráficos, badges, recibos) sobre información técnica útil para evaluar el modelo.
- Evaluaciones internas no comparables: los resultados (0,25 en governed_contract_eval, 3/6 en mass-battery) no son benchmarks estándar y no permiten comparación con otros modelos.
- Repositorios relacionados eliminados: dos modelos citados en los recibos fueron retirados del Hub el 25 de noviembre de 2026, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los datos de entrenamiento del adaptador no impongan restricciones adicionales no declaradas.
- Sin información sobre cuantizaciones disponibles ni sobre compatibilidad con herramientas de despliegue estándar.
- El adaptador se declara "MERGED" pero la librería sigue siendo peft; puede requerir pasos adicionales de carga o fusión según el uso previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/willay-r1
- Organización SZLHOLDINGS en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organización en GitHub: https://github.com/szl-holdings
- Modelo base Qwen/Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/evaluation/governed_contract_eval_2026-09-08.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/adapter-unsloth/training_receipt.json
- Argumentos de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/training_args.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/merge_receipt.json
- Estado del modelo: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/status.json
- Benchmark mass-battery (willay_r1_v2_trained): https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-willay_r1_v2_trained.json
- Benchmark mass-battery (willay_v2_trained): https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-willay_v2_trained.json
