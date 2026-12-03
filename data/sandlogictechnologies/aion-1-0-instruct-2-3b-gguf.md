# SandLogicTechnologies/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion 1.0 Instruct 2.3B es un modelo de lenguaje de instrucciones de 2.288 millones de parametros (2,29B) desarrollado por el Windows Applied Sciences Group de Microsoft. Esta disenado especificamente para IA en dispositivo (on-device), con el objetivo de ofrecer generacion de texto, comprension de documentos, resumen y reescritura sin depender de conectividad cloud. El repositorio que nos ocupa, publicado por SandLogicTechnologies, contiene conversiones cuantizadas en formato GGUF del modelo original en BF16, generadas con llama.cpp.

El modelo emplea una arquitectura Transformer causal de 28 capas con atencion de consulta agrupada (GQA) y un mecanismo de atencion hibrido: 21 capas de atencion de ventana deslizante de 2.048 tokens y 7 capas de atencion completa con RoPE y escalado YaRN. Soporta una ventana de contexto de 32.768 tokens y ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones). Su licencia MIT facilita la adopcion comercial.

La relevancia actual del modelo radica en su equilibrio entre tamano reducido (apto para GPUs de consumo e incluso CPU), contexto largo y soporte de tool calling, lo que lo posiciona como candidato para aplicaciones de agentes locales, procesamiento de documentos y asistentes privados. El repositorio GGUF ofrece cuatro niveles de cuantizacion que van de 1,11 GB a 1,76 GB, cubriendo desde entornos con recursos muy limitados hasta despliegues que priorizan la precision numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA y atencion hibrida (sliding-window + full attention) |
| Parametros totales | 2.288.831.488 (2,29B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ3_M (1,11 GB), IQ4_XS (1,26 GB), IQ4_NL (1,31 GB), Q6_K (1,76 GB); BF16 original 4,27 GB |
| Idiomas soportados | Ingles, aleman, espanol, portugues, italiano, frances, chino, japones |
| Licencia | MIT |
| Formato de pesos | GGUF (repo actual); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es un Transformer causal de 28 capas con un tamano oculto de 2.048. Utiliza Grouped Query Attention con 24 cabezas de consulta y 8 cabezas de clave/valor, lo que reduce el coste de memoria de la cache KV. La innovacion principal es su atencion hibrida: 21 de las 28 capas emplean atencion de ventana deslizante con una ventana de 2.048 tokens, mientras que las 7 restantes aplican atencion completa con Rotary Positional Embeddings y escalado YaRN. Esta combinacion permite manejar contextos largos de 32.768 tokens con un coste computacional menor que la atencion completa en todas las capas, algo especialmente relevante para inferencia en dispositivo.

El entrenamiento parte de los datos utilizados en la generacion anterior de Phi Silica de Microsoft, complementados con datos publicos de alta calidad y ejemplos sinteticos orientados a mejorar capacidades matematicas, de codigo, razonamiento de sentido comun y comprension general del lenguaje. La model card no especifica el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el modelo se describe como instruction-tuned, pero no se detalla la metodologia de alineacion. El modelo original se publica en BF16 y este repositorio contiene las conversiones GGUF realizadas con llama.cpp.

## Capacidades

- Generacion de texto e instrucciones generales: responde a instrucciones variadas de proposito general.
- Comprension de documentos: procesa documentos largos, especificaciones tecnicas y contenido textual extenso gracias a su contexto de 32K tokens.
- Resumicion: genera resumenes concisos de documentos, conversaciones y entradas de texto largas.
- Reescritura de contenido: reestructura y reformula textos manteniendo el significado original.
- Question answering: responde preguntas basadas en contexto proporcionado y en conocimiento general del lenguaje.
- Soporte multilingue: ocho idiomas (en, de, es, pt, it, fr, zh, ja).
- Tool calling: soporta generacion estructurada de llamadas a herramientas mediante su plantilla de chat, integrable en flujos de agentes y funciones externas.
- Procesamiento de contexto largo: hasta 32.768 tokens para conversaciones multi-turno y documentos de multiples paginas.
- Inferencia en dispositivo: disenado para ejecucion local, sin dependencia de cloud.

## Casos de uso

- Asistente de atencion al cliente local: el modelo puede gestionar conversaciones multi-turno con contexto largo (32K tokens) y desplegarse en servidores modestos o incluso en el dispositivo del usuario, reduciendo costes de API y mejorando la privacidad.
- Resumicion de documentos corporativos: procesa contratos, informes o especificaciones tecnicas de varias paginas y genera resumenes concisos; su ventana de 32K permite cubrir documentos extensos en una sola pasada.
- Reescritura y edicion de contenido: integrado en herramientas de edicion o CMS para reformular textos manteniendo el significado, con soporte para ocho idiomas.
- Agentes locales con tool calling: gracias a la plantilla de chat con soporte de llamadas estructuradas, puede orquestar funciones externas (consultas a bases de datos, APIs locales) en flujos de varios pasos.
- Procesamiento de documentacion tecnica multilingue: equipos que trabajan con documentacion en ingles, aleman, espanol, frances, etc., pueden usar el modelo para extraer respuestas y resumir especificaciones sin salir del entorno local.
- Asistente de escritorio integrado: al ser un modelo de 2,3B con cuantizaciones de 1,1-1,8 GB, puede embeberse en aplicaciones de escritorio para tareas de generacion de texto, correccion y Q&A sin conexion.
- Clasificacion y extraccion de informacion en pipelines de datos: con contexto largo y bajo coste de inferencia, es adecuado para tareas batch de resumen y extraccion sobre grandes volumenes de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con IQ3_M (1,11 GB de pesos mas cache KV), 1,8-2,5 GB con IQ4_XS/IQ4_NL, y 2,5-3,5 GB con Q6_K, dependiendo de la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones de 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo esta pensado para hardware modesto.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer con 4 GB o mas; las cuantizaciones de 3-4 bits caben incluso en iGPU y sistemas con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base BF16 puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 2,3B con atencion hibrida, se espera una latencia baja en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aion 1.0 Instruct 2.3B | 2,29B | 32.768 | MIT | GGUF, BF16 | Atencion hibrida, 8 idiomas, tool calling |
| Phi-3-mini (Microsoft) | 3,8B | 4.096 / 128K (variante) | MIT | GGUF, safetensors | Mismo linaje (Phi Silica), mas parametros |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | GGUF, safetensors | Multilingue, tool calling, contexto similar |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community | GGUF, safetensors | Contexto mucho mayor, licencia mas restrictiva |

La comparativa se basa en caracteristicas publicas de los modelos citados; no se dispone de datos de rendimiento comparativo del Aion 1.0 en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no esta cuantificado.
- La model card no detalla la composicion exacta del dataset de entrenamiento ni el proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en tareas de razonamiento complejo o matematicas avanzadas.
- Aunque soporta ocho idiomas, la calidad puede variar significativamente entre ellos; el ingles es probablemente el idioma mejor representado.
- El contexto de 32K se gestiona con atencion hibrida (ventana deslizante de 2.048 en 21 capas), lo que puede degradar la recuperacion de informacion en posiciones muy alejadas dentro del contexto.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se distribuye como GGUF sin garantias del autor original.
- Al estar orientado a dispositivo, su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano; no es adecuado para tareas que requieran conocimiento enciclopedico extenso.
- El repositorio tiene pocas descargas (869) y cero likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SandLogicTechnologies/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- llama.cpp (herramienta de conversion): https://github.com/ggerganov/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
