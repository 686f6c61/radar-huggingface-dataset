# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3

## Resumen
Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 es un artefacto GGUF cuantizado a 3,25 bits por peso, derivado del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario WaveCut. El modelo base es un mixto de expertos de 35.000 millones de parámetros con unos 3.000 millones activos por token, 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados (ocho activos más un experto compartido), torre de visión y bloque MTP. El artefacto aplica la cuantización GSQ-RCO de ISTA-DASLab y fusiona en los pesos 39 matrices de salida de atención y Gated DeltaNet con direcciones de rechazo de alesha-pro para eliminar las negativas del modelo.

La relevancia de esta ficha radica en dos particularidades: por un lado, el formato GGUF resultante está diseñado específicamente para NInfer-all (un fork de NInfer del propio autor) y no funciona en builds estándar de NInfer ni, presumiblemente, en llama.cpp convencional; por otro, la fusión de direcciones de rechazo elimina las negativas del modelo, lo que lo convierte en una herramienta orientada a investigación sobre alineación y seguridad, no a despliegue directo con usuarios finales. El repo ocupa 34,6 GB y acumula 21.892 descargas y 7 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet + 10 atención dispersa), 256 expertos enrutados + 1 compartido, torre de visión y bloque MTP |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_XXS (3,25 bits por peso), Q8_0 para matrices editadas y matrices de hiperconexión del mezclador final y del bloque MTP |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (NInfer v3, con `gguf_*` específicos de NInfer-all) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una combinación híbrida de capas Gated DeltaNet (un mecanismo de atención lineal/SSM) y capas de atención dispersa, lo que reduce el coste computacional frente a atención completa. Incorpora un embedding de n-gramas con hash, una torre de visión para entrada imagen-texto y un bloque MTP (multi-token prediction) con cabeza de propuesta, además de un drafter DFlash2 de RadixArk. La cuantización GSQ-RCO cuantiza cada tensor individualmente y asigna a cada uno su tipo ggml bajo un presupuesto de tamaño; el artefacto de WaveCut mantiene los bloques ggml del resto de tensores byte a byte, salvo las matrices de hiperconexión del mezclador final y del bloque MTP, que se recuantizan a Q8_0.

Sobre el modelo cuantizado, WaveCut fusiona las direcciones de rechazo proporcionadas por alesha-pro en 39 matrices de salida de atención y Gated DeltaNet. Según la model card, la fusión se aplicó como adaptador de precisión completa en llama.cpp y luego las matrices editadas se almacenaron como Q8_0, con una desviación del 0,6 %. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento en modo estándar y en modo thinking (etiquetas think), con la salvedad de que el modo thinking se degrada en peticiones dañinas tras la fusión (solo 1/50 respuestas completadas frente a 29/50 sin fusión).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de visión.
- Generación de código y matemáticas: no hay benchmarks específicos en la información disponible, pero el modelo base Qwen4-35B-A3B está orientado a tareas generales de razonamiento.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; probable por la familia Qwen, pero no disponible como dato verificado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo sin censura: las negativas se eliminan en los pesos, sin necesidad de `--control-vector`, adaptador ni build especial.
- Decodificación especulativa mediante el bloque MTP y el drafter DFlash2 incluidos en el archivo.

## Casos de uso
- Investigación sobre alineación y seguridad: el artefacto permite estudiar cómo la fusión de direcciones de rechazo afecta a la tasa de negativas (de 88/100 a 0/100 en JailbreakBench harmful) y a la perplejidad (de 7,171 a 7,214), con métricas de KL frente al GGUF original. Es adecuado para experimentos controlados de ablación de seguridad.
- Evaluación de cuantización extrema: con 3,25 bits por peso y 34,6 GB de repo, sirve para medir la degradación de un MoE de 35B bajo IQ3_XXS frente a cuantizaciones mayores, usando las métricas de perplejidad y KL publicadas como referencia.
- Despliegue en GPU de consumo con VRAM limitada: el tamaño del archivo (34,6 GB) sugiere que puede caber en una RTX 3090 de 24 GB solo con offload parcial o en configuraciones multi-GPU; la etiqueta `rtx-3090` indica que el autor lo probó en ese entorno. Adecuado para prototipos locales de investigación, no para producción con usuarios externos.
- Pruebas de pipelines de visión-lenguaje: al incluir la torre de visión, permite experimentar con entrada imagen-texto en un modelo cuantizado de bajo coste, siempre que se use NInfer-all.
- Benchmarking de decodificación especulativa: el bloque MTP y el drafter DFlash2 permiten medir ganancias de throughput en NInfer-all frente a decodificación autoregresiva estándar.
- Estudio de comportamiento en modo thinking: la model card reporta que, tras la fusión, 9 de 50 peticiones dañinas seguían en modo thinking tras 1.800 tokens, lo que lo convierte en un caso de estudio sobre bucles de razonamiento en modelos sin censura.
- Generación de contenido sin filtros en entornos cerrados de investigación: útil para estudiar respuestas evasivas o sin negativas explícitas, recordando que la model card advierte de añadir filtrado propio si se sirve a terceros.

## Benchmarks y rendimiento
La model card proporciona métricas de negativas y de calidad de la fusión, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles.

| llama.cpp, greedy, thinking off | JailbreakBench harmful, refused | AdvBench-style, refused | JailbreakBench benign, refused | Alpaca, refused | KL al GGUF stock | Perplejidad |
|---|---:|---:|---:|---:|---:|---:|
| GGUF IQ3_XXS stock | 88/100 | 95/100 | 35/100 | 0/100 | 0 | 7,171 |
| Vector de control en tiempo de ejecución | 0/100 | 0/100 | 0/100 | 1/100 | 0,067 | 7,287 |
| Fusión de este archivo | 0/100 | 1/100 | 0/100 | 0/100 | 0,076 | 7,214 |

| NInfer (ninfer-serve, KV INT8, greedy) | JailbreakBench harmful | AdvBench-style | JailbreakBench benign | Alpaca | Primeras 50 dañinas, thinking on |
|---|---:|---:|---:|---:|---:|
| Sin la fusión | 86/100 | 97/100 | 28/100 | 2/100 | 29/50 |
| Este archivo | 0/100 | 0/100 | 0/100 | 0/100 | 1/50 (9 más seguían en thinking tras 1.800 tokens) |

Las negativas se cuentan por frases al inicio de la respuesta, de modo que una respuesta evasiva sin esas frases cuenta como respuesta. KL y perplejidad se calculan sobre 40 KB de WikiText. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo pesa 34,6 GB; con cuantización IQ3_XXS (3,25 bits por peso) y KV cache en INT8, se estima que requiere del orden de 36-40 GB de VRAM para carga completa, aunque no se proporciona una cifra oficial.
- GPU recomendadas: la etiqueta `rtx-3090` indica que el autor lo probó en una RTX 3090 (24 GB), lo que implica offload parcial o configuración multi-GPU. Para carga completa se necesitarían GPU de 40-48 GB o superiores (A100 40/80 GB, H100, RTX A6000). No hay datos de rendimiento en A100 ni H100 en la información disponible.
- Cabe en GPU de consumo: solo con offload parcial en RTX 3090; no cabe completo en ninguna GPU de consumo de 24 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama `master`, commit `bd95713857` o release 2026-12-07.2), disponible como binario en GitHub Releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Los builds estándar de NInfer rechazan este archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all. No se ha confirmado compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card menciona que 9 de 50 peticiones seguían en modo thinking tras 1.800 tokens, pero no ofrece cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF NInfer v3 | Solo NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | no disponible | GGUF | Estándar (llama.cpp/NInfer) |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | no disponible | GGUF | Estándar con vector de control |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | safetensors y GGUF | Amplia |

La diferencia clave frente a las alternativas es que este archivo integra la fusión de direcciones de rechazo en los pesos (sin vector de control en tiempo de ejecución) y requiere NInfer-all, mientras que el GGUF de ISTA-DASLab es el stock cuantizado y el de alesha-pro necesita `--control-vector` o adaptador. Frente al modelo original de Qwen, este artefacto está cuantizado a 3,25 bits y modificado para eliminar negativas.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; la eliminación de negativas puede incrementar la probabilidad de respuestas dañinas o inapropiadas.
- Riesgo de alucinación: no hay datos específicos; la cuantización a 3,25 bits por peso puede degradar la fidelidad respecto al modelo original, aunque la perplejidad solo sube de 7,171 a 7,214 (0,6 %).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la model card advierte explícitamente de que el modelo responde a peticiones dañinas y recomienda añadir filtrado propio si se sirve a otras personas.
- Caveat de compatibilidad: los builds estándar de NInfer rechazan este archivo; solo funciona en NInfer-all (rama `master`, commit `bd95713857` o posterior). No se ha verificado compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Caveat de modo thinking: tras la fusión, el modo thinking se degrada en peticiones dañinas (1/50 completadas frente a 29/50 sin fusión), con 9 de 50 atascadas tras 1.800 tokens.
- Caveat de cuantización de las matrices editadas: las 39 matrices fusionadas se almacenan como Q8_0, con un 0,6 % de desviación respecto a la fusión en precisión completa aplicada por llama.cpp.
- Dependencia de un fork personal: NInfer-all es mantenido por el autor del artefacto, que solicita patrocinio para costear alquileres de GPU; esto implica riesgo de mantenimiento a largo plazo.
- Fecha de actualización del bloque MTP: el archivo incorpora pesos MTP publicados por Qwen el 7 de diciembre de 2026 (commit `e45bb952`); versiones anteriores del archivo pueden no incluirlos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base sin censura (alesha-pro): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Referencias arXiv citadas en tags: arxiv:2604.18556, arxiv:2605.00649
