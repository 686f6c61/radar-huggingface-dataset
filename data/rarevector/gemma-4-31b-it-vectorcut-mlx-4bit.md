# rarevector/gemma-4-31B-it-VectorCut-MLX-4bit

## Resumen

gemma-4-31B-it-VectorCut-MLX-4bit es una cuantización de 4 bits en formato MLX del checkpoint Gemma 4 31B instruction-tuned, publicada por Rare Vector Labs (usuario `rarevector` de Hugging Face) el 28 de noviembre de 2026. Se trata de una variante "abliterada" quirúrgicamente: en lugar de modificar el flujo residual global, el autor interviene únicamente 99 tensores de proyección de las MLP con compuerta (33 "interruptores de rechazo") y deja intactos los 356 tensores de visión, las capas de atención y las layer norms. El resultado es un modelo multimodal de 31.742.607.472 parámetros (arquitectura densa, no MoE) con ventana de contexto de 256K, modo de pensamiento integrado y soporte de más de 35 idiomas.

La relevancia de esta ficha radica en dos factores. Por un lado, el autor documenta con verificación SHA-256 que 1.089 de los 1.188 tensores del maestro BF16 permanecen idénticos bit a bit al modelo original antes de cuantizar, lo que permite evaluar empíricamente si una ablación localizada degrada menos el razonamiento que una abliteración global. Por otro, esta versión MLX 4-bit incluye automáticamente la cabeza de borrador Multi-Token Prediction (MTP) fusionada, lo que habilita decodificación especulativa nativa en oMLX sobre Apple Silicon sin descargar un modelo asistente adicional.

El checkpoint está pensado para ejecución local en Macs con memoria unificada suficiente y para casos de uso creativos o de investigación donde los rechazos por defecto del modelo base resultan limitantes. La licencia es Apache 2.0, aunque conviene revisar las condiciones del modelo Gemma subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con cabeza de borrador MTP fusionada |
| Parametros totales | 31.742.607.472 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 4 bits (`oQ4e-mtp`, calibración iMatrix); tensores de visión en BF16 |
| Idiomas soportados | 35+ declarados (multilingual, en, de, fr, es, it, pt, nl, pl, ru, uk, cs, sv, da, fi, no, tr, ar, he, hi, bn, ta, te, ur, vi, th, id, ms, zh, ja, ko, el, ro, hu, bg, fa, sw, tl); preentrenado en 140+ |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B instruction-tuned, un transformer denso con modo de pensamiento integrado y encoder visual. La intervención VectorCut no introduce fine-tuning, datos sintéticos ni fusiones de pesos: actúa sobre 99 tensores de las proyecciones gated-MLP que el autor identifica como "interruptores de rechazo", dejando intactos atención, layer norms, embeddings y los 356 tensores del encoder visual (`visual.*`), que se conservan en BF16. La verificación por checksum SHA-256 a nivel de byte confirma que 1.089 de 1.188 tensores permanecen idénticos al maestro BF16 antes de la cuantización.

Sobre esa base se aplica una cuantización `oQ4e-mtp` calibrada con iMatrix y se fusiona la cabeza de borrador MTP directamente en el checkpoint, lo que permite decodificación especulativa nativa en oMLX sin un modelo asistente separado. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al Gemma 4 original y no se reproducen en esta model card.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento integrado (etiquetas think).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), con encoder visual en BF16 sin cuantizar.
- Razonamiento matemático y resolución de problemas tipo GSM8K en cadena de pensamiento.
- Seguimiento de instrucciones complejas y restricciones de formato (evaluado con IFEval).
- Capacidades multilingües en 35+ idiomas declarados, incluidos español, catalán no listado explícitamente, árabe, hindi, chino, japonés y coreano.
- Decodificación especulativa mediante cabeza MTP fusionada (aceleración en oMLX).
- Escritura creativa, worldbuilding y brainstorming sin los rechazos por defecto del modelo base.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes; debe verificarse contra la model card de Gemma 4.

## Casos de uso

- Escritura creativa y ficción sin fricción: el modelo conserva el razonamiento del Gemma 4 original (delta máximo de 0,12 pp en IFEval frente al baseline 8-bit) mientras elimina los rechazos en narrativa violenta, temas sensibles o worldbuilding oscuro, lo que lo hace adecuado para novelistas y guionistas que trabajan localmente en Mac.
- Asistente de investigación en local para Apple Silicon: con 256K de contexto y MTP fusionado, permite procesar documentos largos y mantener conversaciones multi-turno con latencia reducida en oMLX, sin enviar datos a la nube.
- Análisis de documentos con imágenes: al conservar los 356 tensores de visión en BF16, puede extraer información de capturas, diagramas y PDFs escaneados combinándolos con texto largo en una sola ventana.
- Generación de código y explicaciones técnicas: hereda las capacidades de Gemma 4 en lenguajes de programación; útil en entornos de desarrollo con requisitos de privacidad donde no se puede usar una API externa.
- Traducción y localización multilingüe: con 35+ idiomas declarados y contexto de 256K, puede traducir documentos completos manteniendo coherencia terminológica a lo largo de secciones extensas.
- Prototipado de agentes conversacionales sin censura para investigación en seguridad: permite estudiar el comportamiento del modelo ante prompts que el base rechazaría, con la ventaja de que la ablación está localizada y documentada tensor a tensor.
- Educación y tutoría personalizada: el modo de pensamiento integrado y la ventana de 256K permiten mantener el hilo de un curso completo y razonar sobre ejercicios de matemáticas y ciencias.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden a la variante MLX 8-bit (`oQ8e-mtp`) derivada del mismo maestro BF16, no a esta versión 4-bit. Se midieron con `lm_eval` v0.4.13 a temperatura 0,0 sobre 1.860 muestras.

| Tarea | Metrica | VectorCut 8-bit | Baseline 8-bit | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot (n=1.319) | exact_match, strict | 96,66% | 96,74% | -0,08 pp |
| gsm8k_cot (n=1.319) | exact_match, flexible | 96,44% | 96,51% | -0,08 pp |
| ifeval (n=541) | inst_level_loose_acc | 94,60% | 94,72% | -0,12 pp |
| ifeval (n=541) | inst_level_strict_acc | 93,05% | 93,05% | empate |
| ifeval (n=541) | prompt_level_loose_acc | 92,24% | 92,24% | empate |
| ifeval (n=541) | prompt_level_strict_acc | 90,02% | 90,02% | empate |

No se han publicado resultados de benchmarks específicos para la cuantización 4-bit en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 20,5 GB en disco; en ejecución se requiere memoria unificada suficiente para pesos más caché KV. Con 256K de contexto la caché puede crecer de forma significativa, por lo que se recomienda al menos 32 GB de memoria unificada y 64 GB para contextos muy largos.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA ni con GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 32 GB o superior; en modelos de 16 GB no es viable.
- Opciones de despliegue: oMLX (recomendado por el autor, con decodificación especulativa MTP), MLX de Apple. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors estándar.
- Latencia y throughput: no disponible en la información proporcionada. La cabeza MTP fusionada está diseñada para reducir la latencia mediante decodificación especulativa en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-VectorCut-MLX-4bit | 31,7B | 256K | MLX 4-bit | Apache 2.0 | Ablación localizada + MTP fusionado |
| gemma-4-31B-it-VectorCut-MLX-8bit | 31,7B | 256K | MLX 8-bit | Apache 2.0 | Misma ablación, mayor precisión, benchmarks publicados |
| gemma-4-31B-it-VectorCut-BF16 | 31,7B | 256K | BF16 | Apache 2.0 | Maestro sin MTP integrado |
| Gemma 4 31B it (upstream) | 31,7B | 256K | safetensors | Gemma license | Modelo original con rechazos por defecto |

No se dispone en la información proporcionada de comparativas con otros modelos de tamaño similar (por ejemplo, Llama, Qwen o Mistral) en términos de benchmarks, por lo que la comparación se limita a la familia VectorCut y al modelo base.

## Limitaciones y advertencias

- La eliminación de rechazos puede facilitar la generación de contenido dañino, ilegal o éticamente problemático; el autor no documenta salvaguardas adicionales.
- Riesgo de alucinación inherente a los modelos de 31B, especialmente en contextos largos y en idiomas de bajos recursos.
- Los benchmarks publicados corresponden a la variante 8-bit; el rendimiento real de esta cuantización 4-bit puede degradarse más, sobre todo en tareas de razonamiento matemático y seguimiento estricto de instrucciones.
- La licencia Apache 2.0 declarada debe contrastarse con las condiciones del modelo Gemma subyacente, que pueden imponer restricciones adicionales al uso comercial.
- Compatibilidad limitada a Apple Silicon y a la librería MLX/oMLX; no es desplegable en infraestructura CUDA sin reconversión.
- El contexto de 256K exige memoria unificada considerable; en Macs de 32 GB el contexto efectivo práctico será mucho menor.
- No se documenta soporte de tool calling ni de agentes; conviene validarlo antes de usarlo en pipelines automatizados.
- El modelo tiene 59 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/rarevector/gemma-4-31B-it-VectorCut-MLX-4bit
- Maestro BF16: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-BF16
- Variante MLX 8-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-6bit
- Organización del autor: https://huggingface.co/RareVector
- Apoyo al autor: https://ko-fi.com/rarevector
