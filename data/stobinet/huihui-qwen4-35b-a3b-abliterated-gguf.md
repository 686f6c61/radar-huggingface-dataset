# stobinet/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version sin censura (abliterated) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario stobinet a partir del trabajo de huihui-ai. La abliteracion elimina las direcciones de rechazo del modelo base mediante la modificacion de los pesos de las capas 3 a 31 (indexadas desde 0), de modo que el modelo deja de negarse a responder peticiones que el modelo original filtraria. El resultado se distribuye unicamente en formato GGUF, con multiples variantes de cuantizacion procedentes de Unsloth, ISTA-DASLab y ukisai-Swift.

El modelo base es un Mixture of Experts (MoE) de la familia Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token (de ahi el sufijo A3B), lo que permite una inferencia mucho mas economica que un denso de 35B. Segun los metadatos del Hub, el repo contiene 19.105.054.720 parametros en pesos y ocupa 880,7 GB, un tamano que refleja la acumulacion de muchas variantes de cuantizacion en un mismo repositorio. La licencia declarada es Apache 2.0.

Su relevancia practica es doble: por un lado ofrece una via de despliegue local de un MoE grande mediante llama.cpp u Ollama con cuantizaciones agresivas (hasta UD-IQ1_S); por otro, al tratarse de un modelo abliterated, su uso en produccion exige controles de seguridad propios, ya que el filtrado de contenido del modelo original ha sido reducido de forma deliberada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 35B (19.105.054.720 parametros en pesos segun metadatos del Hub) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de llama-cli de la model card) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S hasta BF16; variantes GSQ-RCO (ISTA-DASLab y ukisai-Swift) y cuantizaciones Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards, p. ej. 00001-of-00002) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con capas de expertos dispersos en el que solo se activa una fraccion pequena de parametros por token (~3B de 35B), lo que reduce el coste computacional por token frente a un denso equivalente. El pipeline declarado es image-text-to-text, lo que indica capacidad multimodal de entrada de imagen y texto. La model card menciona etiquetas relacionadas con razonamiento eficiente en tokens ("efficient-thinking", "token-efficient"), post-entrenamiento orientado a agentes ("agentic", "terminal-bench") y cuantizacion de precision mixta (GSQ, RCO, ISTA-DASLab).

Sobre el entrenamiento del modelo base no se proporcionan en la informacion disponible datos de numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion propia de esta publicacion es la abliteracion: se han ablacionado unicamente las capas 3 a 31 (0-indexadas) para eliminar las direcciones de rechazo sin usar TransformerLens, mediante la implementacion de referencia remove-refusals-with-transformers. La model card la describe explicitamente como una implementacion "cruda, proof-of-concept". Ademas se incluye un parche (patch-unsloth) que permite aplicar la abliteracion sobre las cuantizaciones ya existentes de Unsloth, ISTA-DASLab y ukisai-Swift, desde UD-IQ1_S hasta BF16, ahorrando espacio de almacenamiento.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de pensamiento eficiente en tokens segun las etiquetas de la model card.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y uso en entornos de terminal, orientado a tareas agenticas (etiqueta terminal-bench).
- Soporte de tool calling y flujos multi-paso: las etiquetas "agentic" y "post-training" apuntan a este uso, aunque la model card no detalla el formato exacto de llamadas a herramientas.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazos (uncensored) por la abliteracion de las capas 3-31.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve para generar respuestas que un modelo alineado rechazaria, permitiendo a equipos de seguridad probar filtros, clasificadores y politicas de moderacion con casos adversarios realistas.
- Inferencia local de un MoE grande en hardware de consumo: con cuantizaciones UD-IQ1_S o similares y llama.cpp, se puede ejecutar un modelo de 35B totales en GPU consumer o incluso CPU, gracias a que solo ~3B parametros se activan por token.
- Procesamiento de documentos largos: el contexto de 262.144 tokens permite resumir, extraer y razonar sobre contratos, informes o codebases completos en una sola pasada.
- Analisis de imagenes con texto: al ser image-text-to-text, puede describir capturas, extraer datos de diagramas o responder preguntas sobre imagenes en pipelines de documentacion tecnica.
- Asistencia de codigo en entornos controlados: generacion y refactorizacion de codigo con soporte de razonamiento y contexto largo, integrable en flujos de desarrollo internos donde no se requiera filtrado corporativo.
- Investigacion academica sobre abliteracion: permite comparar el comportamiento del modelo base frente a la version ablacionada en benchmarks de utilidad y de rechazo, y estudiar el efecto de ablacionar solo las capas 3-31.
- Despliegue via Ollama para prototipado rapido: el comando `ollama run huihui_ai/Qwen4-abliterated` facilita pruebas locales sin configurar llama.cpp manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con UD-IQ1_S (la mas agresiva del repo) el peso en disco es de aproximadamente 1 bit por parametro mas overhead, del orden de 5-8 GB para 35B; en BF16 serian ~70 GB. Los valores exactos por variante no estan detallados en la informacion disponible.
- GPU recomendadas: para cuantizaciones bajas (IQ1_S, IQ2, Q4) es viable en RTX 4090 (24 GB) y GPUs consumer de 16-24 GB; para cuantizaciones altas (Q6, Q8, BF16) se necesitan A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: si, con las cuantizaciones mas bajas y contexto reducido; el contexto de 262.144 tokens exige mucha KV cache adicional y probablemente offloading a RAM.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama-cli -m ... -c 262144`), Ollama (`huihui_ai/Qwen4-abliterated`), y compatibilidad declarada con endpoints (tag endpoints_compatible). No se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, el throughput por token deberia ser notablemente superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / ~3B activos | 262.144 | Apache 2.0 | GGUF | Version abliterated, sin rechazos |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (base) | Modelo base alineado |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones del base sin abliterar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | no disponible | GGUF | Cuantizacion GSQ-RCO de precision mixta |

La diferencia clave frente a las alternativas es la ausencia de filtrado de rechazos; el resto de caracteristicas tecnicas (arquitectura, contexto, licencia) se heredan del modelo base.

## Limitaciones y advertencias

- Filtrado de seguridad reducido de forma deliberada: el modelo puede generar contenido sensible, controvertido o inapropiado. La propia model card advierte que no es apto para audiencias publicas ni para menores.
- Riesgo de alucinacion: no hay datos especificos publicados; al ser un modelo abliterated y de cuantizacion agresiva en algunas variantes, la fidelidad puede degradarse respecto al base.
- La abliteracion es un proof-of-concept "crudo" y solo afecta a las capas 3-31; el efecto sobre capacidades no esta medido en la informacion disponible.
- Las cuantizaciones de 1-2 bits (UD-IQ1_S) introducen perdida de calidad notable; para tareas criticas se recomienda Q4 o superior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda explicitamente uso de investigacion y entornos controlados, no produccion ni aplicaciones comerciales de cara al publico.
- Responsabilidad legal y etica: el usuario asume toda la responsabilidad por el contenido generado; no hay garantias de seguridad por defecto.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- El contexto de 262.144 tokens requiere memoria KV considerable y puede no ser alcanzable en GPU consumer sin offloading.
- Repositorio de 880,7 GB: descargar el repo completo es impractical; conviene descargar solo la variante de cuantizacion necesaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/stobinet/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Metodo de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion Unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Ko-fi del autor: https://ko-fi.com/huihuiai
