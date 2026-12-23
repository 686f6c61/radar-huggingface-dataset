# Sentovara/Sentinel-3Bv5

## Resumen

Sentinel-3Bv5 es un modelo de lenguaje de 3.075 millones de parametros especializado en uso de herramientas (tool calling) y function calling, desarrollado por Sentovara. Se trata de un fine-tuning de Sentinel-3Bv4.1, que a su vez parte de SmolLM3-3B de Hugging Face, orientado a que el modelo seleccione la herramienta correcta, arrastre los resultados a pasos posteriores y solicite informacion cuando falta algun dato.

El modelo esta disenado para ejecutarse en portatiles y entornos con recursos limitados, manteniendo capacidades de conversacion multi-turno y llamadas a funciones. Su relevancia actual radica en la combinacion de tamano reducido (3B) con un enfoque especifico en agentes y tool use, un area donde los modelos pequenos suelen degradarse rapidamente en conversaciones largas.

La ficha se basa en la informacion publicada en Hugging Face; muchos datos tecnicos (contexto, cuantizacion, arquitectura detallada) no estan disponibles en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base SmolLM3-3B, segun tags del repositorio) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe version GGUF enlazada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer de 3B parametros construido sobre SmolLM3-3B de Hugging Face, afinado primero como Sentinel-3Bv4.1 y posteriormente como Sentinel-3Bv5. No se dispone de detalles publicados sobre numero de capas, dimensiones de atencion ni longitud de contexto en la informacion proporcionada.

El entrenamiento combina conversaciones simuladas de uso de herramientas generadas por Sentovara, con Qwen4-35B-A3B como modelo profesor, junto con ejemplos seleccionados y adaptados de varios datasets publicos de function calling: xLAM 60k (Salesforce), ToolACE, Funcdex-MT (Prem Research), Hermes (Nous Research) y Glaive v2. No se indica si se aplicaron tecnicas de RLHF o DPO. El modelo emplea etiquetas think (modo de razonamiento) que pueden desactivarse mediante el prefijo `/no_think`, tal como se muestra en los ejemplos de la model card.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: seleccion de herramientas, generacion de argumentos y encadenamiento de resultados entre pasos.
- Conversaciones multi-turno con contexto de herramientas.
- Modo de razonamiento con etiquetas think, desactivable con `/no_think`.
- Capacidad de abstenerse de llamar a herramientas cuando no son relevantes (irrelevance handling).
- Capacidad de solicitar informacion cuando falta un detalle necesario.
- Soporte de agentes y razonamiento multi-paso orientado a herramientas.
- Capacidades multilingues: no disponible (solo ingles declarado).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Atencion al cliente automatizada con acceso a APIs: el modelo puede gestionar conversaciones multi-turno donde el usuario pregunta por el estado de un pedido, una reserva o un ticket, invocando las herramientas adecuadas y manteniendo el contexto entre turnos.
- Agentes de automatizacion de tareas internas: integracion en pipelines que consultan bases de datos, calendarios o sistemas de ticketing, encadenando llamadas a funciones a partir de instrucciones en lenguaje natural.
- Asistentes de escritorio o portatil con ejecucion local: al ser un modelo de 3B, puede desplegarse en equipos personales para tareas de asistencia con herramientas sin depender de la nube.
- Prototipado rapido de agentes: util para desarrolladores que quieren validar disenos de agentes y esquemas de herramientas antes de escalar a modelos mayores.
- Enrutamiento de peticiones a herramientas en aplicaciones RAG o de busqueda: el modelo decide que funcion invocar y con que parametros a partir de la consulta del usuario.
- Automatizacion de consultas estructuradas: por ejemplo, consultar fechas de finalizacion de trabajos, estados de proyectos o registros internos mediante llamadas a funciones con parametros extraidos del texto.
- Evaluacion y benchmarking de pipelines de tool calling: al estar especializado en BFCL, sirve como referencia ligera para comparar implementaciones de function calling.

## Benchmarks y rendimiento

Resultados declarados por el autor (autoevaluacion Sentovara, no verificados de forma independiente) sobre BFCL v4:

| Benchmark BFCL v4 | Tests | v4.1 | V5 (dos ejecuciones) |
|---|---:|---:|---:|
| Multi-turn conversations | 800 | 192 | 213 / 219 |
| Live tool calls | 1.351 | 885 | 911 / 904 |
| Standard tool calls | 1.150 | 967 | 980 / 983 |
| Leaves tools alone, live | 884 | 725 | 724 / 725 |
| Leaves tools alone, standard | 240 | 186 | 189 / 189 |
| Calls when it should, live | 16 | 11 | 12 / 12 |
| Total | 4.441 | 2.966 | 3.029 / 3.032 |

Metricas declaradas en el model-index:

| Metrica | Valor (%) |
|---|---:|
| BFCL v4, Multi-turn accuracy | 26,62 |
| BFCL v4, Live AST accuracy | 66,91 |
| BFCL v4, Non-live AST accuracy | 82,58 |
| BFCL v4, Live irrelevance accuracy | 81,90 |
| BFCL v4, Non-live irrelevance accuracy | 78,75 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.075 millones de parametros, en precision completa (fp16/bf16) rondaria los 6 GB de pesos, y en cuantizacion de 4 bits alrededor de 2 GB, aunque estos calculos no estan confirmados en la model card.
- GPU recomendadas: no disponible. Por tamano, es plausible su ejecucion en GPUs consumer como RTX 3060, RTX 4060 o superiores, pero no hay datos oficiales.
- Cabe en GPU consumer: si, segun el propio autor el modelo esta pensado para ejecutarse en un portatil; existe version GGUF para ello.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), llama.cpp/Ollama mediante la version GGUF enlazada; vLLM y TGI no estan confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales en la informacion proporcionada. Como referencias de la misma categoria (modelos pequenos orientados a tool calling) podrian considerarse SmolLM3-3B (modelo base) o modelos de la familia Hermes/Glaive de tamano similar, pero no hay resultados comparativos publicados en la model card para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-3Bv5 | 3,075 B | no disponible | Tool calling / agentes | Apache 2.0 | Hugging Face |
| SmolLM3-3B (base) | ~3 B | no disponible | Uso general | no disponible en la informacion | Hugging Face |
| Alternativas de tool calling de ~3B | no disponible | no disponible | Tool calling | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que las conversaciones largas son la parte mas dificil del modelo y recomienda verificar cada llamada antes de que la aplicacion la ejecute.
- El rendimiento en multi-turno es bajo en terminos absolutos (26,62 % de precision declarada en BFCL v4 Multi-turn), lo que limita su uso en flujos conversacionales largos sin supervision.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion en argumentos de herramientas y en la seleccion de funciones, especialmente en dominios no cubiertos por los datos de entrenamiento.
- Los benchmarks son autoevaluaciones del autor, no verificadas de forma independiente.
- Existe una version GGUF separada; conviene revisar su licencia y calidad de cuantizacion antes de usarla en produccion.
- No hay informacion publicada sobre sesgos, longitud de contexto efectiva ni comportamiento en dominios sensibles.
- Aunque la licencia es Apache 2.0, los datasets de entrenamiento tienen licencias propias (por ejemplo, xLAM 60k bajo CC BY 4.0) que conviene revisar si se redistribuye el modelo o se usa comercialmente.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Sentinel-3Bv5
- Version GGUF: https://huggingface.co/Sentovara/Sentinel-3Bv5-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-3Bv4.1
- SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- BFCL leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- Dataset xLAM 60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset Funcdex-MT: https://huggingface.co/datasets/prem-research/Funcdex-MT-Function-Calling
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset propio: https://huggingface.co/datasets/Sentovara/tool-worlds-v1
