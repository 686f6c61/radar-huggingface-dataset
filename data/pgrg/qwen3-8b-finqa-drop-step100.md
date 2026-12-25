# PGRG/Qwen3-8B-FinQA-Drop-step100

## Resumen
Qwen3-8B-FinQA-Drop-step100 es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario PGRG el 24 de diciembre de 2026. Deriva del checkpoint base Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros orientado a generacion de texto y conversacion, que hereda arquitectura, contexto y capacidades del modelo original. El ajuste se realizo sobre MMOPD Finance, con evaluacion en FinQA, y solo 100 pasos de entrenamiento a una tasa de aprendizaje de 1e-6.

El modelo resuelve tareas de preguntas y respuestas sobre informes financieros, particularmente el tipo de razonamiento numerico y extraccion de datos tabulares que exige FinQA. El autor indica que la etapa combina posiciones de prompt y respuesta con ventajas calculadas unicamente sobre respuestas completadas de forma natural, un detalle de diseno del procedimiento de optimizacion (tipo RL/policy optimization con recompensa por respuesta completa).

Por su naturaleza experimental (0 descargas, 0 likes, publicado el dia anterior a esta ficha), debe tratarse como un checkpoint de investigacion reproducible mas que como un modelo listo para produccion. Su relevancia estriba en la licencia Apache 2.0, la disponibilidad en safetensors y la base Qwen3-8B, que ofrece razonamiento, codigo y soporte multilingue moderado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con attention cos-group MMA (plan original de Qwen3-8B; el fine-tune conserva la arquitectura base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible; el autor recomienda inferencia en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen3-8B dense transformer, con 8.190.735.360 parametros y pesos en safetensors (tamano del repo 16,4 GB). El autor no documenta cambios estructurales respecto al base; el unico cambio es el ajuste fino de los pesos durante 100 pasos.

El entrenamiento se realizo sobre MMOPD Finance con evaluacion en FinQA, durante 100 pasos, con learning rate 1e-6 y semilla 42, en precision BF16 para inferencia. La model card indica que tanto las posiciones del prompt como las de la respuesta usan ventajas calculadas unicamente sobre respuestas completadas de forma natural; esto sugiere un criterio de recompensa/mascara por respuesta completa en lugar de un ajuste supervisado clasico (RLHF/DPO o policy optimization). No se indican el numero de tokens vistos, la composicion exacta del dataset ni si hubo etapas previas de SFT/DPO adicionales, por lo que deben considerarse no disponibles.

## Capacidades
- Generacion de texto y conversacion multi-turno con la plantilla de chat de Qwen3 (heredada del base).
- Razonamiento sobre informes financieros y preguntas con calculo numerico (FinQA): extraccion de cifras, operaciones aritmeticas y generacion de la respuesta en lenguaje natural.
- Capacidad general de razonamiento, matematicas y codigo presente en el checkpoint base Qwen3-8B, aunque puede haberse desplazado por el ajuste especializado.
- Soporte multilingue moderado, heredado del modelo original.
- Modo de razonamiento con etiquetas think en Qwen3; el autor no indica si esta activado o desactivado en este fine-tune.
- No se documenta soporte de tool calling, function calling, agentes multistep, vision ni audio en el fine-tune.

## Casos de uso
- Preguntas y respuestas sobre estados financieros: dado un informe en texto o tabla, el modelo extrae cifras y calcula ratios (margen, deuda, crecimiento). Es adecuado porque se ajusto especificamente sobre FinQA, que exige razonamiento numerico sobre tablas financieras.
- Evaluacion interna de variantes de ajuste: sirve como checkpoint de referencia para comparar el efecto de 100 pasos de optimizacion sobre Qwen3-8B frente a la base y frente a otros fine-tunes del mismo procedimiento.
- Extraccion y normalizacion de magnitudes financieras en pipelines de analisis: el modelo puede convertir texto contable (millones, miles, unidades) en cifras operables, reduciendo trabajo manual en informes extensos.
- Asistente de analisis para equipos de research financiero: responde preguntas de seguimiento sobre un mismo ejercicio contable en conversacion multi-turno, manteniendo el contexto de la empresa y el periodo.
- Generacion de borradores de resumen ejecutivo de balances: partiendo de una nota de resultados, produce un parrafo con las cifras clave y su variacion interperiodo.
- Deteccion de incongruencias en datos: se usa para formular preguntas de verificacion sobre tablas y detectar cifras que no cuadran con el total o la suma de partidas.
- Reproduccion de experimentos academicos: al incluir learning rate, semilla, pasos y datos, permite replicar el ajuste para estudiar el efecto del procedimiento de ventajas sobre respuestas completas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB para los pesos mas el overhead de activaciones y cache KV (del orden de 17-20 GB segun longitud de contexto).
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o una sola RTX 4090 de 24 GB con seq_len moderada.
- Consumer GPU: cabe en una RTX 4090 de 24 GB en BF16 con contexto corto o medio; en GPUs de 16 GB sera necesario cuantizar (no se han publicado archivos GGUF ni AWQ/GPTQ oficiales, aunque puede convertirse a partir de los safetensors).
- Opciones de despliegue: transformers con AutoModelForCausalLM (segun la model card), vLLM o TGI tras configurar el modelo; llama.cpp/Ollama requeririan convertir los pesos a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-FinQA-Drop-step100 | 8,19B | No disponible (heredada) | Fine-tune financiero (FinQA) | Apache 2.0 | Checkpoint experimental, 100 pasos |
| Qwen/Qwen3-8B | 8,19B | Mayor que el fine-tune (dato del base no incluido en la informacion) | Modelo generalista | Apache 2.0 | Modelo base; referencia directa |
| Modelos de la familia Qwen3 sin ajustar | variable | variable | Generalista | Apache 2.0 | Alternativas para tareas no financieras |

No se han proporcionado datos de otros modelos de Q&A financiero ni resultados comparativos de benchmarks.

## Limitaciones y advertencias
- Modelo experimental recien publicado: 0 descargas y 0 likes; no ha sido validado por terceros.
- El ajuste de solo 100 pasos a lr 1e-6 puede producir cambios marginales o un desplazamiento hacia el dominio FinQA en detrimento de capacidades generales, sin evidencia medida en la ficha.
- Riesgo de alucinacion en cifras: en tareas financieras, el modelo puede inventar importes o ratios si no encuentra el dato en el contexto; requiere verificacion contra la fuente.
- No se especifican idiomas soportados en los metadatos; no se garantiza un rendimiento uniforme en castellano aunque el base sea multilingue.
- La longitud de contexto efectiva y la capacidad de tool calling no estan verificadas para este fine-tune concreto.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero se recomienda revisar condiciones de la licencia del modelo base y de los datos de entrenamiento (MMOPD Finance) por si imponen restricciones.
- No hay archivos de cuantizacion publicados; para despliegues en consumer GPU hay que convertir los pesos manualmente.

## Enlaces
- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Drop-step100
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
