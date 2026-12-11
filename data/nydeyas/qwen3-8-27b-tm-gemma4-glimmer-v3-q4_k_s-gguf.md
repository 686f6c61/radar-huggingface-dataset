# Nydeyas/Qwen3.8-27B-TM-Gemma4-Glimmer-v3-Q4_K_S-GGUF

## Resumen

Este repositorio contiene una cuantización en formato GGUF (Q4_K_S) del modelo `YFC-112358/Qwen3.8-27B-TM-Gemma4-Glimmer-v3`, un modelo de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) resultante de una fusión entre arquitecturas distintas mediante técnicas de transporte óptimo (optimal transport). La conversión la ha realizado el usuario Nydeyas con llama.cpp a través del espacio GGUF-my-repo de ggml.ai, y el resultado se distribuye bajo licencia Apache 2.0.

El interés de esta ficha radica en dos factores. Por un lado, el modelo base emplea un enfoque de fusión cross-architecture etiquetado como "transport-and-merge", presentado como alternativa a mergekit, lo que lo sitúa en la línea de investigación de combinación de pesos entre modelos con arquitecturas no idénticas. Por otro lado, esta variante Q4_K_S reduce el peso a unos 15,8 GB en el repositorio, lo que la hace manejable en hardware de consumo con suficiente VRAM o mediante offloading a RAM.

Conviene señalar que el repositorio no incluye model card propia más allá de las instrucciones de uso con llama.cpp, no declara idiomas soportados, no publica benchmarks y no registra descargas ni valoraciones en el momento de la consulta. La información técnica disponible procede del conteo real de parámetros en safetensors, de las etiquetas del repositorio y del repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fusión cross-architecture; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`, pero no confirma el máximo) |
| Tipos de cuantizacion | Q4_K_S (esta variante); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 15,8 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base se describe mediante las etiquetas `cross-architecture-merge`, `optimal-transport`, `transport-and-merge` y `mergekit-alternative`. Esto indica que no se trata de un modelo entrenado desde cero, sino de una fusión de pesos entre modelos de arquitecturas diferentes, resuelta mediante técnicas de transporte óptimo en lugar de las estrategias de alineación de capas habituales de mergekit. La model card del repositorio cuantizado no aporta detalles sobre qué modelos se combinaron, la proporción de mezcla, el número de tokens de entrenamiento posterior ni si hubo fases de RLHF o DPO.

No se dispone de información sobre la composición del dataset de entrenamiento, el tokenizador empleado, innovaciones de inferencia (decodificación especulativa, atención lineal) ni sobre la estrategia exacta de transporte óptimo aplicada. El nombre del modelo sugiere componentes asociados a las familias Qwen y Gemma, pero esto es una inferencia a partir del identificador y no un dato confirmado en la información disponible.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y es compatible con endpoints.
- Razonamiento y respuesta multi-turno: presumible por su naturaleza de modelo de lenguaje de 27B, aunque no se documentan capacidades específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Si la model card del modelo base menciona etiquetas think, no se reflejan en este repositorio.
- Inferencia local vía llama.cpp: confirmada por las instrucciones CLI y servidor incluidas.

## Casos de uso

- Prototipado local de asistentes conversacionales: al ser un GGUF Q4_K_S de unos 15,8 GB, puede ejecutarse con llama.cpp en estaciones de trabajo con GPU de consumo y servir como banco de pruebas para diálogos multi-turno antes de migrar a un modelo con documentación completa.
- Evaluación de técnicas de fusión de modelos: investigadores interesados en transporte óptimo y fusiones cross-architecture pueden usar este checkpoint para comparar cualitativamente el comportamiento de la mezcla frente a los modelos originales.
- Despliegue en entornos con GPU modesta: la cuantización Q4_K_S permite servir el modelo con `llama-server` en hardware donde un modelo de 27B en FP16 no cabría, aceptando la pérdida de calidad asociada a 4 bits.
- Generación de texto offline y privacidad: al ejecutarse íntegramente en local mediante llama.cpp, es apto para flujos donde los datos no deben salir de la infraestructura propia.
- Experimentación con pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere su uso en servicios que consumen la API de Hugging Face o servidores compatibles con OpenAI, útil para pruebas de integración.
- Base para cuantizaciones adicionales o ajustes: al estar en GGUF, sirve como punto de partida para probar otros niveles de cuantización o para comparar degradación entre Q4_K_S y formatos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_S ocupa aproximadamente 15,8 GB, por lo que se necesitan en torno a 16-18 GB de VRAM para cargarlo completo en GPU, con margen para el contexto KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; también válido en GPUs de 16 GB con contexto reducido u offloading parcial.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con limitaciones de contexto, en RTX 4080 (16 GB) o RTX 4060 Ti 16 GB; en GPUs de 12 GB requeriría offloading a RAM.
- Opciones de despliegue: llama.cpp (CLI y servidor, documentado en la model card), y por compatibilidad de formato, herramientas que lean GGUF como Ollama o LM Studio; vLLM y TGI no se documentan para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nydeyas/Qwen3.8-27B-TM-Gemma4-Glimmer-v3-Q4_K_S-GGUF | 27,3B | no disponible | GGUF Q4_K_S | Apache 2.0 | Hugging Face, 0 descargas |
| YFC-112358/Qwen3.8-27B-TM-Gemma4-Glimmer-v3 (base) | 27,3B | no disponible | safetensors | Apache 2.0 (según repo derivado) | Hugging Face |
| Gemma 2 27B | 27B | 8K | safetensors, GGUF | Gemma Terms | Amplia disponibilidad |
| Qwen2.5 32B | 32,5B | 128K | safetensors, GGUF | Apache 2.0 | Amplia disponibilidad |

La comparación con Gemma 2 27B y Qwen2.5 32B se ofrece como referencia de categoría por tamaño; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia de benchmarks y de model card detallada: no hay evidencia publicada sobre calidad, sesgos o rendimiento, lo que impide validar el modelo para producción.
- Fusión cross-architecture no verificada: las mezclas entre arquitecturas distintas pueden producir degradaciones sutiles de coherencia o repetitividad que solo se detectan con evaluación empírica.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin datos de evaluación no puede acotarse su magnitud.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Contexto no documentado: el ejemplo de la model card usa 2048 tokens, pero se desconoce el máximo real; planificar despliegues con contextos largos sin verificación previa es arriesgado.
- Cuantización Q4_K_S: introduce pérdida de precisión respecto al modelo base en safetensors; para tareas sensibles conviene comparar con cuantizaciones de mayor bits.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de una fusión conviene revisar las licencias de los modelos originales combinados, no documentadas aquí.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nydeyas/Qwen3.8-27B-TM-Gemma4-Glimmer-v3-Q4_K_S-GGUF
- Modelo base: https://huggingface.co/YFC-112358/Qwen3.8-27B-TM-Gemma4-Glimmer-v3
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
