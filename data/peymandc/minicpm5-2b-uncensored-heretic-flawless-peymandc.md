# Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc

## Resumen

MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc es una variante "decensored" del modelo openbmb/MiniCPM5-2B, publicada por el usuario Peymandc. El modelo base lo desarrolla OpenBMB y es un transformer denso de 2,52 mil millones de parametros con una ventana de contexto nativa de 131.072 tokens, disenado para despliegue en dispositivo (edge AI) y uso local. Esta version concreta elimina el comportamiento de rechazo (refusal) mediante la tecnica Arbitrary-Rank Ablation (ARA) implementada en la herramienta Heretic v2.1.0, sin reentrenamiento ni fine-tuning adicional.

La relevancia de esta ficha radica en que combina dos tendencias actuales: modelos pequenos de alta capacidad para inferencia local y tecnicas de edicion de pesos que modifican el comportamiento de seguridad sin degradar sustancialmente la distribucion de salida. El autor reporta una reduccion del 98% en rechazos (de 100/100 a 2/100 en su conjunto de prueba) con una divergencia KL de 0,0086 respecto al original, lo que indica que el modelo conserva en gran medida sus capacidades generales.

El modelo hereda las caracteristicas del MiniCPM5-2B original: soporte de tool calling en estilo XML, fortaleza en codigo y matematicas, y capacidad multilingue limitada a ingles y chino. La licencia es Apache 2.0, lo que permite uso comercial, aunque la eliminacion de rechazos plantea consideraciones de responsabilidad para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama, segun tags del Hub) |
| Parametros totales | 2.516.756.480 (~2,52 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 en safetensors; versiones GGUF disponibles en repo separado (llama.cpp, Ollama, LM Studio) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 2 shards, ~5 GB) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de 42 capas (numeradas de 0 a 41) con 2,52 B de parametros. Segun la model card, el release BF16 final fue post-entrenado con SFT, RL y destilacion on-policy. La composicion del dataset de entrenamiento incluye los corpus de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. No se especifica el numero exacto de tokens de entrenamiento en la informacion disponible.

La innovacion tecnica de esta variante es la aplicacion de Arbitrary-Rank Ablation (ARA) mediante Heretic v2.1.0. ARA aprende una correccion de bajo rango en capas seleccionadas para que, ante prompts que normalmente se rechazarian, esas capas produzcan el mismo tipo de salida que ante prompts inofensivos, manteniendo inalteradas las respuestas a prompts benignos. En este caso, la edicion se aplica en el rango de capas [21, 22) (solo la capa 21), con un peso de preservacion de comportamiento benigno de 0,9887, un peso de steering de 0,0009, un peso de sobrecorreccion relativa de 0,9946 y neighbor_count de 8. La busqueda de hiperparametros se automatiza con Optuna, optimizando conjuntamente la tasa de rechazo y la divergencia KL.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo de hasta 131.072 tokens.
- Razonamiento y resolucion de problemas, con enfasis declarado en codigo y matematicas.
- Tool calling / function calling en estilo XML, con parser `minicpm5` integrado en SGLang.
- Soporte para flujos de agente y razonamiento multi-paso (segun los datasets de SFT-Agent y RL empleados en el modelo base).
- Capacidades multilingues limitadas a ingles y chino.
- Optimizado para despliegue on-device y edge AI por su tamano reducido.
- Comportamiento de rechazo practicamente eliminado (2/100 en el conjunto de prueba del autor), lo que permite respuestas directas ante prompts que el modelo original rechazaria.

## Casos de uso

- Asistente local en dispositivo: el modelo cabe en equipos de consumo y puede ejecutarse con llama.cpp u Ollama a partir de los GGUF publicados, ofreciendo un asistente conversacional sin dependencia de la nube y con contexto de 131.072 tokens para documentos largos.
- Generacion de codigo en pipelines de desarrollo: su entrenamiento en UltraData-Code y su soporte de tool calling permiten integrarlo en asistentes de IDE o scripts de automatizacion que invocan funciones externas mediante llamadas XML.
- Procesamiento de documentos extensos: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Agentes autonomos de bajo coste: al ser un modelo de 2,52 B, puede orquestar tareas multi-paso con tool calling en entornos con recursos limitados, como robots de bajo consumo o dispositivos IoT con GPU integrada.
- Investigacion sobre alineacion y seguridad: la variante permite estudiar el efecto de la ablacion de rechazos sobre el comportamiento del modelo, comparando la distribucion de salida con el original (KL 0,0086) en experimentos academicos.
- Atencion al cliente en ingles y chino: conversaciones multi-turno con contexto largo para resolver consultas que requieren recordar informacion de interacciones previas, desplegado en infraestructura propia.
- Prototipado rapido de aplicaciones NLP: su licencia Apache 2.0 y su formato safetensors facilitan la integracion en pipelines de transformers y Text Generation Inference sin restricciones comerciales.

## Benchmarks y rendimiento

La model card no incluye una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor reporta dos metricas propias de su proceso de edicion:

| Metrica | Original | Esta version |
|---|---|---|
| Tasa de rechazo (100 prompts) | 100/100 | 2/100 |
| Divergencia KL respecto al original | 0 (referencia) | 0,0086 |

Ademas, la model card cita que, segun OpenBMB, el modelo base lidera su conjunto de comparacion de clase 2B con una media de 53,9 y supera a los modelos de clase 4B de ese conjunto. No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 5 GB para los pesos, mas overhead de activaciones y cache KV; se recomienda al menos 8 GB para contexto moderado.
- VRAM estimada en cuantizacion GGUF Q4: aproximadamente 1,5-2 GB, adecuada para GPUs de consumo con 4 GB o mas.
- GPU recomendadas: RTX 3060/4060 (12/8 GB) o superiores para BF16; RTX 4090, A100 o H100 para despliegues de mayor throughput; integradas o Apple Silicon para GGUF.
- Cabe en GPU de consumo: si, tanto en BF16 (gama media-alta) como en GGUF (gama de entrada).
- Opciones de despliegue: transformers, Text Generation Inference, SGLang (con parser `minicpm5`), llama.cpp, Ollama y LM Studio mediante los GGUF del repo separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc | 2,52 B | 131.072 | Apache 2.0 | Variante sin rechazos, EN/ZH, tool calling |
| openbmb/MiniCPM5-2B | 2,52 B | 131.072 | Apache 2.0 | Modelo base con rechazos intactos |
| Qwen2.5-3B | ~3 B | 32.768 | Apache 2.0 | Multilingue amplio, sin edicion de rechazos |
| Llama-3.2-3B-Instruct | ~3,2 B | 131.072 | Llama 3.2 Community License | Contexto largo, licencia con restricciones |

La comparativa con Qwen2.5-3B y Llama-3.2-3B-Instruct se ofrece como referencia de categoria (modelos densos de 2-3 B), pero no se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento verificadas.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido que el original bloquearia; el operador asume la responsabilidad de filtrar salidas en produccion.
- Riesgo de alucinacion inherente a modelos de 2,52 B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- La ventana de 131.072 tokens puede degradar la calidad en el extremo superior del contexto; no se han publicado evaluaciones de aguja en pajar para esta variante.
- Aunque la divergencia KL es baja (0,0086), la edicion de la capa 21 puede introducir cambios sutiles de comportamiento no capturados por el conjunto de 100 prompts del autor.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos puede incumplir politicas de plataformas o normativas sectoriales; conviene revisar el marco legal aplicable.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validacion comunitaria independiente.
- No se dispone de informacion sobre sesgos especificos medidos para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc
- Version GGUF: https://huggingface.co/Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Heretic: https://heretic-project.org
- Optuna: https://optuna.org
- Paper referencia 1: https://arxiv.org/abs/2506.07900
- Paper referencia 2: https://arxiv.org/abs/2602.09003
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
