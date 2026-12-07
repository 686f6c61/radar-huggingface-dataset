# vaishnaviakula6/mdh-assist

## Resumen

MDH Assist es un ajuste fino (fine-tuning) por LoRA del modelo base Qwen2.5-0.5B-Instruct, desarrollado por Vaishnavi Akula en el marco de un ejercicio docente del curso Senior IT Project de la Mediadesign Hochschule (MDH). No se trata de un modelo entrenado desde cero, sino de un adaptador de bajo rango que modifica el comportamiento del modelo base de 0,5 mil millones de parámetros para tareas concretas de asistencia, presumiblemente orientadas al ámbito educativo de la propia institución.

El modelo se distribuye en dos formatos: un adaptador LoRA en formato PEFT (safetensors) y una versión fusionada cuantizada en GGUF (Q8_0) pensada para su uso en LM Studio o llama.cpp. El repositorio ocupa 0,6 GB y los pesos en safetensors suman 494.032.768 parámetros, coherentes con el tamaño del modelo base Qwen2.5-0.5B.

Su relevancia es limitada en términos de producción: se trata de un ejercicio académico, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin benchmarks publicados más allá de una puntuación de desarrollo de 13/13 sobre un conjunto de evaluación no especificado. Resulta útil como ejemplo de flujo de trabajo de ajuste fino con Unsloth y LoRA, más que como modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino mediante LoRA sobre el modelo base |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | GGUF Q8_0 (version fusionada); adaptador LoRA en precision completa |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango r=16 y alpha=16 aplicado sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. El entrenamiento se realizó con la librería Unsloth y la técnica de supervisión (SFT, supervisión fine-tuning) sobre un conjunto de datos no especificado en la model card. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO posteriores.

La innovación técnica principal es el uso de LoRA para adaptar un modelo base pequeño con un coste computacional reducido, junto con la distribución en dos artefactos: el adaptador PEFT (para cargar sobre el modelo base con PEFT o Unsloth) y una versión fusionada en GGUF Q8_0 (para inferencia directa en LM Studio o llama.cpp). El archivo `trainer_state.json` contiene el registro de entrenamiento, aunque sus detalles no se reproducen en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Comprensión y generación en inglés y alemán (idiomas declarados en la model card).
- Ajuste específico para tareas de asistencia en el contexto del curso MDH (alcance no detallado).
- Soporte de tool calling / function calling: no confirmado en la información disponible para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional docente en el ámbito de la Mediadesign Hochschule: el ajuste está orientado a responder consultas del curso Senior IT Project, con soporte en inglés y alemán, adecuado para entornos de demostración académica.
- Ejemplo didáctico de flujo de ajuste fino con LoRA y Unsloth: sirve como referencia reproducible para estudiantes que quieran replicar el pipeline (adaptador PEFT + fusión + cuantización GGUF).
- Prototipado rápido en local con LM Studio o llama.cpp: la versión GGUF Q8_0 permite ejecutar el modelo en hardware de consumo sin infraestructura adicional.
- Pruebas de concepto de asistentes bilingües inglés-alemán en entornos educativos, aprovechando el soporte declarado de ambos idiomas.
- Evaluación comparativa de técnicas de ajuste eficiente (LoRA r=16, alpha=16) frente al modelo base sin ajustar, útil en investigación sobre PEFT.
- Base para experimentos de destilación o adaptación a dominios concretos, dado el pequeño tamaño del modelo base (0,5B) y su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una puntuación de desarrollo de 13/13 sobre un conjunto de evaluación no especificado, sin comparación con otros modelos ni detalle del protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización Q8_0 (modelo de 0,5B parámetros); en torno a 1-2 GB en FP16.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.), e incluso en CPU.
- Opciones de despliegue: llama.cpp, LM Studio (formato GGUF Q8_0), PEFT/Unsloth para cargar el adaptador sobre el modelo base; vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MDH Assist (este modelo) | 494 M (adaptador LoRA sobre Qwen2.5-0.5B) | no disponible | no disponible | safetensors (LoRA), GGUF Q8_0 | Ajuste académico, sin benchmarks publicados |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en esta ficha | Apache 2.0 (según el modelo base original) | safetensors, GGUF | Modelo base oficial, con benchmarks publicados por el autor original |
| Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en esta ficha | Apache 2.0 (según el modelo base original) | safetensors, GGUF | Mayor capacidad, mayor coste de inferencia |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | Apache 2.0 (según el modelo original) | safetensors, GGUF | Alternativa de tamaño similar para tareas ligeras |

## Limitaciones y advertencias

- Modelo de carácter académico y docente: la propia model card lo describe como "un ejercicio de enseñanza, no un servicio oficial de MDH".
- Sin licencia declarada: no se especifican términos de uso comercial, por lo que su explotación en producción es jurídicamente incierta.
- Sin benchmarks publicados más allá de una puntuación de desarrollo (13/13) sobre un conjunto no especificado.
- Riesgo de alucinación inherente a un modelo base de 0,5B parámetros, agravado por la falta de evaluación independiente.
- Cobertura lingüística limitada a inglés y alemán; no se declara soporte de castellano.
- Contexto no documentado en la model card; se desconoce si el ajuste preserva la ventana original del modelo base.
- Sesgos potenciales heredados del dataset de ajuste y del modelo base, no analizados en la documentación.
- Cero descargas y cero likes en el momento de la consulta: ausencia de validación por parte de la comunidad.
- No recomendado para tareas críticas de producción sin una evaluación adicional exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/vaishnaviakula6/mdh-assist
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
