# RTorney/Qwen4-35B-A3B-Kurhah-GGUF

## Resumen

Qwen4-35B-A3B-Kurhah-GGUF es una cuantización GGUF de alta precisión del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por Ruben Torney (RTorney) bajo el sello Kurhah Local AI R&D. Se trata de una cuantización IQ4XS que conserva la totalidad de los 256 expertos del modelo original (0 % de poda) y está diseñada específicamente para ejecutarse en una única GPU de 24 GB, como la RTX 3090 o la RTX 4090, manteniendo la ventana de contexto completa de 262 144 tokens (256K) con caché KV en INT8 (q8_0).

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55 518 065 792 parámetros totales según el checkpoint en safetensors, de los cuales 3B están activos por token (según la denominación A3B). La cuantización Kurhah reduce el peso residente en VRAM a aproximadamente 18,56 GiB, delegando el componente PLE (probablemente positional/lookup embeddings) a RAM mediante carga lazy en formato Q4_0, lo que permite alojar los 10 240 expertos en VRAM sin offload de CPU.

Su relevancia actual radica en que hace viable el despliegue local de un MoE de 55B con contexto de 256K en hardware de consumo de gama alta, algo que normalmente requeriría múltiples GPUs o soluciones en la nube. Está pensada para su uso con llama.cpp y ofrece decodificación especulativa nativa mediante archivos MTP opcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos, modelo base Qwen4-35B-A3B |
| Parametros totales | 55 518 065 792 (55,5B) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 262 144 tokens (256K) |
| Tipos de cuantizacion | IQ4XS (principal), PLE lazy en Q4_0, MTP en Q4_0 y Q8_0, cache KV en q8_0 (INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 31,5 GB |
| Tamano del archivo principal | 29,29 GiB |
| VRAM residente estimada | ~18,56 GiB (mas 10,73 GiB de PLE lazy en RAM) |
| Expertos conservados | 256/256 (0 % podados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 55,5B parámetros totales y 3B activos por token, distribuidos en 256 expertos. La cuantización Kurhah se generó directamente desde el checkpoint oficial en BF16, sin poda de expertos, lo que preserva la capacidad completa del modelo original. La innovación principal de esta ficha es la ingeniería de despliegue: separa el componente PLE (10,73 GiB) a RAM con carga lazy (`TENSOR_READ_LAZY`), de modo que los pesos de los expertos y el resto de la red caben en 24 GB de VRAM con caché KV en INT8 para los 256K tokens de contexto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card de esta cuantización no lo detalla. La cuantización incluye soporte para decodificación especulativa nativa mediante archivos MTP (multi-token prediction) en Q4_0 y Q8_0, lo que acelera la generación en modo greedy.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Generación de código: la model card menciona benchmarks de decodificación especulativa en contexto de código (`K=3`, Code).
- Soporte de contexto largo: hasta 262 144 tokens con caché KV INT8.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con servicios de inferencia compatibles.
- Decodificación especulativa nativa mediante MTP opcional.
- Capacidades de visión: no incluidas en este repositorio; la model card remite al repo complementario Tarkh-Mobile para `mmproj`.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local con memoria larga: con 256K tokens de contexto y caché KV INT8, el modelo puede mantener conversaciones o sesiones de trabajo con documentos extensos en una sola GPU de 24 GB, sin recurrir a la nube.
- Análisis de repositorios de código completos: la ventana de 256K permite cargar varios archivos o un repositorio mediano en el contexto para tareas de revisión, refactorización o generación de tests, aprovechando la decodificación especulativa MTP para reducir latencia en código.
- Procesamiento de documentación técnica extensa: resumen, extracción de entidades o preguntas sobre manuales, contratos o informes de cientos de páginas, manteniendo coherencia gracias al contexto completo.
- Despliegue en estación de trabajo de investigación: investigadores con una RTX 3090 o 4090 pueden ejecutar un MoE de 55B con calidad cercana al BF16 (IQ4XS) para experimentos de evaluación y prompting sin depender de APIs externas.
- Generación aumentada por recuperación (RAG) con contexto masivo: al soportar 256K tokens, se pueden inyectar decenas de fragmentos recuperados sin truncar, reduciendo la pérdida de información típica de ventanas más cortas.
- Servicio de inferencia local compatible con endpoints: la etiqueta `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo como API HTTP en una máquina con una sola GPU, útil para prototipos y entornos de desarrollo internos.
- Evaluación comparativa de cuantizaciones: al conservar el 100 % de los expertos, sirve como referencia para medir la degradación de calidad frente a cuantizaciones podadas en tareas de razonamiento y código.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad (no de calidad) en una única RTX 3090 de 24 GB limitada a 280 W, con llama.cpp (`-ngl 999 -fa 1 -ctk q8_0 -ctv q8_0`) y los 10 240/10 240 expertos en VRAM:

| Profundidad de contexto | Cache KV | pp512 (tok/s) | pp2048 (tok/s) | tg128 T=1 (tok/s) | tg + mtp-Q4_0 K=3 (tok/s) |
|---|---:|---:|---:|---:|---:|
| d=0 | q8_0 (INT8) | 3 235,0 | 4 010,9 | 120,0 | 150,7 (mean_len=2,66) |
| d=8 192 | q8_0 (INT8) | 3 476,1 | 3 660,7 | 110,0 | no disponible |
| d=32 768 | q8_0 (INT8) | 3 247,0 | 3 426,5 | 92,0 | no disponible |
| d=262 144 (256K) | q8_0 (INT8) | 2 092,8 | 2 245,4 | 35,1 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~18,56 GiB residentes en GPU para el archivo IQ4XS, más 10,73 GiB de PLE en RAM (carga lazy en Q4_0).
- GPU objetivo: una única RTX 3090 o RTX 4090 de 24 GB. La model card indica que está diseñada para GPU de 24 GB con contexto completo de 256K en KV INT8.
- No cabe en GPUs de consumo de 8-16 GB; para esos casos el autor remite al repo complementario Tarkh-Mobile.
- Despliegue: llama.cpp (`llama-server`), con flags `-ngl 999 -fa 1 -c 262144 -ctk q8_0 -ctv q8_0`. Para decodificación especulativa, añadir `-md mtp-Qwen4-35B-A3B-Q4_0.gguf -ngld 999 --spec-draft-n-max 3`.
- Throughput medido en RTX 3090 a 280 W: 120 tok/s en generación pura a contexto 0 y 35,1 tok/s a 256K; prefill de 4 010,9 tok/s (pp2048) a contexto 0.
- Latencia: no se proporcionan cifras de latencia por petición; el throughput anterior sirve como referencia.
- vLLM, TGI u Ollama: no se mencionan en la model card; el formato GGUF es compatible principalmente con llama.cpp y derivados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de cuantizaciones alternativas en la información proporcionada, por lo que no es posible una comparativa rigurosa de rendimiento. A continuación se comparan únicamente las características técnicas conocidas:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Kurhah-GGUF (IQ4XS) | 55,5B totales / 3B activos | 256K | GGUF | Apache 2.0 | 1× GPU 24 GB + RAM |
| Qwen4-35B-A3B (BF16 original) | 55,5B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Multi-GPU / alta VRAM |
| Qwen4-35B-A3B-Tarkh-Mobile-GGUF | no disponible | no disponible | GGUF | no disponible | 8-16 GB RAM (movil) |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización IQ4XS introduce pérdida de precisión frente al BF16 original; no se han publicado evaluaciones de calidad que cuantifiquen esa degradación.
- El componente PLE se carga de forma lazy desde RAM (10,73 GiB), por lo que el rendimiento depende del ancho de banda de memoria del sistema y de tener RAM suficiente libre.
- El contexto completo de 256K reduce el throughput a 35,1 tok/s en la RTX 3090 medida; para cargas interactivas puede ser preferible limitar el contexto.
- La decodificación especulativa MTP requiere archivos adicionales del repo complementario y solo se ha medido en contexto corto (d=0).
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegarlo en producción.
- El repositorio tiene 0 likes y 658 descargas en el momento de la consulta; es una cuantización de terceros, no oficial de Qwen.
- No se mencionan soporte de visión, tool calling ni function calling en esta cuantización; para visión se remite a otro repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Kurhah-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo complementario (vision, MTP, movil): https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Perfil del autor: https://huggingface.co/RTorney
