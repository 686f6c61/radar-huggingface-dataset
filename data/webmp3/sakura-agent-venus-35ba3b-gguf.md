# webmp3/Sakura-Agent-Venus-35BA3B-GGUF

## Resumen

Sakura-Agent-Venus-35BA3B-GGUF es una conversión comunitaria a formato GGUF del modelo Agent-Venus-35BA3B, un modelo multimodal de mezcla de expertos (MoE) desarrollado por el Venus Team de Ant Group (inclusionAI). El modelo original parte de Qwen4-35B-A3B y se ha ajustado específicamente para trabajar con herramientas, ficheros, navegadores y aplicaciones de escritorio, lo que lo orienta a casos de uso agénticos.

La conversión la firma el usuario webmp3 y está pensada para su uso con llama.cpp, incluyendo un proyector de visión separado (mmproj) para entrada de imágenes. Con 56.376.690.560 parámetros totales según los metadatos del Hub y aproximadamente 3B activos por token (arquitectura MoE), el modelo ofrece un equilibrio entre capacidad y coste de inferencia.

Su relevancia actual radica en que permite ejecutar localmente un modelo agéntico multimodal de 35B en GPUs de consumo (16-24 GB) gracias a cuantizaciones agresivas (IQ2_XS, IQ3_XXS, Q4_K_M), aunque con la advertencia de que la tabla n-gram de 11,5 GB puede residir en SSD y no en memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en Qwen4-35B-A3B; incluye bloque de predicción multi-token y tabla n-gram por capa |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el autor indica 35B totales y 3B activos |
| Parámetros activos | ~3B |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantización | Q4_K_M, IQ3_XXS, IQ2_XS; proyector de visión en F16; tabla n-gram en IQ4_NL; tensores de hiperconexión en Q8_0 o superior; bloque MTP en Q4_K o superior |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card; los metadatos del Hub no listan idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal + mmproj de visión); versión BF16 en repositorio separado |

## Arquitectura y entrenamiento

Agent-Venus-35BA3B es un modelo multimodal de arquitectura MoE derivado de Qwen4-35B-A3B, con 35B parámetros totales y aproximadamente 3B activos por token. El ajuste lo realizó el Venus Team de Ant Group para tareas agénticas: uso de herramientas (tool use), manipulación de ficheros, control de navegadores y aplicaciones de escritorio. La model card de la conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión GGUF introduce elementos técnicos destacables: cada fichero incluye una tabla n-gram por capa de 11,5 GB que llama.cpp puede leer desde el SSD en lugar de cargarla en memoria; también hay un bloque de predicción multi-token (MTP) y tensores de hiperconexión que se mantienen en precisión Q8_0 o superior. La matriz de importancia (imatrix) empleada proviene del modelo base Qwen4-35B-A3B publicada por Unsloth, no de Agent-Venus, lo que el autor señala como limitación. La cuantización se realizó con `llama-quantize` de llama.cpp b13642 sin modificaciones, y el proyector de visión se convirtió a F16 directamente desde los pesos originales.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj F16.
- Uso de herramientas (tool calling) y function calling, orientado a agentes.
- Razonamiento multi-paso para tareas agénticas: manejo de ficheros, navegadores y aplicaciones de escritorio.
- Capacidad de predicción multi-token (bloque MTP) integrada en la arquitectura.
- Ejecución local con llama.cpp desde la build b13642.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede controlar aplicaciones y manipular ficheros gracias a su ajuste específico para entornos agénticos, integrándose en scripts que orquestan acciones sobre el sistema operativo.
- Asistentes de navegación web: con soporte de tool calling, puede interpretar instrucciones y ejecutar acciones sobre navegadores, útil para extracción de datos o rellenado de formularios en flujos supervisados.
- Atención al cliente multimodal: al aceptar entrada de imagen y texto, puede gestionar consultas con capturas de pantalla o documentos escaneados en conversaciones multi-turno.
- Generación y edición de código en pipelines locales: su capacidad de tool use permite integrarlo en flujos de CI/CD o entornos de desarrollo para tareas de análisis y modificación de ficheros.
- Análisis de documentos con imágenes: el proyector de visión permite procesar capturas, diagramas o páginas escaneadas junto con texto, adecuado para extracción de información estructurada.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2_XS e IQ3_XXS permiten ejecutar el modelo en GPUs de 16 GB (RTX 4060 Ti, RX 7800 XT) para prototipado y pruebas locales sin infraestructura de servidor.
- Investigación en agentes multimodales: al ser un GGUF ejecutable con llama.cpp, sirve para experimentar con razonamiento multi-paso y uso de herramientas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión GGUF. La model card incluye una figura con resultados del modelo original Agent-Venus (publicada por inclusionAI), pero el autor advierte explícitamente de que esos resultados corresponden a los modelos originales y no se midieron sobre estos ficheros cuantizados.

La única verificación reportada por el autor consiste en tres prompts cortos (inglés, alemán y Python) completados correctamente en CPU antes de la subida, y una pregunta de chat ("¿cuánto es 17 por 23?", respuesta 391) limitada a 300 tokens, que los tres ficheros respondieron correctamente. El autor indica que no se midieron la divergencia KL respecto al original, benchmarks, tool calls, entrada de imagen ni velocidad.

## Requisitos de hardware

- VRAM estimada para pesos en tarjeta (calculada por el autor desde las cabeceras de los ficheros con `-ngl 99`, no medida):
  - IQ2_XS: 10,5 GiB de pesos; tarjeta mínima de 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT), con 5,5 GiB restantes para contexto.
  - IQ3_XXS: 13,4 GiB de pesos; tarjeta mínima de 16 GB, con 2,6 GiB restantes para contexto.
  - Q4_K_M: 20,3 GiB de pesos; tarjeta mínima de 24 GB (RTX 3090, RTX 4090, RX 7900 XTX), con 3,7 GiB restantes para contexto.
- La tabla n-gram (11,5 GB) permanece en SSD y la tabla de tokens en RAM del sistema, por lo que no se contabilizan en la VRAM.
- La entrada de imagen requiere aproximadamente 0,8 GiB adicionales.
- En tarjetas más pequeñas puede usarse `--n-cpu-moe N` para mantener los expertos de N capas en RAM del sistema, a costa de menor velocidad.
- Opciones de despliegue: llama.cpp b13642 o superior, mediante `llama-server` (ejemplo: `llama-server -hf webmp3/Sakura-Agent-Venus-35BA3B-GGUF:Q4_K_M --jinja -c 32768 --temp 1.0 --top-p 0.95 --top-k 20`). Con `-hf` se descarga también el proyector de visión; en carga local se añade `--mmproj mmproj-Sakura-Agent-Venus-35BA3B-F16.gguf`.
- Latencia y throughput: no disponibles; el autor no midió velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Sakura-Agent-Venus-35BA3B (GGUF) | ~35B totales, ~3B activos (MoE) | No disponible | Apache 2.0 | GGUF para llama.cpp |
| inclusionAI/Agent-Venus-35BA3B (original) | ~35B totales, ~3B activos (MoE) | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos (MoE) | No disponible | No disponible | Pesos originales y GGUF (p. ej. Unsloth) |
| Agent-Venus-125BA6B (hermano mayor) | 125B totales, ~6B activos (MoE) | No disponible | Apache 2.0 | Pesos originales en Hugging Face |

La comparación se limita a los modelos mencionados en la información proporcionada; no hay datos de benchmarks ni de contexto para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- La matriz de importancia usada en la cuantización proviene del modelo base Qwen4-35B-A3B, no de Agent-Venus, lo que puede afectar a la calidad de las cuantizaciones bajas.
- El autor advierte de que IQ2_XS implica una pérdida clara de calidad; los ficheros cuantizados pueden obtener puntuaciones inferiores a los originales.
- No se han medido divergencia KL, benchmarks, tool calling, entrada de imagen ni velocidad; la verificación realizada es básica (tres prompts cortos y una operación aritmética).
- La tabla n-gram de 11,5 GB por fichero debe residir en SSD o RAM; ignorar este requisito puede provocar fallos de memoria.
- Los idiomas soportados son inglés y chino; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación no cuantificado en la información disponible.
- La conversión es comunitaria y no la ha realizado inclusionAI; para producción conviene validar frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B no se detallan en la información proporcionada.
- El contexto máximo no está documentado; el ejemplo usa 32768 tokens, pero no se confirma como límite del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Conversión BF16 GGUF: https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-BF16-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imatrix de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
