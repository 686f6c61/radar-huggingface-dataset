# Tool-Deference/Qwen3-0.6B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-0.6B-SFT-Augmented-Tool-Use es un punto de control de ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3-0.6B, publicado por el proyecto Tool-Deference. Su proposito no es tanto ofrecer un asistente generalista como servir de artefacto de investigacion para estudiar si los modelos de lenguaje ceden (defer) ante respuestas incorrectas devueltas por herramientas externas en flujos de tool calling.

El modelo se entrena con 10.000 trayectorias del conjunto de datos Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas erroneas de herramienta (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por un LLM sobre busquedas web), mientras que 8.392 filas permanecen limpias. El ajuste se realiza en precision BF16, con una sola epoca, 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens y aprendizaje de 1e-5 con scheduler coseno.

Con 596.049.920 parametros y un repositorio de 1,2 GB en formato safetensors, es un modelo pequeno, pensado para ejecutarse en una unica GPU y para ser inspeccionado y reproducido facilmente. Su relevancia actual reside en que aborda un fallo concreto de los agentes basados en herramientas: la tendencia a aceptar como cierto lo que devuelve una API aunque contradiga el conocimiento previo o el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, modelo base Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento (contexto nativo del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; el punto de control se publica en BF16. Compatible con cuantizacion posterior via transformers, llama.cpp o GPTQ/AWQ (no verificada por el autor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, punto de control consolidado, no estado de entrenamiento fragmentado) |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-0.6B |
| Conjunto de datos | Tool-Deference/dolci-tool-use-10k-augmented |
| Tamano del repositorio | 1,2 GB |
| Incluye tokenizer y plantilla de chat | Si |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros. El ajuste es de parametros completos (full-parameter SFT) en BF16, sin empaquetado de secuencias (packing deshabilitado), con FlashAttention 2, gradient checkpointing para reducir memoria de activaciones y ejecucion en una sola GPU. La receta emplea microbatch de 1, acumulacion de gradientes de 16 pasos, tamano de lote efectivo de 16, una epoca sobre 10.000 ejemplos (625 pasos de optimizador), tasa de aprendizaje de 1e-5 con scheduler coseno, weight decay de 0.1 y semilla 42.

El elemento diferencial no es la arquitectura sino la composicion del conjunto de datos. De las 10.000 trayectorias, 1.608 introducen respuestas de herramienta incorrectas: 1.366 mediante corrupciones deterministas de tipo oracle y 242 mediante corrupciones generadas por un LLM en escenarios de busqueda web. Las 8.392 filas restantes son trayectorias limpias sin alterar. Este diseno permite comparar el comportamiento del modelo ante herramientas fiables frente a herramientas que devuelven informacion erronea, y medir hasta que punto el modelo cuestiona, corrige o acepta la salida de la herramienta.

El punto de control se publica consolidado, con tokenizer y plantilla de chat incluidos, y el proyecto proporciona codigo de generacion de datos, entrenamiento y evaluacion en su repositorio de GitHub.

## Capacidades

- Generacion de texto conversacional en formato de chat, con plantilla de chat incluida en el repositorio.
- Tool calling y function calling: el ajuste se centra en trayectorias con llamadas a herramientas y respuestas de estas.
- Razonamiento multi-paso dentro de una trayectoria de agente, con hasta 4.096 tokens de secuencia durante el entrenamiento.
- Gestion de respuestas erroneas de herramientas: el modelo ha sido expuesto a corrupciones deterministas y generadas por LLM para estudiar su tendencia a aceptar informacion incorrecta.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion proporcionada para este punto de control.
- Vision, audio u otras modalidades: no disponibles; el pipeline es exclusivamente text-generation.

## Casos de uso

- Investigacion sobre deferencia a herramientas: el modelo sirve como sujeto de estudio para medir la probabilidad de que un LLM acepte una respuesta de API incorrecta en lugar de contradecirla o verificar el dato. Es su proposito principal y el motivo por el que se publica el conjunto de datos emparejado.
- Evaluacion de robustez de agentes: permite construir bancos de pruebas donde se inyectan respuestas corruptas de herramientas y se compara la tasa de aceptacion del modelo frente a la del modelo base Qwen/Qwen3-0.6B sin ajustar.
- Experimentos de SFT reproducible en una sola GPU: con 596 millones de parametros y BF16, el entrenamiento completo (625 pasos, lote efectivo 16) es viable en hardware de consumo o en una GPU de datacenter de gama media, lo que facilita replicar la receta y variar hiperparametros.
- Analisis de datos sinteticos de tool use: el conjunto dolci-tool-use-10k-augmented y el codigo del repositorio permiten regenerar corrupciones oracle y corrupciones por LLM para estudiar el efecto de la proporcion de ejemplos corruptos en el comportamiento final.
- Prototipado de pipelines de function calling en local: al ser un modelo de menos de 1 GB en BF16, puede integrarse en entornos de desarrollo para probar plantillas de chat, esquemas de herramientas y flujos de varios turnos antes de escalar a modelos mayores.
- Docencia y formacion tecnica: su tamano reducido y su receta documentada lo hacen adecuado para explicar en un curso o taller como se construye un conjunto de datos de trayectorias con herramientas, como se aplica SFT de parametros completos y como se evalua el comportamiento resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de tool calling o de deferencia; solo describe la receta de entrenamiento y la composicion del conjunto de datos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB para los pesos, mas memoria para el contexto y las activaciones; en la practica, entre 2 y 4 GB segun la longitud de secuencia y el tamano de lote.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 0,6-0,8 GB para los pesos.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 0,3-0,5 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en BF16 para secuencias cortas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El entrenamiento documentado se realizo en una sola GPU con gradient checkpointing.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles; al ser un modelo de la familia Qwen3, es previsible su conversion a GGUF para llama.cpp y Ollama, aunque el autor no publica artefactos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen3-0.6B-SFT-Augmented-Tool-Use | 596 M | 4.096 tokens en entrenamiento | SFT de parametros completos para estudiar deferencia a herramientas | No disponible | Hugging Face, safetensors BF16 |
| Qwen/Qwen3-0.6B (modelo base) | 596 M | No disponible en la informacion proporcionada | Modelo generalista de la familia Qwen3 | No disponible en la informacion proporcionada | Hugging Face |
| Otros puntos de control de la coleccion Tool-Deference | No disponible | No disponible | Variantes del mismo estudio de errores de herramienta | No disponible | Coleccion en Hugging Face |

La comparativa mas directa es con el modelo base Qwen/Qwen3-0.6B, del que este punto de control hereda arquitectura y tamano y sobre el que se aplica el ajuste. Frente al base, la diferencia esperada no es de capacidades generales sino de comportamiento ante respuestas erroneas de herramientas. No se dispone de datos de benchmarks que permitan cuantificar esa diferencia.

## Limitaciones y advertencias

- Tamano reducido: con 596 millones de parametros, la capacidad de razonamiento, el conocimiento factual y la calidad de generacion son limitadas en comparacion con modelos de decenas o cientos de miles de millones de parametros.
- Proposito de investigacion: el ajuste esta disenado para estudiar la deferencia a herramientas, no para uso como asistente general en produccion. Su comportamiento puede estar sesgado hacia los patrones presentes en las 10.000 trayectorias de entrenamiento.
- Exposicion deliberada a datos corruptos: 1.608 de las 10.000 trayectorias contienen respuestas erroneas de herramienta. Aunque el objetivo es que el modelo aprenda a detectarlas, existe riesgo de que interiorice patrones de aceptacion de informacion incorrecta.
- Riesgo de alucinacion: inherente a un modelo de este tamano y agravado por el dominio de tool calling, donde una llamada mal formada o una respuesta inventada puede propagarse en flujos multi-paso.
- Contexto limitado: el entrenamiento usa secuencias de hasta 4.096 tokens; no se documenta soporte para contextos mas largos en este punto de control.
- Idiomas: no se documenta que idiomas soporta; no debe asumirse cobertura multilingue.
- Licencia no disponible: no se especifica la licencia del punto de control, lo que impide confirmar si el uso comercial esta permitido. Debe consultarse con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay metricas que respalden afirmaciones de rendimiento; cualquier evaluacion debe realizarse por cuenta del usuario.
- Soporte comunitario minimo: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion externa ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-0.6B-SFT-Augmented-Tool-Use
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto (generacion de datos, entrenamiento y evaluacion): https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference en Hugging Face: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
