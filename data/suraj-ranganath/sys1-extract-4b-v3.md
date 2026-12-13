# suraj-ranganath/sys1-extract-4b-v3

## Resumen

sys1-extract-4b-v3 es un ajuste fino del modelo Qwen/Qwen3.5-4B orientado a la extracción de información estructurada guiada por esquema (schema-guided JSON extraction). Lo desarrolla el usuario suraj-ranganath y se distribuye bajo licencia Apache 2.0. El modelo parte de la base multimodal Qwen3.5-4B (pipeline image-text-to-text) y se especializa en convertir documentos y transcripciones en JSON conforme a un esquema proporcionado en el prompt.

Técnicamente es un modelo fusionado (merged) en precisión mixta: las proyecciones de texto usan FP8 por bloques de 128×128 con activaciones dinámicas, mientras que el resto de pesos permanece en BF16. El ajuste se realizó con LoRA sobre documentos y transcripciones sintéticas. El tamaño real de pesos en safetensors es de 4.539.265.536 parámetros y el repositorio ocupa 5,5 GB.

Su relevancia actual reside en la demanda de modelos pequeños (rango 4B) capaces de ejecutar tareas de extracción estructurada con ventanas de contexto amplias y coste de inferencia reducido gracias a la cuantización FP8 parcial. La plantilla de chat usa por defecto generación sin modo thinking, aunque respeta la configuración explícita de thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), fine-tune con LoRA; proyecciones de texto en FP8 por bloques 128×128 con activaciones dinámicas, resto en BF16 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card indica que la ventana nativa completa no ha sido validada) |
| Tipos de cuantizacion | FP8 (bloques 128×128) en proyecciones de texto; BF16 en el resto; el repositorio se publica en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal con capacidad image-text-to-text. Sobre esa base se aplicó un ajuste fino con LoRA orientado a extracción de información estructurada, entrenado con documentos y transcripciones sintéticas. Posteriormente los pesos se fusionaron en precisión mixta: las proyecciones de texto se almacenan en FP8 con cuantización por bloques de 128×128 y activaciones dinámicas, mientras que el resto de componentes mantiene BF16.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset sintético, ni si hubo fases de RLHF o DPO. La plantilla de chat está configurada para generar por defecto sin modo thinking, pero respeta los ajustes explícitos de thinking. La model card recomienda usar temperatura cero, incluir documento, pregunta y esquema JSON en el prompt, y emplear generación restringida por esquema cuando esté disponible.

## Capacidades

- Extracción de información guiada por esquema: genera JSON conforme a un esquema proporcionado en el prompt a partir de documentos y transcripciones.
- Salida estructurada: soporta generación restringida por esquema (schema-constrained generation) cuando el runtime lo permite.
- Procesamiento multimodal de entrada: el pipeline declarado es image-text-to-text, por lo que acepta imágenes junto a texto.
- Conversación multi-turno: etiqueta conversational en los metadatos del modelo.
- Modo thinking configurable: por defecto desactivado, pero respeta ajustes explícitos mediante etiquetas think.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Extracción de campos de facturas y recibos: se envía la imagen o el texto del documento junto con un esquema JSON de campos (importe, fecha, emisor, líneas de detalle) y el modelo devuelve el JSON estructurado. Adecuado por su especialización en extracción guiada por esquema y su entrada multimodal.
- Procesamiento de transcripciones de reuniones: a partir de una transcripción se solicita un JSON con asistentes, acuerdos, tareas y responsables según un esquema predefinido. El ajuste sobre transcripciones sintéticas encaja con este escenario.
- Enriquecimiento de currículums: extracción estructurada de datos de candidatos (formación, experiencia, habilidades) para alimentar un ATS, usando temperatura cero y validación posterior del JSON.
- Digitalización de formularios y documentos administrativos: conversión de documentos escaneados en registros JSON validables contra un esquema, con revisión independiente de cálculos monetarios tal como advierte la model card.
- Normalización de datos para pipelines ETL: uso del modelo como paso de parsing estructurado dentro de un pipeline, con generación restringida por esquema para garantizar la validez del JSON de salida.
- Extracción de entidades en documentación técnica o legal: definir un esquema de entidades y relaciones y obtener la estructura directamente, aprovechando el contexto amplio de la base Qwen3.5 (pendiente de validación en la ventana completa).
- Asistencia a la revisión documental: comparar el JSON extraído con el documento original para detectar discrepancias, dado que la model card recomienda verificar cálculos y entradas largas de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parámetros, en BF16 se requieren aproximadamente 9 GB solo para pesos; el repositorio en FP8 parcial ocupa 5,5 GB, por lo que la inferencia en el formato publicado ronda los 6-7 GB de VRAM, más overhead de activaciones y caché KV.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con concurrencia; RTX 4090 (24 GB) para desarrollo y pruebas con margen amplio.
- GPU de consumo: cabe en GPUs consumer de 12 GB o más en el formato FP8 publicado; en 8 GB requeriría cuantizaciones adicionales no publicadas.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, y la compatibilidad con FP8 por bloques depende del runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-4b-v3 | 4,54 B | no disponible | Extracción JSON guiada por esquema, multimodal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Modelo general multimodal | no disponible en esta ficha | Hugging Face |
| Alternativas de extracción estructurada de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La ventana de contexto nativa completa no ha sido validada; la model card recomienda comprobar entradas largas de forma independiente.
- Los cálculos monetarios deben verificarse por separado; el modelo puede producir importes incorrectos aunque el JSON sea válido.
- Entrenado con documentos y transcripciones sintéticas: posible brecha de dominio frente a documentos reales y riesgo de sobreajuste a los formatos sintéticos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en campos no presentes en el documento de entrada.
- Se recomienda temperatura cero y generación restringida por esquema; sin estas salvaguardas la validez del JSON no está garantizada.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta: ecosistema y validación comunitaria inexistentes.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías del autor sobre exactitud en producción.
- Compatibilidad del formato FP8 por bloques con distintos runtimes de inferencia no confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suraj-ranganath/sys1-extract-4b-v3
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
