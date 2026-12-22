# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3

## Resumen

`szl-receiptagent-qwen35-0.8b-v3` es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-0.8B`, orientado a generación de texto conversacional en el dominio de agentes de recibos (*receipt agent*). El repositorio contiene tanto el adaptador como un checkpoint completo fusionado (`model.safetensors` + `config.json`, cargable con `transformers`), generado mediante una fusión en CPU documentada en `merge_receipt.json`. El modelo base pertenece a la familia Qwen3.5 en su variante de 0,8 mil millones de parámetros, una escala pensada para ejecución local y despliegues con recursos limitados.

La relevancia de esta ficha es metodológica más que de rendimiento: el autor documenta un sistema de "evidencia" (licencia, base, entrenamiento, evaluación, firma, held-out, benchmarks estándar y código fuente) con estados explícitos, y declara que los benchmarks estándar (MMLU-Pro, GPQA-Diamond, GSM8K) **no se han ejecutado**. No hay resultados de evaluación comparables publicados en la información disponible, por lo que cualquier afirmación sobre calidad debe tratarse con cautela.

El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines propietarios, siempre que se respeten las obligaciones de atribución del modelo base y del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); adaptador LoRA sobre `Qwen/Qwen3.5-0.8B` |
| Parametros totales | No disponible de forma verificada. El nombre del repositorio indica escala 0,8B para el modelo base; el recuento de parámetros del adaptador no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos en precisión completa fusionados; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base y tarjeta) |
| Formato de pesos | PEFT/LoRA (librería `peft`) + checkpoint fusionado en `safetensors` con `config.json` para `transformers` |

## Arquitectura y entrenamiento

El artefacto principal es un adaptador LoRA entrenado sobre `Qwen/Qwen3.5-0.8B`, un modelo de lenguaje de tipo transformer de la familia Qwen3.5. El repositorio incluye además un checkpoint fusionado de precisión completa obtenido mediante una fusión en CPU del adaptador con su base declarada, documentada en `merge_receipt.json`. Según la propia tarjeta, el adaptador es el artefacto de referencia para todas las cifras y el checkpoint fusionado no añade claims adicionales ni dispone de un recibo held-out separado.

En cuanto al entrenamiento, la tarjeta declara la existencia de un recibo de entrenamiento (`training_receipt.laptop-blackwell.json`), lo que sugiere un entrenamiento ejecutado en hardware de tipo portátil con GPU Blackwell, pero no se detallan el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El estado de evidencia declarado es: LICENSE presente, BASE presente, TRAIN presente, EVAL presente, SIGNED con hueco (GAP), HELD-OUT desconocido, STD BENCH no ejecutado y GITHUB desconocido.

## Capacidades

- Generación de texto conversacional en modo multi-turno (pipeline `text-generation`, tag `conversational`).
- Especialización declarada en tareas de agente de recibos (*receipt agent*), según el nombre del repositorio; el alcance exacto de esta especialización no está documentado.
- Capacidad de ejecutarse como adaptador PEFT sobre el modelo base o como checkpoint fusionado con `transformers`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible (el nombre sugiere orientación a agentes, sin evidencia documentada).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible. El tag `qwen3_5_text` indica una variante de texto.

## Casos de uso

- Extracción estructurada de datos de recibos y facturas: el modelo puede recibir texto OCR de un recibo y devolver campos normalizados (fecha, comercio, importe, impuestos) en un formato JSON acordado. Su escala de 0,8B permite ejecutarlo en local dentro del propio flujo de captura documental.
- Clasificación y enrutado de documentos financieros: como paso previo a un pipeline contable, el modelo puede etiquetar el tipo de documento y decidir si requiere revisión humana, reduciendo el coste frente a modelos de mayor tamaño.
- Asistente conversacional de soporte para consultas sobre gastos: con el modelo base Qwen3.5-0.8B y el adaptador, se puede desplegar un chatbot ligero que responda preguntas sobre recibos ya procesados en un entorno con recursos limitados.
- Prototipado rápido de agentes en portátil: al haberse entrenado y fusionado en hardware de tipo portátil (según el recibo de entrenamiento), es adecuado para ciclos de iteración cortos en máquinas de desarrollo sin GPU de datacenter.
- Evaluación de pipelines de adaptadores LoRA: el repositorio sirve como ejemplo reproducible de un flujo con recibos de entrenamiento, fusión y evaluación, útil para equipos que diseñan sus propios procesos de auditoría de modelos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrar el adaptador en productos comerciales cerrados, siempre que se mantenga la atribución correspondiente.
- Filtrado previo en sistemas de gestión documental: usar el modelo para descartar documentos irrelevantes antes de enviarlos a un modelo mayor, ahorrando coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta declara explícitamente el estado **NOT RUN** para MMLU-Pro, GPQA-Diamond y GSM8K, sin intervalos de confianza ni procedencia de recibo. Tampoco se han publicado resultados de evaluaciones específicas del dominio de recibos más allá de los ficheros `eval_dev_named_n.json` y `eval_dev_named_n.bound.json`, cuyos valores no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa basada en el modelo base de 0,8B (sin confirmar por el autor), la inferencia en fp16 requeriría del orden de 1,6-2 GB de VRAM, y en cuantización de 4 bits podría bajar a menos de 1 GB; estas cifras son estimaciones y no están respaldadas por documentación del repositorio.
- GPU recomendadas: no disponible. El recibo de entrenamiento menciona hardware "laptop-blackwell", lo que sugiere que el entrenamiento se realizó en una GPU de portátil de arquitectura Blackwell; no se especifica el modelo concreto.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no hay confirmación documentada.
- Opciones de despliegue: `transformers` (checkpoint fusionado) y `peft` (adaptador). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3` | Base 0,8B (adaptador LoRA) | No disponible | Apache 2.0 | Hugging Face, 256 descargas | Especializado en agentes de recibos; benchmarks no ejecutados |
| `Qwen/Qwen3.5-0.8B` (modelo base) | 0,8B | No disponible | Apache 2.0 | Hugging Face | Modelo generalista sobre el que se entrena el adaptador |
| Otros adaptadores LoRA de 0,8B para tareas documentales | Variable | No disponible | Variable | Variable | No disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la única comparación fiable es con el modelo base, del que este repositorio es una especialización.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar: MMLU-Pro, GPQA-Diamond y GSM8K figuran como NOT RUN, por lo que no hay evidencia pública de calidad general.
- Estado de evidencia incompleto: el recibo de firma (SIGNED) está marcado como GAP, el conjunto held-out es desconocido y el código fuente en GitHub es desconocido. Esto limita la reproducibilidad y la auditoría independiente.
- El checkpoint fusionado no tiene recibo held-out propio; según la tarjeta, no añade claims más allá del adaptador.
- Alcance de especialización poco documentado: el nombre sugiere un agente de recibos, pero no se describe el dataset, el formato de salida esperado ni las métricas de evaluación del dominio.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingüe.
- Riesgo de alucinación: no cuantificado; en tareas de extracción de datos financieros conviene validar las salidas con reglas o revisión humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución del modelo base y del adaptador; no se ha encontrado fichero NOTICE adicional.
- Repositorio con 6,1 GB de tamaño: incluye pesos fusionados en precisión completa, lo que puede resultar pesado para despliegues con almacenamiento limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Revisión concreta citada en la tarjeta: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/tree/73115c1d2fcb12750b2b45762e74bb42572aadfc
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/merge_receipt.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/training_receipt.laptop-blackwell.json
- Evaluación de desarrollo: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/eval_dev_named_n.json
- Evaluación de desarrollo (variante bound): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/eval_dev_named_n.bound.json
