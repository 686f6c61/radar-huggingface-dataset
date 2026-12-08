# tlwu/Qwen4-35B-A3B-ONNX

## Resumen

Qwen4-35B-A3B-ONNX es una conversión al formato ONNX del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta la publica el usuario tlwu en Hugging Face como artefacto derivado, con el objetivo de facilitar el despliegue en runtimes que consumen grafos ONNX (ONNX Runtime, TensorRT, servidores compatibles con endpoints) en lugar de pesos en safetensors o GGUF. El repositorio incluye además artefactos GGUF, según las etiquetas del propio autor.

El modelo base es un MoE de aproximadamente 56.400 millones de parámetros totales, de los cuales se activan alrededor de 3.000 millones por token (de ahí el sufijo A3B), lo que lo sitúa en la categoría de modelos grandes con coste de inferencia contenido. La conversión declara licencia Apache 2.0 y está pensada para uso conversacional. El repositorio ocupa 124,9 GB y acumula 396 descargas en el momento de redactar esta ficha.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue (ONNX/GGUF) más que un modelo nuevo: no aporta pesos originales ni datos de entrenamiento propios, sino una reempaquetadura del modelo base y de un derivado (RadixArk/Qwen4-35B-A3B-Dflash2) orientada a producción. Conviene tratarla como una opción de despliegue, verificando siempre la fidelidad numérica frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según el modelo base Qwen4-35B-A3B; detalles de capas y atención no disponibles |
| Parámetros totales | 56.376.690.560 (≈56,4 mil millones) |
| Parámetros activos | ≈3 mil millones por token (deducido del nombre A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye artefactos ONNX y GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y GGUF (según etiquetas del repositorio) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con enrutamiento disperso: de un total de ~56,4 mil millones de parámetros, solo se activan aproximadamente 3 mil millones por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. No se dispone de información sobre el número de capas, la dimensión oculta, el número de expertos por capa, el mecanismo de atención (si es atención completa, lineal o híbrida) ni sobre la ventana de contexto máxima. Tampoco hay datos publicados sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

Esta versión concreta no entrena nada: es una conversión de formato. El autor parte de Qwen/Qwen4-35B-A3B y de RadixArk/Qwen4-35B-A3B-Dflash2 y genera artefactos ONNX (y GGUF) con etiqueta `imatrix`, lo que sugiere el uso de matrices de importancia para guiar la cuantización de los pesos GGUF. La innovación técnica, por tanto, es de despliegue: permitir la ejecución del modelo en ONNX Runtime o en servidores compatibles con endpoints, y ofrecer una variante GGUF para llama.cpp y derivados. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones internas del modelo base.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational`, orientado a diálogo multi-turno.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en el repositorio).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el artefacto puede servirse mediante infraestructura de endpoints estándar.

## Casos de uso

- Despliegue en ONNX Runtime: el artefacto permite ejecutar el modelo en entornos que consumen grafos ONNX, útil cuando la infraestructura ya está estandarizada en ONNX Runtime o TensorRT y se quiere evitar convertir pesos manualmente.
- Servicio conversacional con endpoints compatibles: gracias a la etiqueta `endpoints_compatible`, puede integrarse en plataformas de inferencia que aceptan modelos ONNX para atender chat multi-turno.
- Inferencia en CPU o aceleradores no NVIDIA: ONNX Runtime ofrece backends para CPU, DirectML y otros aceleradores, lo que amplía las opciones de hardware frente a un despliegue puramente CUDA.
- Despliegue con llama.cpp y derivados: la variante GGUF del repositorio permite ejecutar el modelo en llama.cpp, Ollama o servidores compatibles, con cuantización guiada por matrices de importancia.
- Evaluación comparativa de formatos: útil para equipos que quieran medir latencia y fidelidad numérica entre ONNX y GGUF sobre el mismo modelo base antes de decidir su stack de producción.
- Prototipado de asistentes con coste de activación bajo: al activar solo ~3 mil millones de parámetros por token, es adecuado para prototipos conversacionales donde el throughput importa más que la calidad máxima absoluta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Como referencia de orden de magnitud, los pesos totales en precisión completa rondan los 112 GB (56,4 mil millones de parámetros a 16 bits); una cuantización a 4 bits reduciría el peso a aproximadamente 28-30 GB, pero los niveles concretos incluidos en el repositorio no están documentados.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un despliegue en precisión completa requeriría GPUs de 80 GB (A100, H100) o múltiples GPUs.
- ¿Cabe en GPU de consumo? No disponible. Con cuantización agresiva podría aproximarse a GPUs de 24 GB, pero no hay confirmación en la información.
- Opciones de despliegue: ONNX Runtime, servidores compatibles con endpoints, llama.cpp y ecosistemas que consumen GGUF (Ollama, entre otros).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| tlwu/Qwen4-35B-A3B-ONNX | ≈56,4 mil millones | ≈3 mil millones | no disponible | Apache 2.0 | ONNX, GGUF |
| Qwen/Qwen4-35B-A3B (base) | ≈56,4 mil millones | ≈3 mil millones | no disponible | no disponible en esta ficha | safetensors |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto derivado, no modelo original: la calidad final depende de la fidelidad de la conversión a ONNX y GGUF; conviene validar numéricamente frente al modelo base antes de usarlo en producción.
- Sin datos de entrenamiento ni de alineación: no se documenta el corpus, el número de tokens ni si hubo RLHF/DPO, lo que impide evaluar sesgos y comportamiento en dominios sensibles.
- Idiomas no declarados: no se especifica qué lenguas cubre el modelo, por lo que el rendimiento multilingüe es incierto.
- Contexto desconocido: no se indica la ventana máxima, un dato crítico para aplicaciones de contexto largo.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks publicados no puede acotarse su magnitud.
- Cuantización no documentada: los niveles de cuantización ONNX y GGUF no están especificados, lo que dificulta estimar la pérdida de precisión.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que el modelo base y el derivado Dflash2 mantengan la misma licencia, ya que la ficha solo declara la del artefacto.
- Repositorio de gran tamaño (124,9 GB): requiere espacio de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo derivado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
