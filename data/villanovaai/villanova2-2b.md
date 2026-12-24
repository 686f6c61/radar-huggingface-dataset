# VillanovaAI/Villanova2-2B

## Resumen
Villanova2-2B es un modelo de lenguaje denso de 2.411 millones de parametros, ajustado por instrucciones, desarrollado por Villanova.AI. Forma parte de la familia Villanova2 y esta construido sobre el modelo base Villanova2-2B-Base, preentrenado desde cero con 4,7 billones de tokens. Su propuesta principal es ofrecer un modelo pequeno, abierto en pesos y datos, orientado al mercado europeo y con soporte para ingles, italiano, aleman, espanol y frances.

Arquitectonicamente es un Transformer decoder-only de estilo Qwen3 con 22 capas, tamano oculto de 2.560, atencion GQA (20 cabezas de consulta, 4 grupos KV, dimension de cabeza 128) y una ventana de contexto de 131.072 tokens. Incorpora dos modos de operacion seleccionables mediante la plantilla de chat: razonamiento desactivado y razonamiento activado, ademas de soporte de tool calling con llamadas emitidas como bloques estructurados.

Su relevancia radica en la combinacion de licencia Apache 2.0, transparencia documental sobre los datos de entrenamiento (sin salidas de modelos propietarios) y un tamano que permite inferencia en una unica GPU de consumo. El autor afirma que, entre 18 modelos ajustados por instrucciones de 0,5B a 5B evaluados con el mismo harness, ocupa el primer puesto entre los 6 modelos de la UE y entre los 7 modelos abiertos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, backbone estilo Qwen3 |
| Parametros totales | 2.411.190.272 (2,411B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF (version separada Villanova2-2B-GGUF, p. ej. Q8_0); otros formatos no disponibles |
| Idiomas soportados | Ingles, italiano, aleman, espanol, frances (soporte parcial fuera de estos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio cuantizado |

Datos adicionales: 22 capas, tamano oculto 2.560, atencion GQA con 20 cabezas de consulta, 4 grupos KV y dimension de cabeza 128. En BF16 los pesos ocupan aproximadamente 4,5 GiB y la cache KV consume 44 KiB por token. El repositorio principal ocupa 10,3 GB. Tamano del modelo base: no disponible en la informacion proporcionada.

## Arquitectura y entrenamiento
Villanova2-2B es un Transformer decoder-only denso con un backbone de estilo Qwen3. La atencion utiliza GQA (Grouped Query Attention) con 20 cabezas de consulta agrupadas en 4 grupos KV y dimension de cabeza 128, lo que reduce el coste de la cache KV respecto a atencion multi-cabeza completa. El modelo se deriva del checkpoint base Villanova2-2B-Base, preentrenado desde cero sobre 4,7 billones de tokens.

El entrenamiento de ajuste por instrucciones introduce dos modos de operacion controlados por la plantilla de chat: razonamiento activado (el modelo emite un bloque de razonamiento con etiquetas think antes de la respuesta y la plantilla elimina el razonamiento de turnos anteriores del contexto) y razonamiento desactivado. Tambien se incluye soporte de tool calling: las herramientas se declaran en el turno de sistema como JSON y el modelo emite llamadas en bloques `<tool_call>` con resultados devueltos en bloques `<tool_response>`. El autor declara transparencia completa sobre los datos: cada fuente esta documentada y sujeta a sus propios terminos, sin salidas de modelos propietarios en el conjunto de entrenamiento. No se detallan en la informacion disponible el uso concreto de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de contexto de 131.072 tokens.
- Modo de razonamiento activado y desactivado, seleccionable mediante la plantilla de chat (parametro `enable_thinking` o marcadores en el mensaje de sistema).
- Tool calling y function calling: declaracion de herramientas en el turno de sistema y emision estructurada de llamadas.
- Salida estructurada y formateada orientada a seguir instrucciones.
- Aritmetica paso a paso y matematicas de nivel escolar.
- Traduccion entre ingles e italiano, aleman, espanol y frances.
- Capacidades multilingues en los cinco idiomas principales (soporte parcial fuera de ellos).
- Punto de partida para ajuste fino orientado a tareas especificas.

## Casos de uso
- Asistentes en dispositivo con baja latencia: con 2,411B de parametros y pesos de ~4,5 GiB en BF16, el modelo cabe en una GPU de consumo y puede ejecutarse en local para asistentes en ingles, italiano, aleman, espanol o frances sin depender de la nube.
- Atencion al cliente automatizada multilingue: la ventana de 131.072 tokens permite mantener conversaciones largas con historial extenso, y el soporte de cinco idiomas cubre consultas en los principales mercados europeos.
- Agentes y automatizacion con tool calling: las llamadas emitidas en bloques `<tool_call>` permiten integrar el modelo en pipelines que consulten APIs externas (clima, calendario, bases de datos) con presupuesto de computo reducido.
- Generacion de salida estructurada: el modelo puede producir respuestas en formatos definidos para extraccion de datos, clasificacion o rellenado de plantillas en flujos de back-office.
- Traduccion automatica asistida: traduccion entre ingles e italiano, aleman, espanol y frances como componente de pipelines de localizacion o preprocesado multilingue.
- Educacion y tutoria de matematicas basicas: resolucion de problemas aritmeticos paso a paso con el modo de razonamiento activado, util en aplicaciones educativas de bajo coste.
- Investigacion auditable: al ser abierto en pesos y datos, con documentacion por fuente y sin salidas de modelos propietarios, sirve como base para estudios de reproducibilidad y analisis de sesgos.
- Ajuste fino para dominios verticales: el checkpoint sirve como punto de partida para fine-tuning en tareas especificas con requisitos de privacidad o residencia de datos en la UE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que, entre 18 modelos ajustados por instrucciones de 0,5B a 5B evaluados con el mismo harness y configuracion, Villanova2-2B queda primero entre los 6 modelos de la UE y entre los 7 modelos abiertos, pero no se proporcionan cifras numericas de benchmarks concretos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 4,5 GiB para los pesos; la cache KV consume 44 KiB por token, por lo que una conversacion larga anade memoria proporcionalmente.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto moderado en BF16; para contextos cercanos a los 131.072 tokens se requiere mas VRAM por la cache KV.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, especialmente con cuantizacion GGUF.
- Opciones de despliegue: transformers (BF16), vLLM (`vllm serve VillanovaAI/Villanova2-2B --max-model-len 131072`), llama.cpp con la version GGUF (`VillanovaAI/Villanova2-2B-GGUF`, p. ej. Q8_0), y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos numericos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencias de la misma familia y categoria se pueden citar:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Villanova2-2B | 2,411B (denso) | 131.072 | Apache 2.0 | Objeto de esta ficha; ajuste por instrucciones |
| Villanova2-2B-Base | no disponible | no disponible | no disponible | Modelo base preentrenado con 4,7T tokens |
| Villanova2-15B-A3B | 15,5B totales / 3,9B activos | no disponible | no disponible | Version MoE dispersa de la familia; ajuste por instrucciones |
| Villanova2-15B-A3B-Base | 15,5B totales / 3,9B activos | no disponible | no disponible | Base MoE de la familia |

La comparacion con modelos de otros desarrolladores del mismo rango (0,5B-5B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos abiertos diversos, son previsibles sesgos heredados de las fuentes.
- Riesgo de alucinacion: el autor advierte explicitamente que no es adecuado para respuestas factuales sin recuperacion cuando los errores son costosos.
- Limitaciones de idioma: soporte garantizado solo para ingles, italiano, aleman, espanol y frances; fuera de estos idiomas la calidad no esta garantizada.
- Limitaciones de codigo: no es adecuado para generacion de codigo mas alla de funciones cortas y testeables.
- Aplicaciones criticas: no debe usarse en decisiones de alto riesgo o de seguridad sin revision humana.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento estan sujetos a los terminos de cada fuente, por lo que conviene revisar la documentacion de datos antes de despliegues comerciales.
- Contexto: aunque la ventana es de 131.072 tokens, la cache KV crece 44 KiB por token, lo que puede agotar la VRAM en GPU de consumo con contextos muy largos.
- Modo de razonamiento: la plantilla de chat arranca en modo razonamiento activado; en despliegues OpenAI-compatibles debe pasarse `chat_template_kwargs` con `enable_thinking: false` si se desea el modo evaluado en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-2B
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-2B-Base
- Version cuantizada GGUF: https://huggingface.co/VillanovaAI/Villanova2-2B-GGUF
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.35911
- Articulos referenciados en tags: https://arxiv.org/abs/2610.22086 y https://arxiv.org/abs/2610.37058
- Villanova2-15B-A3B-Base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
- Villanova2-15B-A3B: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
