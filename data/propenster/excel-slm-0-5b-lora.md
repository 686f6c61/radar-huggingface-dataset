# propenster/excel-slm-0.5b-lora

## Resumen

Excel-slm-0.5b-lora es un adaptador LoRA de 0,5 mil millones de parámetros desarrollado por el usuario propenster que convierte una petición en lenguaje natural, junto con una vista previa de una hoja de cálculo, en una fórmula de Excel ejecutable para una celda objetivo. El modelo parte de Qwen2.5-Coder-0.5B-Instruct y se ha ajustado sobre hojas de cálculo reales del conjunto Sheetpedia, con el objetivo de resolver el problema de la traducción de intención a fórmula (nl2formula) en entornos de hoja de cálculo.

La relevancia del modelo reside en su especialización: frente al modelo base, que acierta la fórmula exacta en el 15,2 % de los casos de test, este ajuste alcanza el 46,6 % de coincidencia exacta normalizada y el 87,1 % de uso completo de las funciones de referencia. Es un modelo pequeño, pensado para integrarse en asistentes de hoja de cálculo donde el coste computacional y la latencia importan, y donde la fórmula generada se puede validar ejecutándola.

Se distribuye como adaptador PEFT (safetensors) y también existe una variante fusionada en 16 bits y, si se publica, una variante GGUF Q4_K_M. El contexto de entrenamiento es de 2.048 tokens y el modelo solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-0.5B-Instruct) con adaptador LoRA |
| Parámetros totales | 0,5 mil millones (modelo base) + adaptador LoRA (r=16, alpha=32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | 16 bits (adaptador y versión fusionada); Q4_K_M en la variante GGUF si se publica |
| Idiomas soportados | inglés (en) |
| Licencia | other (ver sección de licencia del autor) |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en la variante cuantizada |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El adaptador LoRA tiene rango 16 y alpha 32, aplicado a todas las proyecciones de atención y MLP. El entrenamiento se realizó con Unsloth en precisión de 16 bits, durante 2 épocas, con learning rate 2e-4, schedule coseno, batch efectivo de 16 y longitud máxima de 2.048 tokens. La pérdida se calcula únicamente sobre la fórmula del asistente, no sobre el prompt, y se conservó el checkpoint con menor pérdida de validación.

Los datos de entrenamiento provienen de hojas de cálculo reales de Sheetpedia. Para cada celda objetivo, el modelo ve una vista previa en Markdown de la hoja con la celda objetivo enmascarada como `<TARGET>` y las demás celdas con fórmula mostradas como valores, de modo que la respuesta no se puede copiar del contexto. Las peticiones en lenguaje natural fueron generadas por un modelo profesor (deepseek/deepseek-chat) a partir de la tabla y la fórmula oculta, y se verificaron exigiendo que el profesor reconstruyera una fórmula equivalente a partir de la petición y la tabla; en caso contrario, el ejemplo se descartaba. Se filtraron fórmulas de más de 150 caracteres y vistas previas de tablas muy grandes, y se eliminaron fórmulas casi duplicadas. La división se hizo por libro de trabajo: 5.137 ejemplos de entrenamiento, 511 de validación y 492 de test.

## Capacidades

- Generación de fórmulas de Excel a partir de una petición en lenguaje natural y una vista previa de la hoja.
- Razonamiento sobre la estructura de la hoja: columnas, filas, rangos y celdas objetivo.
- Uso de funciones de Excel de referencia (el 87,1 % de los casos usa todas las funciones de referencia en test).
- Generación de fórmulas ejecutables que comienzan por `=` y no están vacías (100 % en test).
- Soporte de fórmulas entre hojas solo cuando la petición nombra la otra hoja y sus rangos.
- Formato de prompt conversacional con system prompt y mensaje de usuario.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Asistente de fórmulas en hojas de cálculo: el modelo recibe la petición del usuario y una vista previa de la hoja y devuelve la fórmula para la celda seleccionada; es adecuado por su bajo coste y su especialización en nl2formula.
- Autocompletado de fórmulas en editores de hoja de cálculo: se integra en un complemento que sugiere la fórmula al escribir una descripción, con validación posterior ejecutando la fórmula en un motor de cálculo.
- Generación de fórmulas de agregación condicional: peticiones como sumar ingresos por región y producto se resuelven con SUMIFS, COUNTIFS y similares, que el modelo ha visto en entrenamiento.
- Validación y corrección de fórmulas en pipelines de datos: el modelo puede proponer fórmulas para celdas calculadas en plantillas de informes, que luego se recalculan con LibreOffice o una librería de hoja de cálculo.
- Educación y formación: explicar o generar la fórmula equivalente a una descripción en lenguaje natural para usuarios que aprenden Excel.
- Automatización de plantillas financieras o de inventario: generar fórmulas de totales, medias y búsquedas en plantillas con estructura conocida, siempre con revisión humana por el riesgo de error.
- Procesamiento por lotes de hojas de cálculo: dado un conjunto de hojas con estructura similar, generar fórmulas para celdas objetivo de forma masiva y validar los resultados ejecutándolos.

## Benchmarks y rendimiento

Resultados en el split de test de Sheetpedia (481 tareas de fórmula de libros no vistos en entrenamiento, mismo prompt para ambos modelos):

| Métrica | Qwen2.5-Coder-0.5B-Instruct base | Este modelo |
|---|---|---|
| Coincidencia exacta de fórmula (normalizada) | 15,2 % | 46,6 % |
| Usa todas las funciones de referencia | 45,3 % | 87,1 % |
| Salida empieza por `=` y no está vacía | 100,0 % | 100,0 % |

Comprobación de ejecución (6 tareas escritas a mano, recalculadas con LibreOffice Calc headless):

| | Base | Este modelo |
|---|---|---|
| Resultados correctos | 0/6 | 5/6 |

La coincidencia exacta normalizada elimina espacios y mayúsculas, por lo que subestima la precisión: `=COUNTIF(F2:F7,">"&1000)` es correcta pero no coincide con `=COUNTIF(F2:F7,">1000")`. Se omitieron 11 prompts de test de más de 2.048 tokens para ambos modelos. La prueba de ejecución tiene solo 6 tareas y es una prueba de humo, no una estimación fiable de precisión.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en 16 bits para el modelo base de 0,5B más el adaptador; en Q4_K_M, del orden de 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y sobradas.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 2 GB o más, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PEFT (`AutoPeftModelForCausalLM`), llama.cpp u Ollama con la variante GGUF, vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de decenas de milisegundos por fórmula en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| propenster/excel-slm-0.5b-lora | 0,5B + LoRA | 2.048 | Fórmulas de Excel (nl2formula) | other | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | 32.768 (modelo base) | Código general | Apache 2.0 (modelo base) | Hugging Face |
| Modelos generalistas de 7B o más | 7B+ | 8.000-128.000 | Generación general | variable | Hugging Face |

No se dispone de datos de benchmarks de otros modelos especializados en fórmulas de Excel en la información proporcionada para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Modelo pequeño (0,5B): se esperan errores; hay que comprobar las fórmulas antes de confiar en ellas, especialmente en trabajo financiero.
- Punto débil conocido: las búsquedas en las que la petición da un valor literal ("encuentra el producto del pedido 1004") a veces hacen que el modelo busque una celda en lugar del valor.
- Solo ve aproximadamente 25 filas x 12 columnas de la hoja y únicamente la hoja objetivo; las fórmulas entre hojas solo funcionan si la petición nombra la otra hoja y sus rangos.
- Entrenado solo con fórmulas de hasta 150 caracteres; las fórmulas anidadas largas quedan fuera de alcance.
- Solo soporta inglés; las peticiones en otros idiomas no están cubiertas.
- Licencia "other" con sección de licencia del autor: hay que revisar los términos antes de uso comercial.
- Riesgo de alucinación en fórmulas y referencias de celdas; se recomienda validar ejecutando la fórmula en un motor de cálculo.
- El adaptador requiere cargar el modelo base Qwen2.5-Coder-0.5B-Instruct; la variante fusionada simplifica el despliegue.

## Enlaces

- Modelo LoRA: https://huggingface.co/propenster/excel-slm-0.5b-lora
- Versión fusionada 16 bits: https://huggingface.co/propenster/excel-slm-0.5b
- Versión GGUF (si se publica): https://huggingface.co/propenster/excel-slm-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/tianzl66/Sheetpedia_xlsx
