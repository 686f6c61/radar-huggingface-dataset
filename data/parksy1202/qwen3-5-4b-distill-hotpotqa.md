# parksy1202/Qwen3.5-4B-distill-HotpotQA

## Resumen

Qwen3.5-4B-distill-HotpotQA es un conjunto de checkpoints experimentales publicados por el usuario parksy1202, obtenidos mediante destilación (distillation) sobre el modelo base Qwen/Qwen3.5-4B y especializados en la tarea HotpotQA de question answering multi-salto. El modelo está pensado para responder preguntas que requieren combinar varias piezas de evidencia, por lo que el autor indica que debe proporcionarse los pasajes de soporte o un sistema de recuperación compatible.

El repositorio de Hugging Face ocupa 272,4 GB e incluye varios checkpoints completos organizados en carpetas (por ejemplo, `m02/G-s2026/epoch-08`, de unos 9,10 GB cada uno). La librería declarada es `transformers` y los pesos se distribuyen en formato safetensors. La model card no detalla la arquitectura interna ni los datos de entrenamiento, más allá de la etiqueta de destilación y la tarea objetivo.

Su relevancia es limitada y experimental: se trata de un fine-tune de investigación con 0 descargas en el momento de la consulta, sin datos publicados de benchmarks ni licencia explícita en la ficha. Resulta útil únicamente como referencia para experimentos de destilación y Q&A multi-salto sobre el backbone Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4B (según el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen checkpoints completos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a un fichero LICENSE del repositorio, no accesible en la información proporcionada) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna. Se sabe que el modelo parte de Qwen/Qwen3.5-4B y que ha sido adaptado mediante un proceso de destilación etiquetado como `distillation` y orientado a `hotpotqa`. La model card no indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El único detalle operativo es la organización del repositorio: contiene múltiples checkpoints completos (por ejemplo `m02/G-s2026/epoch-08`), lo que sugiere un barrido de configuraciones o épocas de entrenamiento, pero no se especifican hiperparámetros ni criterios de selección.

## Capacidades

- Question answering multi-salto sobre HotpotQA: el modelo está entrenado para responder preguntas que exigen combinar varias evidencias.
- Razonamiento sobre pasajes proporcionados: requiere que el usuario aporte los pasajes de soporte o un harness de recuperación compatible.
- Generación de texto general: heredada del backbone Qwen3.5-4B, aunque no se documentan capacidades específicas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado, aunque la tarea objetivo es inherentemente multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigación sobre destilación para Q&A multi-salto: usar los checkpoints como punto de partida para estudiar cómo se transfiere la capacidad de razonamiento multi-paso desde un modelo mayor hacia un backbone de 4B.
- Evaluación interna de harnesses de recuperación: integrar el modelo con un retriever (por ejemplo BM25 o un índice vectorial) para medir cómo afecta la calidad de los pasajes al rendimiento final en HotpotQA.
- Banco de pruebas para pipelines RAG: emplear el modelo como generador final en un pipeline de retrieval-augmented generation sobre dominios donde las respuestas requieren combinar varios documentos.
- Experimentación académica en question answering: reproducir configuraciones de entrenamiento y comparar épocas o variantes disponibles en el repositorio.
- Prototipado de asistentes documentales: en entornos de laboratorio, conectar el modelo a una base documental y evaluar la calidad de respuestas con evidencia múltiple.
- Análisis de sensibilidad a formato de prompt: la model card advierte que el formato del prompt y el entorno de evaluación afectan los resultados, por lo que puede usarse para estudiar esta variabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints completos ocupan unos 9,10 GB cada uno (según el ejemplo de descarga de la model card). Con cuantización a 8 bits o 4 bits, un modelo de 4B parámetros requeriría aproximadamente 4-5 GB y 2-3 GB respectivamente, aunque no se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas: para inferencia en precisión completa (bf16/fp16) se necesitaría una GPU con al menos 10-12 GB de VRAM, como una RTX 3080/4080, RTX 3090/4090 o una A100/H100 en entornos de servidor.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16, y en tarjetas de 8 GB si se cuantiza manualmente (formato GGUF no disponible en el repositorio).
- Opciones de despliegue: `transformers` (declarado), `huggingface_hub` para descarga selectiva de checkpoints, vLLM/TGI/Ollama/llama.cpp no documentados; la etiqueta `endpoints_compatible` sugiere compatibilidad con Inference Endpoints.
- Latencia y throughput estimados: no disponibles. El repositorio de 272,4 GB con múltiples checkpoints aumenta los requisitos de almacenamiento, no de inferencia por checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-distill-HotpotQA | ~4B (no confirmado) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | no disponible | no disponible en la ficha | Hugging Face |
| Modelos Q&A multi-salto de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de licencias para establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card, pero al ser un fine-tune sobre HotpotQA puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinación: la model card advierte explícitamente de que las salidas pueden ser incorrectas.
- Dependencia del contexto: requiere pasajes de soporte o un harness de recuperación compatible; sin ellos, la calidad de respuesta previsiblemente cae.
- Sensibilidad al formato: el formato del prompt y el entorno de evaluación influyen en los resultados.
- Ausencia de benchmarks: no hay resultados publicados, por lo que no es posible validar el rendimiento de forma objetiva.
- Licencia: no especificada en la información proporcionada; la model card remite a un fichero LICENSE del repositorio que debe revisarse antes de cualquier uso comercial.
- Estado experimental: se trata de checkpoints de investigación con 0 descargas, sin garantías de estabilidad ni mantenimiento.
- Tamaño del repositorio: 272,4 GB hacen inviable la descarga completa en muchos entornos; se recomienda descargar solo un checkpoint mediante `snapshot_download` con `allow_patterns`.

## Enlaces

- Hugging Face: https://huggingface.co/parksy1202/Qwen3.5-4B-distill-HotpotQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fichero de atribución y modificaciones: https://huggingface.co/parksy1202/Qwen3.5-4B-distill-HotpotQA/blob/main/ATTRIBUTION.md
- Licencia upstream: https://huggingface.co/parksy1202/Qwen3.5-4B-distill-HotpotQA/blob/main/LICENSE
