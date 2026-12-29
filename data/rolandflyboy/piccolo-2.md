# RolandFlyBoy/Piccolo-2

## Resumen

Piccolo-2 es un modelo de lenguaje de tipo decoder denso basado en la arquitectura Qwen3, desarrollado por Roland Selmer (usuario RolandFlyBoy en Hugging Face). Con 251,7 millones de parametros, un contexto de 4.096 tokens y un vocabulario de 49.152 tokens, esta disenado como un modelo pequeno de chat orientado a conversacion y llamada a herramientas (tool calling) en ingles.

Su relevancia actual reside en que demuestra que un modelo de ~250M de parametros puede entrenarse con un pipeline completo de preentrenamiento, ajuste supervisado, destilacion on-policy y aprendizaje por refuerzo, y exportarse tanto en safetensors como en GGUF (con una cuantizacion Q8_0 de 269 MB cuya perplejidad solo empeora un +0,21% frente a la precision completa). Esto lo hace desplegable en portatiles, Raspberry Pi o entornos sin GPU.

La model card enfatiza que el modelo es mas competente llamando a herramientas y reformulando sus resultados que conociendo hechos: recomienda ofrecerle herramientas (busqueda web, calculadora) para cualquier dato que deba ser exacto, en lugar de confiar en su memoria parametrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (decoder denso, transformer) |
| Parametros totales | 251.694.080 (~252M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits, 269 MB, +0,21% ±0,08% de perplejidad vs precision completa); GGUF F16 (505 MB); safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (F16 y Q8_0) |

Detalles arquitectonicos adicionales:

| Parametro | Valor |
|---|---|
| Capas | 16 |
| Dimension oculta (hidden size) | 1.024 |
| Cabezas de atencion | 16 (8 key-value) |
| Vocabulario | 49.152 tokens |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer denso de la familia Qwen3, con 16 capas, dimension oculta de 1.024 y atencion con 16 cabezas de consulta y 8 de key-value (GQA), lo que reduce la memoria de la cache KV. El vocabulario de 49.152 tokens es coherente con la tokenizacion de Qwen y permite reutilizar tooling existente del ecosistema (plantillas de chat Qwen3, parseo de llamadas a herramientas en servidores llama.cpp con `--jinja`).

El entrenamiento se estructura en cuatro etapas: preentrenamiento sobre 25.000 millones de tokens; ajuste supervisado (SFT) con 551 millones de tokens de respuesta por pasada; destilacion on-policy durante 100 pasos; y aprendizaje por refuerzo durante 200 pasos. Los datos de SFT provienen de smol-smoltalk (Apache 2.0), Hermes function calling y su variante Glaive (Apache 2.0), ToolACE (Apache 2.0) y When2Call (CC-BY 4.0), lo que explica el enfasis en tool calling y en decidir cuando llamar a una herramienta. El corpus de preentrenamiento incluye datos web educativos (FineWeb-Edu, ODC-BY) y texto web reescrito en formato pregunta-respuesta (FinePhrase, la licencia aparece truncada en la model card).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat incluida en el tokenizer y en los GGUF.
- Tool calling en formato de Qwen3: las herramientas se pasan en el turno de sistema y las llamadas se devuelven como JSON entre las etiquetas `tool_call`, con el resultado devuelto como mensaje de rol `tool`.
- Llamada al calculo exacto mediante la herramienta `calculate` para sumas, porcentajes y conversiones, en lugar de calcular en el propio modelo.
- Busqueda de informacion actual mediante la herramienta `web_search`.
- Orientacion a agentes de un paso por llamada: el autor reporta que un runner parseo sus llamadas a una calculadora y a sus propias herramientas y que la respuesta final utilizo el resultado de la calculadora.
- Conocimiento factual limitado: el autor indica explicitamente que es mejor llamando a herramientas que recordando hechos.
- No se documentan capacidades de vision, audio, modo de razonamiento visible ni codigo especializado mas alla del SFT generalista.

## Casos de uso

- Asistente de chat local en dispositivos sin GPU: con 269 MB en Q8_0, el modelo cabe en portatiles, routers o Raspberry Pi y puede servir como chatbot de ingles con contexto de 4.096 tokens para conversaciones moderadas.
- Calculadora conversacional con herramienta `calculate`: integracion en interfaces de voz o chat para resolver operaciones aritmeticas exactas delegando en una calculadora externa, evitando que el modelo improvise numeros.
- Asistente con busqueda web para datos actuales: la herramienta `web_search` cubre preguntas sobre eventos recientes que un modelo de 250M no puede conocer; el patron recomendado es preguntar, llamar a la herramienta y resumir los extractos.
- Prototipado de pipelines de agentes y evaluacion de tool calling: como modelo diminuto permite iterar sobre esquemas de herramientas, plantillas de chat y parsers Qwen3 en segundos y sin coste de GPU.
- Filtro previo o router en cascada: un modelo de 250M puede clasificar intenciones y decidir si se requiere una herramienta o un modelo mayor, reduciendo el coste de llamadas a modelos superiores.
- Aplicaciones educativas de ingles: generacion de respuestas cortas con la plantilla de chat Qwen3 para ejercicios de conversacion; adecuado porque la licencia Apache 2.0 permite redistribucion en productos comerciales.
- Inferencia embebida y edge con llama.cpp o MLX: la existencia de GGUF F16 y Q8_0 y el soporte de mlx-lm permiten desplegar el modelo en Apple Silicon o en moviles/servidores embebidos con presupuesto de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un dato cuantitativo de degradacion por cuantizacion: la version Q8_0 presenta una perplejidad de +0,21% ±0,08% frente a la precision completa sobre texto retenido.

## Requisitos de hardware

- VRAM estimada en inferencia: ~505 MB para F16 (solo pesos), ~269 MB para Q8_0; a estos valores hay que sumar la cache KV para 4.096 tokens con 16 capas y 8 cabezas key-value, que es del orden de decenas de MB.
- GPU recomendadas: no hay recomendaciones especificas en la model card; por tamano, el modelo funciona en cualquier GPU con al menos 1 GB de VRAM libre, incluida una RTX 4090 o tarjetas integradas, y tambien en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo, y tambien en CPU y en Apple Silicon.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli -m piccolo-2-Q8_0.gguf -c 4096 -cnv --temp 0.7 --top-p 0.9`), Ollama (via `Modelfile` incluido en el zip), LM Studio, Jan (desde el menu "Use this model" de la pagina de Hugging Face), transformers y mlx-lm en Apple Silicon.
- Parametros de muestreo recomendados: temperatura 0,7 y top-p 0,9 para chat; temperatura 0 para tool calling, para mejorar la fiabilidad de las llamadas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Piccolo-2 | 251,7M | 4.096 | Apache 2.0 | HF (safetensors + GGUF) | Qwen3 denso, tool calling en formato Qwen3, solo ingles |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion |

No se dispone de datos de rendimiento de Piccolo-2 ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se desglosan en la model card; los datos de preentrenamiento incluyen texto web (FineWeb-Edu, FinePhrase), lo que arrastra los sesgos tipicos de corpus web.
- Riesgo de alucinacion: el autor advierte explicitamente que es mejor llamando a herramientas que conociendo hechos; para cualquier dato que deba ser correcto debe ofrecerse una herramienta.
- Tool calling dependiente de la temperatura: con muestreo el autor indica que las llamadas son menos fiables; recomienda temperatura 0 y mantener exactamente los nombres, descripciones y parametros de las herramientas de entrenamiento (`web_search` y `calculate`).
- Herramientas fuera de distribucion: el modelo fue ensenado a llamar a esas dos herramientas concretas; herramientas con otros esquemas o nombres pueden provocar llamadas erroneas.
- Limitacion de contexto: solo 4.096 tokens, y el prompt de sistema y las definiciones de herramientas consumen parte de ese presupuesto.
- Idioma: solo ingles; el rendimiento en castellano u otras lenguas no esta garantizado ni documentado.
- Licencia: Apache 2.0, permisiva para uso comercial; los datos When2Call son CC-BY 4.0, lo que exige atribucion en el uso de sus derivados si aplica a la obra combinada.
- Popularidad y soporte: 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que implica ausencia de comunidad, issues resueltos o verificacion independiente.
- Parametros y contexto modestos: no es adecuado para tareas de razonamiento complejo, generacion de codigo de larga extension ni documentos largos.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/RolandFlyBoy/Piccolo-2
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FinePhrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
