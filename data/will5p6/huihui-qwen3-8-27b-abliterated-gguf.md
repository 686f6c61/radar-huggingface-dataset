# Will5p6/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una distribucion no oficial del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Will5p6 en Hugging Face bajo el paraguas del proyecto huihui-ai. Se trata de una version "abliterated" (sin rechazos) del modelo base, convertida a formato GGUF y empaquetada en multiples variantes de cuantizacion, desde BF16 hasta esquemas ternarios de 2 bits. El pipeline declarado es image-text-to-text, lo que indica que el modelo base incorpora capacidades multimodales de vision.

El modelo conserva la arquitectura del Qwen3.8-27B original, con 27.320.697.856 parametros totales confirmados en safetensors, y anade una ventana de contexto que el autor documenta como ampliable hasta 1.048.576 tokens mediante escalado YaRN sobre un contexto nativo de 262.144. La relevancia actual radica en que combina tres tendencias: modelos de razonamiento de gran contexto, despliegue en hardware de consumo mediante GGUF, y tecnicas de abliteration para eliminar comportamientos de rechazo.

El repositorio es eminentemente experimental: incluye series derivadas de otros modelos (Underdog-Saluki, Swift, Ternary-Bonsai, GSQ-RCO, UD-DW) a las que se han ablacionado solo determinadas capas, con avisos explicitos de que son validaciones de concepto. El tamano del repo (865,3 GB) refleja la acumulacion de todas estas variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (tag hybrid-attention) y MTP; detalles completos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 nativo; hasta 1.048.576 con YaRN (rope-scale 4) segun la model card |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, ternario 2-bit (PTQ1/Q2_K/Q3_K), series UD, UD-DW, GSQ-RCO, Swift, Underdog-Saluki, Ternary |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj separado para vision); transformers como libreria declarada |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida (tag hybrid-attention), componentes MTP (multi-token prediction) y un modulo visual separado que se carga mediante el fichero mmproj en llama.cpp. Los tags del repositorio mencionan ssm_out entre los tensores sujetos a ablacion, lo que sugiere presencia de componentes de espacio de estados (SSM) en la arquitectura hibrida, aunque la model card no detalla la proporcion entre capas de atencion y capas SSM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo original.

La innovacion principal de esta distribucion es el proceso de abliteration: se identifican las direcciones de activacion asociadas a rechazos y se proyectan fuera de los pesos, sin usar TransformerLens (implementacion "cruda" segun el autor). En las series derivadas se ablacionan solo las capas 17 a 52 o 22 a 52 (indexacion 0-based), dejando intactas las primeras capas, el modulo MTP y el visual. Ademas, los tensores criticos (token_embd, output, ffn_down, ssm_out, attn_output) se promocionan a Q8_0 o BF16 en las variantes K_L y Q8_0_L para preservar calidad, lo que rompe la monotonia habitual de tamanos entre cuantizaciones. El autor proporciona un parche (patch-unsloth) de 27 pesos nuevos para aplicar la ablacion sobre las cuantizaciones de unsloth sin duplicar almacenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (--jinja en llama-server).
- Razonamiento y cadenas de pensamiento: el modelo base Qwen3 incluye modo thinking con etiquetas think; la model card no detalla su comportamiento tras la ablacion.
- Capacidades multimodales image-text-to-text: comprension de imagenes mediante el proyector mmproj.
- Procesamiento de contexto muy largo: hasta 1M tokens con YaRN, util para documentos extensos y conversaciones prolongadas.
- Capacidades de codigo y matematicas: heredadas del modelo base Qwen3.8-27B, sin datos especificos publicados en esta ficha.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no confirmado explicitamente en la model card.
- Comportamiento sin rechazos (uncensored): responde a peticiones que el modelo base rechazaria, por diseno de la abliteration.

## Casos de uso

- Procesamiento de documentos largos: con 262.144 tokens nativos y hasta 1.048.576 con YaRN, permite analizar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, usando llama-server con rope-scaling yarn.
- Analisis de imagenes en local: el pipeline image-text-to-text y el fichero mmproj permiten describir, extraer datos o razonar sobre capturas, diagramas y fotografias en hardware propio, sin depender de APIs externas.
- Investigacion sobre alineacion y seguridad: la version abliterated sirve como objeto de estudio para medir como la eliminacion de direcciones de rechazo afecta a la utilidad, la coherencia y los sesgos, comparando con el modelo base original.
- Despliegue en estaciones de trabajo con dos GPU: la configuracion documentada con 2x RTX 6000 Pro en BF16 y contexto de 1M sirve para prototipos de asistentes con memoria de trabajo muy extensa.
- Experimentacion con cuantizaciones extremas: las variantes ternarias de 2 bits y UD-IQ1_S permiten evaluar la viabilidad de modelos de 27B en dispositivos con memoria muy limitada, usando el fork PrismML-Eng/llama.cpp para los kernels ternarios.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o material editorial que el modelo base rechazaria por sus filtros, con la advertencia de que la calidad tras la ablacion puede degradarse en tareas sensibles.
- Evaluacion comparativa de tecnicas de cuantizacion: las series K_L, Q8_0_L, UD, UD-DW, GSQ-RCO y Swift permiten medir el impacto de distintas estrategias (promocion de tensores, imatrix, ablacion parcial) sobre la perplejidad y la calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo describe configuraciones de ejecucion y metodos de cuantizacion.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54,6 GB solo para pesos (27,32B parametros x 2 bytes), mas el proyector visual y la cache KV; la configuracion documentada usa 2x RTX 6000 Pro (48 GB cada una) con cache K/V en BF16 y contexto de 1M.
- VRAM estimada en Q8_0_L: en torno a 29 GB de pesos; en Q4_K_L, aproximadamente 15-16 GB; las variantes ternarias de 2 bits y UD-IQ1_S quedan en el rango de 6-8 GB, aunque con perdida de calidad notable.
- GPU recomendadas: 2x RTX 6000 Pro o A100/H100 de 80 GB para BF16 con contexto largo; RTX 4090 (24 GB) para cuantizaciones Q4_K_L o Q5_K_L con contexto moderado; GPUs de 8-12 GB solo con cuantizaciones de 2-3 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_L o inferior, y en GPUs de 8 GB con las variantes ternarias o IQ1_S, a costa de calidad.
- Opciones de despliegue: llama.cpp (llama-server) es el camino documentado; las variantes ternarias requieren el fork PrismML-Eng/llama.cpp y no funcionan en llama.cpp estandar; Ollama y vLLM no estan confirmados para estas variantes; la libreria transformers figura como declarada pero el formato principal es GGUF.
- Latencia y throughput: no disponibles. La model card solo aporta flags de ejecucion (-ngl 99, -fa on, batch 4096, ubatch 1024) sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated (este) | 27,32B | 262K nativo / 1M con YaRN | apache-2.0 | GGUF | Sin rechazos, multimodal, multiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,32B | no disponible en la informacion | apache-2.0 | safetensors | Modelo original con alineacion de seguridad intacta |
| unsloth/Qwen3.8-27B-GGUF | 27,32B | no disponible | apache-2.0 | GGUF (UD, IQ1_S a BF16) | Cuantizaciones dinamicas de referencia, sin ablacion |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B aprox. | no disponible | no disponible | GGUF ternario | Requiere fork de llama.cpp con kernels ternarios |

La comparativa de rendimiento entre estas variantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration es una tecnica "cruda" y de prueba de concepto segun el propio autor; puede degradar la coherencia, el razonamiento y la calidad general del modelo en tareas que no tienen relacion con los rechazos eliminados.
- Riesgo elevado de contenido danino: al eliminar los mecanismos de rechazo, el modelo puede generar instrucciones peligrosas, contenido ilegal o material ofensivo; no es adecuado para aplicaciones orientadas al publico sin filtros externos.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el modelo hereda los del base Qwen3.8-27B y la ablacion puede alterar su calibracion.
- Alucinacion: sin datos publicados; los modelos de gran contexto con escalado YaRN agresivo (factor 4) suelen degradar la fidelidad en posiciones intermedias del contexto.
- Las series derivadas (Swift, Underdog-Saluki, Ternary, GSQ-RCO, UD-DW) ablacionan solo parte de las capas y son validaciones experimentales; el autor advierte que pueden incluir avisos y que los tamanos tras conversion difieren del GGUF original.
- Las variantes ternarias no funcionan en llama.cpp estandar: requieren el fork PrismML-Eng/llama.cpp, lo que limita el soporte y la portabilidad.
- Las cuantizaciones K_L no son estandar: Q2_K_L puede ocupar mas que Q3_K o Q4_K por la promocion de tensores a Q8_0, lo que complica la planificacion de almacenamiento y VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento del registro, sin validacion de la comunidad; la fecha de creacion (2026-12-07) y el tamano de 865,3 GB sugieren un artefacto reciente y no contrastado.
- Licencia apache-2.0 declarada, pero la condicion de modelo derivado de Qwen3.8-27B obliga a verificar los terminos del modelo base antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza un rendimiento equilibrado fuera del ingles y el chino del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Will5p6/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones de referencia unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio de referencia de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Serie ternaria de origen: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Serie GSQ-RCO de origen: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Underdog-Saluki de origen: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Serie Swift de origen: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Directorio del proyecto huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
