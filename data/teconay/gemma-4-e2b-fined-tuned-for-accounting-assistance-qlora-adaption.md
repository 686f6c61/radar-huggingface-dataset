# TeconaY/Gemma-4-E2B-Fined-Tuned-For-Accounting-Assistance-QLoRA-Adaption

## Resumen

Gemma-4-E2B-Fined-Tuned-For-Accounting-Assistance-QLoRA-Adaption es un ajuste fino del modelo base Gemma 4 E2B de Google, publicado por el usuario TeconaY en Hugging Face. El modelo está especializado en asistencia contable y financiera, y se ha entrenado mediante QLoRA (cuantización de bajo rango aplicada sobre el modelo base) utilizando el dataset Algohype/Accounting disponible en Hugging Face. Se distribuye en formato GGUF, lo que facilita su despliegue en herramientas como llama.cpp, LM Studio, Jan o Unsloth.

El modelo conserva la naturaleza multimodal del Gemma 4 E2B original (etiqueta vision-language-model), por lo que puede procesar texto e imágenes, algo relevante para tareas contables como la lectura de facturas o extractos escaneados. El repositorio incluye tres archivos: un adaptador de proyección multimodal BF16, una versión F16 y una cuantización Q4_K_M, lo que permite elegir entre precisión y requisitos de memoria.

Con 4.647.450.147 parámetros totales y un tamaño de repositorio de 13,7 GB, el modelo se posiciona en la gama de modelos pequeños-medianos, apto para inferencia en hardware de consumo. La información pública sobre licencia, idiomas y benchmarks es muy limitada, por lo que muchos datos de esta ficha se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language model), ajuste fino QLoRA sobre Gemma 4 E2B |
| Parámetros totales | 4.647.450.147 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (mmproj), F16, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base según el dato de parámetros) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un modelo de lenguaje multimodal de Google que combina un codificador de visión con un transformer de lenguaje. Sobre esta base se aplicó un ajuste fino mediante QLoRA, técnica que congela los pesos originales y entrena adaptadores de bajo rango sobre una versión cuantizada, reduciendo los requisitos de memoria durante el entrenamiento. El resultado se exportó a GGUF para su uso en llama.cpp y otros runners compatibles.

El dataset de entrenamiento es Algohype/Accounting, orientado a definiciones y tareas contables y financieras. No se especifica en la model card el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se detalla si el ajuste afectó únicamente al módulo de lenguaje o también al codificador de visión. La innovación principal es la especialización vertical en un dominio financiero concreto sobre un modelo multimodal compacto.

## Capacidades

- Generación de texto especializada en definiciones y tareas contables y financieras.
- Procesamiento multimodal: al conservar la naturaleza vision-language del Gemma 4 E2B, puede interpretar imágenes junto con texto (por ejemplo, documentos escaneados).
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints y runners que aceptan GGUF (llama.cpp, LM Studio, Jan, Unsloth).
- Soporte de plantilla de chat mediante la opción `--jinja` en llama.cpp.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Asistencia contable conversacional: el modelo puede responder dudas sobre definiciones contables y financieras gracias a su ajuste específico sobre el dataset Algohype/Accounting.
- Lectura de facturas y recibos: al ser multimodal, puede recibir una imagen de un documento y extraer o explicar su contenido en el contexto de una consulta contable.
- Apoyo a estudiantes de contabilidad: resolución de dudas sobre terminología financiera y conceptos contables en un chat multi-turno.
- Borradores de explicaciones financieras: generación de textos explicativos sobre partidas, asientos o conceptos contables para informes internos.
- Prototipado local en estaciones de trabajo: su formato GGUF y su cuantización Q4_K_M permiten desplegarlo en equipos sin GPU dedicada de gama alta mediante llama.cpp.
- Integración en asistentes de escritorio: uso en LM Studio o Jan para consultas contables puntuales sin depender de servicios en la nube.
- Pruebas de concepto en pipelines de documentos: combinación con OCR previo para procesar extractos y plantear preguntas sobre ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la versión Q4_K_M de un modelo de ~4,6 mil millones de parámetros requiere aproximadamente 3-4 GB de VRAM o RAM; la versión F16 ronda los 9-10 GB; el adaptador mmproj BF16 añade una cantidad adicional no especificada.
- GPU recomendadas: no disponibles de forma oficial; por tamaño, una RTX 3060 de 12 GB o superior puede alojar las versiones F16 y Q4_K_M; GPUs de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, especialmente la cuantización Q4_K_M en GPUs con 6-8 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-mtmd-cli`), LM Studio, Jan, Unsloth y cualquier proveedor compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E2B-Fined-Tuned-For-Accounting-Assistance-QLoRA-Adaption | 4.647.450.147 | no disponible | Sí | no disponible | GGUF |
| Gemma 4 E2B (base, Google) | no disponible | no disponible | Sí | no disponible | safetensors/GGUF |
| Alternativas especializadas en finanzas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio, por lo que no se puede confirmar si se permite el uso comercial; conviene verificar la licencia del modelo base Gemma 4 E2B de Google antes de usarlo en producción.
- El ajuste se realizó sobre un único dataset (Algohype/Accounting), lo que puede provocar sobreajuste al dominio y degradar el rendimiento general fuera de temas contables.
- Riesgo de alucinación en cifras, normativas o cálculos financieros; no debe usarse como fuente de verdad contable sin verificación humana.
- No se documentan idiomas soportados; el dataset de entrenamiento parece estar en inglés, por lo que el rendimiento en castellano es incierto.
- No se especifica la longitud de contexto, lo que limita la planificación de casos con documentos largos.
- El nombre del repositorio contiene erratas ("Fined-Tuned", "Adaption") y la model card tiene errores ortográficos ("finincial", "Standerd", "infrance"), lo que sugiere una revisión limitada del proyecto.
- Es un ajuste comunitario con muy pocas descargas y likes, sin validación externa ni benchmarks publicados; su fiabilidad en producción no está contrastada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/TeconaY/Gemma-4-E2B-Fined-Tuned-For-Accounting-Assistance-QLoRA-Adaption
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Dataset de entrenamiento: https://huggingface.co/datasets/algohype/accounting
