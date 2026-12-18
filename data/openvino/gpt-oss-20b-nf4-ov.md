# OpenVINO/gpt-oss-20b-nf4-ov

## Resumen

`OpenVINO/gpt-oss-20b-nf4-ov` es la conversion a formato OpenVINO IR del modelo `openai/gpt-oss-20b` de OpenAI, con los pesos comprimidos a NF4 (4 bits) mediante NNCF. Lo publica el equipo de OpenVINO (Intel) y su proposito es habilitar la inferencia del modelo original sobre las NPU integradas en los procesadores Intel Core Ultra 200V y Core Ultra Series 3, algo que no es posible con los pesos en punto flotante originales por limitaciones de memoria y de computo del acelerador.

El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia gpt-oss de OpenAI, con 20.000 millones de parametros totales y una ventana de contexto amplia, orientado a generacion de texto, razonamiento y conversacion. Esta variante no modifica la arquitectura: solo cambia el formato de pesos y la precision, de modo que las capacidades funcionales son las del modelo original, mientras que el rendimiento numerico depende de la cuantizacion NF4 y del backend OpenVINO GenAI.

Su relevancia es practica: permite ejecutar un modelo de 20B en portatiles y equipos de escritorio con NPU Intel sin GPU dedicada, con un repositorio de 11,1 GB y una licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de `openai/gpt-oss-20b` |
| Parametros totales | 20.000 millones (20B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 (4 bits), `ratio=1.0`, `group_size=-1`, compresion canal a canal con NNCF |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

Datos adicionales del repositorio: tamano de 11,1 GB, libreria `openvino`, pipeline `text-generation`, requisito de runtime OpenVINO 2026.5.1 o superior y, en Windows, driver de NPU Intel 32.0.100.4023 o superior.

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base `openai/gpt-oss-20b`: un transformer con capas de mezcla de expertos. Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original paso por fases de RLHF o DPO; esos datos deben consultarse en la model card de OpenAI.

La unica transformacion aplicada es la conversion a OpenVINO IR y la compresion de pesos con `nncf.compress_weights` en modo NF4 con ratio 1.0 y `group_size=-1`, es decir, cuantizacion de 4 bits canal a canal sobre todos los pesos lineales. El resultado es un grafo de inferencia optimizado para el plugin de NPU de OpenVINO, pensado para ejecutarse con OpenVINO GenAI (`ov_genai.LLMPipeline`) sobre dispositivos `NPU`. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal en esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y resolucion de problemas, heredados del modelo base gpt-oss-20b.
- Generacion de codigo y matematicas: capacidades del modelo original, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada; el repositorio no declara lista de idiomas.
- Ejecucion en NPU integrada de Intel Core Ultra 200V y Core Ultra Series 3 mediante OpenVINO GenAI.
- No se declaran capacidades de vision ni de audio en esta publicacion.

## Casos de uso

- Asistentes locales en portatiles con NPU Intel: el modelo se carga con `ov_genai.LLMPipeline(model_path, "NPU")` y permite generar respuestas sin GPU dedicada, aprovechando el bajo consumo del acelerador integrado para sesiones de chat prolongadas.
- Procesamiento de documentos en el dispositivo (RAG local): los notebooks oficiales de OpenVINO incluyen ejemplos de generacion de texto con RAG, de modo que el modelo puede responder preguntas sobre documentacion corporativa sin enviar datos a la nube.
- Copilotos de codigo en el puesto de trabajo: al ser un modelo de 20B con capacidades de programacion heredadas del base, puede integrarse en editores o scripts de linea de comandos para autocompletado y explicacion de fragmentos, siempre que la latencia de la NPU resulte aceptable.
- Clasificacion y resumen de texto en lote: el pipeline `text-generation` permite procesar correos, tickets o informes en local, con la ventaja de que los datos no salen del equipo.
- Prototipado de aplicaciones de IA en Windows: con OpenVINO 2026.5.1 y el driver de NPU 32.0.100.4023, un desarrollador puede validar flujos de generacion antes de migrar a GPU o a servidores.
- Educacion e investigacion: el formato IR y la cuantizacion NF4 permiten estudiar el impacto de la compresion de 4 bits en la calidad de salida comparando contra el modelo original en FP16/BF16.
- Inferencia de bajo consumo en equipos fanless o mini-PC con Core Ultra Series 3, donde una GPU dedicada no cabe por espacio o por presupuesto termico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput para esta variante cuantizada.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 11,1 GB en disco; al estar cuantizado a NF4, la huella en memoria es coherente con ese orden de magnitud, aunque no se publica una cifra exacta de memoria residente en NPU.
- GPU recomendadas: no aplica como requisito; el modelo esta optimizado para NPU, no para GPU. Puede ejecutarse en otros dispositivos soportados por OpenVINO, pero no hay datos de rendimiento publicados.
- NPU compatibles: Intel Core Ultra 200V e Intel Core Ultra Series 3, segun la model card.
- Cabe en hardware consumer: si, en equipos con las NPU citadas; no se requieren GPUs dedicadas como A100, H100 o RTX 4090.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`) con `LLMPipeline` sobre el dispositivo `NPU`; el flujo de instalacion es `pip install openvino-genai huggingface_hub` y descarga con `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Requisitos de software: OpenVINO 2026.5.1 como minimo y, en Windows, driver de NPU Intel 32.0.100.4023 como minimo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVINO/gpt-oss-20b-nf4-ov | 20B (MoE) | no disponible | OpenVINO IR, NF4 | Apache 2.0 | Hugging Face, optimizado para NPU Intel |
| openai/gpt-oss-20b | 20B (MoE) | no disponible | safetensors (original) | Apache 2.0 | Hugging Face, modelo de referencia |
| Otras cuantizaciones de gpt-oss-20b (GGUF, AWQ, etc.) | 20B (MoE) | no disponible | GGUF / otros | Apache 2.0 (heredada) | no verificado en la informacion proporcionada |

La diferencia clave frente al modelo original es el formato y el destino de ejecucion: `gpt-oss-20b-nf4-ov` sacrifica precision (NF4) a cambio de caber y ejecutarse en NPU Intel, mientras que el original esta pensado para GPUs con pesos en precision completa. No se dispone de datos de rendimiento comparativos entre ambas variantes.

## Limitaciones y advertencias

- La cuantizacion NF4 de 4 bits puede degradar la calidad de las respuestas frente al modelo original en FP16/BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- La model card remite a la del modelo original para las limitaciones; no se detallan sesgos conocidos ni tasas de alucinacion en esta publicacion.
- El modelo esta restringido en la practica a plataformas Intel compatibles: requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver de NPU 32.0.100.4023 o superior. El propio autor advierte de que el comportamiento puede variar segun runtime, plataforma y driver.
- No se declara la lista de idiomas soportados, por lo que el soporte multilingue no esta garantizado por la documentacion de esta variante.
- El repositorio no incluye informacion sobre tool calling, agentes ni modo de razonamiento; conviene verificar estas capacidades contra el modelo base antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y los terminos del modelo original `openai/gpt-oss-20b` antes de desplegarlo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion muy reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenVINO/gpt-oss-20b-nf4-ov
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo original: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de optimizacion y compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Repositorio OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
