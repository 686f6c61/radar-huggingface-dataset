# SongGz1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es un repositorio de cuantizaciones GGUF estáticas del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicado por el usuario SongGz1. El modelo subyacente es una destilación de 4.326.350.848 parámetros (aproximadamente 4,3B) construida sobre la base Qwen3.5 y entrenada con datos de razonamiento y matemáticas procedentes de DeepSeek, con un proceso de "abliteration" o "heretic" que elimina las capas de rechazo del modelo, orientado a un uso sin censura.

El repositorio contiene únicamente los archivos GGUF generados por mradermacher (según se indica en la model card), con cuantizaciones desde Q2_K (2,1 GB) hasta f16 (8,8 GB), además de dos complementos multimodales mmproj (Q8_0 y f16). La licencia declarada es Apache 2.0 y los idiomas soportados son inglés, chino, coreano, japonés, español y ruso.

Su relevancia radica en ser una variante sin filtros de seguridad de un modelo pequeño y ligero, ejecutable en GPU de consumo, lo que lo hace atractivo para investigación sobre alineación, estudio de sesgos y despliegue local en entornos controlados donde no se desea el comportamiento de rechazo del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, destilación de DeepSeek) |
| Parámetros totales | 4.326.350.848 (~4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es una destilación de DeepSeek sobre la arquitectura Qwen3.5, con 4,3B de parámetros. Las etiquetas del repositorio indican que el entrenamiento incluyó SFT (supervised fine-tuning), destilación de razonamiento, datos de matemáticas y STEM, y MTP (multi-token prediction). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

La característica técnica más destacable es el proceso "heretic"/"abliterated": una modificación de los pesos orientada a eliminar la tendencia del modelo a rechazar peticiones (refusal behavior). El repositorio incluye además archivos mmproj, lo que sugiere soporte multimodal (visión) en el modelo base, aunque la model card no detalla las capacidades de visión. Se menciona la etiqueta "reasoning", que implica la presencia de un modo de razonamiento con etiquetas think.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento explícito mediante modo de pensamiento (etiquetas think), según la etiqueta "reasoning".
- Matemáticas y problemas STEM, según las etiquetas "math" y "stem".
- Capacidades multimodales inferidas por los archivos mmproj (visión), no detalladas en la model card.
- Multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Comportamiento sin censura (abliterated/heretic): no aplica rechazos de seguridad.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM cuando se eliminan las capas de rechazo, comparando respuestas con el modelo base alineado.
- Evaluación de sesgos y toxicidad: útil para medir la propagación de contenido sensible en entornos de laboratorio controlados.
- Despliegue local en GPU de consumo: con cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB) cabe en tarjetas de 8 GB, permitiendo inferencia offline en estaciones de trabajo.
- Generación de código y matemáticas en entornos sin restricciones: las etiquetas de destilación de razonamiento y STEM sugieren buen rendimiento en tareas técnicas, aunque no hay benchmarks publicados.
- Prototipado de asistentes conversacionales multilingües: cubre seis idiomas y puede integrarse en pipelines de TGI o llama.cpp.
- Análisis de documentos con visión (si se usa el mmproj): los archivos multimodales permiten procesar imágenes junto con texto, aunque la model card no detalla el alcance.
- Estudio de decodificación especulativa y MTP: la etiqueta "mtp" indica que el modelo soporta multi-token prediction, relevante para investigación en aceleración de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 8,8 GB (f16); las cuantizaciones recomendadas Q4_K_M (2,9 GB) y Q5_K_M (3,3 GB) requieren aproximadamente 3-4 GB de VRAM más overhead de contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para mayor velocidad; A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con cuantizaciones Q4_K_M o Q5_K_M; en 4 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), text-generation-inference (etiqueta TGI), transformers con el modelo base en safetensors, y servidores compatibles con GGUF como LM Studio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | HF |
| Llama 3.2 3B Instruct | ~3B | 128K (según documentación pública) | Llama 3.2 Community License | HF |
| Phi-3.5-mini | ~3,8B | 128K (según documentación pública) | MIT | HF |

La comparativa se limita a parámetros, contexto y licencia; no hay datos de rendimiento del modelo en la información disponible para comparar benchmarks. La principal diferencia frente a alternativas es el proceso de abliteration, que no está presente en los modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo "uncensored/abliterated", es probable que genere contenido sensible, ofensivo o inseguro sin filtros; no se han documentado sesgos específicos.
- Riesgo de alucinación: no hay evaluación publicada; los modelos destilados de 4B suelen presentar alucinaciones en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a los seis idiomas listados y no hay evaluación de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en este repositorio; conviene verificar la licencia del modelo xtools-at original.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; la model card es una plantilla de cuantización de mradermacher sin documentación técnica del modelo subyacente; no hay benchmarks ni pruebas de calidad; el uso en producción de un modelo sin censura conlleva riesgos legales y reputacionales según el contexto de aplicación.
- La fecha de creación del repositorio (2026-12-20) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes o un repositorio de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SongGz1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
