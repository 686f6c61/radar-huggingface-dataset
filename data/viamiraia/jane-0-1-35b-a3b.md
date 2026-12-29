# viamiraia/Jane-0.1-35B-A3B

## Resumen

Jane-0.1-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) disperso, publicado por el usuario viamiraia en Hugging Face. Acepta texto e imágenes como entrada y genera texto, con un total de 35.000 millones de parámetros y aproximadamente 3.000 millones activos por token. Incorpora razonamiento controlable mediante presupuesto de tokens y esfuerzo de razonamiento, además de soporte para llamadas a herramientas estructuradas.

El modelo destaca por una arquitectura híbrida poco convencional dentro de la familia Qwen4: 40 capas, de las cuales 30 son capas recurrentes Gated-DeltaNet de estado constante y solo 10 son de atención completa. Los metadatos del Hub indican 56.823.261.843 parámetros de pesos totales, un tamaño de repositorio de 113,7 GB y un formato de pesos en `.safetensors` BF16 distribuido en 31 shards.

Su relevancia práctica reside en la eficiencia de inferencia en hardware de consumo: al activar solo 8 de los 256 expertos ruteados por capa y usar recurrencia de estado constante en la mayoría de las capas, el autor ofrece paquetes cuantizados (NVFP4 vía Basalt y GGUF Q4_K_M) que permiten ejecutar el modelo en portátiles con 8 GB de VRAM y 64 GB de RAM, con ventanas de contexto de hasta 128K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (`qwen4exp`): 40 capas (30 Gated-DeltaNet recurrentes + 10 de atención completa) |
| Parametros totales | 35B (56.823.261.843 según metadatos del Hub); 256 expertos SwiGLU ruteados por capa (top-8 activos) + 1 experto compartido |
| Parametros activos | ~3,0B por token |
| Longitud de contexto | 131.072 (128K) tokens probados; 1.048.576 posiciones máximas de embeddings |
| Tipos de cuantizacion | BF16 (original), NVFP4 (Basalt/Basalt-Ada), Q4_K_M (GGUF) + mmproj BF16 |
| Idiomas soportados | No disponible |
| Licencia | `apache-2.0-and-third-party-notices` (licencia `other` con avisos de terceros en NOTICE.md) |
| Formato de pesos | `.safetensors` (31 shards, 105,8 GiB en BF16); GGUF en repo derivado |

## Arquitectura y entrenamiento

La arquitectura `qwen4_moe` (`qwen4exp`) combina recurrencia lineal con atención completa: de las 40 capas, 30 emplean Gated-DeltaNet (recurrentes de estado constante) y 10 usan atención completa. Cada capa dispone de 256 expertos SwiGLU ruteados, con 8 activos por token y un experto compartido adicional. Las modalidades son texto e imagen como entrada y texto como salida.

La model card no detalla el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí documenta la existencia de un borrador especulativo MTP (*Multi-Token Prediction*) incluido en el paquete Basalt para decodificación especulativa, y una gestión de caché KV orientada a multiturno: el formato de chat `qwen4` codifica `reasoning_effort` antes del mensaje de sistema, de modo que modificarlo a mitad de conversación invalida el prefijo cacheado y obliga a releer el prompt completo. La recomendación del autor es mantener fijo `reasoning_effort` y variar `reasoning_budget_tokens` por petición.

## Capacidades

- Generación de texto conversacional multiturno en formato de chat `qwen4`.
- Razonamiento controlable con modo de pensar (etiquetas think) y parámetros `reasoning_effort` y `reasoning_budget_tokens` ajustables por petición.
- Entrada de imágenes con salida textual (pipeline declarado `image-text-to-text`).
- Llamadas a herramientas estructuradas (*tool calling* / *function calling*).
- Razonamiento de múltiples pasos orientado a agentes (código, matemáticas y flujos de agente según los modos de muestreo recomendados).
- Ventana de contexto de 128K tokens probada.
- Soporte de cuantización para despliegue en GPU de consumo (8 GB VRAM) con descarga de expertos en frío a RAM del sistema.
- Decodificación especulativa mediante borrador MTP en el paquete Basalt.

## Casos de uso

- Asistente de programación local: con los ajustes de muestreo por defecto (temperatura 0,15, `min_p` 0,06, `reasoning_effort` medium y presupuesto de 1536 tokens) el modelo puede resolver tareas de escritura y revisión de código desde un portátil con 8 GB de VRAM usando el paquete GGUF o Basalt.
- Agentes con llamadas a herramientas: el soporte de *tool calling* estructurado permite integrarlo en pipelines de agente que encadenan consultas a APIs externas con razonamiento multi-paso.
- Análisis de documentos largos con imágenes: la combinación de 128K de contexto y entrada multimodal permite procesar informes extensos con gráficos o capturas en una sola ventana.
- Preguntas y respuestas rápidas sobre contexto extenso: el modo "Fast QA and long context" (`reasoning_effort` low, presupuesto 640 tokens, temperatura 0,25) está pensado para consultas de baja latencia sobre documentos largos.
- Razonamiento matemático profundo: el modo "Deep reasoning" (`reasoning_effort` high, presupuesto de 2304 a 4096 tokens) amplía la cadena de pensamiento para problemas que requieren mayor elaboración.
- Despliegue en servidor de desarrollo con LM Studio o `llama.cpp`: el comando documentado (`llama-server` con `Q4_K_M`, `mmproj` BF16, `-ngl 99`, offload de expertos a CPU y `-fa on`) permite servir el modelo con 64K de contexto en equipos sin GPU de gran VRAM.
- Escenarios de privacidad local: al ejecutarse íntegramente en hardware de escritorio con formatos cuantizados, es adecuado para cargas que no deben salir de la máquina, siempre que la licencia de avisos de terceros lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 110 GiB combinados de VRAM y RAM según la model card (31 shards, 105,8 GiB de pesos).
- NVFP4 (Basalt/Basalt-Ada): 31,5 GiB de paquete; en configuración `basalt_jane_4060.json` ocupa ~7,1 GiB de VRAM y ~20,9 GiB de RAM con 128K de contexto (NVIDIA Ada RTX 4060 o superior, o Blackwell).
- GGUF `Q4_K_M` + `mmproj` BF16: 32,2 GiB de paquete; con `lmstudio_jane_preset.json` ocupa ~4,2 GiB de VRAM y ~26,1 GiB de RAM con 64K de contexto.
- Caché KV: 128K tokens en `int8` ocupan aproximadamente 1,25 GiB.
- Cabida en GPU de consumo: sí, mediante cuantización; el autor plantea explícitamente portátiles de 8 GB de VRAM y 64 GB de RAM con expertos ruteados en frío en RAM del sistema.
- GPU recomendadas: RTX 4060 o superior (Ada) o Blackwell para Basalt NVFP4; para el formato BF16 se requiere un entorno con ~110+ GiB de VRAM/RAM combinados.
- Opciones de despliegue: Basalt / Basalt-Ada, LM Studio, `llama.cpp` (`llama-server`), `transformers` con `accelerate` y `tiktoken`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Sí se documenta el uso de decodificación especulativa con borrador MTP en Basalt.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la información proporcionada; la comparativa se limita a características estructurales de las alternativas citadas en la propia model card.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jane-0.1-35B-A3B | 35B totales / ~3,0B activos (MoE, 256 expertos, top-8) | 128K probado (1M posición máx.) | safetensors BF16 | apache-2.0-and-third-party-notices | Hub (viamiraia) |
| Jane-0.1-35B-A3B-Basalt | Mismo modelo base, NVFP4 + borrador MTP | 128K | NVFP4 (31,5 GiB) | apache-2.0-and-third-party-notices | Hub (variante cuantizada) |
| Jane-0.1-35B-A3B-GGUF | Mismo modelo base, Q4_K_M | 64K en preset de 8 GB VRAM | GGUF + mmproj BF16 (32,2 GiB) | apache-2.0-and-third-party-notices | Hub (variante cuantizada) |

No hay modelos externos comparados ni cifras de benchmark en la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero tampoco se detalla la composición del corpus de entrenamiento, lo que impide evaluar cobertura idiomática o sesgos de dominio.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan acotarlo.
- Idiomas soportados: no disponibles. La model card no especifica qué idiomas cubre, por lo que el uso en castellano u otros idiomas no está verificado.
- Licencia `other` con nombre `apache-2.0-and-third-party-notices`: antes de uso comercial es obligatorio revisar `LICENSE` y `NOTICE.md` para las atribuciones de terceros exigidas.
- El repositorio tiene 0 descargas y 0 likes, con fecha de creación 2026-12-28 y actualización el mismo día: hay que tratarlo como un modelo recién publicado y sin validación comunitaria.
- Para cargar en `transformers` se requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del autor.
- El cambio de `reasoning_effort` a mitad de conversación invalida la caché de prompt y provoca una relectura completa del prefijo; en producción conviene fijarlo y ajustar solo el presupuesto de razonamiento.
- La model card recomienda mantener `repetition_penalty` en 1,0 para no penalizar nombres de variables y símbolos matemáticos repetidos; usar valores distintos puede degradar la salida en código y matemáticas.
- El contexto máximo probado es 128K, aunque las posiciones máximas de embeddings sean 1.048.576; no hay evidencia de calidad a 1M de contexto.
- Los datos de cuantización y despliegue corresponden a repositorios derivados del mismo autor; no se verifican en la información disponible con motores estándar como vLLM u Ollama.

## Enlaces

- Modelo principal: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B
- Paquete NVFP4 (Basalt / Basalt-Ada): https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-Basalt
- Paquete GGUF (LM Studio / llama.cpp): https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-GGUF
- Avisos de licencia y terceros: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B/blob/main/NOTICE.md
