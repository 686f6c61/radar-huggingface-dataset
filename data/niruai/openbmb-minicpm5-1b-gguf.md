# niruai/openbmb-MiniCPM5-1B-gguf

## Resumen

MiniCPM5-1B-GGUF es una colección de cuantizaciones en formato GGUF del modelo openbmb/MiniCPM5-1B, publicada por niruai (NIRU AI, un laboratorio independiente con sede en India). El modelo base es un transformer denso de 1.080.632.832 parámetros (679.552.512 sin embeddings) desarrollado por OpenBMB, pensado para despliegue en dispositivo, agentes de código locales, flujos de tool calling y razonamiento híbrido.

Su relevancia radica en la combinación de tamaño reducido (1B), ventana de contexto de 131.072 tokens y soporte nativo de razonamiento conmutables mediante plantilla de chat, todo bajo arquitectura estándar `LlamaForCausalLM`, lo que permite ejecutarlo sin modificaciones en llama.cpp, Ollama, LM Studio y Termux en Android. El repositorio ofrece cuantizaciones desde Q2_K_S (466 MB) hasta Q8_0 (1.15 GB), además de la matriz de importancia (imatrix) y sus shards para reproducir o generar cuantizaciones propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `LlamaForCausalLM` (`llama` en GGUF), 24 capas, GQA con 16 cabezas Q y 2 cabezas KV |
| Parámetros totales | 1.080.632.832 (679.552.512 no-embedding) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, Q2_K, Q2_K_S; imatrix incluida para cuantización personalizada |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en formato safetensors según el repo openbmb/MiniCPM5-1B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal densa estándar con 24 capas y atención por consultas agrupadas (GQA) con 16 cabezas de consulta y 2 cabezas KV, lo que reduce de forma notable la memoria de la caché KV y permite sostener contextos largos con poca RAM. Los pesos en este repositorio son conversiones a GGUF de 2 a 8 bits, generadas con `llama-quantize` y una matriz de importancia (imatrix) calibrada, cuyos artefactos (fichero de 2,83 MB y directorio de shards) se publican para permitir re-cuantizaciones reproducibles.

Según la model card, el post-entrenamiento del modelo base incluye SFT en varias etapas (razonamiento profundo y razonamiento híbrido), profesores de RL especializados y destilación on-policy (OPD) hacia el modelo final de 1B. Para más detalles de entrenamiento y benchmarks, la card remite a la model card original de openbmb/MiniCPM5-1B.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento híbrido conmutable mediante el parámetro `enable_thinking` de la plantilla de chat: modo Think (razonamiento deliberado, matemáticas y código) y modo No Think (respuesta rápida).
- Tool calling nativo con generación de llamadas en estilo XML, orientado a flujos de agentes locales.
- Razonamiento multi-paso y soporte de agentes con trazas que aprovechan la ventana de 128K tokens.
- Capacidades de programación y asistencia de código en local.
- Ejecución en CPU (incluido Android vía Termux) y con offload a GPU opcional.

## Casos de uso

- Asistentes en dispositivo móvil: con cuantización Q4_K_M (688 MB) o Q6_K (892 MB) el modelo cabe en móviles Android con 2-3 GB de RAM libre y funciona vía Termux y llama.cpp sin dependencias de red.
- Agentes locales de tool calling: el modelo genera llamadas a herramientas en estilo XML de forma nativa, lo que permite orquestar pipelines locales de automatización (sistema de ficheros, APIs locales, cálculos) sin exponer datos a servicios externos.
- Asistente de código en IDE o terminal: con el modo Think y temperatura recomendada de 0,9, puede completar tareas de programación y explicación de código en equipos sin GPU dedicada.
- Chat multi-turno con contexto largo: la ventana de 128K permite mantener conversaciones extensas o resumir documentos largos; la GQA mantiene bajo el consumo de caché KV.
- Procesamiento y resumen de documentos en inglés o chino en entornos con hardware modesto, aprovechando el tamaño de 1B y el formato GGUF.
- Investigación en cuantización: la imatrix y sus shards publicados permiten reproducir cuantizaciones, comparar tiers (Q2 a Q8) y medir pérdida de calidad en tareas de razonamiento.
- Educación y prototipado de agentes: al ser Apache 2.0 y ejecutarse en CPU, es adecuado para laboratorios y aulas con equipos básicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite a la model card original de openbmb/MiniCPM5-1B para los benchmarks completos.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamaño del fichero cuantizado más 0,5-1,5 GB adicionales según la longitud de contexto (más si se llega cerca de 128K en trazas de agente).
- Tamaños de referencia: Q2_K_S 466 MB, Q2_K 486 MB, Q3_K_S 548 MB, Q3_K_M 583 MB, Q4_K_S 668 MB, Q4_K_M 688 MB, Q6_K 892 MB, Q8_0 1.15 GB.
- GPU recomendadas: no especificadas por el autor; el modelo está optimizado para CPU y offload opcional a GPU (funciona con cualquier GPU compatible con llama.cpp).
- Cabe en GPU de consumo: sí; por ejemplo, cualquier GPU con 2 GB o más de VRAM puede cargar Q4_K_M o Q6_K.
- Despliegue: llama.cpp, Ollama, LM Studio y Termux en Android, sin forks ni parches; compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles de forma numérica; la card indica ejecución rápida en CPU, con la opción `--no-repack` para reducir el pico de RAM a cambio de algo de velocidad en CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B (este repo, GGUF) | 1,08B | 128K | Apache 2.0 | GGUF en este repo; base en openbmb/MiniCPM5-1B | Tool calling XML, razonamiento híbrido conmutable |
| openbmb/MiniCPM5-1B (base) | 1,08B | 128K | Apache 2.0 | Hugging Face (formato original) | Mismo modelo sin cuantizar; benchmarks en su card |
| Alternativas 1B de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- El autor advierte de pérdida de calidad notable en Q2_K y mayor aún en Q2_K_S; para uso en producción se recomienda Q4_K_M como mínimo y Q6_K o Q8_0 si la memoria lo permite.
- Riesgo de alucinación inherente a modelos de 1B parámetros; conviene validar salidas en tareas críticas.
- Sesgos no documentados en la información disponible.
- El tool calling en estilo XML requiere que el runtime o el prompt del agente interprete ese formato; no es el formato JSON estándar de muchas integraciones.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base debe citarse conforme a la licencia.
- En CPU, `llama.cpp` puede reservar un buffer de repacking que incremente el pico de RAM por encima del tamaño del fichero; usar `--no-repack` si el presupuesto de memoria es ajustado.
- El repositorio es una cuantización de terceros (niruai), no una publicación oficial de OpenBMB; la calidad depende del proceso de cuantización y de la imatrix incluida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niruai/openbmb-MiniCPM5-1B-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Instagram de NIRU AI: https://www.instagram.com/niruailab
