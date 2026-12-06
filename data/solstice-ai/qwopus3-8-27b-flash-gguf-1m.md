# Solstice-AI/Qwopus3.8-27B-Flash-GGUF-1M

## Resumen

Qwopus3.8-27B-Flash-GGUF-1M es la suite de cuantizaciones GGUF publicada por Solstice-AI sobre el modelo base Jackrong/Qwopus3.8-27B-Flash, un modelo multimodal de generacion de texto e imagen con 27.320.697.856 parametros y una ventana de contexto nativa de 1.048.576 tokens (1M). El repositorio empaqueta el modelo en multiples niveles de cuantizacion (Q4 a Q8, incluyendo variantes Unsloth Dynamic), un proyector visual BF16 independiente y un modelo borrador para decodificacion especulativa.

El modelo se construye sobre la arquitectura Qwen3.5/Qwopus con generacion condicional y vision multimodal, y esta orientado a cargas de trabajo de contexto largo, razonamiento cientifico, ingenieria de software agentica y automatizacion de escritorio. Su relevancia actual radica en que ofrece una ventana de 1M tokens utilizable en hardware de consumo (desde 16 GB de VRAM con IQ4_XS) y en que la model card reporta resultados competitivos frente a modelos propietarios en SWE-bench Pro, LiveCodeBench v6 y OSWorld-Verified.

La licencia Apache 2.0 y el soporte para llama.cpp, Ollama, LM Studio y Unsloth lo convierten en una opcion practica para despliegue local y en entornos con requisitos de soberania de datos. El repositorio tiene 152,4 GB de tamano total y 1221 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 / Qwopus Conditional Generation con vision multimodal |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo, con soporte YaRN) |
| Tipos de cuantizacion | Q8_K_XL (UD), Q6_K_XL (UD), Q6_K (MTP), Q5_K_M (MTP), Q5_K_S (MTP), Q4_K_XL (UD), IQ4_XS (UD); proyector visual BF16; borrador DSpark Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de generacion condicional derivada de la familia Qwen3.5, con un cabezal de vision multimodal acoplado mediante un proyector independiente (`mmproj-BF16.gguf`, 0,87 GB) que se carga de forma separada en llama.cpp. El contexto de 1M tokens se soporta de forma nativa y se complementa con extension YaRN, segun las etiquetas del repositorio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion figura como no disponible.

La innovacion tecnica mas destacable del paquete es la inclusion de un modelo borrador DSpark de 0,88 GB (`speculative/Qwopus3.8-27B-DSpark-Q8_0.gguf`) para decodificacion especulativa, que acelera la generacion sin modificar la distribucion de salida. Las cuantizaciones marcadas como UD corresponden a Unsloth Dynamic v3.0, y varias variantes incorporan matrices de importancia (imatrix) para preservar calidad en bits bajos. El repositorio incluye notas de reproduccion en el directorio `reproduce/`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Vision multimodal: procesamiento de imagen y texto combinados mediante el proyector BF16.
- Razonamiento cientifico y resolucion de problemas de nivel avanzado (ARC-C Challenge).
- Generacion y refactorizacion de codigo, incluyendo tareas de ingenieria de software agentica.
- Automatizacion de escritorio y operacion de sistemas (OSWorld-Verified).
- Recuperacion precisa en contextos largos (prueba needle de 256K a 1M tokens con resultado bit-exacto reportado).
- Decodificacion especulativa mediante borrador DSpark para reducir latencia.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints y motores de inferencia estandar (llama.cpp, Ollama, LM Studio, Unsloth).

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepositorio de tamano medio y responder preguntas de arquitectura o localizar la causa de un fallo sin trocear el codigo en fragmentos.
- Agente de ingenieria de software: integrado en un pipeline de CI/CD, puede leer el fallo de un test, navegar por el arbol de fuentes, proponer un parche y validarlo, aprovechando su rendimiento reportado en SWE-bench Pro.
- Automatizacion de escritorio y RPA: el modelo puede interpretar capturas de pantalla y decidir acciones sobre interfaces graficas, adecuado para tareas de operacion de sistemas repetitivas.
- Asistencia documental con vision: extraccion de datos de facturas, formularios escaneados o graficos combinando el proyector visual con el contexto largo para procesar lotes de documentos en una sola sesion.
- Analisis de expedientes y documentacion tecnica extensa: contratos, normativas o manuales de cientos de miles de tokens que requieren preguntas cruzadas y trazabilidad de citas.
- Generacion de codigo en produccion: su soporte de tool calling y su ventana amplia permiten construir asistentes de IDE que mantienen el contexto del proyecto entre ediciones.
- Investigacion cientifica asistida: resolucion de problemas de razonamiento cientifico y sintesis de literatura tecnica en ingles y chino.
- Despliegue local con soberania de datos: al ser Apache 2.0 y ejecutable en llama.cpp, encaja en entornos sanitarios, legales o industriales donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

Resultados reportados en la model card del repositorio:

| Benchmark | Disciplina | Qwopus3.8-27B-Flash (1M) | Claude Opus 4.6 Max | GPT-4o |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7 % | 53,4 % | 48,9 % |
| LiveCodeBench v6 | Resolucion algoritmica | 90,3 % | 88,8 % | 72,8 % |
| QwenSWEBench | Refactorizacion de arquitectura compleja | 79,0 % | 63,8 % | 61,2 % |
| OSWorld-Verified | Automatizacion de escritorio y SO | 84,3 % | 72,7 % | 58,7 % |
| ARC-C (Challenge) | Razonamiento cientifico | 735 (8 bits) / 719 (4 bits) | ~710-720 | 63,8 % |
| Long-Context Needle | Recuperacion de 256K a 1M tokens | 100 % (bit-exacto) | Pass | Pass |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS 16,20 GB (16-24 GB), Q4_K_XL 18,42 GB (24 GB), Q5_K_S 17,67 GB (24 GB), Q5_K_M 18,19 GB (24-32 GB), Q6_K 20,89 GB (32 GB), Q6_K_XL 23,95 GB (32-48 GB), Q8_K_XL 30,15 GB (48-64 GB o mas).
- Proyector visual: 0,87 GB adicionales en BF16.
- Borrador especulativo DSpark: 0,88 GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5, RTX 5090 o A6000 (32-48 GB) para Q6, A100 80 GB o H100 para Q8 con contexto completo.
- Cabe en GPU de consumo: si, desde una RTX 4080 de 16 GB con IQ4_XS, aunque el contexto de 1M requiere memoria adicional para la cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Unsloth; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput: no disponibles de forma cuantificada; la decodificacion especulativa con DSpark esta pensada para reducir la latencia en generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Flash-GGUF-1M | 27,3B | 1M | Si | Apache 2.0 | GGUF |
| Qwen2.5-VL-32B | ~32B | 128K | Si | Apache 2.0 | safetensors, GGUF |
| Gemma 3 27B | 27B | 128K | Si | Gemma Terms | safetensors, GGUF |
| Llama 3.3 70B | 70B | 128K | No | Llama Community | safetensors, GGUF |

La ventaja principal frente a estas alternativas es la combinacion de contexto de 1M tokens con vision y licencia Apache 2.0 en un tamano de 27B desplegable en hardware de consumo. No se dispone de comparaciones directas de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de recuperacion de hechos y en contextos muy largos.
- Los benchmarks de la model card estan autoevaluados por el autor del repositorio; no se han verificado de forma independiente en la informacion disponible.
- El contexto de 1M tokens consume una cantidad considerable de memoria para la cache KV, lo que puede impedir alcanzar la ventana completa en GPU de consumo.
- Las cuantizaciones de 4 bits pueden degradar el rendimiento en tareas de razonamiento; la propia model card reporta una caida de ARC-C de 735 a 719 entre 8 y 4 bits.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Jackrong/Qwopus3.8-27B-Flash y de los componentes Qwen subyacentes.
- El repositorio ocupa 152,4 GB, por lo que la descarga completa requiere espacio en disco significativo; conviene descargar solo el archivo de cuantizacion necesario.
- No hay informacion publicada sobre sesgos especificos, datos de entrenamiento ni procesos de alineacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-GGUF-1M
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash
- Organizacion Qwen: https://huggingface.co/Qwen
- Notas de reproduccion: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-GGUF-1M/tree/main/reproduce
- Perfil del autor: https://huggingface.co/Solstice-AI
