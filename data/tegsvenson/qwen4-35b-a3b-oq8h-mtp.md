# tegsvenson/Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen. El checkpoint ha sido producido por el usuario tegsvenson mediante la herramienta oQ de oMLX (v0.8.6rc1), una técnica de cuantización de precisión mixta orientada al ecosistema MLX de Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una redistribución de pesos ya existentes en un formato optimizado para inferencia en hardware Apple.

El checkpoint contiene 33.167.571.603 parámetros lógicos distribuidos en cuatro componentes: el modelo de lenguaje (11.382B), una tabla de embeddings N-gram (20.480B), un codificador visual (0.447B) y una cabeza MTP (multi-token prediction, 0.859B). La cuantización emplea una mezcla de formatos (affine 8-bit con grupos de 32, 64 y 128, BF16 y U32) que da como resultado una media efectiva de 14.725 bits por peso para el checkpoint completo, o 23.966 bits por peso excluyendo la tabla N-gram.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización comunitaria, sin model card descriptiva del modelo base, sin licencia declarada y sin resultados de benchmarks publicados. Resulta útil para quienes ya trabajan con Qwen4-35B-A3B en MLX y buscan una variante de 8 bits con cabeza MTP para decodificación especulativa, pero no constituye una fuente autoritativa sobre las capacidades del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos; incluye vision encoder y cabeza MTP |
| Parametros totales | 33.167.571.603 (33.168B) |
| Parametros activos | no disponible (la etiqueta A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 32/64/128, BF16, U32; media efectiva 14.725 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint corresponde a un transformer con arquitectura de mezcla de expertos (etiqueta `qwen4_moe`), según los metadatos del repositorio. La distribución de pesos revela cuatro bloques funcionales: un modelo de lenguaje de 11.382B parámetros lógicos, una tabla de embeddings N-gram de 20.480B (el 61.748% de los pesos lógicos, almacenada en affine 8-bit con grupo 32), un codificador visual de 0.447B y una cabeza MTP de 0.859B. La presencia de la cabeza MTP indica soporte para decodificación especulativa multi-token, técnica que acelera la generación prediciendo varios tokens por paso.

No se dispone de información sobre el proceso de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. La model card del checkpoint cuantizado se limita a documentar la distribución de bits y el desglose de almacenamiento. La innovación técnica documentada es exclusivamente la cuantización mixta de oQ, que asigna precisiones distintas por tensor (8-bit para la mayoría de pesos, BF16 para una fracción del 2.935% y U32 para el 24.28% de los pesos lógicos) con el objetivo de preservar calidad en capas sensibles.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas de forma independiente en este checkpoint.
- Procesamiento de visión: el checkpoint incluye un codificador visual de 0.447B parámetros, lo que sugiere entrada multimodal de imagen.
- Decodificación especulativa: la cabeza MTP de 0.859B permite predicción multi-token para acelerar la inferencia.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de 8 bits permiten ejecutar el modelo en Macs con memoria unificada amplia, aprovechando la tabla N-gram comprimida para reducir el peso del checkpoint.
- Decodificación acelerada con MTP: la cabeza multi-token prediction permite generar varios tokens por paso en tareas de generación larga, como resúmenes o redacción, reduciendo la latencia por token.
- Prototipado de pipelines multimodales: el codificador visual incluido permite experimentar con tareas de imagen-texto en local antes de escalar a infraestructura mayor.
- Investigación sobre cuantización mixta: el checkpoint sirve como caso de estudio de la técnica oQ, comparando la distribución de bits por componente con otras cuantizaciones del mismo modelo base.
- Evaluación comparativa de MoE en MLX: útil para medir el rendimiento de una arquitectura MoE de ~33B en hardware Apple frente a alternativas densas o de otros formatos.
- Desarrollo de asistentes con contexto largo: si el modelo base soporta ventanas amplias, el checkpoint permite desplegar asistentes conversacionales en local; la longitud exacta de contexto no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 61.047 GB en disco (56.855 GiB), según el desglose de almacenamiento de la model card.
- VRAM/memoria unificada estimada: al menos ~57 GiB para cargar los pesos en memoria; se recomienda disponer de 64 GB o más de memoria unificada para dejar margen a KV cache y overhead.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 64 GB o superior (por ejemplo, M2 Ultra, M3 Ultra o M4 Max con configuración alta). No está pensado para GPUs NVIDIA por el formato MLX.
- ¿Cabe en consumer GPU? No en GPUs de consumo convencionales de 8-24 GB; sí en configuraciones Apple de gama alta con memoria unificada amplia.
- Opciones de despliegue: MLX (librería declarada), oMLX para la cuantización. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este) | 33.168B (MoE) | no disponible | safetensors MLX, 8-bit mixto | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~35B (MoE, ~3B activos según nombre) | no disponible | safetensors | no disponible | no verificada en esta busqueda |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | ~33B | no disponible | safetensors MLX | no disponible | no verificadas en esta busqueda |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de cuantización comunitaria, no un modelo oficial: la calidad puede diferir del modelo base y no hay garantía de validación por parte del autor original.
- Sin licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue en producción.
- Sin model card descriptiva: no hay información sobre sesgos, alineamiento, idiomas ni limitaciones del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado en este checkpoint.
- La cuantización mixta puede introducir degradación en tareas sensibles a la precisión, especialmente en los tensores almacenados en 8 bits con grupo 32.
- El tamaño de 61 GB limita el despliegue a equipos con memoria unificada muy alta; no es viable en GPUs de consumo estándar.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por la comunidad.
- Compatibilidad restringida al ecosistema MLX; no hay soporte documentado para otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/tegsvenson/Qwen4-35B-A3B-oQ8h-mtp
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
