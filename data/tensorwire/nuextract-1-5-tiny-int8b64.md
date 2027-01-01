# tensorwire/NuExtract-1.5-tiny-int8b64

## Resumen

NuExtract-1.5-tiny-int8b64 es una versión cuantizada a 8 bits del modelo NuExtract-1.5-tiny de NuMind, publicada por tensorwire. NuExtract es un modelo especializado en extracción estructurada de información: recibe un texto y una plantilla JSON y devuelve un JSON relleno con los campos solicitados. El modelo base es un fine-tune de Qwen/Qwen2.5-0.5B, por lo que hereda la arquitectura Qwen2 y un tamaño de aproximadamente 0,5 mil millones de parámetros.

La relevancia de esta variante radica en su formato de almacenamiento: los pesos de las capas lineales y de la cabeza de salida se cuantizan a int8 con bloques de 64 pesos y una escala FP16 por bloque, mientras que embeddings, normas y sesgos se mantienen en FP16. El repositorio ocupa 1,00 GB y se organiza en un archivo safetensors por capa (24 capas) más un archivo esqueleto para tensores no asociados a capas.

Debe tenerse en cuenta que este formato está pensado exclusivamente para el motor Tensorwire: no es un GGUF y no puede cargarse como modelo en transformers o vLLM, aunque los archivos safetensors puedan abrirse con cualquier lector de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (fine-tune de Qwen/Qwen2.5-0.5B), 24 capas |
| Parametros totales | no disponible (el recuento del repositorio no es verificable; el modelo base es Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos, entero con signo de 8 bits, escala FP16 por bloque), FP16 para embeddings, normas y sesgos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors por capa (`L00000.safetensors` a `L00023.safetensors`) y `skeleton.safetensors`; formato propietario del motor Tensorwire, no compatible con transformers ni vLLM |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-0.5B, con 24 capas transformer. La variante int8b64 cuantiza las capas lineales y la cabeza de salida: cada fila de una matriz de pesos se divide en bloques de 64 pesos, cada peso se almacena como entero con signo de 8 bits y cada bloque lleva una escala FP16; el valor reconstruido es el entero multiplicado por la escala de su bloque. Las capas de embedding, las normas y los sesgos permanecen en FP16. Los tensores originales en BF16 se recortaron a FP16, lo que puede perder precisión en valores muy pequeños.

En cuanto a los cambios respecto al original, tensorwire separa la matriz compartida de embedding y cabeza de salida en dos tensores (embedding en FP16 y cabeza cuantizada), reorganiza los tensores en un archivo por capa, añade `chain-freeze.json` con formato, origen y forma de cada tensor, y un `chat_template.jinja` que reproduce el primer prompt del ejemplo de la model card original (mensaje de sistema con la plantilla JSON y mensaje de usuario con el texto). No se dispone de detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO) para el modelo base.

## Capacidades

- Extracción estructurada de información: rellena una plantilla JSON a partir de un texto de entrada.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Uso mediante plantilla de chat propia (`chat_template.jinja`) para el prompt estándar de NuExtract.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo está orientado a una única tarea de extracción).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales: no disponible (sin modo de razonamiento, visión ni audio documentados).

## Casos de uso

- Extracción de datos de contratos y facturas: se suministra una plantilla JSON con los campos relevantes (partes, importes, fechas) y el texto del documento; el modelo devuelve el JSON relleno. Adecuado por su especialización en extracción estructurada y su tamaño reducido.
- Enriquecimiento de registros en pipelines de datos: procesar lotes de textos no estructurados para poblar bases de datos con campos normalizados, usando temperatura cercana a 0 para respuestas deterministas.
- Procesamiento de currículos o fichas de candidatos: extraer nombre, experiencia, formación y habilidades a un JSON predefinido para su ingesta en un ATS.
- Extracción de entidades en documentación técnica o legal: convertir párrafos en campos estructurados (referencias, cláusulas, plazos) para búsqueda y análisis posteriores.
- Clasificación y etiquetado estructurado: definir una plantilla JSON con categorías y dejar que el modelo asigne valores a partir del texto, como paso previo a un pipeline de moderación o triaje.
- Despliegue en entornos con recursos limitados: al ocupar el repositorio 1,00 GB y estar cuantizado a 8 bits, puede ejecutarse en el motor Tensorwire en máquinas modestas para tareas de extracción puntuales.
- Integración en flujos de chat: mediante `chat_template.jinja` se puede construir el prompt estándar de extracción dentro de una interfaz conversacional que pida texto y plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de benchmark de la tarjeta original pertenecen a los pesos originales con el software del autor y no a esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,00 GB en disco (0,51 GB en tensores int8b64 y 0,27 GB en tensores FP16), pero no se especifica el consumo en memoria de ejecución del motor Tensorwire.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI; para esos programas debe usarse el repositorio original `numind/NuExtract-1.5-tiny`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/NuExtract-1.5-tiny-int8b64 | no disponible (base Qwen2.5-0.5B) | no disponible | safetensors por capa, motor Tensorwire | MIT | Hugging Face (25 descargas, 1 like) |
| numind/NuExtract-1.5-tiny | no disponible (base Qwen2.5-0.5B) | no disponible | safetensors estándar | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B | 0,5B (aprox.) | no disponible | safetensors estándar | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los pesos de 8 bits son aproximados a los originales y no idénticos; las respuestas pueden diferir de las del modelo original.
- El modelo realiza una única tarea: rellenar una plantilla JSON a partir de un texto. La plantilla de chat incluida solo construye el primer prompt de la tarjeta original; no construye el segundo prompt para textos largos (con la parte `### Current:`).
- El autor original recomienda una temperatura igual o muy cercana a 0.
- Incompatibilidad de formato: los archivos no se cargan como modelo en transformers ni en vLLM; requieren el motor Tensorwire.
- El recorte de BF16 a FP16 en los tensores no cuantizados puede perder bits en valores muy pequeños.
- Riesgo de alucinación y sesgos: no disponibles de forma específica, pero son aplicables las limitaciones y riesgos de la tarjeta del modelo original.
- Licencia MIT, sin archivo de licencia en el repositorio de modelo ni titular de copyright nombrado; el modelo es un fine-tune de Qwen/Qwen2.5-0.5B (Apache-2.0), cuyo texto de licencia se incluye en el archivo `LICENSE`.
- Los cambios fueron realizados por tensorwire y no han sido revisados por NuMind.
- Verificación de integridad: puede comprobarse con `md5sum -c MANIFEST.md5`.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/NuExtract-1.5-tiny-int8b64
- Modelo base: https://huggingface.co/numind/NuExtract-1.5-tiny
- Licencia del modelo base: https://huggingface.co/numind/NuExtract-1.5-tiny/blob/63e2e80c804d9c97f3f19a4aa25613e7beca83c9/README.md
