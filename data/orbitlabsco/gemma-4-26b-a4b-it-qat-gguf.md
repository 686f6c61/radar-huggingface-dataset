# OrbitLabsCo/gemma-4-26B-A4B-it-qat-GGUF

## Resumen

Gemma 4 26B A4B IT QAT GGUF es una distribucion cuantizada del modelo multimodal Gemma 4 de Google DeepMind, publicada por OrbitLabsCo con el formato GGUF de Unsloth Dynamic 2.0. El modelo base es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un checkpoint instruction-tuned entrenado con Quantization-Aware Training (QAT) que preserva una calidad cercana a bfloat16 reduciendo drasticamente los requisitos de memoria. Esta version concreta empaqueta los pesos en GGUF para su despliegue directo en el ecosistema llama.cpp/Ollama.

La arquitectura es un Mixture-of-Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B). Procesa entrada de texto e imagen (pipeline image-text-to-text) y genera texto, con una ventana de contexto de hasta 256K tokens segun la documentacion de la familia Gemma 4. El modelo esta disenado como razonador con modos de pensamiento configurables y soporte multilingue en mas de 140 idiomas.

Su relevancia actual radica en que combina capacidades multimodales y de razonamiento de un modelo de 26B en un paquete de 14,5 GB que cabe en hardware de consumo, gracias a la combinacion de la arquitectura MoE dispersa y el entrenamiento QAT. Ademas, el repo incluye un drafter de Multi-Token Prediction (MTP) para decodificacion especulativa, lo que acelera la inferencia sin alterar la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (variante A4B) |
| Longitud de contexto | Hasta 256K tokens (familia Gemma 4) |
| Tipos de cuantizacion | GGUF Q4_0, UD-Q4_K_XL (Unsloth Dynamic 2.0); drafter MTP en Q4_0 smart |
| Idiomas soportados | Mas de 140 idiomas (familia Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 14,5 GB) |
| Modalidades de entrada | Texto e imagen (audio solo en E2B, E4B y 12B) |
| Modalidad de salida | Texto |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts dentro de la familia Gemma 4, que combina variantes densas y MoE de distintos tamanos. En esta variante de 26B totales, solo unos 4B de parametros se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo grande. El checkpoint base fue sometido a Quantization-Aware Training (QAT), un proceso en el que el modelo aprende durante el entrenamiento a tolerar la cuantizacion a 4 bits, de modo que los pesos cuantizados conservan una calidad proxima a la version bfloat16. Google publica cuatro formatos derivados del pipeline QAT: checkpoints sin cuantizar Q4_0, GGUF Q4_0, formato movil wNa8o8 y compressed-tensors w4a16 para vLLM.

El modelo es instruction-tuned y esta disenado como razonador con modos de pensamiento configurables. La familia Gemma 4 incorpora procesamiento multimodal de texto, imagen (con soporte de relacion de aspecto y resolucion variables), video y audio en los modelos pequenos. Esta distribucion GGUF anade un drafter de Multi-Token Prediction en el directorio raiz (`mtp-gemma-4-26B-A4B-it.gguf`) para decodificacion especulativa: comparte la cache KV del modelo objetivo y no modifica la salida, ya que el modelo principal verifica cada token propuesto. El numero exacto de tokens de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking mode).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de video (familia Gemma 4); audio nativo solo en E2B, E4B y 12B, no en esta variante.
- Generacion de codigo y matematicas, orientada a tareas de razonamiento.
- Soporte multilingue en mas de 140 idiomas.
- Capacidad de tool calling / function calling, demostrada en la model card con ejemplos en Unsloth Studio.
- Decodificacion especulativa mediante drafter MTP integrado, con aceleracion de inferencia sin perdida de calidad en la salida.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional multi-turno.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener conversaciones multi-turno con contexto de hasta 256K tokens, incorporando imagenes en la entrada, adecuado para soporte tecnico que requiera adjuntar capturas o diagramas.
- Generacion de codigo en produccion: con soporte de tool calling puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores a partir de fragmentos y capturas de pantalla.
- Analisis de documentos e imagenes: extraccion de informacion de facturas, graficos o tablas escaneadas gracias a la entrada image-text-to-text con resolucion variable.
- Despliegue local en estaciones de trabajo: al caber en 14,5 GB en GGUF Q4, permite ejecutar un modelo de razonamiento de 26B en GPUs de consumo mediante llama.cpp u Ollama.
- Razonamiento multi-paso y agentes: los modos de pensamiento configurables y el tool calling lo hacen apto para flujos de agente que encadenan busquedas, calculos y sintesis.
- Atencion al cliente multilingue: el soporte de mas de 140 idiomas permite atender usuarios en multiples lenguas con un unico modelo desplegado.
- Investigacion sobre cuantizacion: el checkpoint QAT sin cuantizar y las variantes GGUF sirven para estudiar el impacto de la cuantizacion en la calidad y para compilar formatos personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente remite a los benchmarks de cuantizacion de Unsloth Dynamic 2.0 y a la guia de ejecucion de Gemma 4 QAT, sin incluir cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 14,5 GB, por lo que la inferencia en Q4 requiere del orden de 15-18 GB de VRAM considerando cache KV y overhead; la variante UD-Q4_K_XL puede diferir ligeramente.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso local en Q4.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) y probablemente en GPUs de 16 GB con cuantizaciones mas agresivas y contexto reducido; no se especifican requisitos minimos oficiales.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, Unsloth Studio; la variante compressed-tensors w4a16 del modelo base esta optimizada para vLLM, aunque esta distribucion concreta es GGUF.
- Decodificacion especulativa: el drafter MTP se autodetecta desde `-hf` en versiones recientes de llama.cpp con `--spec-type draft-mtp --spec-draft-n-max 4`, compartiendo cache KV con el modelo objetivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 26B A4B IT QAT (esta ficha) | 26B totales, ~4B activos | 256K | Texto + imagen | Apache 2.0 | GGUF |
| Gemma 4 31B | 31B (denso) | 256K | Texto + imagen | Apache 2.0 | GGUF, w4a16 |
| Gemma 4 12B | 12B | 256K | Texto + imagen + audio | Apache 2.0 | GGUF, w4a16 |
| Gemma 4 E4B | ~4B (eficiente) | 256K | Texto + imagen + audio | Apache 2.0 | GGUF, wNa8o8 |

La comparativa se limita a variantes de la misma familia, ya que la informacion disponible no incluye modelos de terceros equiparables. El 26B A4B se distingue por ser la unica variante MoE de la lista, ofreciendo capacidad de 26B con coste de inferencia cercano a 4B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo entrenado por Google DeepMind, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto e idioma: aunque la familia declara 256K tokens y mas de 140 idiomas, no se especifica el rendimiento real por idioma ni la degradacion con contextos muy largos en la version cuantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia especifica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), que conviene revisar por posibles terminos adicionales de uso aceptable.
- Cuantizacion: los pesos Q4 pueden degradar ligeramente la calidad frente a bfloat16; el entrenamiento QAT mitiga este efecto, pero no se aportan metricas de la perdida exacta.
- Audio no soportado en esta variante: solo E2B, E4B y 12B procesan audio de forma nativa.
- Repo con pocas descargas (725) y sin likes: distribucion de terceros (OrbitLabsCo), no oficial de Google, lo que anade un riesgo de procedencia frente al repo original de Unsloth o Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrbitLabsCo/gemma-4-26B-A4B-it-qat-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Guia de ejecucion Gemma 4 QAT (Unsloth): https://unsloth.ai/docs/models/gemma-4/qat
- Benchmarks de cuantizacion Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repo de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Documentacion Gemma 4 (Unsloth): https://unsloth.ai/docs/models/gemma-4
- Guia MTP: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Coleccion Gemma 4 QAT: https://huggingface.co/collections/unsloth/gemma-4-qat
- Coleccion Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion oficial: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
