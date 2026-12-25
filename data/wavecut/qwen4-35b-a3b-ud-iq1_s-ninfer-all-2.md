# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, desarrollado por Qwen. Este artefacto concreto, publicado por WaveCut, es una cuantización estática mixta (UD-IQ1_S de Unsloth) empaquetada como GGUF para NInfer-all, un fork del motor de inferencia NInfer v3. El repo ocupa 10,9 GB e incluye la torre de visión, el bloque MTP (Multi-Token Prediction) y el cabezal de propuesta necesario para decodificación especulativa.

El modelo resuelve el problema de servir un MoE grande con capacidades multimodales en GPUs de consumo y estaciones de trabajo de gama alta (las etiquetas apuntan a RTX 3090 y RTX A6000). La relevancia inmediata es que combina una arquitectura híbrida (30 capas Gated DeltaNet y 10 capas de atención dispersa QSA), embeddings de n-gramas con hashing y un bloque MTP que permite generar borradores y verificarlos dentro del propio artefacto.

La ficha corresponde a un repositorio de terceros que reempaqueta pesos de Unsloth/Qwen4-35B-A3B-GGUF manteniendo los bloques ggml de cada tensor byte a byte (salvo las matrices de hiper-conexión, requantizadas de Q4_K a Q8_0). El artefacto solo funciona con NInfer-all: las compilaciones estándar de NInfer lo rechazan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados y un experto compartido por capa |
| Parámetros totales | 35B |
| Parámetros activos | ~3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-IQ1_S mixta: IQ1_S (24 capas, gate/up), IQ1_M (8), IQ2_XXS (8), down IQ2_XXS (32) / IQ2_XS (8), compartidos Q5_K, QSA Q5_K + indexador BF16, GDN Q4_K/Q8_0, cabezal Q4_K e IQ4_NL, hiper-conexiones Q8_0, enrutadores BF16, torre de visión BF16 |
| Idiomas soportados | no disponibles (el cabezal de propuesta incluye 1024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para NInfer-all (NInfer v3); pipeline image-text-to-text |
| Tamaño del repositorio | 10,9 GB |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con dos tipos de capa intercalados: 30 capas Gated DeltaNet (lineales, basadas en estados recurrentes) y 10 capas de atención dispersa QSA (sparse attention). Cada capa contiene 256 expertos enrutados y un experto compartido; por token se activan 8 enrutados más el compartido, lo que suma aproximadamente 3.000 millones de parámetros activos. Además del bloque de capas, el modelo incorpora un embedding de n-gramas con hashing, una torre de visión y un bloque MTP con su cabezal de propuesta.

El artefacto conserva la cuantización mixta del GGUF de Unsloth tensor a tensor, con los enrutadores en BF16 exactos, las proyecciones de hiper-conexión inferiores y de inyección en Q8_0 tal cual y las 80 matrices superiores (atención y MLP de las 40 capas) requantizadas de Q4_K a Q8_0 con el redondeo de referencia de ggml. Los expertos enrutados se almacenan con orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes. El bloque MTP fue actualizado el 7 de diciembre de 2026 con los pesos publicados por Qwen (commit e45bb952) tomados de la revisión 400b9113 del GGUF de Unsloth; el resto de pesos es idéntico byte a byte. No se dispone de información sobre volumen de tokens, composición del dataset ni etapas de alineamiento (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento y código con tamaño efectivo de ~3B parámetros activos.
- Capacidades multimodales de entrada: pipeline image-text-to-text con torre de visión BF16 (mmproj-BF16.gguf, 0,9 GB), incluidas las configuraciones de preprocesador de imagen y vídeo de la release.
- Decodificación especulativa integrada mediante el bloque MTP y su cabezal de propuesta, que proyecta borradores sobre 131.072 filas del cabezal de salida y verifica cada borrador con el cabezal completo.
- Atención dispersa (QSA) e indexador en BF16 sobre las 10 capas correspondientes.
- Etiquetas de la ficha del repo indican tool calling y agentes: no disponible como capacidad verificada en la model card.
- Multilingüismo: no disponible; el cabezal de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura del ruso en el corpus de ranking, sin confirmación oficial.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Asistencia multimodal en escritorio: el artefacto carga la torre de visión en BF16 y permite describir imágenes o vídeos en una estación de trabajo con RTX 3090 o RTX A6000, manteniendo la memoria en un rango manejable gracias a la cuantización IQ1_S mixta.
- Generación de código asistida en local: con ~3B parámetros activos por token, el coste de cómputo por paso es bajo y el modelo encaja en una única GPU de consumo, lo que lo hace apto para autocompletado en IDE con latencia aceptable.
- Experimentación con decodificación especulativa: el bloque MTP y el cabezal de propuesta permiten medir ganancias de throughput frente a decodificación sin borradores, y comparar borradores propuestos por el propio modelo con el cabezal completo.
- Investigación sobre arquitecturas híbridas recurrentes/densas: al combinar Gated DeltaNet y QSA en un solo modelo, sirve para estudiar el compromiso entre memoria de estado y atención dispersa.
- Evaluación de cuantización extrema: al conservar los bloques ggml byte a byte y solo requantizar hiper-conexiones, es útil para medir el impacto de IQ1_S/IQ1_M/IQ2_XXS en calidad de salida frente al GGUF de Unsloth.
- Servicio de chat con contexto multimodo en entornos con una sola GPU: siempre que se use NInfer-all (Docker cuda13.4 o cuda12.9 para Pascal y Volta) y se acepte que no hay soporte en vLLM, llama.cpp ni Ollama.
- Reproducción de benchmarks propios: el artefacto permite reejecutar evaluaciones del modelo base Qwen4-35B-A3B comparando salidas con y sin MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 10,9 GB; el mínimo práctico debe cubrir pesos más caché KV, estado de Gated DeltaNet y activaciones. El dato exacto de VRAM pico no está disponible.
- GPU recomendadas según las etiquetas de la ficha: RTX 3090 (24 GB) y RTX A6000 (48 GB).
- Cabida en GPU de consumo: sí, según la etiqueta rtx-3090. No hay datos sobre RTX 4090 u otras.
- Opciones de despliegue: solo NInfer-all (fork de iamwavecut), desde GitHub Releases o con la imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta). Las compilaciones estándar de NInfer rechazan el archivo; vLLM, llama.cpp, Ollama y TGI no están soportados.
- Latencia y throughput: no disponibles en la información proporcionada. El bloque MTP existe para acelerar la generación mediante borradores, pero no hay cifras publicadas.
- Requisito de versión: NInfer-all desde el commit e626020593 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF para NInfer-all | Hugging Face, 5.807 descargas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | no disponible | Apache 2.0 (por herencia) | GGUF | Hugging Face; es el modelo base de este artefacto |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible en la información | safetensors (presumible) | Hugging Face; versión original de Qwen |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia dura de un fork: el archivo solo se ejecuta en NInfer-all; las compilaciones estándar de NInfer lo rechazan y el ecosistema habitual (llama.cpp, Ollama, vLLM) no lo carga.
- Actualización del bloque MTP el 7 de diciembre de 2026: los archivos descargados antes tienen el bloque antiguo y deben volver a descargarse; además, las cachés de contexto o de perfil de expertos registradas con la versión anterior se invalidan.
- Cuantización extrema en el 70 % de las capas de expertos (IQ1_S/IQ1_M/IQ2_XXS): la degradación de calidad frente al modelo original no está medida en la información disponible.
- Riesgo de alucinación: no evaluado en la ficha; cualquier despliegue en producción debe asumir ausencia de datos de fiabilidad.
- Idiomas: no se declaran idiomas soportados; el enriquecimiento del cabezal de propuesta con 1.024 tokens rusos es un indicador indirecto, no una garantía de cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar uso con ventanas largas sin verificarla antes.
- Licencia Apache 2.0 heredada del modelo base, con las obligaciones estándar de atribución y aviso.
- Soporte solo vía CUDA: la imagen cuda12.9 es para Pascal y Volta y cuda13.4 para el resto; no se documenta backend ROCm ni CPU.
- El autor solicita patrocinio para mantener las alquileres de GPU de NInfer-all, lo que implica un riesgo de continuidad del mantenimiento.
- Reputación limitada del artefacto: 5.807 descargas y 1 like en el momento de la consulta; no hay informes públicos de calidad citados en la ficha.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit mínimo para ejecutar el artefacto: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de los pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y :cuda12.9)
