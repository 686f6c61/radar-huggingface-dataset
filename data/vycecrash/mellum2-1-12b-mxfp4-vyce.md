# vycecrash/mellum2.1-12b-mxfp4-vyce

## Resumen

`vycecrash/mellum2.1-12b-mxfp4-vyce` es una instantánea (snapshot) sin modificaciones del repositorio GGUF de JetBrains `Mellum2.1-12B-A2.5B-Thinking-GGUF`, redistribuida bajo licencia Apache 2.0. El modelo subyacente es Mellum 2.1, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 12.149.923.072 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según se deduce de la nomenclatura `12B-A2.5B` del nombre del modelo base.

El propósito de este repositorio concreto no es técnico sino de disponibilidad: el autor (vycecrash) lo mantiene como copia de seguridad para que una versión conocida y funcional del modelo siga siendo accesible aunque el repositorio original de JetBrains cambie o se retire. El archivo incluido es `Mellum2.1-12B-A2.5B-Thinking-MXFP4_MOE.gguf`, una cuantización MXFP4 del modelo MoE, con un tamaño de repositorio de 7,0 GB.

Su relevancia radica en que permite ejecutar un modelo MoE de 12B con solo ~2,5B de parámetros activos en hardware con recursos limitados gracias a la cuantización MXFP4 y al formato GGUF, y en que el sufijo `Thinking` indica que el modelo base está orientado a razonamiento con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (según nomenclatura `12B-A2.5B` y archivo `MXFP4_MOE.gguf`) |
| Parametros totales | 12.149.923.072 |
| Parametros activos | ~2.500 millones (inferido de `A2.5B`; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (archivo `Mellum2.1-12B-A2.5B-Thinking-MXFP4_MOE.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es Mixture-of-Experts según la nomenclatura del modelo base (`12B-A2.5B`) y el nombre del archivo (`MXFP4_MOE.gguf`). El modelo tiene 12.149.923.072 parámetros totales y activa aproximadamente 2,5B por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamaño. La cuantización MXFP4 (formato de punto flotante de 4 bits con escala compartida, orientado a hardware Blackwell) reduce el peso en disco a 7,0 GB.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. El sufijo `Thinking` del modelo base indica que está entrenado o ajustado para razonamiento con etiquetas think, pero no se detallan los métodos empleados.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento con etiquetas think, según el nombre del modelo base (`Thinking`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de código, matemáticas, tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Ejecución local en hardware con recursos limitados: al ser un MoE con ~2,5B de parámetros activos y cuantización MXFP4, puede desplegarse en GPUs de consumo o en estaciones de trabajo con menos VRAM que un modelo denso de 12B.
- Razonamiento en entornos con presupuesto de memoria ajustado: el modo `Thinking` (etiquetas think) permite tareas de razonamiento multi-paso donde el coste por token es menor gracias a los parámetros activos reducidos.
- Conversación multi-turno: la etiqueta `conversational` y la compatibilidad con endpoints facilitan su uso en asistentes conversacionales, aunque la longitud de contexto no está documentada.
- Integración en pipelines con GGUF: al ser un archivo GGUF, puede cargarse con llama.cpp, Ollama u otros motores compatibles para prototipado rápido.
- Reproducibilidad en producción: al ser una instantánea congelada, permite fijar una versión concreta del modelo para evitar cambios inesperados en el repositorio original.
- Evaluación comparativa de cuantizaciones: sirve como referencia MXFP4 frente a otras cuantizaciones del mismo modelo base para medir el impacto en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 7,0 GB en disco; la VRAM necesaria depende del contexto y del motor de inferencia, pero se estima en torno a 7-9 GB para cargar los pesos en GPU.
- GPU recomendadas: no disponible en la información proporcionada. La cuantización MXFP4 está orientada a hardware con soporte de FP4 (por ejemplo, GPUs Blackwell); en GPUs sin soporte nativo de MXFP4 el motor puede dequantizar a otro formato.
- Cabe en GPU de consumo: por el tamaño de 7,0 GB, es plausible en GPUs con 8 GB o más de VRAM, aunque no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vycecrash/mellum2.1-12b-mxfp4-vyce | 12.149.923.072 | ~2,5B (inferido) | no disponible | apache-2.0 | GGUF, snapshot |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF | no disponible | no disponible | no disponible | apache-2.0 (según modelo base) | GGUF, repositorio original |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una instantánea sin modificaciones: cualquier cambio o corrección en el repositorio original de JetBrains no se refleja aquí.
- No se documentan sesgos conocidos ni riesgo de alucinación específico.
- La longitud de contexto y los idiomas soportados no están disponibles, lo que limita la planificación de despliegues en producción.
- La cuantización MXFP4 puede degradar la calidad respecto al modelo en precisión completa; no hay datos de evaluación que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero los pesos pertenecen a sus autores (JetBrains) y se redistribuyen sin cambios; conviene verificar la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vycecrash/mellum2.1-12b-mxfp4-vyce
- Modelo base GGUF: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Modelo base original: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
