# npario/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive es una variante "sin censura" (uncensored) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario npario a partir del trabajo de HauhauCS. El modelo mantiene íntegras las capacidades del original (razonamiento, código, agentes, visión) pero elimina los rechazos de contenido, con el objetivo declarado de conseguir "0/465 refusals" en pruebas del autor. Se distribuye exclusivamente en formato GGUF, pensado para ejecutarse en runtimes locales como llama.cpp.

La arquitectura es un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, según el nombre del modelo. Los metadatos del Hub indican 56.376.690.561 parámetros en los pesos completos, cifra que corresponde a la suma de los 35B del modelo de lenguaje más la tabla de embeddings n-gram (Engram) y la cabeza MTP. Incluye soporte multimodal de visión mediante un proyector separado en F16.

Su relevancia radica en que cada cuantización conserva la cabeza MTP nativa de Qwen4 (con pesos actualizados en diciembre) para decodificación especulativa de stock, con una mejora declarada de hasta un 13 % de velocidad sobre MTP estándar. La variante "Aggressive" prioriza la respuesta directa sin deliberación previa de cumplimiento, a diferencia de la variante "Balanced" del mismo autor, orientada a fiabilidad en contextos agénticos largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y cabeza MTP nativa (según la model card) |
| Parámetros totales | 35B (nombre del modelo); 56.376.690.561 en los pesos completos del Hub (incluye Engram y MTP) |
| Parámetros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q8_K_P, Q6_K_P, Q5_K_P, Q4_K_P, Q3_K_P, IQ4_XS, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M; proyector de visión mmproj F16 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other") |
| Formato de pesos | GGUF (texto) y GGUF mmproj F16 para visión |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, un transformer híbrido con MoE de 35B parámetros totales y 3B activos. Según la model card, incorpora una tabla de embeddings n-gram (Engram) de 21,76 GB almacenada en Q8_0 en todas las cuantizaciones de texto, y una cabeza MTP (multi-token prediction) nativa con pesos actualizados por Qwen en diciembre, que habilita decodificación especulativa de stock con hasta un 13 % de velocidad adicional frente al MTP estándar. El autor menciona un tratamiento específico de la "atención híbrida" de Qwen4, aunque no detalla su configuración.

No se proporcionan datos sobre el dataset de entrenamiento, número de tokens, composición, ni sobre el proceso de alineación (RLHF/DPO). El autor afirma explícitamente que no se han modificado datasets ni capacidades respecto al modelo base: se trata de un ajuste de censura, no de un reentrenamiento. Las cuantizaciones se generaron con imatrix y con un perfil propio denominado K_P ("Perfect") que, según la model card, sube la calidad equivalente en 1-2 niveles a cambio de un 5-15 % de tamaño adicional, con gestión dedicada de la atención híbrida, el enrutado MoE, la tabla Engram y la cabeza MTP.

## Capacidades

- Generación de texto, razonamiento, programación y matemáticas: hereda las capacidades del Qwen4-35B-A3B base.
- Visión multimodal (image-text-to-text): soportada mediante el proyector mmproj F16 separado, compatible con todas las cuantizaciones de texto.
- Tool calling y function calling: etiquetada como "agentic" por el autor; el modelo base de Qwen4 soporta uso de herramientas.
- Agentes y razonamiento multi-paso: indicada para flujos agénticos, aunque el autor recomienda la variante "Balanced" para trabajo agéntico crítico o de contexto largo.
- Multilingüe: inglés y chino como idiomas principales, con soporte multilingüe general.
- Modo sin censura: la variante Aggressive no rechaza peticiones y responde directamente; puede añadir avisos breves heredados del entrenamiento base, pero siempre genera el contenido solicitado.
- Roleplay y conversación: etiquetada como "roleplay", "rp" y "conversational".

## Casos de uso

- Investigación en seguridad y jailbreaks: sirve como sujeto de estudio para medir la tasa de rechazo y evaluar mecanismos de alineación, comparando sus "0/465 refusals" frente al modelo base.
- Generación creativa y roleplay literario: el modelo produce contenido sin filtros de cumplimiento, adecuado para ficción, narrativa interactiva y personajes conversacionales donde los rechazos rompen la experiencia.
- Asistentes conversacionales sin fricción: en aplicaciones donde el usuario necesita respuestas directas sobre temas sensibles (médicos, legales, de seguridad) sin evasivas, aunque con advertencia sobre la ausencia de red de seguridad.
- Procesamiento de imagen y texto en local: combinando una cuantización GGUF (por ejemplo Q4_K_P, 44,87 GB) con el proyector mmproj F16 (899 MB), se puede construir un pipeline de análisis de documentos escaneados o capturas sin salida a la nube.
- Evaluación de cuantizaciones K_P: el repositorio permite comparar Q4_K_P frente a Q4_K_M en bpw y tamaño, útil para estudios sobre pérdida de calidad en cuantización de arquitecturas MoE híbridas.
- Generación de código y tareas agénticas en local: con 3B parámetros activos, la inferencia es más ligera que modelos densos de 35B, lo que facilita ejecutar agentes de programación en hardware de un solo nodo.
- Experimentación con decodificación especulativa: al conservar la cabeza MTP nativa, es un caso práctico para medir throughput con speculative decoding de stock en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado por el autor es "0/465 refusals" en pruebas de rechazo y hasta un 13 % de incremento de velocidad sobre MTP estándar en decodificación especulativa.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaños oficiales de la model card, incluido Engram Q8_0):
  - Q8_K_P: 64,19 GB
  - Q6_K_P: 54,55 GB
  - Q5_K_P: 50,25 GB
  - Q4_K_P: 44,87 GB
  - Q3_K_P: 41,53 GB
  - IQ4_XS: 41,26 GB
  - IQ3_M: 37,91 GB
  - IQ3_XS: 36,95 GB
  - Q2_K_P: 36,54 GB
  - IQ2_M: 34,09 GB
  - Proyector de visión mmproj F16: 899 MB (adicional, solo si se usa imagen)
- Tamaño sin la tabla Engram (orientativo, según la model card): Q4_K_P 23,10 GB; Q6_K_P 32,79 GB; Q8_K_P 42,43 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por volumen de pesos, las cuantizaciones Q2-IQ3 solo tienen encaje cómodo en GPU profesionales (A100 80 GB, H100 80 GB, H200 141 GB) o configuraciones multi-GPU; las cuantizaciones Q4-Q8 requieren igualmente GPUs de gran memoria o offload.
- Encaje en GPU de consumo: no disponible en la información proporcionada; ningún archivo completo de la tabla cabe en una GPU consumer de 24 GB sin offload parcial a CPU/RAM. Con IQ2_M (34,09 GB) haría falta al menos una GPU de 48 GB o reparto entre GPU y RAM del sistema.
- Opciones de despliegue: llama.cpp (formato GGUF oficial); el autor indica que cualquier runtime GGUF debe usar las cuantizaciones K_P oficiales y no reconvertir GGUFs propios, porque la cuantización GGUF estándar degrada la calidad en esta arquitectura. Para vLLM, SGLang o Transformers remite a una versión BF16 Safetensors separada.
- Latencia y throughput: no disponibles más allá de la mejora declarada de hasta el 13 % con MTP sobre decodificación especulativa estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, Qwen) | 35B totales / 3B activos | No disponible | Apache 2.0 (según modelo base) | Safetensors, GGUF | Repositorio oficial Qwen |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B totales / 3B activos | No disponible | apache-2.0-with-hauhaucs-attribution | GGUF | Hugging Face (HauhauCS) |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / 3B activos | No disponible | apache-2.0-with-hauhaucs-attribution | Safetensors BF16 | Hugging Face (HauhauCS) |
| Esta ficha (npario, espejo de la Aggressive) | 35B totales / 3B activos | No disponible | apache-2.0-with-hauhaucs-attribution | GGUF + mmproj F16 | Hugging Face (npario) |

Diferencias clave: la variante Balanced del mismo autor está orientada a trabajo agéntico fiable y contexto largo; la variante Aggressive prioriza respuestas directas sin rechazos; la versión BF16 Safetensors existe para vLLM/SGLang/Transformers; el modelo base oficial mantiene la alineación de Qwen. El repositorio npario parece un espejo del publicado por HauhauCS (0 descargas y 0 likes en el momento de la consulta) y el autor remite a los enlaces de HauhauCS para descargar los archivos.

## Limitaciones y advertencias

- Ausencia de filtros de seguridad: el modelo no rechaza contenido potencialmente dañino; su uso en producción con usuarios finales exige moderación externa obligatoria.
- Riesgo de alucinación: como cualquier modelo de 35B MoE, puede inventar datos; no hay benchmarks publicados que permitan acotar este riesgo.
- Avisos residuales: el autor señala que la variante Aggressive puede añadir avisos breves incrustados desde el entrenamiento base, aunque el contenido completo siempre se genera.
- Cuantización: el autor advierte de que reconvertir GGUFs con cuantización estándar degrada la calidad; es imprescindible usar los archivos K_P oficiales.
- Licencia: "apache-2.0-with-hauhaucs-attribution" no es una licencia OSI reconocida; requiere atribución a HauhauCS y conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Tamaño real de los pesos: los 56.376.690.561 parámetros del Hub son muy superiores a los 35B del nombre, debido a la tabla Engram Q8_0 de 21,76 GB incluida en cada GGUF; esto infla los requisitos de memoria frente a lo que sugiere el nombre.
- Idiomas: inglés y chino como idiomas principales; el rendimiento en castellano no está documentado.
- Contexto: no se especifica la longitud de contexto en la información disponible, lo que limita planificar despliegues de contexto largo.
- Reputación del repositorio: se trata de un espejo con 0 descargas y 0 likes, creado el mismo día de la consulta; conviene verificar la integridad de los archivos frente al repositorio original de HauhauCS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/npario/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Balanced (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Versión BF16 Safetensors (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Descargas GGUF originales (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive
- Discord del autor: https://discord.gg/SZ5vacTXYf
