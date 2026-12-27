# SakinaSaif/Arabic-Writing-Assistant-AraBART

## Resumen
Arabic-Writing-Assistant-AraBART es un modelo de corrección de escritura en árabe, especializado en detectar y corregir errores ortográficos y gramaticales. Lo desarrolla SakinaSaif como proyecto académico de la asignatura de Procesamiento de Lenguaje Natural (NLP), mediante ajuste fino del modelo base AraBART de moussaKam. La tarea resolutiva es la generación de texto a texto: recibe una oración árabe con posibles errores y devuelve una versión corregida intentando preservar el significado original.

El modelo se basa en la arquitectura MBartForConditionalGeneration (transformer secuencial encoder-decoder) y cuenta con 139.221.506 parámetros y un vocabulario de 50.002 tokens. Está pensado para corregir confusiones entre hamzas y alif, entre ta marbuta y ha, entre alif maqsura y ya, repeticiones de letras, omisiones, permutaciones de letras, discordancias entre demostrativos y sustantivos, y ciertos errores gramaticales. Es relevante porque aborda una tarea compleja del árabe con un modelo de tamaño moderado de dominio público en el Hub y una interfaz demo asociada, aunque con limitaciones claras de contexto (128 tokens) y de documentación de evaluación.

El modelo figura con 569 descargas y 3 "likes" en Hugging Face, con última actualización el 25 de diciembre de 2026. Su licencia no está especificada en la información disponible, por lo que no puede asumirse uso comercial sin consultar al autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MBartForConditionalGeneration, base AraBART) |
| Parametros totales | 139.221.506 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Máximo 128 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (ar) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 0,6 GB); inferencia con PyTorch y Hugging Face Transformers |
| Vocabulario | 50.002 tokens |
| Tarea | Text2text-generation (corrección ortográfica y gramatical) |
| Framework | PyTorch / Hugging Face Transformers |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura encoder-decoder de tipo transformer, heredada de AraBART (MBartForConditionalGeneration). El encoder recibe el texto árabe tokenizado y extrae representaciones lingüísticas y relaciones contextuales; el decoder genera de forma secuencial el texto corregido hasta el token de fin de secuencia. La model card describe un flujo completo de preprocesado, tokenización, extracción de representaciones contextuales y decodificación.

El entrenamiento se realizó mediante ajuste fino del modelo base AraBART sobre datos árabes. Las fuentes de datos citadas son el dataset propio SakinaSaif/Arabic-Writing-Correction-Cleaned (resultado de limpieza de datos), Wikimedia Wikipedia y el dataset nael4ik/arabic-grammar-clean-dataset (este último destinado a evaluación adicional según la model card). El proceso de datos y entrenamiento se llevó a cabo en Google Colab para el preprocesado y Kaggle para el entrenamiento, usando una GPU NVIDIA Tesla T4. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset tras la limpieza ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades
- Generación de texto con corrección de errores ortográficos y gramaticales en árabe.
- Corrección de confusiones entre hamza y alif, ta marbuta y ha, alif maqsura y ya.
- Detección de repeticiones de letras, omisiones y permutaciones de letras.
- Ajuste de discordancias entre demostrativos y nombres.
- Corrección de ciertos errores gramaticales y de caso (i'rab), según ejemplos de la model card.
- Preservación de oraciones ya correctas, con ejemplos documentados de frases sin cambios en la salida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al árabe.
- Capacidades especiales: no se describen modos de pensamiento, visión o audio en la información disponible.

## Casos de uso
- Corrección de redacción académica en árabe: el modelo puede limpiar ensayos y trabajos de estudiantes, corrigiendo hamzas, ta marbuta y concordancias en cada oración; es adecuado porque los ejemplos dados cubren precisamente esos patrones de error.
- Preprocesado de textos para ingestión en motores de búsqueda: aplicar el modelo a fragmentos de entrada de hasta 128 tokens para normalizar ortografía y gramática antes de indexar; útil en pipelines de datos árabes.
- Asistente de escritura en editores y formularios: integración como servicio text2text para sugerir correcciones en tiempo real en contenido corto (títulos, mensajes, campos de formulario), gracias a su tamaño moderado de 139M parámetros.
- Normalización de contenido generado por usuarios en plataformas árabes: detectar errores comunes en comentarios y publicaciones antes de publicarlos; el modelo está entrenado específicamente en errores tipificados en la model card.
- Apoyo a la enseñanza de la lengua árabe: proporcionar retroalimentación automática a estudiantes mostrando la diferencia entre el texto original y la corrección generada; adecuado por su simplicidad de despliegue en transformers.
- Curaduría y limpieza de datasets en árabe: usar el modelo para corregir entradas ruidosas en corpus de texto antes de su publicación o uso en otros entrenamientos, respetando la ventana de 128 tokens.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye ejemplos cualitativos de corrección antes/después, pero no tablas de métricas como MMLU, HumanEval o GSM8K. El autor menciona objetivos de evaluación con métricas científicas (como comparar el rendimiento antes y después del ajuste), pero no se aportan valores numéricos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo, con 139,2M parámetros y un repositorio de 0,6 GB, puede cargarse en aproximadamente 0,6-1,5 GB en precisión de 16 bits (estimación basada en el tamaño de pesos; no se especifican cuantizaciones oficiales).
- GPU recomendadas: no se proporcionan recomendaciones concretas; el entrenamiento se realizó en una NVIDIA Tesla T4, lo que indica viabilidad en GPU de rango medio.
- Cabida en GPU de consumo: sí, por tamaño de parámetros cabe en tarjetas como RTX 3060, RTX 4090 o incluso entornos con 4-8 GB de VRAM, aunque no hay confirmación experimental en la información disponible.
- Opciones de despliegue: Hugging Face Transformers (PyTorch) como vía principal; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakinaSaif/Arabic-Writing-Assistant-AraBART | 139,2M | 128 tokens | Corrección ortográfica y gramatical en árabe | No disponible | Hugging Face (569 descargas, 3 likes) |
| moussaKam/AraBART (modelo base) | No disponible en la información | No disponible | Preentrenamiento text2text en árabe | No disponible | Hugging Face (base de este modelo) |
| Otros modelos de corrección gramatical en árabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para construir una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: aunque el modelo está orientado a corrección y la model card incluye ejemplos de preservación de frases correctas, no se aportan métricas de tasa de falsos positivos ni de modificaciones innecesarias.
- Limitación de contexto: la ventana máxima es de 128 tokens, lo que restringe su uso a oraciones o fragmentos cortos y obliga a trocear textos largos.
- Limitación de idioma: solo se declara árabe; no hay soporte multilingüe documentado.
- Restricciones de licencia: la licencia no está disponible; no debe asumirse permiso de uso comercial sin consultar al autor.
- Caveats para producción: el modelo procede de un proyecto académico y no se han publicado benchmarks ni datos de latencia; conviene validar su tasa de error en el dominio concreto antes de integrarlo en pipelines críticos.
- El pipeline del Hub aparece con etiqueta text-generation, mientras que la model card indica text2text-generation; en la práctica debe usarse como modelo text2text.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-Writing-Assistant-AraBART
- Demo (Space): https://huggingface.co/spaces/SakinaSaif/Arabic-Writing-Assistant
- Notebook de Colab: https://huggingface.co/SakinaSaif/Arabic-Writing-Assistant-AraBART/blob/main/Arabic_Writing_Assistant_Final.ipynb
- Dataset de entrenamiento limpio: https://huggingface.co/datasets/SakinaSaif/Arabic-Writing-Correction-Cleaned
- Dataset Wikipedia (árabe): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluación adicional: https://huggingface.co/datasets/nael4ik/arabic-grammar-clean-dataset
- Modelo base AraBART: https://huggingface.co/moussaKam/AraBART
