# prithivMLmods/LogT-RL-GGUF

## Resumen

LogT-RL es un checkpoint de un modelo de visión-lenguaje de 7B de parámetros desarrollado por Yanjun Fu y colaboradores, presentado junto al artículo de NeurIPS 2026 *LogT: Logically Think with Images for Visual Search* (arXiv:2611.19200). Se inicializa a partir de Qwen/Qwen2.5-VL-7B-Instruct y se entrena mediante aprendizaje por refuerzo para realizar búsqueda visual y razonamiento lógico fundamentado en imágenes, con un enfoque de razonamiento estructurado paso a paso sobre la entrada visual en lugar de percepción pasiva.

El repositorio LogT-RL-GGUF, publicado por prithivMLmods, ofrece conversiones cuantizadas en formato GGUF del checkpoint original para su uso con llama.cpp y llama-cli, incluyendo ficheros de proyección multimodal (mmproj) necesarios para las capacidades de visión. El modelo está orientado a investigación en razonamiento multimodal y búsqueda visual, y se distribuye junto con el pipeline de síntesis de datos `Dynamite321/LogT` y scripts de evaluación con soporte para vLLM.

La relevancia actual reside en que combina un backbone consolidado (Qwen2.5-VL-7B) con entrenamiento por RL específico para razonamiento visual, y lo empaqueta en cuantizaciones GGUF que van desde 3,02 GB (Q2_K) hasta 15,2 GB (BF16), lo que permite desplegarlo en hardware de consumo con las variantes de menor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (inicializado desde Qwen/Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0 (Q4_1), Q4_K_S, Q4_K_M, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en BF16, F16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7,6B de parámetros que procesa entradas de imagen y texto. Sobre ese backbone, LogT aplica un entrenamiento de aprendizaje por refuerzo (RL) orientado a búsqueda visual y razonamiento lógico fundamentado en imágenes, según el artículo arXiv:2611.19200. El framework LogT incluye además un pipeline de síntesis de datos (`Dynamite321/LogT`) y recetas de SFT, lo que sugiere un proceso de entrenamiento en dos fases (SFT seguido de RL) para enseñar al modelo a razonar de forma estructurada sobre la evidencia visual.

La innovación principal es el enfoque de razonamiento lógico con imágenes: el modelo genera cadenas de razonamiento paso a paso ancladas en la entrada visual, en lugar de limitarse a describir o clasificar la imagen. El repositorio GGUF añade los ficheros de proyección multimodal (mmproj) en BF16, F16 y Q8_0, imprescindibles para conservar la capacidad de visión al ejecutar en llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como DPO o decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal fundamentado en imágenes (image-text-to-text).
- Búsqueda visual y razonamiento lógico paso a paso sobre la entrada visual (enfoque LogT).
- Comprensión de imágenes y preguntas visuales (VQA) mediante el proyector multimodal mmproj.
- Conversación multi-turno (etiqueta `conversational`).
- Capacidades de razonamiento estructurado orientadas a tareas de búsqueda visual.
- Soporte de inferencia con llama.cpp, llama-cli y text-generation-inference.
- Soporte de inferencia con vLLM mediante el script `logt_vllm_inference.py` del proyecto original.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`en`).

## Casos de uso

- Búsqueda visual en catálogos e inventarios: el modelo puede recibir una imagen de consulta y razonar paso a paso sobre sus atributos para localizar coincidencias, aprovechando su entrenamiento específico en visual search.
- Preguntas y respuestas sobre imágenes (VQA) en aplicaciones de accesibilidad: descripción y razonamiento sobre el contenido visual para asistir a usuarios con discapacidad visual, con la ventaja de un razonamiento estructurado en lugar de una descripción superficial.
- Verificación de evidencia visual en flujos de auditoría: el modelo puede analizar capturas o fotografías y generar una cadena de razonamiento que justifique una conclusión, útil en revisión de documentos o control de calidad.
- Investigación en razonamiento multimodal: como checkpoint de 7B con RL específico para razonamiento visual, sirve de base reproducible para experimentos académicos y comparativas con otros modelos de la misma familia.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (4,68 GB) y Q3_K_M (3,81 GB) permiten ejecutar el modelo en GPU de consumo o CPU con llama.cpp, manteniendo la proyección multimodal en Q8_0 (856 MB).
- Prototipado de asistentes conversacionales con entrada de imagen: la etiqueta `conversational` y el soporte de llama-cli facilitan integrar el modelo en demos locales de chat multimodal sin infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (de Q2_K a Q8_0 y BF16) para medir el impacto de la precisión en tareas de razonamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según fichero GGUF): Q2_K ~3,02 GB; Q3_K_S ~3,49 GB; Q3_K_M ~3,81 GB; Q3_K_L ~4,09 GB; Q4_K_S ~4,46 GB; Q4_K_M ~4,68 GB; Q4_1 ~4,87 GB; Q5_K_S ~5,32 GB; Q5_K_M ~5,44 GB; Q5_1 ~5,76 GB; Q6_K ~6,25 GB; Q8_0 ~8,1 GB; BF16 ~15,2 GB. Añadir entre 856 MB (mmproj Q8_0) y 1,36 GB (mmproj BF16) para las capacidades de visión, más el overhead de contexto KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, las variantes Q4_K_M y Q5_K_M caben en GPU de consumo de 8-12 GB, y las variantes Q8_0 y BF16 requieren GPU de 12-24 GB o superiores.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q2_K a Q6_K (3-6,3 GB más proyector); las variantes Q8_0 y BF16 requieren más VRAM.
- Opciones de despliegue: llama.cpp, llama-cli (soportados explícitamente), text-generation-inference (etiqueta del repo), vLLM (mediante `logt_vllm_inference.py` del proyecto original) y transformers (librería declarada).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogT-RL-GGUF | ~7,6B | no disponible | Razonamiento visual con RL (base Qwen2.5-VL-7B) | no disponible | GGUF en HF; base en transformers |
| Qwen/Qwen2.5-VL-7B-Instruct | ~7,6B | no disponible | Vision-lenguaje general | no disponible en esta ficha | HF (transformers) |
| Modelos VLM de 7B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con Qwen/Qwen2.5-VL-7B-Instruct, del que LogT-RL deriva: comparten backbone y tamaño, pero LogT-RL añade entrenamiento por RL para razonamiento visual estructurado. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen2.5-VL-7B, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; el razonamiento paso a paso no elimina el riesgo de afirmaciones incorrectas sobre la imagen.
- Limitaciones de idioma: el modelo está etiquetado únicamente como inglés (`en`), por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información proporcionada.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada; antes de uso comercial debe verificarse la licencia del modelo base (Qwen2.5-VL-7B-Instruct) y la del checkpoint LogT-RL.
- Caveat de cuantización: las variantes de baja precisión (Q2_K, Q3_K) degradan la calidad; la model card recomienda Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S y Q6_K para uso general.
- Caveat de visión en GGUF: para conservar las capacidades de imagen es obligatorio cargar el fichero mmproj correspondiente; sin él, el modelo solo procesa texto.
- Caveat de producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el checkpoint está orientado a investigación; no hay evidencia de validación en producción.
- El artículo asociado (arXiv:2611.19200) y el checkpoint se presentan para NeurIPS 2026; la información disponible no incluye resultados de evaluación que respalden afirmaciones de rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/LogT-RL-GGUF
- Modelo base: https://huggingface.co/yanjunfu/LogT-RL
- Artículo: https://arxiv.org/abs/2611.19200
- Pipeline de datos: https://huggingface.co/Dynamite321/LogT
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor de las cuantizaciones: https://huggingface.co/prithivMLmods
