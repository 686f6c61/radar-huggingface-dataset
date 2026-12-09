# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo1320-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-grpo1320-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador especializa un modelo de lenguaje muy pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. El entrenamiento se realizo con Group Relative Policy Optimization (GRPO) partiendo directamente del modelo instructivo base, sin etapa intermedia de SFT.

El modelo resuelve un problema concreto: que un SLM (small language model) genere llamadas a funciones con formato correcto y, ademas, sepa decir "no hay herramienta adecuada" en lugar de inventar una llamada. Esto es relevante para despliegues en entornos con recursos limitados, donde un modelo de 0,5B puede ejecutarse en CPU o en GPUs de consumo, y donde la fiabilidad del enrutamiento de herramientas importa mas que la amplitud de conocimiento general.

El adaptador se entreno en 1.320 actualizaciones GRPO (aproximadamente 1 hora de tiempo de bucle de entrenamiento) sobre el dataset uygarkurt/xlam-tool-calling-mixed. El repositorio contiene unicamente los pesos del adaptador (0,0 GB reportados), por lo que es necesario cargarlo sobre el modelo base original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA entrenado por GRPO |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. La innovacion del entrenamiento no esta en la arquitectura sino en el procedimiento: se parte directamente del modelo instructivo y se aplica GRPO (Group Relative Policy Optimization), una variante de optimizacion por politica con recompensas relativas dentro de un grupo de muestras, sin fase previa de supervised fine-tuning. El objetivo declarado es doble: aprender llamadas a herramientas con estructura correcta y aprender a abstenerse cuando las herramientas ofrecidas son irrelevantes.

El dataset de entrenamiento es uygarkurt/xlam-tool-calling-mixed, derivado del ecosistema xLAM de Salesforce. El entrenamiento consistio en 1.320 actualizaciones GRPO con un tiempo de bucle de aproximadamente 1 hora, excluyendo carga de modelo, preparacion de datos y evaluacion externa. El autor publica el codigo en el repositorio Post-Training Lab, lo que permite reproducir el pipeline. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de GRPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling / function calling estructurado: genera llamadas con nombre de funcion y argumentos en formato valido.
- Abstención ante herramientas irrelevantes: capacidad entrenada explicitamente para no forzar una llamada cuando ninguna herramienta encaja.
- Razonamiento multi-paso limitado, heredado del modelo base y no reforzado especificamente en este adaptador.
- Capacidades matematicas y de codigo basicas, limitadas por el tamano de 0,5B parametros.
- Multilingue: solo se declara ingles; el modelo base Qwen2.5 tiene cobertura multilingue, pero el adaptador no la refuerza.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede decidir que funcion invocar y con que argumentos en un agente de bajo coste, y abstenerse cuando la consulta no corresponde a ninguna herramienta disponible, gracias al entrenamiento especifico en relevancia e irrelevancia.
- Despliegue en edge o CPU: con 0,5B parametros, el modelo cabe en entornos sin GPU dedicada; util para asistentes de dispositivo, plugins de navegador o herramientas de escritorio donde no hay presupuesto de VRAM.
- Clasificacion y extraccion de intenciones con salida estructurada: usar el tool calling como mecanismo de salida JSON para extraer parametros de consultas de usuario en pipelines de automatizacion.
- Filtrado previo en arquitecturas multi-agente: actuar como primer nivel que decide si una consulta requiere una herramienta o puede responderse directamente, reduciendo llamadas innecesarias a modelos mayores.
- Prototipado rapido de agentes: al ser un adaptador LoRA pequeno y entrenable en una GPU de consumo, sirve para validar pipelines de GRPO y tool calling antes de escalar a modelos mayores.
- Investigacion en post-entrenamiento: el repositorio Post-Training Lab y el paper asociado permiten reproducir el experimento de especializacion de un SLM en una GPU de consumo, util como caso de estudio docente o de ablacion.
- Demos de abstención controlada: escenarios donde el coste de una llamada erronea es alto (por ejemplo, acciones sobre sistemas) y se prefiere que el modelo decline actuar.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las puntuaciones son porcentajes. La primera fila es el modelo base Qwen2.5-0.5B-Instruct; la segunda, el adaptador GRPO tras 1.320 actualizaciones.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04 | 15,80 | 26,80 | 63,84 | 90,03 | 50,28 | 77,78 | 66,93 |
| GRPO (este adaptador) | 42,05 | 16,80 | 28,28 | 66,29 | 90,38 | 46,87 | 77,78 | 75,94 |

Notas metodologicas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion. Las puntuaciones xLAM usan el holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios del Post-Training Lab.

Lectura de los datos: el adaptador mejora xLAM ETC (+2,45 puntos), IFEval (+1,48), MATH-500 (+1,00) e Irrelevance (+9,01), mantiene MMLU y Relevance, y empeora BFCL single-turn FC (-3,41) y mejora marginalmente xLAM FNA (+0,35).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA anade unos pocos MB. En cuantizacion de 4 bits el modelo base baja de 0,5 GB, aunque la cuantizacion del adaptador sobre un base cuantizado requiere atencion (PEFT sobre modelos cuantizados con bitsandbytes es posible, pero no esta documentado en la model card).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en iGPU y CPU.
- Opciones de despliegue: transformers + PEFT (ruta oficial), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI con adaptadores. La model card solo documenta la carga via PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta 1 hora para 1.320 actualizaciones GRPO en una GPU de consumo (el titulo del paper menciona "a Consumer GPU"), pero no se detalla el hardware exacto ni metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B | no disponible | Tool calling + abstención via GRPO | no disponible | Hugging Face, 32 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (segun modelo base) | Instruct generalista | Apache 2.0 (segun modelo base) | Hugging Face, ampliamente usado |
| Salesforce/xLAM-1B-fc-r | 1B | no disponible | Function calling especializado | CC-BY-NC-4.0 (segun modelo original) | Hugging Face |
| Salesforce/xLAM-7B-fc-r | 7B | no disponible | Function calling especializado | CC-BY-NC-4.0 (segun modelo original) | Hugging Face |

La comparacion directa con la familia xLAM es pertinente porque el dataset de entrenamiento deriva de ese ecosistema y las metricas xLAM ETC/FNA se usan como referencia. No se dispone en la informacion proporcionada de resultados de este adaptador frente a xLAM-1B o xLAM-7B en las mismas condiciones, por lo que la comparacion de rendimiento queda como "no disponible".

## Limitaciones y advertencias

- Licencia no declarada: la model card no especifica licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el adaptador no hereda automaticamente esa licencia.
- Solo ingles declarado: el adaptador no refuerza capacidades multilingues y su entrenamiento se realizo en ingles.
- Tamano muy limitado: con 0,5B parametros, el conocimiento factual, el razonamiento complejo y la generacion de codigo son debiles (MMLU 42,05%, MATH-500 16,80%), lo que limita su uso fuera del tool calling.
- Regresion en BFCL single-turn FC: el adaptador baja de 50,28% a 46,87% en este agregado, lo que sugiere que la especializacion en abstención puede penalizar la llamada en algunos subconjuntos.
- Riesgo de alucinacion: inherente a modelos pequenos; el entrenamiento en abstención mitiga el caso de herramientas irrelevantes, pero no elimina la generacion de argumentos incorrectos.
- Dependencia del modelo base: es un adaptador LoRA, no un modelo autonomo; requiere cargar Qwen2.5-0.5B-Instruct y aplicar PEFT. No se distribuyen pesos fusionados.
- Evaluacion limitada: las metricas xLAM y BFCL son agregados propios del estudio, no comparables directamente con los numeros oficiales de los benchmarks originales.
- Reproducibilidad: el dataset de entrenamiento es propio del autor y el pipeline depende del repositorio Post-Training Lab; no se detallan hiperparametros de GRPO en la model card.
- Fecha de creacion futura (2026-10-25) y actualizacion (2026-11-29) en los metadatos de Hugging Face, lo que conviene verificar antes de citar el modelo en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo1320-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper asociado: https://doi.org/10.21203/rs.3.rs-11540864/v1 (Research Square, "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU")
