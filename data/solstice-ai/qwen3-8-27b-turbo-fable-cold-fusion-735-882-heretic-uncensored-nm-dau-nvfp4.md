# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4 es una cuantización NVFP4 (FP4 de NVIDIA con microscaling) del modelo Qwen3.8-27B Cold Fusion de DavidAU, empaquetada y publicada por Solstice-AI para su despliegue en hardware NVIDIA Blackwell. El modelo base es un merge de pesos de la familia Qwen 3.8 que combina la técnica GAIN (Guided Activation Interleaved Normalization) de DavidAU con una ablación de alineamiento del «Project Heretic» que elimina los vectores de rechazo corporativos. El checkpoint resultante tiene 26.895.998.464 parámetros y se distribuye en formato `compressed-tensors` de 8 bits (según los tags del repositorio) junto con pesos GGUF y un proyector multimodal `mmproj-BF16.gguf`.

La propuesta de valor del autor es una ventana de contexto nativa de 262.144 tokens, decodificación especulativa mediante cabezas de Multi-Token Prediction (MTP) con una aceleración declarada de 1,72× a 2,20×, y capacidades multimodales de imagen-texto (pipeline `image-text-to-text`). La model card afirma una superioridad empírica sobre Claude Opus 4.6 Max en nueve disciplinas de evaluación, incluyendo SWE-bench Pro (61,7 %), LiveCodeBench v6 (90,3 %) y ARC-C (735). Estas cifras proceden exclusivamente de la documentación del autor y no se han verificado de forma independiente.

El interés actual del checkpoint radica en su orientación a inferencia de alto rendimiento en GPUs Blackwell (B200, GB200, RTX 5090) y Ada Lovelace (RTX 4090), con recetas para vLLM y SGLang, y en su carácter «uncensored», que lo hace adecuado para entornos donde los filtros de rechazo resultan contraproducentes (seguridad ofensiva, análisis de sistemas). La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen 3.8: 75 % de capas con atención lineal GDN (Gated Delta Recurrent Network, complejidad O(1) en memoria) y 25 % con GQA global |
| Parametros totales | 26.895.998.464 (≈26,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (FP4 con microscaling de dos niveles, formato `compressed-tensors`); el repositorio incluye también pesos GGUF y un proyector `mmproj-BF16.gguf` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, 8 bits según tags), GGUF |
| Tamano del repositorio | 20,7 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU |
| Fecha de creacion / actualizacion | 2026-09-02 / 2026-11-28 |
| Descargas / likes | 186.095 / 11 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de la familia Qwen 3.8 en la que aproximadamente el 75 % de las capas usan atención lineal GDN (Gated Delta Recurrent Network) con complejidad de memoria constante, mientras que el 25 % restante emplea atención global con Grouped-Query Attention. Esta combinación permite sostener una ventana de 262.144 tokens sin el coste cuadrático típico de un transformer denso. Sobre esta base, DavidAU aplica un merge de pesos denominado Cold Fusion con la técnica GAIN (Guided Activation Interleaved Normalization), que según la model card fusiona pesos de razonamiento «sin degradación», y una ablación de alineamiento del Project Heretic que elimina los vectores de rechazo del modelo original.

La contribución específica de esta publicación de Solstice-AI es la cuantización a NVFP4, el formato de coma flotante de 4 bits con microscaling de dos niveles de NVIDIA para Tensor Cores Blackwell, que según el autor duplica el throughput de cómputo respecto a un GEMM INT4 estándar manteniendo el rango dinámico de coma flotante. El checkpoint incorpora además cabezas de decodificación especulativa MTP (Multi-Token Prediction) que generan dos tokens por pasada forward, y un proyector multimodal BF16 para entrada de imagen y vídeo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de cadena de pensamiento (CoT) declarado en los tags del repositorio.
- Generación y depuración de código, con soporte declarado para tareas de ingeniería de software agéntica (SWE-bench Pro, QwenSWEBench).
- Razonamiento matemático y científico de nivel avanzado (ARC-C, ARC-E).
- Capacidades multimodales de imagen-texto: el pipeline es `image-text-to-text` y se incluye el proyector `mmproj-BF16.gguf` para comprensión de esquemas, interfaces de código y fotogramas de vídeo.
- Control de ordenador y autonomía en sistemas operativos (OSWorld-Verified, AndroidWorld según la model card).
- Seguimiento de restricciones complejas en instrucciones (IFBench) y flujos de trabajo multi-archivo de largo horizonte (CoWorkBench).
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible, aunque las evaluaciones agénticas y de control de SO implican uso de herramientas.
- Multilingüismo limitado a inglés y chino.
- Modo «uncensored»: ausencia deliberada de vectores de rechazo para dominios sensibles.

## Casos de uso

- Ingeniería de software agéntica: el modelo puede resolver issues de repositorios completos y generar parches en pipelines de CI/CD, apoyándose en su contexto de 262K tokens para cargar múltiples archivos y el historial de commits de un proyecto mediano.
- Automatización de control de sistemas operativos: con los resultados declarados en OSWorld-Verified y AndroidWorld, es adecuado para agentes que ejecutan tareas de escritorio o móvil mediante tool calling e interacción con interfaces gráficas.
- Análisis de seguridad ofensiva y auditoría de sistemas: la ablación de rechazo permite analizar exploits, configuraciones inseguras y código malicioso sin bloqueos, en entornos de pentesting autorizados.
- Asistencia a la investigación científica: su rendimiento declarado en ARC-C (735) y ARC-E (882) lo orienta a tareas de abstracción científica y razonamiento de sentido común que requieren cadenas de pensamiento largas.
- Procesamiento de documentación técnica multimodal: la entrada de imagen permite interpretar diagramas de arquitectura, capturas de interfaces y fotogramas de vídeo junto con texto, útil para generar documentación a partir de material visual.
- Despliegue de alto throughput en infraestructura Blackwell: con NVFP4 y cabezas MTP, es adecuado para servir cargas concurrentes en B200/GB200 o RTX 5090 con vLLM o SGLang, priorizando latencia y coste por token.
- Refactorización de bases de código extensas: la ventana de 262K tokens permite mantener en contexto módulos completos y sus dependencias para tareas de migración o reescritura coherente.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor, evaluados según este con el arnés oficial de Claude Code a 256K tokens de contexto (temperature=1,0, top_p=0,95). No se han verificado de forma independiente.

| Suite de evaluacion | Enfoque | Qwen3.8-27B TURBO (Solstice-AI x DavidAU) | Claude Opus 4.6 Max | Margen declarado |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7 % | 53,4 % | +8,3 % |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3 % | 88,8 % | +1,5 % |
| QwenSWEBench | Depuración de repositorio completo | 79,0 % | 63,8 % | +15,2 % |
| OSWorld-Verified | Control de ordenador | 84,3 % | 72,7 % | +11,6 % |
| AndroidWorld | Autonomía en SO móvil | 81,9 % | 62,0 % | +19,9 % |
| IFBench | Seguimiento de restricciones complejas | 79,5 % | 62,5 % | +17,0 % |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7 % | 68,2 % | +2,5 % |
| ARC-C (Challenge) | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710–720 | Nivel frontier cerrado |
| ARC-E (Easy) | Razonamiento de sentido común | 882 | ~870 | Supera frontier cerrado |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,7 GB en formato NVFP4/8 bits, por lo que se necesita al menos 24 GB de VRAM para cargar los pesos con margen para el contexto; con 262K tokens de contexto la caché KV eleva el requisito sustancialmente.
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) para aprovechar los Tensor Cores FP4; Ada Lovelace (RTX 4090) es compatible según el autor, aunque sin la aceleración nativa FP4.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y RTX 4090 (24 GB) con cuantización NVFP4 y contextos moderados; contextos cercanos a 262K requieren GPUs de datacenter o configuraciones multi-GPU.
- Opciones de despliegue: vLLM (detección automática del formato `compressed-tensors` desde `config.json`, sin flag `--quantization`), SGLang, llama.cpp/Ollama para los pesos GGUF.
- Latencia y throughput: el autor declara una aceleración de 1,72× a 2,20× gracias a las cabezas MTP; no se proporcionan cifras absolutas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B TURBO Cold Fusion (NVFP4, este) | 26,9 B | 262.144 | Apache 2.0 | safetensors `compressed-tensors`, GGUF | Multimodal, MTP, orientado a Blackwell |
| Modelo base DavidAU Qwen3.8-27B Cold Fusion | 26,9 B (mismo linaje) | 262.144 | Apache 2.0 | safetensors | Sin cuantización NVFP4; referencia para comparar impacto de la cuantización |
| Claude Opus 4.6 Max (Anthropic) | No disponible | No disponible | Propietaria | API cerrada | Referencia empleada por el autor en sus evaluaciones; sin pesos abiertos |
| Alternativas abiertas de ~27B de la familia Qwen | No disponible | No disponible | Apache 2.0 | safetensors, GGUF | No se dispone de datos verificados de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Las cifras de benchmarks proceden únicamente de la model card del autor y no han sido verificadas de forma independiente; deben tratarse como afirmaciones de marketing hasta su reproducción.
- El modelo ha sido sometido a una ablación de alineamiento («Heretic») que elimina los vectores de rechazo; esto implica un riesgo elevado de generar contenido dañino, ilegal o inseguro y traslada al operador toda la responsabilidad de filtrado y moderación.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en contextos muy largos donde la atención lineal GDN puede degradar el recuerdo de detalles lejanos.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización NVFP4 puede introducir degradación de precisión respecto al modelo base en tareas sensibles; el propio autor reporta una caída en ARC-C de 735 (8 bits) a 719 (4 bits).
- El formato NVFP4 requiere hardware Blackwell para aprovechar su rendimiento; en GPUs sin soporte nativo FP4 el rendimiento será inferior al declarado.
- Aunque la licencia es Apache 2.0, el modelo base es un merge de pesos de terceros cuya procedencia y términos de los componentes originales conviene verificar antes de un uso comercial.
- La publicación está alojada también en infraestructura descentralizada (PirateFace), lo que añade incertidumbre sobre la disponibilidad y la integridad a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4
- Modelo base en Hugging Face: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Perfil de Solstice-AI: https://huggingface.co/Solstice-AI
- Espejo en infraestructura descentralizada: https://pirateface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
