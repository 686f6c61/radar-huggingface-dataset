# Xylolabs/gemma-4-E4B-MLX-4bit

## Resumen

Gemma 4 E4B MLX 4-bit es una conversión comunitaria del modelo google/gemma-4-E4B de Google DeepMind al formato MLX con cuantización de 4 bits, publicada por Xylolabs. El modelo base pertenece a la familia Gemma 4, que Google distribuye con licencia Apache 2.0 y que incluye variantes densas y Mixture-of-Experts (MoE) en cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. Esta version concreta elimina las torres de vision y audio y conserva unicamente los pesos de texto, por lo que esta pensada para generacion de texto en Apple Silicon mediante la libreria mlx-lm.

El modelo resuelve el problema de ejecutar un LLM de la familia Gemma 4 en hardware de Apple con memoria unificada limitada: los pesos cuantizados ocupan 5,3 GB, lo que permite desplegarlo en un Mac mini M4 con 16 GB de RAM. Segun la model card, el modelo base soporta hasta 256K tokens de contexto (aunque la tabla de hardware de esta conversion indica 32K para el archivo de 4 bits), mas de 140 idiomas, modos de razonamiento configurables y function calling nativo.

La relevancia de esta ficha radica en que ofrece una via practica para probar Gemma 4 en local sin GPU dedicada, con una perdida de calidad medida y documentada frente a los pesos BF16. El repositorio tiene 97 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; variante E4B, densa o MoE segun familia; no se especifica para E4B en la informacion disponible) |
| Parametros totales | 7.463.013.418 (7,46 mil millones, dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de hardware de la model card; el modelo base declara hasta 256K en la familia, con 128K para modelos pequenos |
| Tipos de cuantizacion | 4-bit (esta version); existe version 8-bit del mismo autor |
| Idiomas soportados | no disponible en esta conversion; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un modelo de la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y MoE segun el tamano. La familia incorpora soporte multimodal nativo (texto, imagen, video y audio en E2B, E4B y 12B), ventana de contexto de hasta 256K tokens en los modelos medianos y 128K en los pequenos, y modos de razonamiento configurables (thinking modes). La model card upstream menciona un informe tecnico en arXiv (2607.02770) y variantes preentrenadas e instruidas.

Esta conversion concreta, realizada por Xylolabs, transforma los pesos a formato MLX y los cuantiza a 4 bits, omitiendo las torres de vision y audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada. La model card del conversor documenta la perdida de calidad mediante divergencia KL y acuerdo top-1 frente a los pesos BF16 del propio modelo en formato MLX.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think), segun el modelo base.
- Capacidades de codigo y matematicas mejoradas respecto a generaciones anteriores de Gemma, segun la model card upstream.
- Function calling nativo y capacidades agenticas (multi-step reasoning) en el modelo base.
- Soporte multilingue de mas de 140 idiomas en el modelo base; esta conversion no documenta idiomas especificos.
- Vision y audio: no disponibles en esta conversion, ya que las torres correspondientes fueron omitidas.
- No se documentan capacidades adicionales especificas de esta cuantizacion.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con mlx-lm en un Mac mini M4 de 16 GB para probar prompts y flujos de generacion de texto sin GPU dedicada, gracias a los 5,3 GB de pesos cuantizados.
- Asistentes de texto en escritorio: integrar el modelo en aplicaciones macOS nativas que requieran generacion de texto offline con contexto de hasta 32K tokens.
- Generacion de codigo en local: usar el modelo para autocompletado o explicacion de codigo en entornos de desarrollo sin conexion, aprovechando las mejoras de coding del modelo base.
- Razonamiento multi-paso: emplear los modos de pensamiento configurables para tareas de analisis o resolucion de problemas en local.
- Experimentacion academica: comparar la calidad de la cuantizacion 4-bit frente a BF16 usando las metricas KL y top-1 documentadas, como base para estudios de compresion de modelos.
- Pipelines de CI/CD para pruebas de modelos: desplegar el modelo en runners macOS con Apple Silicon para validar prompts y respuestas sin depender de servicios en la nube.
- Evaluacion de function calling: probar integraciones de tool calling en local antes de migrar a variantes mayores o a la API de Google.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a los pesos BF16 en formato MLX, medidas con WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,282 GB | 0,026612 | 93,049% | 0,022053 | 93,833% | 6/7 |
| Xylolabs MLX 8-bit | 7,930153 GB | 0,007654 | 96,127% | 0,007133 | 96,196% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,3 GB solo para pesos; se requiere memoria adicional para KV cache y contexto.
- Hardware validado en la model card: Mac mini M4 (16 GB y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB), todos con contexto de 32K.
- Cabe en GPU de consumo con memoria unificada de Apple Silicon de 16 GB o superior; no se documenta soporte para GPU NVIDIA en esta conversion.
- Despliegue: mlx-lm version 0.32.2 (segun la model card); existe una version GGUF del mismo autor para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-4bit | 7,46 B | 32K (segun tabla de hardware) | MLX safetensors 4-bit | Apache 2.0 | Solo texto; sin torres de vision ni audio |
| Xylolabs/gemma-4-E4B-MLX-8bit | 7,46 B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,0077) a costa de 7,93 GB |
| Xylolabs/gemma-4-E4B-GGUF | 7,46 B | no disponible | GGUF | Apache 2.0 | Compatible con llama.cpp y Ollama |
| google/gemma-4-E4B (base) | 7,46 B | hasta 128K (modelos pequenos) | safetensors BF16 | Apache 2.0 | Multimodal completo (texto, imagen, audio) |

## Limitaciones y advertencias

- Esta conversion omite las torres de vision y audio: no puede procesar imagenes ni audio, a diferencia del modelo base.
- La cuantizacion 4-bit introduce perdida de calidad medible: KL de 0,0266 y acuerdo top-1 del 93,05% frente a BF16 en WikiText-2.
- La tabla de hardware de la model card limita el contexto a 32K, muy por debajo de los 128K-256K que declara la familia Gemma 4; conviene verificar el comportamiento real en contextos largos.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que se copio la licencia en el archivo LICENSE y que la conversion tiene avisos en NOTICE; conviene revisarlos antes de redistribuir.
- El modelo esta pensado exclusivamente para Apple Silicon con mlx-lm; no es directamente utilizable en GPU NVIDIA sin convertir a otro formato.
- Adopcion muy baja (97 descargas, 0 likes) y actualizaciones recientes: la estabilidad y el soporte a largo plazo no estan garantizados.
- No se dispone de informacion sobre idiomas especificos soportados en esta conversion, aunque el modelo base declara mas de 140.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Version GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit/blob/main/BENCHMARKS.md
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
