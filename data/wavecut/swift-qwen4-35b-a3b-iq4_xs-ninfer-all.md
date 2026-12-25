# WaveCut/Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all

## Resumen

Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all es un artefacto cuantizado en formato GGUF (IQ4_XS) del modelo Swift Qwen4-35B-A3B de UkisAI, publicado por WaveCut para su motor de inferencia NInfer-all (un fork de NInfer). El modelo base es un ajuste fino de Qwen4-35B-A3B entrenado para razonar con menos tokens, manteniendo la arquitectura original: una mezcla de expertos (MoE) de 35B parámetros totales con unos 3B parámetros activos, 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa con 8 activos más un experto compartido, embedding de n-gramas con hashing, torre de visión y un bloque MTP (multi-token prediction).

La relevancia de este artefacto es doble: por un lado, ofrece una cuantización mixta IQ4_XS/Q4_K/Q8_0/Q5_K/Q6_K de un modelo MoE de última generación en aproximadamente 20,15 GiB (21.638.727.424 bytes), lo que permite ejecutarlo en tarjetas de consumo como la RTX 4090; por otro, según el autor, con dos borradores MTP alcanza 318–323 tokens/s en decodificación. El ajuste Swift mantiene el mismo coste por token que el Qwen4-35B-A3B original, pero reduce la longitud de la cadena de pensamiento, reportando UkisAI entre un 21% y un 54% menos de tokens en mediana sobre ocho benchmarks.

El artefacto solo funciona con NInfer-all (rama master de iamwavecut/ninfer-all), ya que el NInfer original no soporta esta familia de modelos ni los formatos gguf_* empleados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados con 8 activos + 1 compartido, embedding n-gram con hashing (PLE), torre de visión, bloque MTP |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mezcla: IQ4_XS (gate y up de expertos), Q4_K (down de expertos), Q8_0 (expertos compartidos, proyecciones QSA, proyecciones de Gated DeltaNet, hiperconexiones), Q5_K (query/key/value/gate `z` de Gated DeltaNet, tabla de tokens), Q6_K (output head, matriz), BF16 (indexador, proyecciones PLE, routers), F32/GGML reference rounding para remuestreo de matrices up |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; requiere NInfer-all) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen4-35B-A3B: una mezcla de expertos con 40 capas, de las cuales 30 son Gated DeltaNet (mecanismo lineal recurrente tipo DeltaNet) y 10 son capas de atención dispersa denominadas QSA (sparse attention). Cada capa MoE dispone de 256 expertos enrutados, activando 8 por token más un experto compartido, lo que da lugar a aproximadamente 3B parámetros activos sobre 35B totales. Adicionalmente incorpora embedding de n-gramas con hashing (PLE, projections of learned embeddings), una torre de visión para entrada image-text-to-text y un bloque MTP (multi-token prediction) que actúa como cabeza de borradores para decodificación especulativa.

El ajuste fino Swift, desarrollado por UkisAI, modifica respecto al Qwen4-35B-A3B original los pesos de los expertos enrutados, las proyecciones de Gated DeltaNet y de atención dispersa, las 80 matrices "up" de hiperconexiones y la atención del bloque MTP; el resto (expertos compartidos, routers, output head, tabla de tokens, torre de visión, tokenizador y plantilla de chat) conserva los mismos bytes. El objetivo del ajuste es reducir la longitud de la cadena de pensamiento (efficient-thinking) manteniendo o mejorando la precisión. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos no están disponibles en la información proporcionada. La cuantización IQ4_XS la realiza WaveCut a partir del GGUF de ukisai/Swift-Qwen4-35B-A3B-GGUF, con remuestreo de las matrices up de hiperconexiones desde Q6_K usando el redondeo de referencia de ggml.

## Capacidades

- Generación de texto con razonamiento extenso (thinking) y modo eficiente de razonamiento con menos tokens (etiquetas think reducidas en número de tokens).
- Capacidades multimodales image-text-to-text mediante la torre de visión integrada.
- Razonamiento matemático y competitivo (AIME 2026, GPQA-Diamond según benchmarks reportados por UkisAI).
- Generación de código (LiveCodeBench) y resolución de problemas de programación.
- Decodificación especulativa mediante el bloque MTP, con propuestas de hasta dos borradores evaluadas contra el output head completo.
- Soporte multilingüe: no disponible (no se especifican idiomas).
- Tool calling y uso de agentes: no disponible (no se menciona explícitamente en la información proporcionada).
- Capacidad de modo thinking explícito, con ajuste fino para cadenas de pensamiento más cortas.

## Casos de uso

- Inferencia local en RTX 4090 para razonamiento multimodal: el artefacto cabe en ~20 GiB y combina torre de visión con 3B parámetros activos, permitiendo ejecutar modelos de razonamiento image-text-to-text en una única GPU de consumo.
- Asistentes de razonamiento con latencia reducida: la cadena de pensamiento más corta del ajuste Swift (21–54% menos tokens en mediana) reduce el tiempo de respuesta en aplicaciones interactivas como chatbots de soporte técnico o tutores.
- Resolución de problemas matemáticos y de competición: los benchmarks reportados (AIME 2026 95,33%) lo sitúan para tareas de matemáticas avanzadas y preparación de exámenes con validación paso a paso.
- Generación y revisión de código en pipelines de desarrollo: los resultados en LiveCodeBench (72,16%) lo hacen apto para completado de código, generación de tests y explicación de funciones, a integrar mediante un servidor compatible con API de NInfer-all.
- Análisis de imágenes técnicas con texto: la torre de visión permite interpretar capturas de pantalla, diagramas y documentación escaneada, combinando percepción visual con razonamiento textual en un mismo modelo.
- Decodificación especulativa en producción: el bloque MTP y el proposal head habilitan 318–323 tokens/s con dos borradores, adecuado para servicios de alto throughput en una sola GPU donde el coste por servidor es crítico.
- Experimentación en investigación sobre MoE híbridos y atención dispersa: la combinación de Gated DeltaNet, QSA y MTP permite estudiar eficiencia de mecanismos lineales frente a atención clásica.

## Benchmarks y rendimiento

Los datos reportados por UkisAI proceden de ejecuciones en BF16 sobre vLLM y no han sido repetidas en NInfer-all por el autor del artefacto.

| Benchmark | Swift Qwen4-35B-A3B | Qwen4-35B-A3B | Diferencia |
|---|---|---|---|
| LiveCodeBench | 72,16% | 65,03% | +7,13 pp |
| AIME 2026 | 95,33% | 94,00% | +1,33 pp |
| MMLU-Pro | 84,48% | 84,91% | -0,43 pp |
| GPQA-Diamond (bajo esfuerzo de razonamiento) | 82,22% | 84,24% | -2,02 pp |

Reducción de tokens en mediana sobre ocho benchmarks: 21–54% menos tokens que el Qwen4-35B-A3B original, con puntuaciones superiores en siete de los ocho benchmarks. No se han publicado el resto de resultados numéricos en la información disponible.

Rendimiento de decodificación en NInfer-all: 318 tok/s (este artefacto) y 323 tok/s el UD-IQ4_XS equivalente, con dos borradores MTP activos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,15 GiB de pesos (21.638.727.424 bytes), más overhead de KV cache y buffers, lo que exige ~22–24 GiB en la práctica; no disponible el desglose exacto.
- GPU recomendadas: RTX 4090 (tag rtx-4090 en la model card), NVIDIA H100 o A100 para mayor margen de contexto y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GiB) y GPUs equivalentes; no cabe en RTX 4080/4070 Ti Super (16 GiB).
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama master de iamwavecut/ninfer-all), mediante binarios de GitHub Releases o la imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta). El NInfer upstream rechaza el archivo; no compatible con vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: 318 tok/s de decodificación con dos borradores MTP en el hardware de prueba del autor (no especificado); latencia y throughput en el resto de configuraciones no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B IQ4_XS (NInfer-all) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Solo NInfer-all | Ajuste para razonamiento con menos tokens; 318 tok/s con 2 MTP |
| Qwen4-35B-A3B UD-IQ4_XS (NInfer-all) | 35B totales / ~3B activos | No disponible | Apache 2.0 (modelo base) | Solo NInfer-all | Modelo Qwen original en los mismos formatos, 21,63 GB; 323 tok/s con 2 MTP; mismas capacidades, sin optimización de cadena de pensamiento |
| Qwen4-35B-A3B (BF16, vLLM) | 35B totales / ~3B activos | No disponible | Apache 2.0 | vLLM / NInfer-all | Modelo de referencia sobre el que se mide Swift: MMLU-Pro 84,91% y LPGA-Diamond 84,24%, LiveCodeBench 65,03% |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el artefacto no funciona en el NInfer upstream ni en otros motores (vLLM, llama.cpp, Ollama, TGI). Las versiones de NInfer-all anteriores a 2026-12-15.1 no lo soportan.
- Los benchmarks publicados son del modelo BF16 en vLLM, no de esta cuantización IQ4_XS en NInfer-all; el autor no ha repetido las mediciones en su motor. La precisión efectiva tras la cuantización no está verificada de forma pública.
- El modelo Swift obtiene peores resultados que Qwen4-35B-A3B en MMLU-Pro (-0,43 pp) y en GPQA-Diamond con bajo esfuerzo de razonamiento (-2,02 pp); debe evaluarse según el modo de razonamiento configurado.
- Riesgo de alucinación: no hay datos cuantitativos específicos para este ajuste; como cualquier LLM de su tamaño, puede producir contenido plausible pero falso, especialmente en contextos largos o dominios especializados.
- Sesgos conocidos: no disponibles en la documentación del artefacto ni del modelo base.
- Idiomas soportados: no especificados; no hay garantía de rendimiento fuera del inglés y el chino (idiomas predominantes de la familia Qwen).
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige mantener atribución y avisos de la licencia. No se listan restricciones adicionales en la documentación.
- Uso en producción: la cadena de herramientas (NInfer-all) es un fork mantenido por un único desarrollador que solicita patrocinio para sufragar el alquiler de GPU; el soporte a largo plazo y la cadencia de actualizaciones son inciertos.
- El tamaño de contexto no está documentado en la ficha; planificar despliegues con ventanas largas sin una verificación previa es arriesgado.
- Formato de pesos mixto (15 combinaciones de cuantización distintas): cualquier modificación o reconversión requiere respetar los bloques originales, no es portable a otras herramientas de cuantización sin pérdida.

## Enlaces

- [Artefacto en Hugging Face](https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all)
- [Modelo base en Hugging Face (GGUF)](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF)
- [Modelo Swift Qwen4-35B-A3B de UkisAI](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Modelo Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [NInfer upstream](https://github.com/Neroued/ninfer)
- [NInfer-all (GitHub)](https://github.com/iamwavecut/ninfer-all)
- [NInfer-all releases](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Versión 2026-12-15.1 de NInfer-all](https://github.com/iamwavecut/ninfer-all/tree/2026-12-15.1)
- [Artefacto Qwen4-35B-A3B UD-IQ4_XS (NInfer-all)](https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all)
- [Contacto del autor (patrocinio)](https://selit.ski/#contact)
