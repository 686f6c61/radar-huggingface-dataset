# zapabobouj/Inkling-2-Mini-Heretic-Agentic-128K-GGUF

## Resumen

Inkling-2-Mini-Heretic-Agentic-128K-GGUF es una conversión a formato GGUF del modelo Inkling-2-Mini, publicada por el usuario zapabobouj en Hugging Face. Se trata de una variante "herética" (es decir, un ajuste o modificación no oficial respecto al modelo original de thinkingmachines) orientada a uso agéntico y conversacional, con una ventana de contexto nominal de 128K tokens y un total de 26.070.391.296 parámetros. El repositorio, de 29,9 GB, distribuye pesos cuantizados en un esquema mixto que combina proyecciones densas en Q4_K, bancos de expertos enrutados en NVFP4 y embeddings y cabeza LM en Q6_K.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo de cuantización híbrida agresiva pensada para ejecución local en GPU de consumo (el autor reporta pruebas en una RTX 5060 Ti). Por otro, expone las limitaciones de un artefacto de este tipo: el propio autor declara `releaseQualified=false`, no hay resultados de benchmarks generales publicados y la model card solo aporta una medición parcial de MMLU sobre 30 preguntas de matemáticas elementales.

Conviene subrayar que la información disponible es escasa y en gran parte procede de la model card del autor de la cuantización, no del modelo base. Los datos sobre arquitectura original, datos de entrenamiento, idiomas y rendimiento general no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se describe como denso con bancos de expertos enrutados, pero no se detalla la arquitectura completa) |
| Parametros totales | 26.070.391.296 |
| Parametros activos | No disponible (hay 48 bancos de expertos enrutados, pero no se indica cuántos se activan por token) |
| Longitud de contexto | 128K tokens (según el nombre del repositorio; no verificado con inferencia de ventana completa) |
| Tipos de cuantizacion | Mixta: Q4_K en 120 proyecciones de atención densas, NVFP4 en 48 bancos de expertos enrutados, Q6_K en embedding de tokens y cabeza LM |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Inkling-2-Mini-Heretic-ModeB-NVFP4-DenseQ4_K.gguf`, 15.036.265.248 bytes, 14,004 GiB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Inkling-2-Mini más allá de lo que se deduce del esquema de cuantización: el autor menciona 120 proyecciones de atención densas y 48 bancos de expertos enrutados, lo que sugiere una arquitectura de mezcla de expertos (MoE) con componentes densos en la atención. No se detalla el número de capas, dimensión oculta, número de cabezas ni el mecanismo de enrutamiento.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento. El sufijo "Heretic" indica una modificación respecto al modelo original (probablemente un ajuste o ablación de alineamiento), pero la model card no describe el proceso. La contribución técnica documentada de esta publicación es exclusivamente la receta de cuantización mixta (Q4_K + NVFP4 + Q6_K) y una medición comparativa parcial frente a una build anterior en PQ2_0.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y la etiqueta principal es conversational.
- Uso agéntico: el nombre del repositorio incluye "Agentic" y la model card menciona un adaptador PrismML necesario para la aplicación local, lo que apunta a integración en flujos de agente, aunque no se detalla el soporte real de tool calling.
- Contexto largo: ventana nominal de 128K tokens, si bien el autor advierte que no se ha realizado inferencia de ventana completa.
- Razonamiento matemático elemental: la única evidencia empírica es un subconjunto de 30 preguntas de matemáticas elementales de MMLU.
- Capacidades multilingües: no disponible.
- Modo thinking: no confirmado en la información proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentación local en GPU de consumo: el tamaño del fichero (14,004 GiB) y el esquema NVFP4/Q4_K permiten cargar el modelo en una GPU con 16 GB de VRAM, como la RTX 5060 Ti usada por el autor, para pruebas de generación de texto y evaluación de calidad.
- Evaluación de recetas de cuantización: sirve como referencia para comparar el impacto de Q4_K frente a PQ2_0 en proyecciones densas, replicando el protocolo de 30 preguntas descrito en la model card.
- Prototipado de asistentes conversacionales: al ser un GGUF compatible con endpoints, puede desplegarse detrás de una API compatible con OpenAI para probar diálogos multi-turno con contexto largo.
- Investigación sobre alineamiento y variantes "heréticas": permite estudiar el comportamiento de un modelo modificado respecto al original en tareas sensibles, siempre con las cautelas éticas correspondientes.
- Pruebas de integración con adaptadores de inferencia: la model card indica que la aplicación local requiere un adaptador PrismML explícito, por lo que es útil para validar cadenas de herramientas de inferencia personalizadas.
- Benchmarking de latencia en hardware modesto: con una RTX 5060 Ti y 32 GiB de RAM se pueden medir tiempos de carga y generación para estimar viabilidad en estaciones de trabajo de gama media.

## Benchmarks y rendimiento

| Build | MMLU, 30 preguntas, logits de letra siguiente |
|---|---|
| Dense PQ2_0 (Mode B anterior) | 15/30 = 50,00% |
| Dense Q4_K (esta build) | 23/30 = 76,67% |

El autor advierte explícitamente de que se trata de un subconjunto de 30 preguntas de matemáticas elementales (`mmlu-sm120`), con los mismos cuatro IDs de token de etiqueta, ejecutado con `inkling-logits.exe --last --gpu-layers 99` en una RTX 5060 Ti con driver 621.24, Ryzen 5 4500 y 32 GiB de RAM. No es una puntuación MMLU general ni sustituye a una ejecución completa de 1.000 preguntas. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 14,004 GiB, por lo que se necesita al menos 16 GB de VRAM para cargarlo completo en GPU; con offloading a RAM se puede ejecutar en GPUs de 8-12 GB a costa de latencia.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware usado por el autor), RTX 4080/4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de VRAM; en GPUs de 8 GB requerirá descarga parcial de capas a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama si se empaqueta el GGUF, y servidores compatibles con endpoints; el autor menciona que su aplicación requiere un adaptador PrismML específico para este GGUF.
- Latencia y throughput: no disponibles; el autor no publica métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic-Agentic-128K-GGUF (esta ficha) | 26,07 B | 128K (nominal) | Apache 2.0 | GGUF | Cuantización mixta Q4_K/NVFP4/Q6_K; `releaseQualified=false` |
| Inkling-2-Mini (base, thinkingmachines) | No disponible | No disponible | No disponible | No disponible | Modelo original sin modificar |
| Inkling-2-Mini-heretic-full (yanauto) | No disponible | No disponible | No disponible | No disponible | Variante herética completa previa a la cuantización |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto, rendimiento y disponibilidad. La comparativa se limita a las variantes del propio linaje Inkling-2-Mini.

## Limitaciones y advertencias

- `releaseQualified=false`: el propio autor declara que la build no está cualificada para producción.
- Sin verificación de inferencia de ventana completa: la ventana de 128K tokens es nominal y no se ha validado su funcionamiento real.
- Sin datos de calidad general: la única medición es un subconjunto de 30 preguntas de matemáticas elementales; no hay evidencia sobre razonamiento, código, multilingüismo ni seguridad.
- Sin datos de concurrencia en GPU ni de throughput.
- Sin firma Authenticode en Windows: el autor no reclama firma del binario ni del artefacto.
- Requiere un adaptador PrismML explícito para la aplicación local, lo que limita su uso directo con herramientas estándar.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera del inglés.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza "herética" del ajuste puede implicar riesgos de cumplimiento si el modelo base tuviera restricciones adicionales no reflejadas en esta información.
- Procedencia de los datos: la model card es la única fuente y está redactada por el autor de la cuantización, no por el desarrollador del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zapabobouj/Inkling-2-Mini-Heretic-Agentic-128K-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante herética completa: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full
