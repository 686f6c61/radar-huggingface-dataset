# Xylolabs/Hy4-MLX-4bit

## Resumen

Hy4 MLX 4-bit es una conversión cuantizada a 4 bits del modelo tencent/Hy4, un transformer de tipo mezcla de expertos (MoE) con 770.000 millones de parámetros totales y 49.000 millones activos por token. La conversión la firma Xylolabs, que adapta los pesos originales al formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon. El paquete incluye además la torre de visión y un drafter DFly2 para decodificación especulativa como ficheros separados.

El interés de esta ficha es doble: por un lado, documenta una de las pocas rutas prácticas para ejecutar un MoE de escala 770B en un equipo de sobremesa con memoria unificada grande (a partir de 512 GB en Mac Studio M5 Ultra); por otro, sirve como referencia de la pérdida de calidad que introduce una cuantización de 4 bits frente a BF16 y frente a la variante de 8 bits del mismo autor.

La licencia es la Tencent Hy License 1.0, que no es una licencia de código abierto al uso y establece condiciones propias para el uso comercial. Los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tags del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 770.000 millones |
| Parametros activos | 49.000 millones |
| Longitud de contexto | 16K (segun la tabla de hardware de la model card, para el fichero de 4 bits) |
| Tipos de cuantizacion | 4 bits (esta variante); existe una variante de 8 bits del mismo autor |
| Idiomas soportados | Ingles y chino |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`); torre de vision y drafter DFly2 en ficheros separados |
| Tamano del repositorio | 456,6 GB |
| Modalidad | Texto (la torre de vision se distribuye aparte) |
| Requiere codigo remoto | Si (`--trust-remote-code`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE, con 770.000 millones de parámetros totales y 49.000 millones activos, lo que sitúa la ratio de activación en torno al 6,4 %. No se detalla en la información disponible el número de expertos, la estrategia de enrutamiento, el tipo de atención ni la composición del dataset de entrenamiento del modelo base. Tampoco se documentan fases de RLHF, DPO u otras etapas de alineación.

La contribución técnica de esta ficha no está en la arquitectura, sino en el proceso de conversión y cuantización: Xylolabs traslada los pesos de tencent/Hy4 a MLX y los cuantiza a 4 bits, y publica métricas de divergencia frente a BF16. Adicionalmente, el paquete incorpora un drafter DFly2 que habilita decodificación especulativa mediante la API `speculative_v4`, lo que permite acelerar la generación al proponer tokens que el modelo grande verifica en paralelo. El código `hy_v4.py` incorpora fragmentos de Transformers y de `mlx-lm`, según se indica en la model card.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado `text-generation`.
- Razonamiento y respuesta a instrucciones en inglés y chino.
- Capacidad de visión mediante la torre de visión distribuida como fichero separado (no integrada en el fichero principal).
- Decodificación especulativa con el drafter DFly2 incluido, con estadísticas de aceptación vía `SpecStats`.
- Servido local mediante `mlx_lm.server`, lo que permite exponer una API compatible con clientes HTTP.
- No se documenta en la información disponible soporte de tool calling, function calling ni flujos de agente multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon de gama alta: con 512 GB de memoria unificada y el límite de memoria GPU de macOS elevado, el fichero de 456,6 GB cabe y permite ejecutar un MoE de 770B sin infraestructura de centro de datos. Es el escenario principal para el que existe esta conversión.
- Prototipado e investigación sin dependencia de la nube: investigadores que necesitan evaluar el comportamiento de un modelo de escala 770B en tareas de generación libre pueden hacerlo en local, con la ventaja de no enviar datos a terceros.
- Procesamiento de documentos largos en inglés o chino: con 16K tokens de contexto se pueden resumir informes, contratos o artículos técnicos de extensión media en una sola pasada.
- Generación asistida con latencia reducida: el drafter DFly2 y la API de decodificación especulativa permiten acelerar la salida en escenarios interactivos como chat o autocompletado, a costa de memoria adicional.
- Servicio interno de generación de texto: `mlx_lm.server` permite levantar un endpoint local para equipos pequeños que necesiten un modelo de alta capacidad sin salir de la red corporativa.
- Evaluación comparativa de cuantizaciones: las métricas de KL y top-1 frente a BF16 publicadas por el autor permiten usar esta variante como referencia para estudiar el impacto de 4 bits en modelos MoE de gran escala.
- Análisis de imágenes en local: cargando la torre de visión aparte, se pueden describir o interpretar imágenes, aunque esta capacidad requiere pasos de configuración adicionales no cubiertos por los comandos básicos de `mlx_lm.generate`.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 publicadas por el autor. No son benchmarks de tarea (MMLU, HumanEval, GSM8K), sino medidas de divergencia de la distribución de salida y de acuerdo top-1.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 456,63 GB | 0,142528 | 88,549 % | 0,193011 | 90,126 % | 0,066185 | 92,363 % |
| Xylolabs MLX 8-bit | 828,68 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el fichero de 4 bits ocupa 456,6 GB, por lo que se necesita al menos esa cantidad de memoria disponible para los pesos, más margen para el contexto y el drafter.
- GPU recomendadas: Apple Silicon con memoria unificada grande. La model card solo contempla Mac Studio M5 Ultra con 512 GB y GPU de 80 núcleos para esta variante; el resto de configuraciones listadas (36, 48, 64, 96 y 128 GB) no admiten ningún fichero del modelo.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090, 5090, etc.) ni en configuraciones multi-GPU convencionales sin particionado adicional no documentado.
- Ajuste necesario: en macOS hay que elevar el límite de memoria de la GPU del sistema para poder cargar el modelo.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code`, mediante `mlx_lm.generate`, `mlx_lm.chat` o `mlx_lm.server`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa con DFly2 está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Hy4 MLX 4-bit | 770B | 49B | 16K | MLX safetensors, 4 bits | Tencent Hy License 1.0 | Hugging Face, 839 descargas |
| Xylolabs Hy4 MLX 8-bit | 770B | 49B | no disponible | MLX safetensors, 8 bits | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4 (BF16) | 770B | 49B | no disponible | safetensors | Tencent Hy License 1.0 | Hugging Face |

La comparación relevante es interna a la familia: la variante de 8 bits ocupa 828,68 GB y mejora de forma clara la fidelidad frente a BF16 (KL de 0,0386 frente a 0,1425 en WikiText-2), mientras que la de 4 bits reduce el espacio a 456,63 GB a costa de un aumento notable de la divergencia. No se dispone de información sobre modelos de otros fabricantes con los que comparar en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia Tencent Hy License 1.0 no es una licencia de código abierto estándar; es imprescindible revisar el fichero `LICENSE` antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- La cuantización a 4 bits degrada la fidelidad de forma medible: el KL en WikiText-2 es 3,7 veces mayor que en la variante de 8 bits, y el acuerdo top-1 cae alrededor de 5,5 puntos porcentuales en ese conjunto.
- El contexto documentado para esta variante es de 16K tokens, inferior al que muchos modelos actuales ofrecen; no se especifica si es un límite del modelo base o de la conversión.
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado y no debería asumirse.
- El modelo requiere `--trust-remote-code`, lo que implica ejecutar código Python del repositorio; conviene auditar `hy_v4.py` antes de desplegarlo en entornos sensibles.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de sesgos.
- El requisito de hardware es extremo: 456,6 GB de memoria unificada y elevación del límite de memoria GPU en macOS. No es desplegable en infraestructura convencional.
- La torre de visión y el drafter se distribuyen como ficheros separados; los comandos básicos de `mlx_lm` no los cargan automáticamente.
- El repositorio tiene muy poca tracción (1 like, 839 descargas) y una única versión publicada, por lo que el soporte de la comunidad es limitado.
- No se documentan capacidades de tool calling ni de agente, lo que limita su uso en pipelines automatizados que dependan de esas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante de 8 bits: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Documentación de mlx-lm: https://github.com/ml-explore/mlx-lm
