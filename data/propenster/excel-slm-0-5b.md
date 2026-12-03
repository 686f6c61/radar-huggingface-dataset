# propenster/excel-slm-0.5b

## Resumen

Excel-slm-0.5b es un modelo de lenguaje especializado de 0,5 mil millones de parámetros (494.032.768 exactos) desarrollado por el usuario propenster y publicado en Hugging Face. Su única tarea es convertir una petición en lenguaje natural junto con una vista previa de una hoja de cálculo en una fórmula de Excel ejecutable para una celda objetivo. Se trata de un ajuste fino supervisado del modelo base Qwen2.5-Coder-0.5B-Instruct mediante LoRA con la librería Unsloth, sobre hojas de cálculo reales del conjunto de datos Sheetpedia.

El modelo aborda un problema muy concreto y recurrente: la generación de fórmulas NL2Formula (natural language to formula) dentro de hojas de cálculo. Frente al modelo base, que obtiene un 15,2 % de coincidencia exacta en el split de test, este ajuste alcanza el 46,6 %, y eleva del 45,3 % al 87,1 % la proporción de respuestas que emplean todas las funciones de referencia esperadas. Es relevante para quien necesite integrar asistencia de fórmulas en herramientas ofimáticas sin depender de un modelo grande en la nube.

La arquitectura subyacente es un transformer decoder-only de tipo Qwen2 con 0,5B parámetros, contexto de entrenamiento de 2.048 tokens y pesos fusionados en 16 bits listos para usar con Transformers. El modelo solo está entrenado y evaluado en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de entrenamiento); prompts de test de más de 2.048 tokens fueron descartados |
| Tipos de cuantizacion | Pesos fusionados en 16 bits; variante GGUF Q4_K_M anunciada (si se publica) |
| Idiomas soportados | Inglés (en) |
| Licencia | other, con nombre "see-license-section" (remite a la sección de licencia del repositorio; no se detalla el texto) |
| Formato de pesos | safetensors (Transformers); GGUF en variante separada |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta mediante LoRA con r=16, alpha=32, aplicado a todas las proyecciones de atención y MLP, usando Unsloth en precisión de 16 bits. El entrenamiento consta de 2 épocas, learning rate 2e-4, schedule coseno, batch efectivo de 16 y longitud máxima de 2.048 tokens. La pérdida se calcula únicamente sobre la fórmula generada por el asistente, no sobre el prompt, y se conserva el checkpoint con menor pérdida de validación. Los pesos LoRA se fusionan en los pesos base, dando lugar a un modelo de 16 bits listo para inferencia directa.

Los datos de entrenamiento provienen de hojas de cálculo reales de Sheetpedia. Para cada celda objetivo, el modelo ve una vista previa en Markdown de la hoja con la celda marcada como `<TARGET>` y las demás celdas con fórmula mostradas como valores, de modo que la respuesta no puede copiarse del contexto. Las peticiones en lenguaje natural fueron generadas por un modelo profesor (deepseek/deepseek-chat) a partir de la tabla y la fórmula oculta, y se verificaron reconstruyendo una fórmula equivalente a partir de la petición y la tabla (mismas funciones y referencias de celda); en caso contrario, el ejemplo se descartaba. Se filtraron fórmulas de más de 150 caracteres y vistas previas de tablas muy grandes, y se eliminaron fórmulas casi duplicadas. El split se hizo por libro de trabajo: 5.137 ejemplos de entrenamiento, 511 de validación y 492 de test, sin que ninguna tabla aparezca en train y test a la vez.

## Capacidades

- Generación de fórmulas de Excel a partir de una petición en inglés y una vista previa de la hoja en Markdown con la celda objetivo marcada como `<TARGET>`.
- NL2Formula especializado: produce fórmulas que empiezan por `=` y son no vacías en el 100 % de los casos del test.
- Uso correcto de las funciones de referencia en el 87,1 % de los casos (frente al 45,3 % del base).
- Coincidencia exacta normalizada del 46,6 % en el split de test de Sheetpedia.
- Capacidad de generar fórmulas condicionales con múltiples criterios (por ejemplo, SUMIFS con varios rangos y criterios).
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente multi-paso.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en castellano.
- No se mencionan capacidades de conversación general más allá del formato de chat system/user empleado en el entrenamiento.

## Casos de uso

- Asistente de fórmulas dentro de una hoja de cálculo: el modelo recibe la petición del usuario y una vista previa de las filas y columnas relevantes, y devuelve la fórmula para la celda seleccionada. Es adecuado porque su entrenamiento replica exactamente ese formato de prompt.
- Automatización de plantillas financieras: generar fórmulas de agregación condicional (SUMIFS, COUNTIFS) sobre tablas de ventas, presupuestos o inventarios, donde el 87,1 % de uso correcto de funciones de referencia reduce la revisión manual.
- Integración en complementos de ofimática (add-ins): un complemento de Excel o LibreOffice puede llamar al modelo localmente con los pesos de 16 bits o la variante GGUF Q4_K_M para sugerir fórmulas sin enviar datos a la nube.
- Generación de fórmulas en pipelines de datos tabulares: convertir especificaciones en lenguaje natural en fórmulas que luego se escriben en archivos .xlsx y se recalculan con LibreOffice Calc headless, tal como hace la prueba de ejecución del autor.
- Educación y formación: explicar o proponer fórmulas a partir de una descripción del problema y una tabla de ejemplo, con la advertencia de que el resultado debe validarse.
- Pruebas de concepto de NL2Formula en investigación: servir como línea base ligera (0,5B) para comparar con modelos mayores en tareas de generación de fórmulas sobre hojas de cálculo.
- Generación de fórmulas de búsqueda vertical (VLOOKUP, INDEX/MATCH) cuando la petición nombra explícitamente los rangos; conviene revisar los casos en que la petición da un valor literal, que es un punto débil conocido.

## Benchmarks y rendimiento

Datos del split de test de Sheetpedia (481 tareas de fórmula de libros nunca vistos en entrenamiento, mismo prompt para ambos modelos):

| Métrica | Qwen2.5-Coder-0.5B-Instruct (base) | Este modelo |
|---|---|---|
| Coincidencia exacta de fórmula (normalizada) | 15,2 % | 46,6 % |
| Usa todas las funciones de referencia | 45,3 % | 87,1 % |
| Salida empieza por `=` y no está vacía | 100,0 % | 100,0 % |

Prueba de ejecución (smoke test con 6 tareas escritas a mano, fórmulas recalculadas con LibreOffice Calc headless):

| | Base | Este modelo |
|---|---|---|
| Resultados correctos | 0/6 | 5/6 |

El autor advierte que la coincidencia exacta subestima la precisión real (por ejemplo, `=COUNTIF(F2:F7,">"&1000)` es correcta pero no coincide con `=COUNTIF(F2:F7,">1000")`), y que la prueba de ejecución de 6 tareas es solo un smoke test, no una estimación fiable de precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica cabe en GPUs consumer con 4 GB o más.
- En cuantización Q4_K_M (variante GGUF anunciada): alrededor de 0,3-0,4 GB de pesos, apto para CPU y GPUs de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 para despliegues por lotes, aunque el modelo es demasiado pequeño para aprovecharlas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, e incluso en CPU con llama.cpp.
- Opciones de despliegue: Transformers (formato de referencia), llama.cpp/Ollama con la variante GGUF, y text-generation-inference (el modelo está etiquetado como endpoints_compatible). vLLM es viable por ser un transformer Qwen2 estándar, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento NL2Formula (exact match) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| propenster/excel-slm-0.5b | 494M | 2.048 tokens | 46,6 % (test Sheetpedia) | other (see-license-section) | Hugging Face, pesos safetensors y GGUF |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494M | 32.768 tokens (modelo base) | 15,2 % (test Sheetpedia) | Apache 2.0 (modelo base Qwen) | Hugging Face |
| Modelos NL2Formula de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos especializados en NL2Formula en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Modelo pequeño (0,5B): se esperan errores; el autor recomienda revisar las fórmulas antes de confiar en ellas, especialmente en trabajos financieros.
- Punto débil conocido: las búsquedas en las que la petición da un valor literal ("encuentra el producto del pedido 1004") a veces hacen que el modelo busque una celda en lugar del valor.
- Solo ve aproximadamente 25 filas × 12 columnas de la hoja y únicamente la hoja objetivo; las fórmulas entre hojas solo funcionan si la petición nombra la otra hoja y sus rangos.
- Entrenado solo con fórmulas de hasta 150 caracteres; las fórmulas anidadas largas quedan fuera de alcance.
- Las peticiones de entrenamiento son sintéticas (escritas por un modelo profesor), lo que puede introducir un sesgo de estilo y vocabulario respecto a peticiones reales de usuarios.
- Idioma: solo inglés; no se ha entrenado ni evaluado en castellano.
- Licencia "other" con nombre "see-license-section": las condiciones exactas de uso comercial no se detallan en la información disponible, por lo que hay que consultar la sección de licencia del repositorio antes de usarlo en producción.
- Riesgo de alucinación de referencias de celda o de funciones inexistentes; la métrica de "usa todas las funciones de referencia" (87,1 %) no garantiza que las referencias sean correctas.
- La ventana de contexto efectiva está limitada a 2.048 tokens por el entrenamiento, aunque el modelo base soporte más; prompts más largos no fueron evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/propenster/excel-slm-0.5b
- Variante LoRA: https://huggingface.co/propenster/excel-slm-0.5b-lora
- Variante GGUF (Q4_K_M, si se publica): https://huggingface.co/propenster/excel-slm-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Conjunto de datos Sheetpedia: https://huggingface.co/datasets/tianzl66/Sheetpedia_xlsx
- Unsloth (librería de ajuste fino): https://github.com/unslothai/unsloth
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
