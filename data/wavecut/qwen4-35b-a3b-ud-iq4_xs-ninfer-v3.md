# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario WaveCut y preparado específicamente para NInfer-all, un fork del motor de inferencia NInfer. El modelo original es un mixture of experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa (8 activos más un experto compartido), torre de visión y bloque MTP para decodificación especulativa.

La relevancia de este artefacto radica en su cuantización mixta UD-IQ4_XS de Unsloth, que permite ejecutar un MoE de 35B en GPUs de consumo como la RTX 3090, manteniendo los bloques ggml originales byte a byte (salvo las matrices de hiperconexión, requantizadas a Q8_0). El autor ha integrado además el bloque MTP actualizado por Qwen el 7 de diciembre de 2026, lo que habilita decodificación especulativa con borradores proyectados sobre las 131.072 filas más frecuentes del head de salida.

Su uso está restringido: las builds estándar de NInfer rechazan el archivo, y solo NInfer-all (rama `master` de iamwavecut/ninfer-all, commit `e626020593` o posterior) puede cargarlo. El pipeline declarado es image-text-to-text, lo que confirma soporte multimodal a través de la torre de visión incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, bloque MTP, torre de visión |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta UD-IQ4_XS: expertos gate/up IQ4_XS, down Q4_K; expertos compartidos Q8_0; QSA Q8_0 + indexer BF16; GDN Q5_K/Q8_0; head y token table Q6_K/Q5_K; routers BF16; hiperconexión Q8_0; torre de visión BF16 |
| Idiomas soportados | no disponible (el corpus de ranking del proposal head incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3); repo de 43,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa QSA, una arquitectura híbrida que reduce el coste de atención en contextos largos. Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 más un experto compartido por token, lo que da los ~3B parámetros activos sobre 35B totales. Incluye un embedding de n-gramas hasheado, una torre de visión para entrada image-text-to-text y un bloque MTP (multi-token prediction) con su propio proposal head.

El artefacto de WaveCut no reentrena el modelo: preserva los bloques ggml de la cuantización UD-IQ4_XS de Unsloth byte a byte, con la excepción de las 80 matrices de hiperconexión `up` (atención y MLP de las 40 capas), requantizadas de Q6_K a Q8_0 con el redondeo de referencia de ggml. Los expertos se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados de la revisión `400b9113` del GGUF de Unsloth; el resto de pesos no cambió. El proposal head contiene 131.072 filas del head de salida en sus bloques Q6_K, correspondientes a los tokens más frecuentes del corpus de ranking del repositorio, y el head completo verifica cada borrador. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante el bloque MTP y decodificación especulativa.
- Procesamiento de imagen y vídeo: pipeline image-text-to-text con torre de visión BF16 (0,9 GB) y preprocesadores de imagen y vídeo incluidos.
- Decodificación especulativa nativa: el bloque MTP propone borradores que se validan contra el head completo, acelerando la generación.
- Capacidades multilingües: no disponibles de forma explícita; el proposal head incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura al menos parcial de ruso además del inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque la arquitectura MoE con 3B activos y MTP es adecuada para cargas agénticas.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en RTX 3090: el artefacto está etiquetado `rtx-3090` y cuantizado a IQ4_XS, por lo que puede ejecutarse en una GPU de 24 GB con NInfer-all, aprovechando la decodificación especulativa del MTP para reducir latencia.
- Asistentes multimodales de escritorio: la torre de visión BF16 integrada permite responder preguntas sobre imágenes y vídeos en local, sin depender de APIs externas, con el pipeline image-text-to-text.
- Generación de código asistida con verificación de borradores: el MTP y el proposal head de 131.072 filas aceleran la generación de secuencias largas de código, útil en entornos de autocompletado o revisión.
- Procesamiento de documentos con OCR y razonamiento: al combinar visión y un MoE de 35B con 3B activos, es adecuado para extraer información de capturas, PDF renderizados o diagramas y razonar sobre ella.
- Experimentación en investigación con arquitecturas híbridas: las 30 capas Gated DeltaNet y 10 QSA permiten estudiar el comportamiento de atención lineal frente a atención dispersa en un modelo de escala media.
- Despliegue en servidores con múltiples GPUs de consumo: el formato GGUF y el orden expert-major facilitan el reparto de expertos entre GPUs, aunque el motor NInfer-all es el único compatible.
- Evaluación de cuantizaciones mixtas: el artefacto sirve como referencia para comparar UD-IQ4_XS frente a otras cuantizaciones del mismo modelo base, ya que preserva los bloques ggml originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 43,3 GB en disco; con cuantización IQ4_XS mixta y torre de visión BF16 de 0,9 GB, la inferencia requiere aproximadamente 20-24 GB de VRAM para el modelo completo en una sola GPU, aunque no se dispone de cifra oficial.
- GPU recomendadas: RTX 3090 (etiqueta explícita del autor), RTX 4090, A100, H100; el autor menciona alquiler de GPUs para pruebas, sin especificar modelos.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 de 24 GB según la etiqueta `rtx-3090`; no se confirma para GPUs de 16 GB.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, commit `e626020593` o posterior) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`; las builds estándar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles; el autor indica que el MTP acelera la generación mediante borradores, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 | 35B totales / ~3B activos | no disponible | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B totales / ~3B activos | no disponible | Apache 2.0 | llama.cpp y motores GGUF estándar |
| Qwen4-35B-A3B-GGUF (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | llama.cpp y motores GGUF estándar |

El artefacto de WaveCut se diferencia del GGUF de Unsloth en la integración del MTP actualizado, el proposal head reducido a 131.072 filas y la compatibilidad exclusiva con NInfer-all; el GGUF de Unsloth es más portable pero no incluye esas optimizaciones.

## Limitaciones y advertencias

- Compatibilidad restringida: las builds estándar de NInfer rechazan el archivo; solo NInfer-all (commit `e626020593` o posterior) puede cargarlo. No es utilizable en llama.cpp, Ollama, vLLM ni TGI.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; al ser una cuantización agresiva (IQ4_XS en expertos), puede degradar ligeramente la precisión respecto al modelo en BF16.
- Idiomas: no se especifican los idiomas soportados; el proposal head incluye 1.024 tokens rusos frecuentes, lo que sugiere sesgo hacia inglés y ruso en la decodificación especulativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la dependencia de NInfer-all (fork mantenido por un particular que busca patrocinadores) introduce riesgo de mantenimiento.
- Caveat de producción: el autor advierte que un archivo descargado antes del 7 de diciembre de 2026 contiene el bloque MTP antiguo y debe descargarse de nuevo; además, el id del artefacto cambió, por lo que cachés de contexto en disco y perfiles de expertos previos se invalidan.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto del modelo base ni del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
