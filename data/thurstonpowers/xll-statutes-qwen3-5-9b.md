# thurstonpowers/xll-statutes-qwen3.5-9b

## Resumen

XLL Statutes Qwen3.5-9B es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario thurstonpowers, especializado en una tarea muy concreta: predecir la jerarquía estructural de secciones de estatutos legales de Estados Unidos a partir de texto indexado. El modelo localiza encabezados, apartados numerados, contenido, referencias y notas, y devuelve una proyección XML de la estructura; el renderizador posterior copia el texto legal de la fuente, de modo que el modelo no genera el contenido legal en sí, sino su árbol estructural.

La relevancia de este modelo radica en su enfoque: en lugar de ser un asistente legal generalista, es un extractor estructural entrenado con el dataset thurstonpowers/xll-statutes-dataset (v3.0.0), orientado al formato USLM (United States Legislative Markup) y a la representación XLL. Con 9.409.813.744 parámetros, pesos safetensors de 38,2 GB en el repositorio y una ventana de contexto de 32.768 tokens por ejemplo (con hasta 8.192 tokens generados), está pensado para pipelines de procesamiento documental legal, no para conversación abierta.

El modelo se publica bajo licencia Apache 2.0, con 97 descargas y 0 likes en el momento de la consulta, y la versión v3.0.0 supone un cambio disruptivo respecto a v2.0.0 (que era un adaptador PEFT solo federal): los pesos son independientes, cambian las entradas, la mezcla de entrenamiento y las pruebas, y no existe comparación pareada de precisión entre versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos de capas y atención no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por ejemplo, incluyendo hasta 8.192 tokens generados; presupuesto de prompt con padding de 65.536 tokens en la evaluación |
| Tipos de cuantizacion | No disponible (la evaluación se realizó en BF16; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión del modelo base c202236235762e1c871ad0ccb60c8ee5ba337b9a) y se somete a un ajuste fino completo, no a un adaptador LoRA/PEFT como en la versión anterior. La tarea es de generación de texto estructurado: dado el texto de una sección legal indexada, el modelo produce una proyección XML con la jerarquía de nodos (encabezados, apartados numerados, contenido, referencias y notas), con atributos vacíos. El renderizador copia el texto legal de la fuente, por lo que el modelo actúa como un parser estructural aprendido.

El entrenamiento utiliza el dataset thurstonpowers/xll-statutes-dataset en su versión v3.0.0, con etiquetas USLM y estructura legal. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. La evaluación se realizó con decodificación greedy en BF16, SDPA, padding a la izquierda, lotes de hasta 16, un presupuesto de prompt con padding de 65.536 tokens, un guardia de repetición y un tiempo límite de 1.200 segundos por lote. Se utilizó PyTorch 2.13.0+cu130, Transformers 5.15.1 y tokenizers 0.22.2. Como innovación destacable, el modelo incluye un script de inferencia (inference.py) que rechaza desbordamientos de contexto y generaciones incompletas, y exige no truncar la entrada ni aplicar otra plantilla de chat.

## Capacidades

- Predicción de jerarquía estructural de secciones de estatutos legales de EE. UU. (federales y estatales) a partir de texto indexado.
- Localización de encabezados, apartados numerados, contenido, referencias y notas dentro de una sección.
- Generación de una proyección XML con la estructura del árbol legal, con atributos vacíos.
- Soporte de dos ámbitos jurisdiccionales: federal (código "US") y estatal (por ejemplo, "CT" para Connecticut).
- Modo de predicción "whole" para secciones completas.
- Generación de texto estructurado con validación posterior (parseo, vocabulario, raíz, contención, orden y lectura de texto XML).
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking mode), aunque la etiqueta image-text-to-text aparece en los metadatos del Hub sin más detalle en la model card.

## Casos de uso

- Digitalización de códigos estatales: el modelo toma el texto plano de una sección de estatuto y devuelve su árbol XML, lo que permite convertir documentos legales heredados a formatos estructurados (USLM/XLL) sin intervención manual. Es adecuado porque su entrenamiento se centra exactamente en esa tarea y su benchmark estatal alcanza un 97 % de coincidencia exacta en el panel evaluado.
- Procesamiento de estatutos federales en pipelines de publicación: el modelo puede integrarse en flujos que indexan secciones del Código de los Estados Unidos, generando la estructura necesaria para renderizar y enlazar referencias. Su contexto de 32.768 tokens cubre secciones largas, aunque el benchmark muestra que 9 de 100 secciones federales excedieron el contexto disponible.
- Construcción de bases de datos legales consultables: al extraer la jerarquía de apartados y subapartados, el modelo facilita la creación de índices y grafos de referencias cruzadas entre secciones, útiles para motores de búsqueda jurídica.
- Validación de documentos legales existentes: el modelo puede comparar la estructura predicha con la estructura de referencia de un documento ya marcado, detectando discrepancias en encabezados o apartados numerados (el benchmark reporta 19 salidas que pasaron las comprobaciones estructurales pero diferían de la referencia).
- Extracción de metadatos estructurales para sistemas de gestión documental: los encabezados y apartados numerados identificados pueden alimentar sistemas de clasificación y recuperación de información legal, con la ventaja de que el renderizador copia el texto fuente y evita alucinaciones de contenido.
- Investigación en procesamiento de lenguaje legal: el modelo y su benchmark de 200 secciones (con árboles de referencia, generaciones registradas y script de replay en CPU) sirven como base reproducible para estudiar extracción de estructura en documentos legales.
- Procesamiento de secciones de Connecticut y otros estados: con 11 secciones de Connecticut evaluadas y 89 cruces plateados de nueve estados, el modelo es aplicable a códigos estatales relativamente simples, aunque no debe extrapolarse su precisión a todos los códigos, tablas o documentos escaneados.

## Benchmarks y rendimiento

La model card publica un benchmark sobre 200 secciones completas (100 estatales y 100 federales), con las siguientes métricas:

| Cohort | Secciones | Válidas | Exact | Block match | Rutas numeradas | Node F1 | Edge F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Todas | 200 | 189 | 170 | 172 | 183 | 93,7 % | 93,2 % |
| Estatal | 100 | 100 | 97 | 97 | 99 | 99,6 % | 99,4 % |
| Federal | 100 | 89 | 73 | 75 | 84 | 87,7 % | 87,0 % |
| Connecticut (incluida en Estatal) | 11 | 11 | 8 | 8 | 10 | 96,8 % | 94,6 % |

Interpretación de las métricas según la model card: "Exact" exige el mismo árbol ordenado y los mismos límites Unicode, incluidos espacios en blanco; "Block match" elimina los envoltorios `b`, `i`, `inline`, `ref`, `sub`, `sup`, `date` y `name`; "Rutas numeradas" compara ancestros y posiciones de sus hijos numéricos directos; "Node F1" y "Edge F1" promedian por sección las puntuaciones multiconjunto de spans etiquetados y pares padre-hijo, con las predicciones incompletas puntuando cero. Un resultado válido supera comprobaciones de parseo, vocabulario, raíz, contención, orden y lectura de texto XML.

Se lograron 170/200 (85 %) de coincidencia con el árbol de referencia completo; los 11 intentos incompletos cuentan como fallos. Nueve prompts federales excedieron el contexto disponible; dos más se quedaron sin espacio (19 USC § 3473 con 985 tokens de finalización disponibles y 42 USC § 2991a con 2.171). Otros 19 resultados pasaron las comprobaciones estructurales pero diferían de sus referencias. En Connecticut, los tres desaciertos fueron §§ 1-213, 4e-3 y 8-1aa, con solo 11 secciones evaluadas. La model card advierte que las comprobaciones no establecen corrección legal ni conformidad con esquemas, y que no debe extrapolarse el 97/100 estatal a todos los códigos, tablas o documentos escaneados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros en BF16 los pesos ocupan aproximadamente 18,8 GB, por lo que se necesita una GPU con al menos 24 GB de VRAM para cargar el modelo completo en BF16 sin cuantizar.
- GPU recomendadas: la evaluación se realizó en un entorno CUDA con capacidad BF16 (PyTorch 2.13.0+cu130); no se especifican modelos concretos, pero por tamaño encajan A100 (40/80 GB), H100 y GPUs de consumo con 24 GB o más (por ejemplo, RTX 4090).
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más en BF16; no se documentan opciones de cuantización para reducir requisitos.
- Opciones de despliegue: transformers (versión 5.15.1) con tokenizers 0.22.2 y lxml; el repositorio incluye inference.py con la función predict. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluación usó lotes de hasta 16, un presupuesto de prompt con padding de 65.536 tokens y un tiempo límite de 1.200 segundos por lote, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL Statutes Qwen3.5-9B (v3.0.0) | 9.409.813.744 | 32.768 tokens por ejemplo | Extracción de jerarquía de estatutos de EE. UU. | Apache 2.0 | Hugging Face, 97 descargas |
| XLL Statutes Qwen3.5-9B (v2.0.0) | Adaptador PEFT sobre Qwen3.5-9B | No disponible | Solo federal | Apache 2.0 | Hugging Face (etiqueta v2.0.0) |
| Qwen/Qwen3.5-9B (modelo base) | No disponible en la información | No disponible | Generación de texto general | No disponible en la información | Hugging Face |

La model card indica que entre v3.0.0 y v2.0.0 cambiaron las entradas, la mezcla de entrenamiento y las pruebas, y que no existe comparación pareada de precisión entre releases. No se dispone de datos de otros modelos especializados en extracción estructural legal para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no genera el texto legal, sino una proyección estructural; sin embargo, puede producir árboles incorrectos o incompletos (19 salidas pasaron las comprobaciones estructurales pero diferían de la referencia). La model card recomienda revisar la salida XML antes de usarla.
- Limitaciones de contexto: la ventana es de 32.768 tokens por ejemplo, con hasta 8.192 tokens generados; en el benchmark, 9 de 100 secciones federales excedieron el contexto y 2 más se quedaron sin espacio de finalización. El helper de inferencia rechaza desbordamientos y generaciones incompletas, y no debe truncarse la entrada.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que las comprobaciones estructurales no establecen corrección legal ni conformidad con esquemas.
- Caveats para producción: la evaluación se hizo con decodificación greedy en BF16 y una configuración concreta; no se documentan cuantizaciones. No debe extrapolarse la precisión estatal (97/100) a todos los códigos estatales, tablas o documentos escaneados. El panel estatal incluye 89 cruces plateados relativamente simples de nueve estados y 11 secciones de Connecticut, y los paneles federal y estatal difieren en complejidad. La selección del benchmark no puede descartar lenguaje compartido más corto ni exposición durante el preentrenamiento del modelo base. El modelo no debe usarse con otra plantilla de chat ni truncando la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b
- Versión v2.0.0 del modelo (adaptador PEFT federal): https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b/tree/v2.0.0
- Dataset de entrenamiento y benchmark (v3.0.0): https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/tree/v3.0.0
- Dataset v2.0.0: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/tree/v2.0.0
- Benchmark de 200 secciones (entradas, árboles de referencia y generaciones): https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/resolve/v3.0.0/benchmark200.jsonl
- Puntuaciones por sección: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/blob/v3.0.0/scores.json
- Script de replay en CPU: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/blob/v3.0.0/replay.py
- Seis casos excluidos: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/resolve/v3.0.0/excluded6.jsonl
- Ejemplo de Connecticut (§ 4-189h, Definitions): https://www.cga.ct.gov/current/pub/chap_054a.htm#sec_4-189h
