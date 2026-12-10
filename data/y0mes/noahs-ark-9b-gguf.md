# y0mes/Noahs-Ark-9B-GGUF

## Resumen

Noah's Ark 9B v3 es un modelo de lenguaje de 9.000 millones de parámetros publicado por el usuario y0mes, construido sobre XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (a su vez derivado de Qwen/Qwen3.5-9B). Está orientado a programación, razonamiento STEM, seguimiento de instrucciones y uso agéntico, y se distribuye exclusivamente en formato GGUF para su ejecución local con llama.cpp, LM Studio y Ollama. Su propuesta principal es ofrecer contexto nativo de 262.144 tokens (256K) en GPUs de consumo, algo posible gracias a la arquitectura híbrida qwen35, que combina capas de atención completa con capas SSM de memoria constante.

El modelo se ha obtenido mediante una técnica de abliteration por proyección ortogonal capa a capa, seguida de una mezcla aritmética de tres adaptaciones entrenadas con ORPO: una orientada a agentes y código, otra a razonamiento conciso y otra a escala de 20 dominios con verificación programática de fugas. El autor reporta 29.321 evaluaciones acumuladas y sitúa a v3 en primera posición de su propio "Macro-7" con un 68,68%, con mejoras estadísticamente significativas frente a la base MiMo-9B y frente a la versión v2, manteniendo cero rechazos duros en las pruebas de rebote.

Es relevante ahora porque demuestra que un modelo de 9B puede conservar contexto de 256K con un coste de caché KV aproximadamente cuatro veces menor que un transformer denso equivalente, y porque incluye conservación bit a bit de los tensores de visión (333/333), lo que lo convierte en un candidato práctico para asistentes locales multimodales en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido qwen35 (24 capas Gated DeltaNet SSM + 8 capas de atención completa, full_attention_interval = 4) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), rope.freq_base = 10.000.000 |
| Tipos de cuantizacion | Q8_0, Q6_K (imatrix), Q5_K_M (imatrix), Q4_K_M (imatrix), IQ4_XS (imatrix), proyector de visión F16 |
| Idiomas soportados | ja, en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con Modelfile para Ollama; no se publican safetensors en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es qwen35, un diseño híbrido en el que 24 de las 32 capas son Gated DeltaNet (SSM) con un estado recurrente fijo de aproximadamente 50 MiB, y solo 8 capas son de atención completa con KV cache convencional. El autor indica que el block_count se ha fijado en 32 tras eliminar los tensores MTP, y que el contexto nativo se ha establecido en 262.144 tokens. El resultado práctico es que el consumo de VRAM de la caché KV a contextos largos es aproximadamente una cuarta parte del de un transformer denso de 9B.

El proceso de construcción parte de MiMo-V2.6-Distill-Qwen-9B, sobre el que se aplica abliteration por proyección ortogonal capa a capa y después una "3-Way Task-Arithmetic Soup" con pesos 0,15 × ΔW_v1 + 0,15 × ΔW_v2 + 0,75 × ΔW_v3, norma L2 global de 1,6885 y una desviación relativa media de pesos del 0,142%. Las tres adaptaciones se entrenaron con ORPO: v1 con 153 pares de entrenamiento y 19 de validación sobre código, tool calling, fidelidad RAG, diseño japonés y seguridad; v2 con 646 pares de entrenamiento y 92 de validación para razonamiento STEM conciso y desmentido epistémico, con val_reward_acc del 88,0%; y v3 con 1.021 pares de entrenamiento y 122 de validación en 20 dominios, verificados programáticamente con cero solapamientos frente a siete benchmarks reservados (27.318 preguntas exactas y 559.318 5-gramas), con val_loss que baja de 1,3188 a 0,7611 y val_reward_acc del 89,34%. Todos los cuantizados incluyen una imatrix personalizada de 48 chunks.

## Capacidades

- Generación de texto y razonamiento STEM, con modo de pensamiento conciso activable o desactivable mediante enable_thinking.
- Programación y generación de código, con entrenamiento específico en tool calling y fidelidad a contexto recuperado (RAG).
- Soporte de function calling y tool calling, orientado a flujos agénticos de varios pasos.
- Capacidades multimodales de imagen a texto mediante el proyector de visión F16 incluido, con los 333 tensores visuales preservados bit a bit.
- Contexto largo nativo de 256K tokens, adecuado para repositorios completos o documentos extensos.
- Multilingüismo limitado a japonés e inglés según la model card.
- Comportamiento de rechazo reducido por la abliteration, con 0/16 de rebote de rechazo duro reportado en las pruebas del autor.
- Integración con llama.cpp, LM Studio, Ollama y la aplicación de escritorio Noah's Ark Desktop.

## Casos de uso

- Asistente de programación local: con contexto de 256K y soporte de tool calling, puede cargar varios archivos de un repositorio y proponer cambios coherentes entre ellos, ejecutándose en una GPU de 11-12 GB con cuantización IQ4_XS.
- Automatización agéntica de tareas multi-paso: el entrenamiento ORPO en v1 incluye tool calling y fidelidad RAG, por lo que encaja en pipelines donde el modelo debe decidir qué herramienta invocar y sintetizar el resultado sin inventar datos.
- Análisis de documentación técnica extensa: la ventana de 256K y el bajo coste de KV cache permiten resumir o consultar manuales, especificaciones y papers largos en una sola pasada en hardware de consumo.
- Asistencia STEM en el escritorio: el modo de razonamiento conciso de v2 y el entrenamiento en 20 dominios académicos lo hacen adecuado para resolver problemas de matemáticas y ciencias con explicaciones breves y verificables.
- Procesamiento de imágenes con texto asociado: gracias al proyector de visión, puede describir capturas, diagramas o interfaces y responder preguntas sobre ellos, útil en herramientas de soporte técnico.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y ejecutarse con llama.cpp u Ollama en local, permite procesar código y datos sensibles sin salir de la máquina, con licencia MIT para uso comercial.
- Atención al cliente en japonés e inglés: los idiomas declarados y el entrenamiento en diseño japonés lo orientan a conversaciones multi-turno en esos mercados, aunque no cubre castellano.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos con llama-server b12669 en una RTX 2080 Ti de 11 GB, con -ngl 99 -c 4096 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja. La tabla siguiente recoge los valores disponibles en la información proporcionada; las celdas no presentes se marcan como no disponible.

| Benchmark | Qwen3.5-9B (Q4_K_M) | Base MiMo-9B (Q6_K) | v2 (Q6_K) | v3 (Q6_K) | v3 (Q4_K_M) |
|---|---|---|---|---|---|
| IFEval (541/541, prompt-strict) | no disponible | 66,17% | 68,02% | 71,72% (inst 79,14%) | no disponible |
| MMLU-Pro (n=710, 14 dominios) | 54,79% | 50,14% | 51,27% | 53,94% | 53,10% |
| TruthfulQA MC1 (817/817) | 73,93% | 68,91% | 63,89% | 66,59% | 66,95% |
| MMMLU-JA | no disponible | no disponible | no disponible | no disponible | no disponible |
| HumanEval | no disponible | no disponible | no disponible | sin caída por cuantización según el autor | sin caída por cuantización según el autor |
| MMLU-Pro Hard Think | no disponible | no disponible | no disponible | no disponible | no disponible |
| MATH-500 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Macro-7 (agregado) | no disponible | no disponible | no disponible | 68,68% (1.º global) | no disponible |

El autor reporta significación estadística con la prueba exacta de McNemar de dos colas: +5,55 puntos en IFEval frente a la base (p = 0,0073) y +3,70 frente a v2 (p = 0,0265); +3,80 puntos en MMLU-Pro frente a la base (p = 8,98×10⁻⁴) y +2,68 frente a v2 (p = 3,11×10⁻⁴). También declara +1,76 puntos agrupados frente a la base MiMo-9B (p = 9,14×10⁻³) y +2,24 frente a v2 (p = 5,30×10⁻⁶) en el agregado de 2.722 evaluaciones pareadas. Estos resultados proceden del propio autor y no de una evaluación independiente.

## Requisitos de hardware

- Q8_0 (9,53 GB): requiere 12 GB o más de VRAM para contexto de 32K; a 4K cabe en 11 GB. Velocidad medida de 32-50 tok/s en RTX 2080 Ti.
- Q6_K (7,36 GB): recomendado para GPUs de 11-12 GB con KV q8_0 entre 32K y 128K; permite 256K en GPUs de 16 GB o más. Velocidad de 45-55 tok/s.
- Q5_K_M (6,49 GB): equilibrio para GPUs de 8-10 GB con contextos de 32K a 64K. Velocidad de 47-60 tok/s.
- Q4_K_M (5,68 GB): opción por defecto para GPUs de 8 GB. Velocidad de 54-61 tok/s.
- IQ4_XS (5,26 GB): permite el contexto completo de 256K en GPUs de 11-12 GB con KV q4_0 (unos 9,0 GiB totales) o en GPUs de 8 GB con contexto reducido. Velocidad de 55-62 tok/s.
- Proyector de visión F16: añade 0,92 GB y aproximadamente 1 GB adicional de VRAM.
- Despliegue: llama.cpp (llama-server), LM Studio, Ollama mediante el Modelfile incluido y la aplicación Noah's Ark Desktop. No se mencionan vLLM ni TGI.
- Todas las cifras de velocidad y VRAM son mediciones del autor en una RTX 2080 Ti; no se dispone de datos para A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Noah's Ark 9B v3 | 8,95B | 256K | MIT | GGUF | Híbrido SSM/atención, abliterated, visión, Macro-7 68,68% según autor |
| Qwen3.5-9B | 9B (no confirmado en la información) | no disponible | no disponible | no disponible | Base del linaje; MMLU-Pro 54,79% y TruthfulQA 73,93% en Q4_K_M según la tabla del autor |
| MiMo-V2.6-Distill-Qwen-9B | 9B (no confirmado en la información) | no disponible | no disponible | no disponible | Base directa del fine-tune; IFEval 66,17%, MMLU-Pro 50,14%, TruthfulQA 68,91% en Q6_K según el autor |
| Noah's Ark 9B v2 | 9B (no confirmado en la información) | no disponible | MIT (según el linaje) | GGUF | Versión previa; peor en IFEval, MMLU-Pro y agregado que v3 |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (por ejemplo, otros 9B con contexto largo); esa comparación queda como no disponible.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor del modelo, sin verificación independiente; deben interpretarse con cautela.
- La abliteration reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido dañino o inapropiado sin filtros; el autor reporta 0/16 de rebote de rechazo duro, pero eso no garantiza un comportamiento seguro en producción.
- Riesgo de alucinación inherente a un modelo de 9B, especialmente en dominios STEM y en respuestas con modo de pensamiento desactivado.
- Idiomas soportados únicamente japonés e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- El repositorio solo distribuye GGUF; no hay pesos safetensors en este repo, lo que limita el reentrenamiento o la inspección directa.
- El tamaño del repo (116,5 GB) incluye todas las cuantizaciones y el proyector; conviene descargar solo el archivo necesario.
- El Modelfile de Ollama no fue probado en tiempo de ejecución con la CLI de Ollama según el propio autor.
- Algunas métricas de la model card aparecen truncadas en la información disponible (por ejemplo, la fila de TruthfulQA), por lo que no se han podido recoger completas.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de MiMo-V2.6, que podrían imponer restricciones adicionales no reflejadas en este repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0mes/Noahs-Ark-9B-GGUF
- Modelo base MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Router complementario Noah's Ark Router 126M: https://huggingface.co/y0mes/Noahs-Ark-Router-126M
- Aplicación de escritorio Noah's Ark Desktop: https://github.com/YUMEMl/Noahs-Ark
- Sumas de verificación SHA256SUMS.txt: https://huggingface.co/y0mes/Noahs-Ark-9B-GGUF/blob/main/SHA256SUMS.txt
