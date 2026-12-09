# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.1000.5304

## Resumen

alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.1000.5304 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus, orientado a la resolucion de tareas de hogar en el entorno ALFWorld (TextWorld). No es un modelo de proposito general: es un checkpoint intermedio de un entrenamiento supervisado (SFT) diseñado especificamente para actuar como agente textual en entornos interactivos, donde el modelo debe encadenar comandos de navegacion, manipulacion de objetos y transformacion de estados hasta completar una instruccion de alto nivel.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 parametros segun los pesos en safetensors) y se entrena con LlamaFactory en modo full fine-tune, sin congelar capas, con bf16, AdamW 8-bit paginado y una longitud maxima de 4.096 tokens. El nombre codifica el procedimiento experimental completo: benchmark alfworld, ARM MemoSim-r2, batch efectivo de 16 filas por paso, una unica etapa ILSR (expertos + reflexiones mezclados) y un snapshot en el paso 1.000 de un schedule de 5.304 pasos.

Su relevancia es acotada pero clara para investigadores de agentes: documenta una receta reproducible de destilacion de reflexiones generadas por un modelo mayor (Qwen3.8-27B-FP8) sobre las alternativas del propio modelo base, filtradas con el propio Llama-3.2-3B, y publica un resultado de exito del 76,6% en 128 episodios del split seen de ALFWorld. Es, por tanto, un artefacto de investigacion mas que un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16/fp32) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | 1 etapa ILSR, paso 1.000 de 5.304 (0,38 epocas) |
| Datos de entrenamiento | 42.421 filas (21.335 expertas + 21.086 reflexiones) |
| Tamano del repo | 7,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales. El ajuste es full fine-tune, es decir, se actualizan todos los parametros, no solo adaptadores. El entrenamiento se realizo con LlamaFactory en precision bf16, optimizador paged AdamW 8-bit, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, semilla 0 y longitud maxima de 4.096 tokens. Un paso equivale a una actualizacion del optimizador sobre 16 filas efectivas.

El dataset de la etapa ILSR combina dos fuentes mezcladas y barajadas: 21.335 filas expertas liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.086 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim-r2, filtradas posteriormente con el modelo base (criterios D-108 y D-128). La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de datos: se destila razonamiento reflexivo de un modelo mayor sobre trayectorias alternativas del modelo pequeno, simulando sus consecuencias antes de incorporarlas al SFT. El checkpoint publicado corresponde al paso 1.000 de 5.304, equivalente a 0,38 epocas sobre las 42.421 filas, por lo que el entrenamiento no esta finalizado.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Ejecucion de tareas de hogar en ALFWorld: navegacion entre habitaciones, localizacion de objetos, manipulacion (tomar, dejar, abrir, encender) y transformacion de estados (limpiar, enfriar, calentar).
- Razonamiento multi-paso en entornos interactivos con observaciones textuales y recompensa escasa.
- Generacion de comandos de accion en el formato del entorno TextWorld/ALFWorld.
- Capacidad de reflexion aprendida por destilacion: el modelo ha visto trayectorias alternativas y sus resultados simulados, lo que puede favorecer la autocorreccion dentro del episodio.
- Soporte de tool calling / function calling: no documentado de forma especifica para este checkpoint; heredado parcialmente del modelo base.
- Capacidades multilingues: no documentadas; el modelo base esta orientado principalmente al ingles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en agentes textuales: usar el checkpoint como linea base reproducible en ALFWorld para comparar tecnicas de destilacion de reflexiones o de simulacion de consecuencias (MemoSim). El resultado publicado de 76,6% de exito facilita la comparacion.
- Evaluacion de recetas de SFT con LlamaFactory: el nombre del modelo documenta batch, learning rate implicito, etapa y numero de pasos, lo que permite replicar el experimento con precision y estudiar el efecto del checkpoint intermedio frente al final.
- Generacion de datos sinteticos de reflexion: el pipeline descrito (Qwen3.8-27B-FP8 generando reflexiones sobre alternativas del modelo pequeno, filtradas por el propio modelo) se puede reutilizar para otros entornos con recompensa escasa.
- Estudio de currículos de datos mixtos experto + reflexion: comparar el 76,6% con variantes sin reflexiones (nomem) o con distintas proporciones ayuda a medir el valor real de la destilacion reflexiva.
- Prototipado de agentes de hogar simulado: integrable en pipelines de evaluacion de agentes (por ejemplo, verl-agent) para validar infraestructura antes de escalar a modelos mayores.
- Analisis de calibracion y alucinacion en agentes: al ser un modelo de 3B, sirve para estudiar como el tamano afecta a la adherencia al estado del entorno y a la tasa de acciones invalidas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 76,6 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en update 1.000 de 5.304 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento es la tasa de exito en ALFWorld.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits (si se generan pesos GGUF/AWQ a partir del checkpoint), alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes a gran escala; RTX 4090, RTX 3090 o L40S para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB si se cuantiza. En GPUs de 6 GB solo con cuantizacion de 4 bits agresiva.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama si se convierten los pesos a GGUF; transformers con LlamaFactory para evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B MemoSim-r2) | 3,6B | 4.096 | 76,6% | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | no disponible | llama3.2 | Hugging Face, ampliamente usado |
| Modelos agenticos de 7B-8B afinados para ALFWorld | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa cuantitativa con alternativas no es posible con la informacion disponible: no se aportan resultados de otros modelos bajo el mismo protocolo de evaluacion (128 episodios, seeds 1000+, 50 pasos, temperatura 0,4). Cualquier comparacion directa con el modelo base requeriria ejecutar esa misma evaluacion.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.304 (0,38 epocas), no al modelo final del schedule; el rendimiento puede mejorar o degradarse en pasos posteriores.
- Especializacion estrecha: el ajuste esta orientado a ALFWorld; su comportamiento fuera de ese entorno o en conversacion general no esta validado y puede degradarse respecto al modelo base.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos de Llama-3.2-3B-Instruct, que no se han auditado en este checkpoint.
- Riesgo de alucinacion: alto en el contexto de agentes, ya que el modelo puede inventar objetos, ubicaciones o acciones no presentes en el estado del entorno; el 76,6% de exito implica un 23,4% de episodios fallidos.
- Limitacion de contexto: 4.096 tokens de entrenamiento, insuficiente para episodios largos o historiales extensos sin truncado.
- Idiomas: no documentados; probablemente limitado al ingles por el dataset de ALFWorld y el modelo base.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con obligaciones de atribucion y restricciones de uso (por ejemplo, prohibicion de usos ilicitos y requisitos de nombrado); conviene revisar el texto completo antes de desplegar.
- Procedencia: el autor no incluye informacion sobre evaluacion de seguridad, red teaming ni auditoria de los datos sinteticos generados por Qwen3.8-27B-FP8.
- Reproducibilidad: el dataset de reflexiones no se publica como artefacto independiente en la informacion disponible, lo que dificulta replicar exactamente el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.1000.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (entorno y benchmark): https://github.com/alfworld/alfworld
- verl-agent (infraestructura de evaluacion citada): https://github.com/volcengine/verl
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
