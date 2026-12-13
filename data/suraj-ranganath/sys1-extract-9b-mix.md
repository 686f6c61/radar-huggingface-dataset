# suraj-ranganath/sys1-extract-9b-mix

## Resumen

sys1-extract-9b-mix es un modelo de extracción de información estructurada desarrollado por el usuario suraj-ranganath, obtenido mediante un fine-tune con LoRA sobre Qwen/Qwen3.5-9B y posteriormente fusionado en precisión mixta. Su propósito concreto es la extracción guiada por esquema: dado un documento (texto o imagen) junto con una pregunta y un esquema JSON, el modelo devuelve una salida JSON conforme a dicho esquema. Con 9.409.813.744 parámetros totales y un repositorio de 11,9 GB, se posiciona como un modelo de tamaño medio orientado a pipelines de extracción documental.

La relevancia del modelo radica en su enfoque de producto: la model card recomienda explícitamente temperatura cero, generación restringida por esquema y verificación independiente de cálculos monetarios y entradas largas. Esto lo aleja de los modelos conversacionales genéricos y lo acerca a tareas de ingeniería de datos y automatización documental. El pipeline declarado es image-text-to-text, lo que sugiere capacidad de procesar documentos con componente visual además de texto.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y se distribuye en formato safetensors compatible con transformers y con endpoints. La información pública disponible es escasa: cero descargas, cero likes y una model card muy breve, por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); proyecciones de texto en FP8 por bloques 128×128 con activaciones dinámicas, resto en BF16 |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card indica que la ventana nativa completa no ha sido validada) |
| Tipos de cuantización | FP8 por bloques 128×128 (proyecciones de texto) + BF16; el repositorio incluye pesos en safetensors con etiqueta fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.400 millones de parámetros. Sobre esa base se aplicó un fine-tune con LoRA utilizando documentos y transcripciones sintéticas, orientado a la extracción JSON guiada por esquema. Posteriormente, los pesos se fusionaron en un esquema de precisión mixta: las proyecciones de texto emplean FP8 con bloques de 128×128 y activaciones dinámicas, mientras que el resto de componentes permanecen en BF16. Esta combinación reduce el coste de memoria y cómputo de las capas más pesadas sin degradar el resto de la red.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset sintético, ni si se aplicaron etapas de RLHF o DPO. La plantilla de chat del modelo usa por defecto generación sin modo pensamiento (no-thinking) y respeta la configuración explícita de modo pensamiento cuando se activa. La model card recomienda usar temperatura cero y generación restringida por esquema, lo que sugiere que el entrenamiento priorizó la determinación y el cumplimiento estricto del esquema frente a la creatividad.

## Capacidades

- Extracción de información estructurada: genera JSON conforme a un esquema proporcionado en el prompt, a partir de documentos y transcripciones.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, por lo que puede procesar documentos con contenido visual además de texto.
- Generación conversacional: etiqueta conversational en el repositorio, con plantilla de chat propia.
- Modo pensamiento configurable: la plantilla respeta ajustes explícitos de thinking, aunque por defecto opera sin modo pensamiento.
- Generación restringida por esquema: la model card recomienda schema-constrained generation cuando el entorno de despliegue lo permita.
- Compatibilidad con endpoints: etiqueta endpoints_compatible, lo que facilita el despliegue en infraestructuras de inferencia gestionadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de facturas y recibos: el modelo recibe la imagen o el texto del documento junto con un esquema JSON de campos (importe, fecha, emisor, líneas de detalle) y devuelve la estructura rellenada; la model card advierte de verificar los cálculos monetarios de forma independiente.
- Procesamiento de transcripciones de reuniones: a partir de una transcripción y un esquema de acuerdos, asistentes y fechas, el modelo genera un JSON de seguimiento utilizable por herramientas de gestión de proyectos.
- Enriquecimiento de datos en pipelines ETL: inserción del modelo como etapa de extracción entre la ingesta documental y el almacenamiento estructurado, aprovechando la generación restringida por esquema para garantizar contratos de datos estables.
- Digitalización de formularios y documentos administrativos: extracción de campos definidos por la administración a partir de escaneos, con salida JSON validable contra un JSON Schema.
- Extracción de entidades en contratos y documentos legales: identificación de partes, fechas, cláusulas y obligaciones según un esquema predefinido, con revisión humana posterior dado el riesgo de alucinación.
- Automatización de back office financiero: conversión de extractos y comprobantes en registros estructurados para conciliación, con verificación independiente de importes tal como recomienda el autor.
- Preprocesamiento para sistemas RAG: extracción de metadatos estructurados de documentos antes de su indexación, mejorando los filtros y la recuperación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 11,9 GB en el repositorio; en FP8/BF16 mixto se puede estimar un consumo cercano a 12-14 GB solo para pesos, más overhead de activaciones y caché KV. Con cuantización adicional a 8 bits o 4 bits podría reducirse, aunque no se documentan versiones GGUF ni AWQ/GPTQ.
- GPU recomendadas: para FP8 nativo, GPU con soporte FP8 como H100, H200 o L40S; en BF16, A100 40 GB o superiores. Para consumer, una RTX 4090 (24 GB) podría alojar los pesos, aunque el soporte FP8 en Ada Lovelace es limitado y requeriría conversión.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen ajustado; en GPUs de 16 GB requeriría cuantización adicional no publicada.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según la etiqueta del repositorio; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-9b-mix | 9.409.813.744 | no disponible | Extracción JSON guiada por esquema, multimodal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Modelo generalista | según modelo base | Hugging Face |
| Alternativas de extracción estructurada de ~7-9B | no disponible | no disponible | Extracción de información | variable | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La ventana de contexto nativa completa no ha sido validada según la propia model card; conviene probar entradas largas antes de usarlas en producción.
- Riesgo de alucinación en campos no presentes en el documento; se recomienda validación contra el esquema y revisión humana en dominios sensibles.
- La model card advierte de verificar de forma independiente los cálculos monetarios y las entradas largas.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- El entrenamiento se realizó sobre documentos y transcripciones sintéticas, lo que puede introducir un sesgo de dominio hacia ese tipo de datos y degradar el rendimiento en documentos reales muy distintos.
- No se especifican sesgos conocidos ni evaluaciones de seguridad.
- El modelo tiene cero descargas y cero likes en el momento de la ficha, sin validación comunitaria documentada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- El formato FP8 por bloques puede no ser compatible con todos los motores de inferencia; verificar el soporte antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suraj-ranganath/sys1-extract-9b-mix
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Página del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
