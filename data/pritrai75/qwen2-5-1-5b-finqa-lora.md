# PritRai75/qwen2.5-1.5b-finqa-lora

## Resumen

El modelo `PritRai75/qwen2.5-1.5b-finqa-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba. Su propósito específico es la generación de programas de cálculo para el conjunto de datos FinQA, una tarea de razonamiento numérico sobre informes financieros de empresas. Dado un conjunto de hechos extraídos de un informe financiero y una pregunta en lenguaje natural, el adaptador escribe un programa simbólico (por ejemplo, `subtract(5829, 5735), divide(#0, 5735)`) que posteriormente se ejecuta con un intérprete de Python para obtener la respuesta numérica.

El adaptador resuelve un problema concreto: los modelos de lenguaje generalistas tienen un rendimiento muy bajo en la ejecución de cálculos financieros multi-paso cuando se les presenta sin ejemplos. Según la model card, el modelo base sin ajuste acierta solo un 1,6% de los ítems del conjunto de test de FinQA, mientras que este adaptador alcanza un 65,4% de exactitud de ejecución. Esto lo convierte en una herramienta útil para tareas de extracción y cálculo sobre documentos financieros estructurados.

La relevancia actual del modelo radica en su enfoque híbrido: en lugar de pedir al modelo que realice la aritmética directamente, se le entrena para que genere un programa que un ejecutor determinista resuelve. Este patrón reduce errores de cálculo y hace que el resultado sea auditable y reproducible. El adaptador es pequeño (0,1 GB en el repositorio) y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en pipelines existentes que ya utilicen Qwen2.5-1.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA es un conjunto de pesos de bajo rango; el modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el adaptador no especifica una ventana propia) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; se puede combinar con el modelo base cuantizado, pero no se documentan recetas específicas) |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA para PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parámetros. El adaptador LoRA introduce matrices de bajo rango en las capas del modelo base, lo que permite un ajuste eficiente sin modificar los pesos originales. El repositorio ocupa 0,1 GB, lo que confirma que se trata únicamente de los pesos del adaptador, no del modelo completo.

El entrenamiento se realizó sobre el conjunto de datos FinQA, que contiene pares de hechos financieros, preguntas y programas de cálculo anotados. La model card indica que se entrenaron dos variantes: una con el conjunto completo de entrenamiento (6.251 ítems) y otra con un subconjunto "limpio" de 5.820 ítems, tras eliminar 431 ítems donde una pantalla automática detectó discrepancias entre el resultado del programa gold y la respuesta escrita por el anotador. El adaptador publicado corresponde a la semilla 3 de la variante "limpia", seleccionada por tener la puntuación mediana en el conjunto de desarrollo (585 de 883). No se menciona el uso de RLHF o DPO; el entrenamiento es supervisado sobre pares de instrucción y programa. La innovación técnica principal es el enfoque de generación de programas en lugar de cálculo directo, lo que permite delegar la aritmética a un ejecutor determinista.

## Capacidades

- Generación de programas de cálculo financiero: dado un conjunto de hechos y una pregunta, produce una secuencia de operaciones (add, subtract, multiply, divide, exp, greater, table_sum, table_average, table_max, table_min) que un ejecutor de Python puede interpretar.
- Razonamiento numérico multi-paso: los programas pueden encadenar resultados intermedios mediante referencias `#n`.
- Manejo de operaciones sobre filas de tablas: soporta funciones agregadas sobre filas de tablas financieras.
- Generación de texto en inglés: el adaptador hereda las capacidades del modelo base, aunque su ajuste está especializado en la tarea FinQA.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode) en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Extracción y cálculo automático sobre informes financieros: el adaptador recibe hechos extraídos de un informe (por ejemplo, líneas de una tabla convertidas en oraciones) y una pregunta como "¿cuál es el cambio neto en ingresos durante 2015?", y genera un programa que un ejecutor resuelve. Es adecuado porque el modelo base sin ajuste acierta solo un 1,6% en esta tarea, mientras que el adaptador alcanza un 65,4%.
- Auditoría de cálculos financieros: al generar un programa explícito, el resultado es reproducible y auditable. Un analista puede revisar la secuencia de operaciones antes de ejecutarla, lo que reduce el riesgo de errores silenciosos en comparación con la aritmética directa del modelo.
- Automatización de informes trimestrales: integrado en un pipeline que extraiga hechos de documentos XBRL o PDF, el adaptador puede generar los programas necesarios para calcular métricas como variaciones interanuales, márgenes o ratios, y ejecutarlos de forma determinista.
- Asistencia a analistas financieros: el modelo puede sugerir el programa de cálculo para una pregunta concreta, y el analista puede validarlo y ejecutarlo en su propio entorno, manteniendo el control sobre los datos.
- Generación de datos sintéticos para entrenamiento: el adaptador puede utilizarse para generar programas de cálculo a partir de hechos financieros, que luego sirvan como datos de entrenamiento para modelos más grandes o para aumentar un conjunto de datos existente.
- Evaluación de modelos de razonamiento numérico: al ser un adaptador pequeño y reproducible (con semilla y commit documentados), sirve como línea base para comparar enfoques de ajuste fino en tareas de razonamiento financiero.
- Integración en sistemas de preguntas y respuestas sobre documentos: el adaptador se puede combinar con un recuperador que seleccione los hechos relevantes de un informe y luego generar el programa de cálculo, formando un sistema completo de QA financiero.

## Benchmarks y rendimiento

La model card proporciona resultados de exactitud de ejecución en el conjunto de test de FinQA (1.147 preguntas), con decodificación greedy y sin ejemplos en el prompt.

| Modelo | Test, vista oficial | Notas |
|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA) | 750 = 65,4% (IC 95%: 62,6–68,1%) | Semilla 3, variante "limpia" |
| Qwen2.5-1.5B-Instruct, 0-shot | 18 = 1,6% | Modelo base sin ajuste |
| Qwen2.5-1.5B-Instruct, 4-shot | 63 = 5,5% | Modelo base con 4 ejemplos |
| Qwen3-4B-Instruct-2507, 4-shot | 252 = 22,0% | Modelo más grande con 4 ejemplos |
| 10 ejecuciones LoRA (2 brazos × 5 semillas) | 63,1–66,4% | Rango de todas las ejecuciones |

Además, en la vista "consistente" (1.046 ítems, excluyendo etiquetas erróneas) el adaptador alcanza 723 = 69,1% (66,3–71,8%), y en la vista "corregida" (1.139 ítems) alcanza 779 = 68,4% (65,6–71,0%). La precisión de programa exacto es de 708 ítems (program accuracy). El programa se ejecuta correctamente en 1.143 de 1.147 ítems. Frente a Qwen3-4B 4-shot, el adaptador acierta en 539 ítems donde Qwen3-4B falla y falla en 41 donde Qwen3-4B acierta (McNemar exacto p = 7,7e-112).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa 0,1 GB, pero requiere cargar el modelo base Qwen2.5-1.5B-Instruct. En fp16, el modelo base necesita aproximadamente 3 GB de VRAM; en cuantización de 8 bits, unos 1,5 GB; en 4 bits, alrededor de 1 GB. El adaptador añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo base en fp16. Para mayor comodidad, se recomiendan GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB). En entornos de servidor, A100 o H100 no son necesarias para este tamaño, pero pueden usarse para lotes grandes.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más de VRAM, especialmente con cuantización.
- Opciones de despliegue: el adaptador se carga con `peft` y `transformers`. Para servir el modelo, se puede usar vLLM (con soporte de adaptadores LoRA), TGI o llama.cpp (si se convierte el modelo base a GGUF y se aplica el adaptador, aunque no se documenta en la model card). Ollama no soporta adaptadores LoRA de forma nativa en el momento de la información.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo base (1.5B), se espera una latencia baja en GPUs modernas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en FinQA (test oficial) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA) | 1.5B (base) + LoRA | No especificado (base: 32k) | 65,4% | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (0-shot) | 1.5B | 32k | 1,6% | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (4-shot) | 1.5B | 32k | 5,5% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (4-shot) | 4B | No disponible | 22,0% | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros adaptadores LoRA específicos para FinQA en la información proporcionada. La comparativa se limita a los modelos evaluados en la model card.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para la tarea FinQA y el formato de prompt específico (versión 1, huella `4139bfc3519c`). Cualquier variación en el prompt puede degradar el rendimiento.
- El modelo no realiza recuperación de información: el usuario debe proporcionar los hechos relevantes extraídos del informe financiero. Si los hechos son incorrectos o incompletos, el programa generado será erróneo.
- El idioma soportado es únicamente el inglés, según la model card.
- Riesgo de alucinación: aunque el modelo genera programas, puede producir operaciones o referencias a hechos inexistentes. La ejecución del programa puede fallar o dar resultados incorrectos si los hechos no coinciden.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también tiene licencia Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El adaptador se seleccionó por su puntuación mediana en desarrollo, no por ser el mejor en test. La model card indica que, dentro de su brazo, es el segundo más bajo en test (745, 750, 754, 759, 762), lo que sugiere cierta variabilidad entre semillas.
- No se ha demostrado que la limpieza del conjunto de entrenamiento (eliminar 431 ítems) mejore el rendimiento de forma significativa: el intervalo de confianza de la diferencia incluye cero.
- El modelo no soporta tool calling ni agentes multi-paso de forma nativa; su uso está acotado a la generación de programas para FinQA.
- Para producción, es necesario implementar un ejecutor de programas seguro (el ejecutor oficial de FinQA) y validar que los hechos de entrada sean correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PritRai75/qwen2.5-1.5b-finqa-lora
- Repositorio del proyecto: https://github.com/PritRai75/finqa-lora
- Dataset de auditoría de etiquetas: https://huggingface.co/datasets/PritRai75/finqa-label-audit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo comparado Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han proporcionado enlaces a papers, blogs o demos adicionales en la información disponible.
