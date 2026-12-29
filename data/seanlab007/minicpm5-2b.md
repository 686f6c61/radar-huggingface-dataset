# seanlab007/MiniCPM5-2B

## Resumen

MiniCPM5-2B es un modelo de generacion de texto de tipo transformer denso con 2.000 millones de parametros, segundo miembro de la serie MiniCPM5 de OpenBMB tras MiniCPM5-1B. El repositorio analizado es una publicacion de terceros (usuario seanlab007) que replica la model card oficial de openbmb/MiniCPM5-2B. El modelo esta disenado para despliegue local y en dispositivo (on-device, edge AI) en entornos con recursos limitados, y segun la model card alcanza el estado del arte en la categoria de 2B en codigo, matematicas, comprension de contexto largo, uso de herramientas y tareas agenticas.

La propuesta de valor es ofrecer capacidades comparables a modelos de la clase 4B con solo 2B de parametros, lo que reduce los requisitos de memoria y permite inferencia en GPU de consumo e incluso en hardware integrado. Soporta ventanas de contexto largas y tool calling, dos requisitos habituales en pipelines de agentes y automatizacion de codigo. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

El modelo se distribuye en formato safetensors para la libreria transformers, con compatibilidad declarada con text-generation-inference y endpoints de Hugging Face. Los idiomas oficialmente soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta llama en los metadatos) |
| Parametros totales | 2.000 millones (denominacion de la serie; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona soporte de contexto largo sin cifra) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repositorio) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano de 5,0 GB, pipeline text-generation, libreria transformers, 0 descargas y 0 likes en el momento de la consulta (29 de diciembre de 2026), creado y actualizado el mismo dia. El dato de "0 descargas" es coherente con un repositorio recien creado.

## Arquitectura y entrenamiento

MiniCPM5-2B es un transformer denso de 2B parametros que escala la misma receta de entrenamiento empleada en MiniCPM5-1B. No es un modelo MoE ni un hibrido SSM: no hay parametros activos distintos del total ni mecanismos de atencion lineal documentados en la informacion disponible. La arquitectura se etiqueta como "llama" en los metadatos, lo que sugiere una estructura tipo decoder-only compatible con el ecosistema Llama.

El preentrenamiento y el ajuste utilizan datasets del proyecto UltraData de OpenBMB: Ultra-FineWeb, UltraX-Preview y Ultra-FineWeb-L3 para datos web de alta calidad; UltraData-Math y UltraData-Code para dominios especializados; UltraData-SFT-2605 y UltraData-SFT-Agent-2609 para instrucciones y agentes; y UltraData-RL-2609 para la fase de refuerzo. La model card no indica el volumen total de tokens ni la proporcion de cada dataset, ni especifica si se aplicaron RLHF, DPO u otra tecnica de alineacion concreta. La presencia de UltraData-RL-2609 sugiere una etapa de aprendizaje por refuerzo, pero no se detalla el algoritmo.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o mecanismos de razonamiento explicito en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento de codigo: la model card cita la dimension "Code Reasoning" en el radar de capacidades, con ventaja frente a modelos de tamano comparable.
- Razonamiento matematico: dimension "Math Reasoning" presente en el radar de capacidades.
- Seguimiento de instrucciones: dimension "Instruction Following".
- Conocimiento general: dimension "General Knowledge".
- Comprension de contexto largo: etiqueta long-context y dimension "Long Context"; sin cifra publicada.
- Tool calling y function calling: etiqueta tool-calling y dimension "Tool Use" en el radar.
- Tareas agenticas multi-paso: respaldadas por el dataset UltraData-SFT-Agent-2609 y la dimension "Tool Use".
- Despliegue en dispositivo y edge AI: etiquetas on-device y edge-ai.
- Multilingue limitado a ingles y chino.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente local en dispositivo (edge): el modelo esta disenado para ejecutarse en hardware con recursos limitados, de modo que puede empaquetarse en aplicaciones de escritorio o moviles que necesiten inferencia sin conexion con solo 2B parametros y licencia Apache 2.0.
- Generacion y revision de codigo en entornos de desarrollo: con 2B parametros y soporte de tool calling, es viable como autocompletado y explicacion de codigo en IDEs con latencia baja en GPU de consumo.
- Agentes de automatizacion con herramientas: la combinacion de tool calling, el dataset UltraData-SFT-Agent-2609 y la dimension "Tool Use" lo hace adecuado para orquestar llamadas a APIs externas en flujos de varios pasos.
- Resolucion de problemas matematicos en tutorizacion: la dimension "Math Reasoning" y el dataset UltraData-Math permiten construir tutores de ejercicios paso a paso en ingles y chino.
- Procesamiento de documentos largos: aunque no se publica la longitud de contexto, la etiqueta long-context y la dimension correspondiente indican que puede resumir y consultar documentos extensos, util en extraccion de informacion de informes.
- Atencion al cliente bilingue ingles-chino: las conversaciones multi-turno en ambos idiomas con 2B parametros reducen el coste por consulta frente a modelos de 4B o mayores.
- Clasificacion y enrutado de texto en pipelines de datos: un modelo denso de 2B con vocabulario ingles y chino es adecuado para etiquetado masivo con coste computacional bajo en vLLM o TGI.

## Benchmarks y rendimiento

La model card afirma que MiniCPM5-2B alcanza el estado del arte en la clase 2B y es competitivo con modelos de 4B, con ventajas en codigo, matematicas, contexto largo, uso de herramientas y tareas agenticas. Sin embargo, no se proporcionan cifras numericas de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 4-5 GB de pesos mas la cache KV; el repositorio ocupado por los safetensors pesa 5,0 GB. La estimacion exacta depende de la longitud de contexto, que no se publica.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5-3 GB mas cache KV.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,5-2 GB mas cache KV. El propio repositorio solo distribuye safetensors; las versiones GGUF o cuantizadas no estan disponibles en la informacion proporcionada.
- GPU recomendadas: por tamano, cabe con holgura en una RTX 4090, RTX 3090 o RTX 4080 y en GPUs de consumo con 8 GB o mas. Para servicio de alto rendimiento en datacenter, A100, H100 o L40S permiten aumentar el tamano de lote.
- Cabe en GPU de consumo: si, incluidas tarjetas con 8 GB de VRAM en bf16 y con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (etiqueta explicita) y endpoints de Hugging Face. No se confirmo disponibilidad de GGUF para llama.cpp u Ollama, ni de vLLM, en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento |
|---|---|---|---|---|---|
| MiniCPM5-2B | 2B densos | No disponible (etiqueta long-context) | Apache 2.0 | en, zh | SOTA en clase 2B segun la model card, sin cifras |
| MiniCPM5-1B | 1B densos | No disponible | No disponible | No disponible | Modelo previo de la misma serie |
| Modelos de clase 4B | ~4B | No disponible | No disponible | No disponible | La model card afirma que MiniCPM5-2B es competitivo con ellos, sin cifras |

La model card compara el modelo con "modelos de codigo abierto de tamano similar" y con "modelos de clase 4B" en un radar de capacidades normalizado, pero no nombra los modelos concretos ni publica sus valores. Por tanto, los modelos comparables especificos no estan disponibles en la informacion proporcionada, salvo el predecesor MiniCPM5-1B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. El entrenamiento con datos web (Ultra-FineWeb, UltraX-Preview) puede arrastrar sesgos de internet no evaluados.
- Riesgo de alucinacion: no hay evaluacion publicada de tasas de alucinacion; en un modelo de 2B el riesgo es relevante en tareas de conocimiento general y contexto largo.
- Limitaciones de contexto e idioma: la longitud de contexto no se cuantifica; el soporte multilingue se limita a ingles y chino.
- Licencia Apache 2.0: sin restricciones de uso comercial declaradas, pero conviene verificar los terminos de los datasets UltraData empleados en el entrenamiento.
- Repositorio de terceros: el identificador analizado (seanlab007/MiniCPM5-2B) no pertenece a la organizacion OpenBMB; la model card apunta a la publicacion oficial openbmb/MiniCPM5-2B. Para produccion debe usarse el repositorio oficial y verificar la integridad de los pesos.
- Recuento de parametros sin verificar: la plataforma lo advierte expresamente; no debe dedicarse el tamano de los pesos ni la VRAM a partir de ese dato.
- Datos de adopcion: 0 descargas y 0 likes en la instantanea consultada, coherente con un repositorio recien creado.
- Sin cuantizaciones publicadas en el repositorio: para despliegues en hardware muy limitado habria que generar conversiones GGUF o AWQ por cuenta propia.

## Enlaces

- Repositorio Hugging Face analizado: https://huggingface.co/seanlab007/MiniCPM5-2B
- Repositorio oficial citado en la model card: https://huggingface.co/openbmb/MiniCPM5-2B
- Modelo previo: https://huggingface.co/openbmb/MiniCPM5-1B
- Plantilla oficial en chino: https://huggingface.co/openbmb/MiniCPM5-2B/blob/main/README-cn.md
- Informe tecnico de MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv adicional (2602.09003): https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Documentacion MiniCPM Wiki (chino): https://openbmb.cn/docs/
- Plataforma UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
