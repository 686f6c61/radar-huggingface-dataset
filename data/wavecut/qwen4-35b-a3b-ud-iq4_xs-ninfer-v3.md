# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, desarrollado por el equipo Qwen (Alibaba). El artefacto que nos ocupa, publicado por el usuario WaveCut, no es el modelo original, sino una conversión al formato propietario NInfer v3 a partir de la cuantización dinámica UD-IQ4_XS de Unsloth. Está pensado para ejecutarse con el motor NInfer-all sobre una única GPU de consumo, concretamente una RTX 3090.

El modelo combina 40 capas: 30 capas Gated DeltaNet (atención lineal de estado) y 10 capas de atención dispersa (QSA), con 256 expertos enrutados por capa, de los cuales ocho más un experto compartido se activan por token. Incorpora además un codificador de visión, un bloque de predicción multi-token (MTP) y una tabla de embeddings n-gram con hash. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales.

La relevancia de este artefacto es práctica: empaqueta un MoE de 35B con visión y decodificación especulativa en un único fichero de 20,15 GiB que cabe en los 24 GB de una RTX 3090, manteniendo los bloques de cuantización del GGUF original byte a byte. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA); bloque MTP; torre de visión |
| Parámetros totales | 35B (aproximado, según model card) |
| Parámetros activos | ~3B por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 32.768 tokens (configurado en los comandos de servicio con `--max-context 32768`) |
| Tipos de cuantización | Mixta: IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q8_0 (expertos compartidos, proyecciones QSA, salida GDN, hiperconexiones), Q5_K (QKV y gate de GDN, tabla de tokens, MTP), Q6_K (cabeza de salida), BF16 (routers, indexadores, torre de visión), FP32 (controles GDN, normas, `A_log`, `dt_bias`) |
| Idiomas soportados | No disponible (la model card no los detalla; la tabla de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer v3); derivado de GGUF UD-IQ4_XS |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido con dos tipos de capa de atención. Las 30 capas Gated DeltaNet implementan atención lineal de estado con puertas, lo que reduce el coste de contexto largo frente a la atención cuadrática. Las 10 capas restantes usan atención dispersa (QSA) con un indexador en BF16. Cada capa contiene 256 expertos enrutados con enrutadores en BF16; por token se activan ocho expertos más uno compartido, lo que da los ~3B parámetros activos. El modelo incorpora un embedding n-gram con hash (tabla IQ4_NL publicada aparte), un bloque MTP con su cabeza de propuesta para decodificación especulativa, y una torre de visión en BF16 de 0,9 GB con preprocesadores de imagen y vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card del artefacto no los detalla y remite al modelo base `Qwen/Qwen4-35B-A3B`. La innovación técnica destacable del artefacto es la preservación exacta de los bloques ggml de cada tensor (con la excepción de las matrices de hiperconexión, re-cuantizadas a Q8_0) y la decodificación especulativa mediante el bloque MTP: dos tokens por ronda con todos los expertos en GPU, tres tokens por ronda con residencia de expertos en memoria de host.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (el artefacto incluye la plantilla de chat del release).
- Comprensión de imagen y vídeo mediante la torre de visión incluida en el fichero.
- Generación de código y matemáticas (capacidades esperadas de la familia Qwen4; no detalladas en la model card del artefacto).
- Decodificación especulativa con bloque MTP y cabeza de propuesta, que acelera la generación.
- Embeddings n-gram con hash para mejorar la coherencia léxica.
- Capacidades multilingües: no detalladas explícitamente, aunque la tabla de propuesta incluye tokens rusos frecuentes.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes: no confirmado en la información disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX 3090 y el motor NInfer-all, el modelo procesa imágenes y texto en un solo flujo, adecuado para prototipos de asistentes que no pueden enviar datos a la nube.
- Análisis de documentos con imágenes: la torre de visión y el contexto de 32.768 tokens permiten procesar capturas, diagramas o páginas escaneadas junto con instrucciones extensas en una sola petición.
- Generación de código asistida en local: un MoE de 35B con ~3B activos ofrece calidad de modelo grande con coste de cómputo de modelo pequeño, lo que lo hace viable en una GPU de consumo para autocompletado y refactorización.
- Despliegue con residencia de expertos en host: el modo `--expert-residency host` permite servir el modelo cuando no todos los expertos caben en VRAM, útil en equipos con 24 GB o menos y mucha RAM del sistema.
- Investigación sobre decodificación especulativa: el bloque MTP y la cabeza de propuesta permiten medir el impacto de la generación de borradores (dos o tres tokens por ronda) en latencia y throughput.
- Evaluación de cuantizaciones mixtas: el artefacto conserva los bloques ggml originales, por lo que sirve para comparar fidelidad de cuantización frente al GGUF de Unsloth en tareas de razonamiento y visión.
- Servicio de inferencia por Docker: la imagen oficial de NInfer-all permite levantar el modelo como servicio con los ficheros montados en `/models`, adecuado para entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 20,15 GiB; con todos los expertos y la torre de visión en GPU cabe en 24 GB (RTX 3090 confirmada en la model card). El modo con residencia de expertos en host reduce la VRAM necesaria a costa de latencia.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado; GPU con 24 GB o más de VRAM para el modo totalmente en GPU. Para el modo host se necesita RAM del sistema suficiente para alojar los expertos paginados.
- Cabe en GPU de consumo: sí, en RTX 3090 y previsiblemente en RTX 4090 (24 GB), siempre que el resto de componentes quepan junto a los 20,15 GiB del artefacto.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama `master`, commit `e626020593` o posterior) mediante `ninfer-serve`; también la imagen Docker oficial. El NInfer estándar rechaza este fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas; la model card indica que con todos los expertos en GPU el motor genera dos tokens por ronda y con residencia en host tres tokens por ronda, sin datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (UD-IQ4_XS, NInfer v3) | 35B | ~3B | 32.768 | Apache 2.0 | `.ninfer` / NInfer-all |
| Qwen4-35B-A3B (GGUF UD-IQ4_XS de Unsloth) | 35B | ~3B | No disponible | Apache 2.0 | GGUF / llama.cpp y derivados |
| Qwen4-35B-A3B (modelo original) | 35B | ~3B | No disponible | Apache 2.0 | safetensors / transformers |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks ni de alternativas de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El fichero solo funciona con NInfer-all; el NInfer estándar lo rechaza. Esto limita la portabilidad frente a GGUF, que funciona en llama.cpp, Ollama y otros motores.
- Requiere descargar por separado la tabla n-gram (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`); sin ella el motor no puede cargar el componente n-gram.
- La cuantización mixta IQ4_XS/Q4_K en los expertos introduce pérdida de precisión frente al modelo en BF16; las matrices de hiperconexión se re-cuantizan de Q6_K a Q8_0, lo que puede afectar ligeramente a la fidelidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la model card.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no detallados; la presencia de tokens rusos en la tabla de propuesta no garantiza cobertura completa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del GGUF de Unsloth, ya que el artefacto es una conversión derivada.
- El contexto máximo configurado en los ejemplos es de 32.768 tokens; no se documenta si el modelo soporta ventanas mayores.
- El proyecto NInfer-all es un motor de nicho; la estabilidad y el soporte a largo plazo no están garantizados.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Página de releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Documentación de Qwen4-35B-A3B en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md
- Documentación de placements (Qwen3.8-Flash-Next): https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen3-8-flash-next.md
- Instrucciones Docker: https://github.com/iamwavecut/ninfer-all#docker
