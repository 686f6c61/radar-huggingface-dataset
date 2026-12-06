# voodooquant/Eval-ISTA-DASLab-Inkling-2-Mini-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo Inkling-2-Mini desarrollado originalmente por Thinking Machines Lab. Esta copia concreta, publicada por el usuario voodooquant y derivada de la publicada por ISTA-DASLab, emplea la cuantización GSQ-RCO en variante IQ3_S (aproximadamente 3 bits por peso), concebida como referencia de baja precisión para experimentos de comparación PTQR. El modelo cuenta con 26.070.385.152 parámetros totales según los datos de safetensors del repositorio base.

El modelo resuelve el problema de ejecutar un modelo de gran tamaño en entornos con recursos limitados de memoria, al ofrecer una versión cuantizada a muy baja precisión que reduce sustancialmente el espacio en disco y los requisitos de VRAM frente a los pesos originales en precisión completa. Está pensado para generación de texto conversacional y su licencia Apache 2.0 facilita su uso tanto en investigación como en producción.

La relevancia de esta ficha reside en que se trata de una copia de evaluación: el repositorio fija los pesos del publicador original para servir de referencia en comparaciones de cuantización, no como un lanzamiento independiente. El tamaño del repositorio es de 42,6 GB y el modelo se distribuye exclusivamente en formato GGUF con nombre de archivo `Inkling-2-Mini-GSQ-RCO-IQ3_S.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Thinking Machines Lab; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_S (GSQ-RCO, aproximadamente 3 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la informacion proporcionada. El modelo original fue publicado por Thinking Machines Lab y esta ficha corresponde a una cuantizacion GGUF en variante IQ3_S realizada con el metodo GSQ-RCO por ISTA-DASLab, posteriormente replicada por voodooquant como copia de evaluacion.

Tampoco se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada es el propio esquema de cuantizacion GSQ-RCO en IQ3_S, orientado a preservar la calidad del modelo con una huella de memoria muy reducida, y el uso de ficheros de calibracion imatrix (segun los tags del repositorio).

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue en infraestructuras de inferencia compatibles.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizacion: el proposito declarado del repositorio es servir de referencia de baja precision en comparaciones PTQR, por lo que su uso principal es medir la degradacion de calidad frente a pesos de mayor precision.
- Despliegue en entornos con VRAM limitada: al tratarse de una cuantizacion IQ3_S de un modelo de 26.000 millones de parametros, permite ejecutar inferencia en hardware donde los pesos completos no cabrian.
- Generacion de texto conversacional en local: adecuado para prototipos de chatbots o asistentes que requieran un modelo de gran tamano sin infraestructura de centro de datos.
- Investigacion en tecnicas de compresion: util para estudiar el impacto de esquemas GSQ-RCO e imatrix en la fidelidad del modelo.
- Pruebas de integracion con runtimes GGUF: sirve para validar pipelines de inferencia basados en llama.cpp u otros motores compatibles con GGUF.
- Reproducibilidad de experimentos: al fijar los pesos del publicador original en un commit concreto, permite reproducir resultados de evaluacion de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ3_S (aproximadamente 3 bits por peso) sobre 26.000 millones de parametros, la huella de pesos ronda los 10-12 GB, a lo que hay que sumar la cache KV y el overhead del runtime; el tamano del repositorio (42,6 GB) incluye artefactos adicionales.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, tarjetas con 16-24 GB de VRAM o superiores son las candidatas razonables.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini GSQ-RCO IQ3_S (esta ficha) | 26,07 B | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (original, Thinking Machines Lab) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 26,07 B | no disponible | GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ3_S (aproximadamente 3 bits) implica una perdida de calidad respecto a los pesos originales; no se documenta la magnitud de esa degradacion.
- Es una copia de evaluacion, no un lanzamiento oficial: puede no recibir mantenimiento ni actualizaciones.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 se aplica junto con la politica de uso aceptable del modelo original de Thinking Machines Lab, que debe consultarse antes de un uso en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- No se han publicado benchmarks que permitan verificar el rendimiento real de esta cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voodooquant/Eval-ISTA-DASLab-Inkling-2-Mini-GSQ-RCO-GGUF
- Repositorio del publicador de la cuantizacion: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Model card del publicador (commit f0da109763): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/blob/f0da1097633dd7c2f5733e4077cff861be122245/README.md
- Ficheros originales (commit f0da109763): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/tree/f0da1097633dd7c2f5733e4077cff861be122245
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
