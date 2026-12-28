# turkishai/ufakzeka-2

## Resumen

ufakzeka-2 es un modelo de lenguaje de 1.507 millones de parametros orientado al turco, desarrollado por ufak AI (publicado bajo la organizacion turkishai en Hugging Face) a partir de `Qwen/Qwen3.5-2B-Base`. Conserva la parte textual del modelo base pero sustituye su vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco, seguido de un preentrenamiento continuado sobre 35.000 millones de tokens (aproximadamente el 70 % en turco) y un post-entrenamiento especifico para chat en turco, llamada nativa a herramientas, respuesta fundamentada en texto proporcionado, respuestas habladas breves para uso por voz y matematicas.

El modelo se distribuye en pesos bf16 para `transformers` y deriva de `ufakai/ufakzeka-2-base`, el checkpoint posterior al preentrenamiento continuado. Los archivos GGUF (Q4_K_M y Q3_K_M) se publican por separado en `ufakai/ufakzeka-2-GGUF` y funcionan en CPU, GPU y navegador mediante llama.cpp estandar. Es relevante porque combina un tamano pequeno (1,5 B) con vocabulario y datos de post-entrenamiento especificos de turco, un idioma historicamente infrarrepresentado en modelos abiertos, y porque el autor publica de forma explicita sus puntos debiles medidos en ingles, codigo y seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (etiqueta `qwen3_5_text`), solo texto |
| Parametros totales | 1.507.483.456 (1,51 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF Q4_K_M y Q3_K_M en `ufakai/ufakzeka-2-GGUF` |
| Idiomas soportados | turco (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo GGUF separado) |

## Arquitectura y entrenamiento

ufakzeka-2 parte de `Qwen/Qwen3.5-2B-Base` y mantiene la parte text del modelo base. El cambio principal es el vocabulario: un tokenizador de 65.536 tokens al que se anaden 20.000 tokens nuevos aprendidos a partir de texto turco. Tras esa sustitucion se realizo un preentrenamiento continuado con 35.000 millones de tokens, de los que cerca del 70 % son turcos, usando fuentes como fineweb-2, fineweb-edu, finemath, HPLT3.0, DocHPLT-v3-clean, finepdfs-edu, UltraData-Stack-v3-L2, AcademicDerlem y compilaciones sinteticas del BILGEM-AI.

El post-entrenamiento se orienta a cinco objetivos: chat en turco, llamada nativa a herramientas, respuesta a partir de texto dado (estilo RAG), respuestas habladas cortas para voz y matematicas. Para ello se emplean mezclas de datasets turcos de instrucciones y conversacion (Turkish-SFT-Dataset, Turkce-Atlas-Instruct, Marul-SFT-TR, muri-it, turkish_instructions, everyday-conversations-tur), conjuntos de tool calling especificos de turco (turkish-tool-calling-10k, turkish-function-calling-20k, turkish-tool-calling, turkish-hermes-function-calling, oellm-eu-tooluse-v1, When2Call), datos de razonamiento matematico (OpenMathReasoning, Nemotron-SFT-Math-v4, orca-math-word-problems-200k, gsm8k) y datos agenticos y de codigo (Nemotron-SFT-Agentic-v4, OpenCodeInstruct, Magicoder-OSS-Instruct-75K, tulu-3-sft-mixture, Toucan-1.5M). Tambien hay mezclas de seguridad (Nemotron-SFT-Safety-v2) y alineamiento (tr-alignment-dataset) y datos de RL para seguimiento de instrucciones (Nemotron-RL-instruction_following). Una ultima pasada de entrenamiento redujo la tendencia del modelo a copiar sus respuestas previas cuando el usuario pide continuar, alargar o reescribir un texto.

## Capacidades

- Generacion de texto y chat multi-turno en turco, con ingles como idioma secundario.
- Llamada nativa a herramientas y funciones (function calling), entrenada con varios datasets especificos de turco y de tool use europeo.
- Razonamiento agentico de varios pasos y ejecucion de tareas con herramientas, apoyado por datos de Nemotron-SFT-Agentic-v4 y When2Call.
- Respuesta a partir de un texto proporcionado (extractive / grounded QA), orientada a pipelines RAG.
- Respuestas cortas de estilo hablado, pensadas para interfaces de voz.
- Resolucion de problemas matematicos y aritmeticos, incluidos problemas de enunciado.
- Generacion y asistencia de codigo, aunque el propio autor advierte que su rendimiento en codigo esta por debajo del modelo de referencia.
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con respuestas breves y naturales; su post-entrenamiento en dialogos turcos cotidianos lo hace adecuado para soporte textual en ese idioma.
- Asistente RAG sobre documentacion turca: al haberse entrenado explicitamente para responder a partir de un texto dado, se puede integrar en un pipeline de recuperacion y generacion donde las respuestas deban citar el contexto recuperado.
- Agentes con herramientas en backend turco: su soporte de function calling permite conectarlo a APIs internas (consultas de pedidos, calendarios, busquedas de catalogo) con esquemas de herramientas en turco.
- Ejecucion local en portatil o edge: con cuantizaciones GGUF Q4_K_M y Q3_K_M se puede desplegar en CPU o en GPU de consumo, util para prototipos o entornos sin acceso a la nube.
- Interfaz de voz en turco: su entrenamiento en respuestas habladas cortas lo hace apto como capa de generacion de texto para asistentes conversacionales por voz.
- Tutoria matematica basica: puede resolver y explicar problemas aritmeticos de enunciado, con soporte para preguntas frecuentes en educacion secundaria o refuerzo escolar.
- Preprocesado y clasificacion de texto turco: generacion de resumenes, extraccion de campos y normalizacion de documentos turcos antes de indexarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica de forma cualitativa que el ingles, el codigo y el seguimiento de instrucciones en ingles estan por debajo del modelo de referencia (Qwen3.5-2B instruct sin podar) evaluado con el mismo harness, y que existen evaluaciones propias descritas en la card pero cuyo detalle no se ha incluido en la informacion proporcionada. En particular se menciona el benchmark English GSM8K como ejemplo de punto debil.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, alrededor de 3 GB de pesos mas margen para KV cache y activaciones (tipicamente 4-6 GB segun longitud de contexto). En GGUF Q4_K_M, aproximadamente 1 GB de peso mas overhead; en Q3_K_M, por debajo de 1 GB.
- GPU recomendadas: cualquiera con 6-8 GB o mas en bf16 (RTX 3060, RTX 4070, RTX 4090, L4, A100, H100). Para cuantizado, GPUs de 4 GB o menos son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas en bf16, y en GPUs de gama entrada con cuantizacion Q4_K_M o Q3_K_M.
- Opciones de despliegue: `transformers` (pesos bf16), llama.cpp (GGUF Q4_K_M y Q3_K_M), Ollama (a partir de los GGUF), y otros runners compatibles con Qwen3.5 textual.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque idiomatico | Licencia |
|---|---|---|---|---|
| ufakzeka-2 | 1,51 B | no disponible | Turco primero, ingles secundario | Apache 2.0 |
| Qwen/Qwen3.5-2B-Base (origen) | ~2 B | no disponible | Multilingue general | Qwen (no especificada) |
| ufakai/ufakzeka-2-base | ~1,51 B | no disponible | Turco preentrenado, sin post-entrenamiento | Apache 2.0 |

La model card indica que, en el mismo harness, ufakzeka-2 es inferior al Qwen3.5-2B instruct sin podar en ingles, codigo y seguimiento de instrucciones en ingles. No se han publicado comparaciones numericas con otros modelos turcos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara puntos debiles medidos en ingles, codigo y seguimiento de instrucciones en ingles frente a Qwen3.5-2B instruct.
- Es un modelo de 1,5 B: cabe esperar alucinaciones en preguntas factuales fuera de su ventana de conocimiento y errores en razonamiento complejo.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir una ventana larga sin verificar la configuracion del modelo.
- Capacidad multilingue limitada a turco e ingles: no se garantiza buen comportamiento en castellano ni en otros idiomas.
- Para uso comercial, la licencia Apache 2.0 permita reutilizacion, pero la model card recomienda citar el trabajo original `ufakai/ufakzeka-2` y no la copia redistribuida por Turkish AI.
- Al estar entrenado con datos sinteticos (BILGE-Synthetic-*, EuroMultiSynth) y mezclas de instrucciones, puede reflejar sesgos de esas fuentes y de los prompts sinteticos.
- La model card de la copia redistribuida por Turkish AI no incluye los detalles completos de evaluacion del autor original; conviene consultar el repositorio `ufakai/ufakzeka-2` para las evaluaciones definitivas.
- Al ser un modelo reciente (publicado en diciembre de 2026), puede faltar soporte de herramientas de terceros (plantillas de chat, integraciones de vLLM/TGI) y conviene validar el formato de prompt antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/ufakzeka-2
- Modelo original: https://huggingface.co/ufakai/ufakzeka-2
- Modelo base: https://huggingface.co/ufakai/ufakzeka-2-base
- GGUF: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Paper: https://arxiv.org/abs/2612.39131
- Repositorio de codigo: https://github.com/ufakai/ufakzeka-2
- Demo en navegador: https://sohbet.ufakzeka.com/en
- Pagina del modelo: https://ufakzeka.com/en/ufakzeka-2
- Demostracion interactiva (Turkish AI): https://turkishai-blog.static.hf.space/kartlar/ufakzeka-2.html
- Entrada de blog relacionada: https://turkishai-blog.static.hf.space/posts/turkce-rag-arama.html
- Lista de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de evaluacion: https://huggingface.co/datasets/boun-tabilab/XQuAD-TR
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
