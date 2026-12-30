# Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen3-4B-Thinking-2507, desarrollado originalmente por el equipo Qwen de Alibaba. Esta release, publicada por Xylolabs el 7 de diciembre de 2026, esta disenada para ejecutarse en Apple Silicon mediante la librería mlx-lm, lo que permite desplegar un modelo de razonamiento de 4.000 millones de parametros en hardware de consumo con memoria unificada. El reprsitorio ocupa 2,1 GB, con pesos cuantizados que rondan los 2,06 GB, lo que facilita su carga en equipos con 8 GB de RAM unificada o superiores.

El modelo base es un transformer causal de 36 capas con atencion GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. Su caracteristica principal es que opera exclusivamente en modo de razonamiento extendido: la plantilla de chat incluye por defecto las etiquetas think, de modo que el modelo genera cadenas de pensamiento largas antes de responder. Esta version 2507 mejora respecto a la anterior en tareas de razonamiento logico, matematicas, ciencia, codigo y uso de herramientas, con especial enfasis en contextos largos de hasta 256K tokens.

La relevancia de esta ficha radica en que ofrece una alternativa ligera para ejecutar localmente un modelo de razonamiento con capacidades de agente y contexto masivo en Macs y otros dispositivos Apple, manteniendo la licencia Apache 2.0 del modelo original y un equilibrio razonable entre compresion (3 bits) y fidelidad (87,28% de top-1 en WikiText-2 frente al BF16 de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion GQA (32 cabezas Q, 8 cabezas KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantizacion | 3 bits (MLX), con variantes de 4 y 8 bits del mismo autor |
| Idiomas soportados | No disponibles en la model card (el modelo base reporta evaluaciones multilingues como MultiIF, MMLU-ProX, INCLUDE y PolyMATH) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal estandar con 36 capas y atencion de grupo de consulta (GQA), con 32 cabezas de consulta y 8 de clave-valor. Cuenta con 4.000 millones de parametros totales, de los cuales 3.600 millones son no-embedding. La ventana de contexto nativa es de 262.144 tokens, lo que permite procesar documentos extensos y conversaciones multi-turno largas sin truncamiento.

El entrenamiento del modelo base Qwen3-4B-Thinking-2507 comprendio fases de preentrenamiento y postentrenamiento. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas concretas como RLHF o DPO. La model card del modelo base indica que esta version 2507 mejora la capacidad de razonamiento del Qwen3-4B original en tareas logicas, matematicas, cientificas, de codigo y de benchmarks academicos, asi como en seguimiento de instrucciones, uso de herramientas, generacion de texto y alineacion con preferencias humanas. Tambien se ha reforzado la comprension de contextos largos de 256K tokens. Esta cuantizacion concreta realiza la conversion y cuantizacion a 3 bits con MLX, midiendo la fidelidad frente a la referencia BF16 mediante divergencia KL y coincidencia top-1 en WikiText-2, chats y datos held-out.

## Capacidades

- Razonamiento logico y matematico avanzado, con cadenas de pensamiento extensas (modo thinking obligatorio).
- Generacion de codigo y resolucion de problemas de programacion competitiva.
- Conocimiento cientifico y academico evaluado en benchmarks como GPQA y SuperGPQA.
- Seguimiento de instrucciones y alineacion con preferencias humanas (IFEval, Arena-Hard, WritingBench).
- Uso de herramientas y function calling (BFCL-v3, TAU1 y TAU2).
- Capacidades de agente y razonamiento multi-paso.
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues evaluadas en MultiIF, MMLU-ProX, INCLUDE y PolyMATH.
- Generacion de texto creativo y escritura estructurada.
- Modo de razonamiento obligatorio: la plantilla de chat incluye etiquetas think por defecto.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo puede resolver problemas de competicion (AIME25, HMMT25) y cuestiones cientificas de nivel avanzado (GPQA), utilisable en herramientas educativas o de apoyo a investigadores que necesiten pasos intermedios verificables.
- Generacion y revision de codigo en local: con soporte de tool calling y evaluaciones en LiveCodeBench v6 y CFEval, puede integrarse en editores o pipelines de CI/CD para sugerir parches, explicar errores y generar pruebas unitarias sin salir del equipo Apple.
- Agentes autonomos con uso de herramientas: las puntuaciones en BFCL-v3 (71,2) y TAU2-Retail (53,5) lo hacen adecuado para prototipos de agentes que consultan APIs, bases de datos o servicios externos en flujos multi-paso.
- Analisis de documentos extensos: gracias a su ventana de 262.144 tokens, puede procesar contratos, informes tecnicos o articulos cientificos completos en una sola pasada, extrayendo conclusiones razonadas.
- Atencion al cliente automatizada: puede gestionar conversaciones multi-turno con contexto largo y razonamiento sobre politicas de empresa, util en entornos donde la privacidad exige ejecucion local.
- Escritura tecnica y creativa: las evaluaciones en WritingBench (83,3) y Creative Writing v3 (75,6) lo hacen util para redaccion de documentacion, articulos o narrativa con estructura compleja.
- Prototipado de investigación en IA: al ejecutarse en Apple Silicon con MLX, sirve para experimentos de razonamiento, evaluacion de prompt engineering y estudio de cadenas de pensamiento sin depender de la nube.

## Benchmarks y rendimiento

Los datos de benchmarks del modelo base Qwen3-4B-Thinking-2507 publicados en la model card son los siguientes (comparados con Qwen3-30B-A3B Thinking y Qwen3-4B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Fidelidad de la cuantizacion frente al BF16 de referencia (datos del autor de la cuantizacion):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,06 GB | 0,101756 | 87,28% | 0,104437 | 87,78% | 0,087469 | 86,24% |
| Xylolabs MLX 4-bit | 2,32 GB | 0,055407 | 88,86% | 0,061059 | 89,20% | 0,067007 | 87,63% |
| Xylolabs MLX 8-bit | 4,27 GB | 0,001442 | 98,27% | 0,002618 | 98,65% | 0,001809 | 97,86% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero de pesos ocupa 2,06 GB; en Apple Silicon con memoria unificada se recomienda un minimo de 6-8 GB de RAM unificada para cargar el modelo y el contexto. No se dispone de mediciones de consumo de memoria en tiempo de ejecucion para esta cuantizacion concreta.
- GPU recomendadas: MLX esta disenado para chips Apple (familia M1, M2, M3 y M4). No es directamente compatible con GPU NVIDIA/AMD al no ser GGUF ni CUDA.
- Compatibilidad con GPU de consumo: si cabe en Mac con memoria unificada de 8 GB o superior. En GPUs NVIDIA de consumo requeriria conversion a otro formato (no incluida en esta release).
- Opciones de despliegue: mlx-lm (libreria oficial para cargar y ejecutar modelos MLX en Apple Silicon). Para otros ecosistemas (llama.cpp, Ollama, vLLM, TGI) no se proporcionan pesos en este repositorio; seria necesario buscar formatos alternativos del mismo modelo base.
- Latencia y throughput: no disponible. No se han publicado mediciones de tokens por segundo ni latencia para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Rendimiento destacado |
|---|---:|---:|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-MLX-3bit | 4,0B | 262.144 | 3 bits (MLX) | Apache 2.0 | MLX safetensors | 87,28% top-1 en WikiText-2; AIME25 81,3 en el base |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | 4 bits (MLX) | Apache 2.0 | MLX safetensors | 88,86% top-1; 2,32 GB |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | 8 bits (MLX) | Apache 2.0 | MLX safetensors | 98,27% top-1; 4,27 GB |
| Qwen3-4B Thinking (base original) | 4,0B | no disponible en la informacion proporcionada | BF16 | Apache 2.0 | safetensors | AIME25 65,6; GPQA 55,9 |
| Qwen3-4B-Thinking-2507 (base original) | 4,0B | 262.144 | BF16 | Apache 2.0 | safetensors | AIME25 81,3; GPQA 65,8 |

El modelo base compite con alternativas de su misma franja como Qwen3-30B-A3B Thinking (MoE de 30B con 3B activos), que obtiene mejores resultados en conocimiento general y codigo pero requiere mucho mas hardware. Esta cuantizacion de 3 bits sacrifica aproximadamente 1-2 puntos de top-1 frente a la version 4-bit y alrededor de 11 puntos frente a la 8-bit, a cambio de reducir el tamano a 2,06 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, aunque al tratarse de un modelo entrenado con datos web es probable que herede sesgos sociales y culturales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion incorrecta, especialmente en tareas fuera de su dominio de entrenamiento. El modo thinking obligatorio incrementa la longitud de las respuestas pero no elimina las alucinaciones.
- Limitaciones de contexto e idioma: aunque nominalmente soporta 262.144 tokens, el rendimiento en contextos muy largos no ha sido verificado de forma independiente en esta cuantizacion. La model card del modelo base no lista los idiomas concretos soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, siempre que se conserve el aviso de licencia y la atribucion. No se identifican restricciones adicionales en la informacion disponible.
- Caveat de produccion: la cuantizacion de 3 bits introduce una perdida apreciable de fidelidad (KL de 0,10 en WikiText-2 frente a 0,001 del 8-bit), por lo que se desaconseja para tareas que requieran precision numerica o de codigo critico; el autor indica explicitamente que es "for memory-limited use". La ejecucion via MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni CUDA en este repositorio.
- El modelo solo opera en modo thinking: no admite respuestas directas sin cadena de razonamiento, lo que aumenta el coste en tokens de salida.
- La model card advierte que la plantilla de chat incluye las etiquetas think por defecto, por lo que la salida puede contener solo la etiqueta de cierre sin apertura explicita.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper (arXiv): https://arxiv.org/abs/2505.09388
