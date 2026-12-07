# Project-Ikusei/Tane-Heretic-Gemma-4-E2B

## Resumen

Tane-Heretic-Gemma-4-E2B es un checkpoint intermedio publicado por Project Ikusei, un proyecto de investigación que trabaja en la construcción de una familia de modelos denominada Tane (semilla). Se deriva de google/gemma-4-E2B-it mediante una ablación ortogonalizada de la dirección de rechazo aplicada con la herramienta Heretic, un procedimiento que reduce la tendencia del modelo a declinar peticiones manteniendo la distribución original lo más intacta posible. El resultado reportado es de 14 rechazos sobre 100 con una divergencia KL de 0,1731 respecto al modelo base.

El modelo no está pensado como una release de uso final, sino como un rootstock de primera etapa sobre el que Project Ikusei planea aplicar upcycling a una mezcla dispersa de expertos (MoE) y cabezas de predicción multi-token (MTP) en sus ramas de especialización MAIA, Archivist y Playwright. Conserva la naturaleza multimodal del modelo base de Google, que según la model card es capaz de procesar texto, imagen y audio, y mantiene la licencia Apache 2.0.

Con 5.104.297.539 parámetros reales según los pesos en safetensors y un repositorio de 10,2 GB, es un modelo de escala media-baja orientado a experimentación. Su relevancia actual es acotada: se trata de un artefacto de pipeline con cero descargas y cero likes en el momento de la consulta, útil para quien quiera reproducir o auditar la cadena de destilación de Project Ikusei, no como asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (texto, imagen y audio según la model card) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (no es MoE en esta etapa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 10,2 GB de repositorio) |

## Arquitectura y entrenamiento

La arquitectura de partida es la de google/gemma-4-E2B-it, un transformer multimodal de la familia Gemma 4. Sobre ese checkpoint, Project Ikusei aplica una ablación de la dirección de rechazo mediante Heretic, descrita como ortogonalizada. Este tipo de intervención identifica una dirección en el espacio de activaciones asociada a las respuestas de negativa y la proyecta fuera, de modo que el modelo pierde parte de su comportamiento de rechazo sin reentrenar los pesos desde cero. La model card reporta un perfil de 14 rechazos por cada 100 evaluaciones con una divergencia KL de 0,1731 frente al modelo base, lo que cuantifica el coste de fidelidad respecto al original.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO posteriores a la ablación. La model card sí indica el siguiente paso del pipeline: el upcycling a Tane-Upcycled-Gemma-4-9B-A3B-PLE, con 32 expertos enrutados, 9,07B de parámetros totales, 2,67B activos y cabezas MTP. Es decir, este checkpoint actúa como inicialización para una etapa MoE posterior, no como modelo final.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct de Gemma 4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), según la etiqueta del repositorio.
- Capacidad de audio mencionada en la model card del modelo base, aunque no se detalla su alcance.
- Razonamiento y respuesta a instrucciones propias de un modelo instruct, con el sesgo de rechazo reducido por la ablación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: el checkpoint permite estudiar cómo varía la tasa de negativas y la divergencia KL al aplicar ablación de dirección de rechazo, con métricas concretas (14/100 rechazos, KL 0,1731) para comparar contra el modelo base.
- Reproducción de pipelines de upcycling MoE: sirve como punto de partida documentado para quien quiera replicar la conversión a Tane-Upcycled-Gemma-4-9B-A3B-PLE con 32 expertos y 2,67B parámetros activos.
- Evaluación de robustez multimodal: al conservar las entradas de imagen y texto, permite medir si la ablación afecta al rendimiento en tareas visión-lenguaje respecto a google/gemma-4-E2B-it.
- Base para fine-tuning de dominio: al ser un modelo de 5,1B parámetros con licencia Apache 2.0, se puede ajustar en tareas concretas en inglés sin las restricciones de uso de la licencia Gemma original, según lo declarado por el autor.
- Auditoría de derivados de Gemma 4: útil para comparar el comportamiento del modelo base frente a la versión ablacionada en pruebas de seguridad y sesgo.
- Prototipado de asistentes conversacionales en inglés: con 5,1B parámetros y pesos safetensors, se puede desplegar en una GPU de gama alta para experimentar con diálogo multi-turno, siempre que se acepte su naturaleza de artefacto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas del proceso de ablación: 14 rechazos sobre 100 y divergencia KL de 0,1731 frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 10,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda entre 16 y 24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos, con margen adicional para contexto.
- VRAM estimada en cuantización de 4 bits: alrededor de 3 GB de pesos, aunque el repositorio no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para fp16; RTX 3090 o RTX 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza, aunque habría que generar las cuantizaciones por cuenta propia.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving, llama.cpp u Ollama solo si se convierten los pesos a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tane-Heretic-Gemma-4-E2B | 5,10B | no disponible | Apache 2.0 | Derivado ablacionado de Gemma 4 E2B-it; 14/100 rechazos, KL 0,1731 |
| google/gemma-4-E2B-it | no disponible en la información | no disponible | Licencia Gemma | Modelo base instruct multimodal; sin ablación |
| Tane-Upcycled-Gemma-4-9B-A3B-PLE | 9,07B totales / 2,67B activos | no disponible | no disponible | Siguiente etapa del pipeline, MoE con 32 expertos y cabezas MTP |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La ablación de rechazo reduce deliberadamente las negativas del modelo; esto puede aumentar la probabilidad de generar contenido dañino, inexacto o que el modelo base habría declinado.
- La divergencia KL de 0,1731 indica una desviación medible respecto a la distribución original, con posible degradación en tareas fuera del eje de la ablación.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Es un checkpoint intermedio de investigación, no una release de producción; no hay benchmarks publicados que avalen su calidad.
- El repositorio no incluye cuantizaciones GGUF ni versiones optimizadas para despliegue ligero.
- Aunque el autor declara Apache 2.0, el modelo deriva de Gemma 4 de Google; conviene verificar la compatibilidad de licencias antes de un uso comercial.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de 5B parámetros.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Siguiente etapa del pipeline: https://huggingface.co/Project-Ikusei/Tane-Playwright-Gemma-4-9B-A3B-PLE-QAT
- Hub del proyecto: https://huggingface.co/Project-Ikusei
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
