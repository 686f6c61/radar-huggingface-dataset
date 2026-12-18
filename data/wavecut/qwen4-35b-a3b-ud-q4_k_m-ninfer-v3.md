# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, desarrollado por Qwen. Esta ficha corresponde al artefacto de cuantización dinámica UD-Q4_K_M de Unsloth, empaquetado por WaveCut en el formato específico de NInfer v3 para el motor NInfer-all (un fork de NInfer mantenido por iamwavecut). El modelo combina 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa con 8 activos más un experto compartido, una torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa.

El problema que resuelve este artefacto es doble: por un lado, ofrece una cuantización mixta de precisión (Q4_K, Q5_K, IQ4_XS, Q6_K, Q8_0 y BF16 según el tensor) que reduce el peso a un tamaño manejable en GPUs de consumo y estaciones de trabajo (RTX 3090, RTX A6000); por otro, incluye el bloque MTP y su cabecera de propuesta, lo que permite decodificación especulativa integrada en el propio motor. Es relevante ahora porque el ecosistema de motores de inferencia alternativos a llama.cpp está fragmentándose en forks con formatos propios, y este artefacto solo funciona en NInfer-all, no en NInfer estándar.

El repositorio ocupa 74,1 GB, tiene 35.487 descargas y 5 likes, y se publicó el 4 de diciembre de 2026 con una actualización el 17 de diciembre de 2026. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, experto compartido, torre de visión, bloque MTP, embedding de n-gramas con hash |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | Aproximadamente 3.000 millones (3B) por token: 8 expertos enrutados + 1 compartido |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixta por tensor: Q4_K, Q5_K, IQ4_XS, Q6_K, Q8_0, BF16, FP32 (según componente) |
| Idiomas soportados | No disponible (la cabecera de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura multilingüe, pero no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con bloques ggml propietarios de NInfer-all; incluye mmproj-BF16.gguf para visión |

## Arquitectura y entrenamiento

La arquitectura es una MoE híbrida con dos tipos de capa: 30 capas Gated DeltaNet (un mecanismo de atención lineal recurrente) y 10 capas de atención dispersa QSA (Query Sparse Attention). Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido siempre activo. El modelo incorpora además un embedding de n-gramas con hash, una torre de visión (mmproj-BF16.gguf, 0,9 GB) para entrada image-text-to-text y un bloque MTP (multi-token prediction) que actúa como cabecera de propuesta para decodificación especulativa.

La cuantización preserva los bloques ggml del GGUF original de Unsloth byte a byte, con una excepción: las matrices de hiperconexión del bloque MTP, que venían en Q5_K, se recuantizan a Q8_0. Los expertos enrutados se almacenan en orden expert-major (un experto es un rango contiguo de bytes), lo que facilita el acceso por experto en el motor. Los routers se guardan en BF16 (los valores F32 del GGUF son exactamente representables en BF16). La cabecera de propuesta contiene 131.072 filas de la cabecera de salida en bloques Q8_0, seleccionadas por frecuencia en el corpus de ranking del repositorio, e incluye 1.024 tokens rusos frecuentes. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo multimodal image-text-to-text (la torre de visión está incluida en el artefacto).
- Decodificación especulativa mediante el bloque MTP y su cabecera de propuesta, que proyecta borradores sobre las filas más frecuentes de la cabecera de salida y los verifica con la cabecera completa.
- Procesamiento de imagen y vídeo: el artefacto incluye las configuraciones de preprocesador de imagen y vídeo de la release.
- Atención lineal (Gated DeltaNet) en 30 de las 40 capas, lo que reduce el coste de atención en contextos largos frente a un transformer denso.
- Capacidades multilingües: no documentadas explícitamente, aunque la presencia de 1.024 tokens rusos frecuentes en la cabecera de propuesta indica cobertura al menos parcial de ruso.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en estación de trabajo: el artefacto incluye la torre de visión en BF16 (0,9 GB) y el preprocesador de imagen y vídeo, por lo que puede desplegarse en una RTX A6000 o RTX 3090 para tareas de descripción de imágenes, extracción de información de documentos escaneados y respuesta a preguntas sobre vídeo sin depender de un servidor externo.
- Decodificación especulativa de baja latencia: el bloque MTP y la cabecera de propuesta permiten generar varios tokens por paso de verificación; es adecuado para aplicaciones interactivas donde la latencia por token es crítica, como asistentes de código o chat en tiempo real.
- Procesamiento de documentos largos con atención lineal: las 30 capas Gated DeltaNet reducen el coste cuadrático de la atención, lo que hace viable el análisis de documentos extensos (contratos, informes, expedientes) en GPUs de 24-48 GB con cuantización Q4_K/Q5_K.
- Generación de código asistida en local: con 3B parámetros activos por token, el modelo puede ejecutarse en una RTX 3090 con cuantización mixta y servir como autocompletado o generador de código en entornos con requisitos de privacidad, sin enviar datos a la nube.
- Investigación en motores de inferencia: el artefacto está diseñado específicamente para NInfer-all y expone bloques ggml propietarios, routers en BF16 y orden expert-major; es un banco de pruebas para estudiar el rendimiento de cuantizaciones mixtas y decodificación especulativa en MoE.
- Despliegue en contenedor con Docker: la imagen ghcr.io/iamwavecut/ninfer-all permite levantar el modelo en un entorno reproducible, adecuado para equipos que quieran evaluar el modelo sin compilar el motor desde cero.
- Evaluación comparativa de cuantizaciones: al mantener los bloques del GGUF byte a byte (salvo el bloque MTP), el artefacto sirve para medir el impacto de la cuantización Q4_K/Q5_K/IQ4_XS en calidad frente al modelo original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 74,1 GB, pero el peso efectivo en memoria depende de la cuantización mixta y del motor; con 35B parámetros totales y bloques Q4_K/Q5_K/IQ4_XS/Q6_K/Q8_0, el peso ronda los 20-25 GB para los expertos enrutados, más la torre de visión (0,9 GB) y el bloque MTP. No se dispone de una cifra oficial de VRAM.
- GPU recomendadas: los tags del repositorio mencionan RTX 3090 y RTX A6000. Por tamaño, también cabría en A100 (40/80 GB) y H100 (80 GB), aunque no están citadas explícitamente.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) según los tags del autor, presumiblemente con la cuantización mixta y el motor NInfer-all; no se detalla el margen de memoria.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), desde la release 2026-12-17.4 o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all. Las builds estándar de NInfer rechazan el archivo; llama.cpp, vLLM, Ollama y TGI no están soportados según la model card.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con MTP debería reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto, UD-Q4_K_M NInfer v3) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B (original, BF16) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF); compatible con llama.cpp |

La comparativa se limita al mismo modelo base en distintas representaciones, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estándar de NInfer rechazan este archivo; el modelo y los formatos gguf_* solo existen en el fork iamwavecut/ninfer-all. Esto limita la portabilidad y ata el despliegue a un proyecto mantenido por un solo desarrollador que solicita patrocinio para costear las GPU.
- Riesgo de mantenimiento: el autor declara que no puede sostener indefinidamente el coste de alquiler de GPU (varios cientos de dólares al mes); un abandono del fork dejaría el artefacto sin soporte.
- Actualización del bloque MTP: el 7 de diciembre de 2026 se sustituyó el bloque MTP por los pesos publicados por Qwen ese día; los archivos descargados antes contienen el bloque antiguo y deben descargarse de nuevo. Las cachés de contexto en disco y los perfiles de expertos grabados con el archivo anterior no son compatibles.
- Tabla de n-gramas ausente: el componente ngram del modelo no está incluido en este archivo; el modelo referencia su tabla, pero no se especifica dónde obtenerla ni si su ausencia degrada la calidad.
- Idiomas no documentados: la model card no lista los idiomas soportados; la única evidencia es la inclusión de 1.024 tokens rusos frecuentes en la cabecera de propuesta, insuficiente para afirmar cobertura multilingüe amplia.
- Sesgos y alucinación: no se dispone de información sobre sesgos conocidos ni de evaluaciones de alucinación; al ser un modelo de 3B parámetros activos, cabe esperar una tasa de alucinación superior a la de modelos densos de mayor tamaño activo, pero no hay datos que lo confirmen.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto concreto depende de un motor cuyo soporte no está garantizado; conviene revisar la licencia del fork NInfer-all antes de integrarlo en producción.
- Longitud de contexto no disponible: no se puede planificar el uso en contextos largos sin verificar experimentalmente el límite efectivo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo compatible: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Repositorio NInfer (upstream): https://github.com/Neroued/ninfer
- Commit de Qwen con el bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto para patrocinio: https://selit.ski/#contact
