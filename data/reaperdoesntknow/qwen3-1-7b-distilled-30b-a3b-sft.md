# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 1.700 millones de parametros publicado por el usuario reaperdoesntknow (asociado a Convergent Intelligence LLC) sobre la arquitectura Qwen3. Se construye en dos etapas: primero una destilacion de conocimiento desde el modelo MoE Qwen3-30B-A3B-Instruct-2507 (30.000 millones de parametros totales, unos 3.000 millones activos) sobre 6.122 muestras de chain-of-thought de ambito STEM, y despues un ajuste supervisado (SFT) sobre datos de instrucciones legales.

La propuesta metodologica es explicita: ensenar primero *como razonar* (destilacion con perdida ponderada por la derivacion) y despues *sobre que razonar* (SFT de dominio). El resultado es un modelo desplegable en hardware de borde, sin coste de enrutamiento MoE, orientado a tareas de razonamiento estructurado y analisis juridico en ingles.

Es relevante porque documenta una receta reproducible de destilacion de un MoE grande a un denso pequeno con una funcion de perdida no estandar (55% cross-entropy ponderada en la region de prueba, 45% divergencia KL a temperatura 2.0), y porque su licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), sin mezcla de expertos |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,1 GB |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B |
| Profesor de destilacion | Qwen/Qwen3-30B-A3B-Instruct-2507 (MoE, 30B totales / ~3B activos) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 2.031.739.904 parametros, derivado de Qwen3-1.7B. La etapa 1 de destilacion parte de Qwen3-30B-A3B-Instruct-2507 como profesor: un MoE de 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El estudiante aprende de la distribucion completa del profesor pero se despliega como modelo denso, eliminando el coste de enrutamiento.

Los datos de la etapa 1 son 6.122 muestras de chain-of-thought STEM agregadas de 12 subconjuntos de 0xZee (Physics 2.254, Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Engineering 574, Classical Mechanics 343, Theoretical Mechanics 307, Advanced Calculus 268, Modern Physics 177, Physiology 114, Molecular Biology 71), mas KK04/LogicInference_OA en los metadatos. Se barajaron con semilla 42 y se dividieron 95/5 (5.815 de entrenamiento, 307 de evaluacion), en una sola epoca con precision bf16, AdamW (weight decay 0,01), learning rate 1,5e-5 a 1e-6 con coseno y 30 pasos de warmup, clipping de gradiente 1,0 y batch efectivo de 8.

La innovacion principal es la funcion de perdida: `L = 0,55 * CE_weighted + 0,45 * KD_kl`. La cross-entropy pondera los tokens de la region de derivacion (entre "Proof:" y "Final Answer:") con un peso que decae linealmente de 2,5x a 1,5x, de modo que los errores en los pasos intermedios penalizan mas que los errores en la cadena de respuesta final. La divergencia KL se calcula a temperatura 2,0 escalada por T al cuadrado, lo que expone al estudiante el paisaje de probabilidad completo del profesor y no solo su token top-1. La etapa 2 aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct, con formato de instruccion/respuesta, 1 epoca y batch efectivo de 8 (2 x 4 de acumulacion de gradiente). El autor justifica el orden STEM y luego legal por el solapamiento estructural entre derivacion matematica y argumentacion juridica: identificacion de premisas, encadenamiento logico y manejo de excepciones.

## Capacidades

- Generacion de texto en ingles con formato de derivacion estructurada (problema, prueba, respuesta final).
- Razonamiento matematico y cientifico paso a paso en fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica clasica y teoria, calculo avanzado, biologia molecular y fisiologia.
- Razonamiento logico e inferencia, apoyado en el conjunto KK04/LogicInference_OA.
- Analisis y razonamiento juridico en ingles: conceptos legales, analisis de casos, interpretacion estatutaria y argumentacion estructurada (etapa SFT).
- Seguimiento de instrucciones en formato `### Instruction:` / `### Response:`.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de pensamiento explicito con etiquetas think en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.

## Casos de uso

- Tutoria STEM automatizada: el modelo genera derivaciones paso a paso con separacion explicita entre prueba y respuesta final, lo que permite mostrar al estudiante el desarrollo intermedio y no solo el resultado; es adecuado porque la perdida ponderada por la derivacion prioriza precisamente esa region.
- Generacion de problemas resueltos para plataformas educativas: se puede usar para producir pares pregunta-derivacion-respuesta en fisica, algebra lineal o ecuaciones diferenciales a partir de enunciados, aprovechando el formato de entrenamiento de la etapa 1.
- Asistente de analisis juridico preliminar en ingles: redaccion de borradores de analisis de casos, resumenes de interpretacion estatutaria y esquemas argumentativos; el SFT sobre Lawyer-Instruct le da el registro y la estructura, aunque requiere revision humana.
- Clasificacion y extraccion de razonamiento en documentacion tecnica: al estar entrenado para explicitar cadenas de derivacion, sirve para tareas donde se necesita justificar una conclusion con pasos verificables en lugar de una respuesta directa.
- Despliegue en borde o entornos con GPU consumer: con aproximadamente 2,03 B de parametros y pesos safetensors de 4,1 GB en el repositorio, cabe en tarjetas de gama media y permite inferencia local sin dependencia de API, algo relevante para entornos con requisitos de privacidad.
- Prototipado rapido de pipelines de razonamiento: como modelo denso sin enrutamiento MoE, la latencia es predecible y simplifica el despliegue en servidores de inferencia estandar frente a un profesor MoE de 30B.
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia reproducible para investigar el efecto de la ponderacion de la region de derivacion y de la temperatura KL en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia de entrenamiento y las hiperparametros, pero no incluye tablas de MMLU, GSM8K, HumanEval ni evaluaciones equivalentes para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamano, un modelo de 2,03 B en bf16 requiere del orden de 4-5 GB de VRAM solo para pesos, mas la cache KV; en cuantizacion de 8 bits rondaria los 2-3 GB y en 4 bits aproximadamente 1,5-2 GB. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPU consumer de gama media y alta (por ejemplo, series RTX 3060 en adelante con cuantizacion) y con aceleradores de datacenter (A100, H100) para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 6-8 GB de VRAM o mas en bf16, y en tarjetas de 4 GB con cuantizacion. No hay confirmacion oficial en la model card.
- Opciones de despliegue: no se documentan en la informacion disponible. Al ser un modelo de la familia Qwen3 con pesos safetensors, los runners habituales de esa familia (vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF) son candidatos tecnicos, pero el autor no los menciona.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT (este) | 2,03 B densos | No disponible | Apache 2.0 | Destilado de un MoE de 30B y ajustado con SFT legal; solo ingles |
| Qwen3-1.7B (base de la familia) | ~1,7 B densos | No disponible en esta ficha | Apache 2.0 | Modelo generalista multilingue de Qwen; no especializado en derivaciones STEM |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30 B totales / ~3 B activos | No disponible en esta ficha | Apache 2.0 | MoE de referencia usado como profesor; mayor capacidad pero mayor coste de despliegue |
| Qwen3-1.7B-STEM-Proof-Distilled (etapa 1) | ~1,7 B densos | No disponible | Apache 2.0 | Checkpoint intermedio del mismo autor, solo con la fase de destilacion STEM |

La comparativa se limita a los modelos citados en la informacion proporcionada; no hay datos de benchmarks que permitan ordenar el rendimiento relativo.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- El ajuste SFT de la etapa 2 se realiza sobre un unico conjunto de instrucciones legales (Lawyer-Instruct), lo que puede estrechar el estilo de respuesta hacia el dominio juridico y degradar el seguimiento de instrucciones generales.
- Riesgo de alucinacion en contenido legal y cientifico: un modelo de 2 B de parametros con SFT de dominio puede producir citas, articulos o resultados plausibles pero incorrectos; no debe usarse como fuente de asesoramiento juridico sin verificacion humana.
- La destilacion desde un profesor MoE de 30B no garantiza que el estudiante reproduzca la calidad del profesor; la model card no aporta evaluaciones que cuantifiquen la brecha.
- El entrenamiento se realizo en 1 epoca sobre 5.815 muestras en la etapa 1, un volumen modesto que limita la generalizacion fuera de los dominios cubiertos.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no se debe asumir la ventana nativa de Qwen3 sin verificar la configuracion del repositorio.
- No se documentan politicas de seguridad, filtrado de contenido ni evaluaciones de sesgo; antes de un uso en produccion conviene realizar pruebas propias de sesgo y robustez.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los conjuntos de datos de entrenamiento (0xZee, Lawyer-Instruct, LogicInference_OA) por si imponen restricciones adicionales.
- El repositorio tiene 775 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado; es un checkpoint de investigacion con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base (etapa previa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Checkpoint de la etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Conjunto de datos SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Conjuntos de datos STEM (autor 0xZee): https://huggingface.co/0xZee
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
