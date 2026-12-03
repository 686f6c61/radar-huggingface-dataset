# propenster/excel-slm-0.5b-GGUF

## Resumen

Excel-SLM-0.5B es un modelo de lenguaje pequeno (SLM) especializado en la generacion de formulas de Excel a partir de una peticion en lenguaje natural y una vista previa de la hoja de calculo. Lo desarrolla el usuario independiente propenster como un fine-tuning supervisado (LoRA) sobre Qwen/Qwen2.5-Coder-0.5B-Instruct, utilizando hojas de calculo reales del corpus Sheetpedia. Su proposito es resolver una tarea muy concreta: dado un objetivo expresado en ingles y el contexto de una tabla, devolver la formula que debe escribirse en una celda objetivo.

El modelo tiene 494.032.768 parametros (aproximadamente 0,5 mil millones) y se distribuye en esta variante como un archivo GGUF con cuantizacion Q4_K_M, pensado para inferencia local en llama.cpp, LM Studio u Ollama. Su relevancia radica en que demuestra que un modelo de menos de 1 GB puede superar de forma clara a su base en una tarea vertical: el ajuste eleva el acierto exacto de formula del 15,2 % al 46,6 % en el conjunto de test de Sheetpedia, y el uso de todas las funciones de referencia del 45,3 % al 87,1 %.

No es un modelo de proposito general ni un asistente conversacional: esta entrenado exclusivamente para la tarea nl2formula (lenguaje natural a formula) sobre hojas de calculo en ingles, con un contexto de entrenamiento de 2.048 tokens y una ventana de vision de aproximadamente 25 filas por 12 columnas. Su licencia es "other", con terminos que remiten a la licencia del modelo base Qwen y a las condiciones del dataset Sheetpedia (CC-BY-SA-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF, no confirmadas para esta variante |
| Idiomas soportados | Ingles (en) |
| Licencia | Other ("see-license-section"); base Qwen2.5-Coder-0.5B-Instruct y dataset Sheetpedia CC-BY-SA-4.0 |
| Formato de pesos | GGUF (Q4_K_M); variantes en safetensors 16-bit y adaptador LoRA en otros repositorios |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 0,5 mil millones de parametros, y se ajusta mediante LoRA con r=16, alpha=32, aplicado a todas las proyecciones de atencion y MLP. El entrenamiento se realizo con Unsloth en precision de 16 bits, durante 2 epocas, con learning rate 2e-4, scheduler cosine, batch efectivo de 16 y longitud maxima de 2.048 tokens. La perdida se calcula unicamente sobre la formula del asistente, no sobre el prompt, y se conserva el checkpoint con menor perdida de validacion.

Los datos de entrenamiento provienen de hojas de calculo reales del corpus Sheetpedia. Para cada celda objetivo, el modelo recibe una vista previa en Markdown de la hoja con la celda marcada como `<TARGET>` y las demas celdas con formula mostradas como valores (nunca como formulas), de modo que la respuesta no pueda copiarse del contexto. Las peticiones en lenguaje natural fueron generadas por un modelo profesor (deepseek/deepseek-chat) y verificadas: el profesor debia reconstruir una formula equivalente a partir de la peticion y la tabla, con las mismas funciones y referencias de celda, o el ejemplo se descartaba. Se filtraron formulas de mas de 150 caracteres, vistas previas de tablas muy grandes y formulas casi duplicadas. El split se hizo por libro de trabajo: 5.137 ejemplos de entrenamiento, 511 de validacion y 492 de test.

## Capacidades

- Generacion de formulas de Excel a partir de una peticion en lenguaje natural y una vista previa de la hoja de calculo.
- Razonamiento sobre referencias de celdas y rangos dentro de la hoja objetivo.
- Uso de funciones de Excel de referencia: el modelo emplea todas las funciones de referencia en el 87,1 % de los casos de test.
- Generacion de formulas que comienzan por `=` y no estan vacias en el 100 % de los casos evaluados.
- Soporte de formulas entre hojas solo cuando la peticion nombra explicitamente la otra hoja y sus rangos.
- Capacidad conversacional segun el pipeline declarado (text-generation, conversational), heredada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de formulas integrado en un editor de hojas de calculo: el modelo recibe la peticion del usuario y una vista previa de la tabla, y devuelve la formula para la celda activa; su tamano de 0,4 GB permite ejecutarlo en local dentro de la propia aplicacion sin depender de la nube.
- Automatizacion de plantillas financieras: para hojas con estructuras repetitivas (sumas condicionales, busquedas, agregaciones), el modelo genera formulas de forma masiva a partir de descripciones en ingles, aunque requiere revision humana por su tasa de acierto exacto del 46,6 %.
- Generacion de formulas en pipelines de datos: integrado en un flujo que procesa libros de Excel y rellena celdas calculadas, usando la vista previa en Markdown como entrada y validando despues el resultado con un motor de recalculo como LibreOffice Calc.
- Prototipado rapido de cuadros de mando: un analista describe en lenguaje natural las metricas que quiere y el modelo propone las formulas para las columnas derivadas, acelerando la construccion inicial de la hoja.
- Educacion y formacion en Excel: el modelo puede mostrar que formula corresponde a una operacion descrita, sirviendo como apoyo didactico para usuarios que estan aprendiendo funciones de hoja de calculo.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q4_K_M de 0,4 GB, cabe en CPU y en GPU de gama baja, lo que permite ofrecer asistencia de formulas en equipos de sobremesa o portatiles sin GPU dedicada.
- Filtrado y normalizacion de formulas en migraciones: dado un conjunto de hojas heredadas, el modelo ayuda a reconstruir formulas equivalentes a partir de descripciones, siempre que las formulas no superen los 150 caracteres y la tabla quepa en la ventana de vision.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de Sheetpedia (481 tareas de formula de libros nunca vistos en entrenamiento, mismo prompt para ambos modelos):

| Metrica | Qwen2.5-Coder-0.5B-Instruct base | Excel-SLM-0.5B |
|---|---|---|
| Coincidencia exacta de formula (normalizada) | 15,2 % | 46,6 % |
| Usa todas las funciones de referencia | 45,3 % | 87,1 % |
| Salida empieza por `=` y no esta vacia | 100,0 % | 100,0 % |

Prueba de ejecucion (6 tareas escritas a mano, formulas recalculadas con LibreOffice Calc headless; el valor de celda debe coincidir con el esperado):

| Metrica | Base | Excel-SLM-0.5B |
|---|---|---|
| Resultados correctos | 0/6 | 5/6 |

El autor advierte que la coincidencia exacta normalizada subestima la precision real (por ejemplo, `=COUNTIF(F2:F7,">"&1000)` es correcta pero no coincide con `=COUNTIF(F2:F7,">1000")`), que 11 prompts de test de mas de 2.048 tokens se omitieron en ambos modelos, y que la prueba de ejecucion con 6 tareas es solo un smoke test, no una estimacion fiable de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB para el archivo GGUF Q4_K_M; en la practica, entre 1 y 2 GB de RAM/VRAM contando el contexto y el runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y runtimes compatibles con GGUF; el autor indica usar la plantilla de chat embebida en el archivo y el formato de prompt de la model card principal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Excel-SLM-0.5B (este modelo) | 494 M | 2.048 tokens en entrenamiento | Generacion de formulas Excel (nl2formula) | Other (ver seccion de licencia) | GGUF Q4_K_M, safetensors 16-bit y LoRA en Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5 B | No disponible en la informacion proporcionada | Codigo y texto general | Licencia Qwen (consultar su model card) | Hugging Face |
| Alternativas especializadas en formulas de hoja de calculo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos especializados en generacion de formulas de Excel en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Modelo muy pequeno (0,5 B): el propio autor advierte que comete errores y que las formulas deben revisarse antes de usarlas, especialmente en contextos financieros.
- Punto debil conocido: las busquedas en las que la peticion da un valor literal ("encuentra el producto del pedido 1004") a veces hacen que el modelo busque una celda en lugar del valor.
- Ventana de vision limitada: ve como maximo unas 25 filas por 12 columnas de la hoja y solo la hoja objetivo; las formulas entre hojas solo funcionan si la peticion nombra la otra hoja y sus rangos.
- Solo se entreno con formulas de hasta 150 caracteres; las formulas largas y muy anidadas quedan fuera de alcance.
- Las peticiones de entrenamiento son sinteticas (escritas por un modelo profesor) y las hojas de calculo son mayoritariamente en ingles; el modelo solo declara soporte de ingles.
- La evaluacion es mayoritariamente textual; la evaluacion basada en ejecucion cubre solo un punado de tareas (6), por lo que no es una estimacion fiable de precision.
- Riesgo de alucinacion en referencias de celdas y funciones: la metrica de "usa todas las funciones de referencia" (87,1 %) no garantiza que las referencias sean correctas.
- Restricciones de licencia: la licencia es "other" y remite a los terminos del modelo base Qwen y del dataset Sheetpedia (CC-BY-SA-4.0, que exige atribucion y compartir igual); las peticiones generadas con deepseek/deepseek-chat pueden estar sujetas a los terminos de licencia de ese modelo profesor. Revisar estos terminos antes de un uso comercial.
- No se documentan sesgos especificos mas alla de los heredados del modelo base y de la composicion del corpus de hojas de calculo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/propenster/excel-slm-0.5b-GGUF
- Model card principal (pesos 16-bit fusionados): https://huggingface.co/propenster/excel-slm-0.5b
- Adaptador LoRA: https://huggingface.co/propenster/excel-slm-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset Sheetpedia: https://huggingface.co/datasets/tianzl66/Sheetpedia_xlsx
- Paper de Sheetpedia (NeurIPS Datasets and Benchmarks Track, 2025): referencia bibliografica incluida en la model card; no se proporciona URL directa en la informacion disponible.
