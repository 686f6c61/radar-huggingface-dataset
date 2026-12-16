# prithivMLmods/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la version cuantizada en formato GGUF de Ornith-1.5-9B, un modelo denso de razonamiento de 9.197 millones de parametros desarrollado por Ornith AI y publicado bajo licencia MIT. La ficha corresponde al repositorio de cuantizaciones mantenido por prithivMLmods, que ofrece mas de una veintena de variantes (desde BF16 de 18,4 GB hasta IQ3_XXS de 4,15 GB) orientadas a inferencia local en una sola GPU y despliegue en dispositivos edge.

El modelo base deriva de linajes arquitectonicos de Qwen3.5 y Gemma-4, con preentrenamiento continuado, mid-training y aprendizaje por refuerzo, e incorpora un bucle interno de auto-mejora que sintetiza tareas de entrenamiento y optimiza rollouts de solucion. Funciona de forma nativa como razonador chain-of-thought, separando las deliberaciones intermedias mediante etiquetas think de la salida final, y expone tool calling estructurado en XML compatible con las APIs de OpenAI y con runtimes de agentes como vLLM, SGLang, Ollama y llama.cpp.

Su relevancia actual radica en la combinacion de ventana de contexto nativa de 262.144 tokens (ampliable a 1M mediante escalado YaRN RoPE), soporte de Multi-Token Prediction (MTP) integrado en los propios pesos GGUF para acelerar la decodificacion especulativa sin modelo borrador separado, y resultados en benchmarks agenticos que, segun la model card, compiten con modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (linaje Qwen3.5 / Gemma-4), con cabezales MTP para decodificacion especulativa |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; ampliable a 1M mediante YaRN RoPE |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_0, Q5_1 y otras variantes de la familia Q_K/IQ |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en safetensors en ornith-ai/Ornith-1.5-9B |

## Arquitectura y entrenamiento

Ornith-1.5-9B es un transformer denso de aproximadamente 9,2B de parametros construido sobre linajes arquitectonicos derivados de Qwen3.5 y Gemma-4. El entrenamiento combina preentrenamiento continuado, mid-training y aprendizaje por refuerzo; la model card destaca que el modelo opera un bucle interno de auto-mejora que sintetiza dinamicamente nuevas tareas de entrenamiento, descubre harnesses de ejecucion efectivos y optimiza los rollouts de solucion, alejandose de datasets estaticos curados por humanos. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica mas destacable en esta ficha es la integracion de Multi-Token Prediction (MTP) directamente en los pesos GGUF: en lugar de requerir un modelo borrador separado para decodificacion especulativa, el archivo incluye cabezales adicionales que predicen varios tokens futuros en un unico forward pass, acelerando la inferencia local. El modelo tambien soporta razonamiento chain-of-thought nativo con etiquetas think y tool calling estructurado en XML compatible con OpenAI, vLLM, SGLang, Ollama y llama.cpp. El pipeline declarado en el Hub es image-text-to-text, aunque la model card se centra en capacidades de texto, razonamiento y uso de herramientas.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo chain-of-thought nativo (etiquetas think).
- Programacion y resolucion de tareas de ingenieria de software: la model card reporta 70,6% en SWE-bench Verified.
- Razonamiento cientifico y de conocimiento avanzado: 86,4% en GPQA Diamond.
- Tool calling y function calling con salida XML estructurada, compatible con APIs OpenAI y runtimes de agentes.
- Ejecucion agentica en entornos de terminal y protocolos MCP (benchmarks Terminal-Bench 2.1 y MCP-Atlas mencionados en la model card).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Decodificacion especulativa integrada via MTP para acelerar la generacion local.
- Contexto largo de hasta 262K tokens nativos (1M con YaRN RoPE), adecuado para documentos extensos y sesiones agenticas prolongadas.
- Pipeline image-text-to-text declarado en el Hub, aunque no se detallan capacidades de vision en la informacion disponible.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede recibir un issue o tarea, explorar un repositorio mediante tool calling en XML y proponer parches; su 70,6% en SWE-bench Verified lo hace adecuado para pipelines de correccion automatica de bugs y revision de PRs.
- Asistentes de terminal y automatizacion de sistemas: con soporte para Terminal-Bench 2.1 y tool calling estructurado, puede integrarse en shells agenticas que ejecutan comandos, interpretan salidas y encadenan pasos multi-turno.
- Razonamiento cientifico asistido: su 86,4% en GPQA Diamond permite usarlo como copiloto para preguntas de fisica, quimica y biologia de nivel graduado, con el modo think activado para problemas que requieren deliberacion larga.
- Analisis de documentacion extensa: la ventana nativa de 262K tokens permite procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin troceado agresivo, y ampliar a 1M con YaRN para casos extremos.
- Servidores MCP y orquestacion de herramientas: al ser compatible con MCP-Atlas y APIs OpenAI, puede actuar como cerebro de agentes que coordinan multiples servidores de herramientas en flujos empresariales.
- Inferencia local en portatil o estacion de trabajo: las cuantizaciones IQ4_XS (5,4 GB) y Q4_K_M (5,83 GB) caben en GPUs consumer de 8-12 GB de VRAM, permitiendo asistentes de codigo y razonamiento sin conexion a la nube.
- Despliegue en dispositivos edge: el modelo esta disenado para inferencia en una sola GPU y despliegue edge movil; las variantes IQ3 (4,15-4,61 GB) son viables en equipos con 8 GB de RAM unificada.

## Benchmarks y rendimiento

Datos reportados en la model card del modelo base:

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 70,6% |
| GPQA Diamond | 86,4% |
| Terminal-Bench 2.1 | Mencionado, sin cifra en la informacion disponible |
| MCP-Atlas | Mencionado, sin cifra en la informacion disponible |

No se han publicado en la informacion disponible resultados comparativos de MMLU, HumanEval, GSM8K ni de otros modelos de referencia en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2-4,6 GB en cuantizaciones IQ3, 5,4-5,8 GB en IQ4/Q4_K_M, 6,5-7,1 GB en Q5/Q4_K_XL y 18,4 GB en BF16, mas overhead de contexto KV (que crece con la ventana; a 262K tokens el coste de KV cache es significativo y conviene cuantizarlo).
- GPU recomendadas: H100 o A100 para BF16 y contextos muy largos; RTX 4090 (24 GB) para BF16 o cuantizaciones altas con contexto extendido; RTX 3090/4080 (16-24 GB) para Q5/Q4_K_XL con contexto largo.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizaciones IQ4_XS, IQ4_NL o Q4_K_M; en 6 GB con IQ3_M/IQ3_S y contextos moderados.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM, SGLang y text-generation-inference; el formato GGUF con MTP esta pensado para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card indica que MTP acelera la decodificacion especulativa local sin modelo borrador, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ornith-1.5-9B-GGUF | 9,2B denso | 262K (1M con YaRN) | MIT | MTP integrado, tool calling XML, SWE-bench 70,6%, GPQA 86,4% |
| Qwen3.5 (linaje base) | No disponible | No disponible | No disponible | Linaje arquitectonico declarado del modelo; datos concretos no disponibles |
| Gemma-4 (linaje base) | No disponible | No disponible | No disponible | Linaje arquitectonico declarado del modelo; datos concretos no disponibles |

No se dispone en la informacion proporcionada de cifras comparativas con alternativas concretas de la misma categoria (mismo tamano o misma tarea); la comparativa se limita a los linajes declarados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como todo modelo generativo con modo chain-of-thought, puede producir razonamientos plausibles pero incorrectos; los benchmarks reportados son del modelo base y no garantizan el mismo rendimiento tras cuantizacion agresiva (IQ3).
- Limitaciones de contexto e idioma: solo ingles declarado; el contexto de 262K requiere tecnicas de gestion de KV cache para no agotar VRAM, y la extension a 1M con YaRN puede degradar la calidad en tareas de recuperacion precisa.
- Restricciones de licencia: MIT, permisiva para uso comercial con atribucion; no obstante, el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en esta ficha.
- Caveats para produccion: las cuantizaciones de 3 bits (IQ3_XXS, IQ3_XS, Q3_K_S) reducen calidad de forma apreciable; la model card recomienda Q4_K_M o IQ4_NL/IQ4_XS como equilibrio. El soporte de vision implicito en el pipeline image-text-to-text no esta documentado en detalle. El repo ocupa 165,3 GB por incluir todas las variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Archivo BF16: https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF/blob/main/Ornith-1.5-9B.BF16.gguf
- Archivo Q4_K_M (recomendado): https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF/blob/main/Ornith-1.5-9B.Q4_K_M.gguf
- Archivo IQ4_XS (recomendado): https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF/blob/main/Ornith-1.5-9B.IQ4_XS.gguf
- Archivo IQ3_M: https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF/blob/main/Ornith-1.5-9B.IQ3_M.gguf
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs o demos adicionales.
