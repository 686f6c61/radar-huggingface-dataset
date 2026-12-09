# StationPC/Gemma4-E4B-RKNN3-RK1828

## Resumen

Gemma4-E4B-RKNN3-RK1828 es una conversión del modelo Gemma 4 E4B (variante de 4.000 millones de parámetros efectivos de la familia Gemma 4 de Google DeepMind) al formato RKNN3, el runtime de inferencia para NPU de los SoC Rockchip de la serie RK1828. El autor del repositorio es StationPC, un fabricante de hardware conocido por sus mini-PC y dispositivos basados en plataformas ARM, que publica aquí los artefactos necesarios para ejecutar el modelo sobre aceleradores NPU integrados en lugar de GPU convencionales.

El repositorio tiene un tamaño de 13,9 GB, lo que es coherente con pesos en precisión reducida (probablemente int8 o similar, dado el destino NPU) más los artefactos de compilación RKNN. La model card publicada es mínima: solo declara la licencia Apache 2.0 y la etiqueta de pipeline any-to-any, sin especificaciones técnicas, datos de entrenamiento ni instrucciones de uso. La etiqueta any-to-any sugiere capacidades multimodales (entrada y salida en más de una modalidad), aunque no se detalla qué modalidades cubre.

La relevancia de esta ficha es acotada pero específica: se trata de un artefacto de despliegue para edge computing con NPU Rockchip, no de un modelo nuevo. Resulta útil para desarrolladores que quieran ejecutar un modelo de la familia Gemma 4 en dispositivos RK1828 sin pasar por el proceso de conversión, pero la ausencia de documentación limita seriamente su evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 E4B; presumiblemente transformer) |
| Parámetros totales | no disponible (la denominación E4B sugiere 4.000 millones de parámetros efectivos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato RKNN3 orientado a NPU; precisión exacta no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN3 (artefactos de compilación para NPU Rockchip); el tag gguf aparece en el repositorio, aunque el formato principal es RKNN3 |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO u otras). El nombre del repositorio indica que se trata de una conversión del modelo Gemma 4 E4B, por lo que la arquitectura subyacente sería la del modelo original de Google DeepMind, pero no se documenta en este repositorio.

La innovación técnica de este artefacto no está en el modelo sino en el proceso de conversión: la compilación a RKNN3 para la NPU del RK1828. Este formato implica una cuantización y un grafo de operaciones adaptados al acelerador, lo que puede introducir diferencias de precisión respecto al modelo original en punto flotante. No se especifica qué operadores se han delegado a la NPU ni cuáles se ejecutan en CPU.

## Capacidades

- Generación de texto conversacional, según la etiqueta conversational del repositorio.
- Capacidades any-to-any declaradas por el pipeline tag, sin detalle de qué modalidades concretas cubre.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking mode, visión, audio) más allá de la etiqueta any-to-any.

## Casos de uso

- Inferencia en dispositivos edge con NPU Rockchip RK1828: el artefacto está compilado específicamente para esta NPU, por lo que su uso principal es ejecutar el modelo en hardware StationPC o compatible sin necesidad de GPU dedicada.
- Asistentes conversacionales embebidos: la etiqueta conversational y el tamaño de 4B efectivos permiten desplegar un chatbot local en un mini-PC con bajo consumo energético.
- Procesamiento offline en entornos sin conectividad: al ejecutarse en hardware local, el modelo puede operar sin acceso a la nube, útil en entornos industriales o de campo.
- Prototipado de aplicaciones multimodales en edge: la etiqueta any-to-any sugiere que puede servir para experimentar con entrada/salida multimodal en dispositivos RK1828, aunque la falta de documentación obliga a validar cada modalidad.
- Evaluación de la cadena de herramientas RKNN3: el repositorio sirve como referencia para desarrolladores que quieran replicar el proceso de conversión de modelos Gemma a NPU Rockchip.
- Integración en kioscos o terminales de atención al público: un modelo de 4B en NPU permite respuestas locales con latencia baja y sin coste de API, adecuado para despliegues de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1828 (el nombre del repositorio lo indica explícitamente). No se documentan requisitos de VRAM porque el destino es una NPU integrada, no una GPU.
- No se especifica si el modelo puede ejecutarse en GPU convencionales; el formato RKNN3 es específico de Rockchip y no es directamente compatible con CUDA, ROCm ni Metal.
- El tag gguf en el repositorio sugiere que podría existir una variante GGUF ejecutable con llama.cpp u Ollama, pero no se detalla su contenido ni se confirma que sea funcional.
- Memoria del sistema: el repositorio ocupa 13,9 GB, por lo que se necesita al menos esa cantidad de almacenamiento; la RAM necesaria para la inferencia no está documentada.
- Latencia y throughput: no disponibles.
- Opciones de despliegue: runtime RKNN3 de Rockchip; no se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama para el artefacto principal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E4B-RKNN3-RK1828 | ~4B efectivos (no confirmado) | no disponible | RKNN3 | Apache 2.0 | Hugging Face, 52 descargas |
| Gemma 4 E4B original | ~4B efectivos (no confirmado) | no disponible | safetensors (presumible) | no disponible en esta ficha | Repositorio de Google DeepMind |
| Alternativas edge de 3-4B (p. ej. Phi-3-mini, Qwen2.5-3B) | 3-4B | 4K-128K según modelo | GGUF, safetensors | MIT / Apache 2.0 / otras | Hugging Face, ampliamente documentados |

La comparación es limitada porque la model card no aporta especificaciones del modelo base ni del artefacto convertido. Frente a alternativas edge bien documentadas, este repositorio carece de información sobre contexto, idiomas y rendimiento, lo que dificulta una evaluación objetiva.

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay información sobre arquitectura, contexto, idiomas ni proceso de entrenamiento, lo que impide evaluar el modelo antes de desplegarlo.
- Especificidad de hardware: el formato RKNN3 solo es ejecutable en NPU Rockchip RK1828 (o compatible); no sirve para GPU convencionales sin reconversión.
- Riesgo de degradación por cuantización: la conversión a NPU suele implicar cuantización int8, con posible pérdida de precisión respecto al modelo original; no se documenta el impacto.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique.
- Sesgos: no documentados; al derivar de Gemma 4, heredaría los sesgos del modelo base, que tampoco se detallan aquí.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero conviene verificar que la licencia del modelo base Gemma 4 sea compatible con la redistribución en este formato.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano.
- Solo 52 descargas y 0 likes: comunidad mínima, sin validación independiente del funcionamiento del artefacto.
- El tag gguf junto al formato RKNN3 puede generar confusión sobre qué artefactos contiene realmente el repositorio; no se especifica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StationPC/Gemma4-E4B-RKNN3-RK1828
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
