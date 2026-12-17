# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen. Esta ficha cubre el artefacto cuantizado publicado por WaveCut, que empaqueta los pesos GGUF de ISTA-DASLab (formato GSQ-RCO, 3,50 bits por peso) en un contenedor específico para el motor de inferencia NInfer-all, un fork de NInfer mantenido por el propio autor.

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, ocho expertos activos más un experto compartido, incrustación de n-gramas con hash (PLE), una torre de visión y un bloque MTP (multi-token prediction) con cabeza de propuesta. La cuantización GSQ cuantiza cada tensor individualmente y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño, lo que permite ejecutar un modelo de 35B en GPU de consumo como la RTX 3090.

La relevancia de este artefacto es doble: por un lado, demuestra que la cuantización mixta por tensor (hasta IQ1_M en algunos expertos, IQ3_S en la mayoría) mantiene utilidad práctica en modelos MoE grandes; por otro, introduce dependencias fuertes del motor (NInfer-all), con lo que la portabilidad a vLLM, llama.cpp u Ollama no está garantizada.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, bloque MTP y torre de visión |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GSQ-RCO mixta: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S en expertos enrutados; Q8_0 en expertos compartidos; IQ4_XS, Q4_K, Q5_K, Q6_K en proyecciones de atención y GDN; BF16 en routers, claves/valores, indexador, proyecciones PLE y proyecciones a/b; Q8_0 en matrices de hiperconexión. Media de 3,50 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, librería `ninfer`) |
| Tamaño del repositorio | 54,2 GB |
| Modelo base | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE híbrido: 30 capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y 10 capas de atención dispersa QSA. Cada capa MoE contiene 256 expertos enrutados, de los cuales se activan ocho más un experto compartido por token, lo que da unos 3B de parámetros activos sobre 35B totales. El modelo incorpora además una tabla de incrustación de n-gramas con hash (PLE), una torre de visión para entrada image-text-to-text, un bloque MTP con cabeza de propuesta para decodificación especulativa y un borrador DFlash2 de RadixArk.

El artefacto de WaveCut no reentrena el modelo: redistribuye los pesos del GGUF de ISTA-DASLab conservando bloque a bloque los tipos ggml de cada tensor (salvo las matrices de hiperconexión, re-cuantizadas a Q8_0 con el redondeo de referencia de ggml). La cuantización GSQ actúa tensor a tensor y RCO decide el tipo de cada tensor bajo un presupuesto de tamaño; el motor NInfer-all multiplica los bloques directamente en memoria sin descomprimirlos. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados del GGUF actualizado de ISTA-DASLab (revisión `cd2fc3d8`); el resto de pesos no cambió byte a byte. No se dispone de datos sobre el corpus de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo de pensamiento implícito en el modelo base (etiquetas think según la familia Qwen4).
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en el artefacto.
- Generación de código y matemáticas, capacidades habituales de la familia Qwen4 (no verificadas con benchmarks en esta ficha).
- Decodificación especulativa mediante el bloque MTP con cabeza de propuesta y el borrador DFlash2, que acelera la generación al proponer varios tokens por paso.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Ejecución en GPU de consumo (RTX 3090) gracias a la cuantización mixta de 3,50 bits por peso.

## Casos de uso
- Asistente multimodal en estación de trabajo: con una RTX 3090 (24 GB) y el artefacto de 54,2 GB en disco, el motor NInfer-all puede servir consultas image-text-to-text para análisis de documentos, capturas o diagramas en un entorno local sin depender de la nube.
- Generación de código asistida en IDE: el modelo base Qwen4-35B-A3B está orientado a código y razonamiento; el artefacto permite ejecutarlo en local con decodificación especulativa (MTP) para reducir latencia en autocompletado y refactorización.
- Investigación sobre cuantización extrema en MoE: el artefacto documenta capa a capa los tipos ggml asignados (IQ1_M a IQ3_S en expertos), lo que lo convierte en un banco de pruebas para estudiar el impacto de la precisión mixta en calidad y throughput.
- Evaluación de motores de inferencia alternativos: sirve para comparar NInfer-all frente a llama.cpp o vLLM en modelos MoE cuantizados, midiendo latencia, consumo de VRAM y fidelidad de salida.
- Prototipado de agentes con visión en local: la combinación de torre de visión, MTP y ~3B activos permite probar flujos agente-herramienta en una sola GPU sin coste de API, siempre que se acepte la dependencia de NInfer-all.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware propio con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la organización (análisis de imágenes médicas o documentos internos, por ejemplo).
- Benchmarking de decodificación especulativa: el bloque MTP actualizado y el borrador DFlash2 permiten medir ganancias de throughput frente a decodificación autoregresiva estándar en el mismo hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 54,2 GB en disco; con cuantización de 3,50 bits por peso y ~3B parámetros activos, la inferencia completa requiere cargar los pesos en memoria, por lo que se necesita al menos ~54 GB de VRAM o RAM mapeada. El tag `rtx-3090` sugiere que el autor lo prueba en una GPU de 24 GB, probablemente con descarga parcial de expertos a RAM o SSD (offloading), aunque no se detalla el mecanismo.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo declarado; para carga completa sin offloading se necesitarían GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 según el tag del repositorio, con la salvedad del offloading mencionada.
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer-all`, build compatible `2026-12-17.4` o release `2026-12-06.2`, commit `bd95713857`), disponible como binario en GitHub Releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el archivo; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all (este) | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF / NInfer-all | Cuantización GSQ-RCO de 3,50 bits/peso, MTP y visión incluidos |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF / NInfer | Modelo base del que deriva este artefacto; sin dependencia de NInfer-all |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Apache 2.0 | Pesos originales (no especificado) | Modelo base sin cuantizar; requiere hardware de mayor capacidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- Dependencia fuerte del motor: el artefacto solo funciona en NInfer-all; las builds estándar de NInfer lo rechazan y no hay soporte para vLLM, llama.cpp, Ollama ni TGI. Esto limita la portabilidad y la integración en producción.
- Cuantización extrema: los expertos enrutados usan tipos desde IQ1_M hasta IQ3_S (media de 3,50 bits por peso), lo que puede degradar la calidad frente al modelo original, especialmente en tareas de razonamiento y matemáticas; no hay benchmarks publicados que cuantifiquen la pérdida.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 35B con cuantización agresiva; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que declare el modelo base Qwen4.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto depende de NInfer-all, cuyo soporte y mantenimiento recaen en un único desarrollador que solicita patrocinio; el riesgo de abandono del proyecto es relevante para producción.
- Actualización del bloque MTP: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo; además, el identificador del artefacto cambió, por lo que las cachés de contexto en disco y los perfiles de expertos previos dejan de ser válidos.
- Tamaño del repositorio: 54,2 GB, lo que exige almacenamiento considerable y tiempos de descarga largos.
- Sin datos de contexto: se desconoce la longitud máxima de contexto, dato crítico para planificar casos de uso con documentos largos.

## Enlaces
- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Commit bd95713857: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Repositorio NInfer original: https://github.com/Neroued/ninfer
- Commit del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Papers referenciados en tags: arxiv:2604.18556 y arxiv:2605.00649 (no verificados en esta ficha)
