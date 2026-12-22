# netprojects/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una conversión a formato MLX de 4 bits del modelo Muse-Glimmer 1.5 30B de Meta, preparada por el usuario netprojects para su ejecución en Macs con Apple Silicon. Se trata de un modelo denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con ventana de contexto de 1 millón de tokens y capacidad de razonamiento de esfuerzo ajustable. La conversión conserva los pesos de 4 bits que Meta entrenó específicamente para uso en 4 bits mediante destilación con conciencia de cuantización, sin volver a redondearlos, y los reempaqueta en el formato propio de MLX con escalas en bfloat16.

El resultado ocupa 16,5 GB en disco, frente a los 19,5 GB de una conversión 4 bits convencional, y mantiene una divergencia KL de 0,133 respecto al modelo BF16 de referencia, muy próxima a la de una conversión estándar (0,142). El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen además de texto, y soporta tool calling. La licencia es Apache 2.0. El modelo base es meta-models/Muse-Glimmer-1.5-30B-INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer 1.5) |
| Parametros totales | 30B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4 bits (pesos INT4 originales de Meta reempaquetados en MLX; escalas en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 es un transformer denso de 30.000 millones de parámetros diseñado por Meta para programación y flujos de trabajo de agente. El modelo permite ajustar el esfuerzo de razonamiento y soporta un contexto de hasta 1 millón de tokens. La versión INT4 de Meta se obtuvo mediante destilación con conciencia de cuantización, de modo que los pesos de 4 bits forman parte del entrenamiento original y no son el resultado de un redondeo posterior.

Esta build de netprojects no re-cuantiza: toma los códigos de peso de 4 bits (y los de 8 bits) tal como los publicó Meta y los reempaqueta en el formato de MLX sin redondear de nuevo, almacenando las escalas en bfloat16. Según la model card, Meta desaconseja re-cuantizar a grupos más pequeños porque el redondeo adicional degrada la precisión, y este reempaquetado evita ese problema. La build incluye además soporte de visión mediante MLX-VLM y una corrección para un token de inicio duplicado en los prompts de Muse Glimmer, integrada en MLX-VLM.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Programación y tareas de ingeniería de software.
- Comprensión de imágenes (pipeline image-text-to-text) mediante MLX-VLM.
- Tool calling y function calling.
- Flujos de agente y razonamiento multi-paso.
- Contexto largo de hasta 1 millón de tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en un Mac con Apple Silicon aprovechando su ventana de 1M tokens para incluir repositorios completos en el contexto.
- Agentes autónomos con tool calling: su soporte nativo de llamadas a herramientas permite integrarlo en bucles de agente que consultan APIs, ejecutan comandos o editan ficheros.
- Análisis de documentos extensos: con 1M de tokens de contexto puede procesar manuales, contratos o bases de código completas sin fragmentar.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y posible entrada de imagen para adjuntos o capturas.
- Procesamiento de capturas y diagramas: la entrada de imagen permite extraer información de pantallas, diagramas de arquitectura o documentación escaneada.
- Automatización de CI/CD: integrado como paso de revisión de código o generación de parches mediante tool calling.
- Investigación y prototipado en Mac: ejecución local sin GPU dedicada para experimentar con modelos de 30B en 4 bits.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo BF16 de Meta, medidas en un MacBook Pro M5 Max (128 GB):

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,086 | 193/200 | 18,8 GB |
| **4-bit INT4 de Meta (esta build)** | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5% | 85,6% | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0% | 81,3% | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,322 | 187/200 | 10,6 GB |

Las métricas de "mismo siguiente token" y KL comparan cada build con la release BF16 de Meta ejecutada en MLX. GSM8K se ejecutó con decodificación greedy y respuesta directa, sin razonamiento privado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,9 GB de pico medidos en las pruebas de la model card; el repositorio ocupa 16,5 GB.
- Equipo recomendado: Mac con Apple Silicon de 32 GB o más (la tabla del autor sugiere 32 GB para la build 4-bit LayerFit de 17,4 GB; esta build de 16,5 GB es ligeramente menor).
- No está pensado para GPUs NVIDIA: la librería es MLX y el formato de pesos es específico de Apple Silicon.
- Opciones de despliegue: MLX-VLM para imagen y texto; mlx-lm para las builds solo texto; existe una versión GGUF para llama.cpp publicada por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit (esta build) | 30B denso | 1M | 4-bit INT4 de Meta | Apache 2.0 | Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso | 1M | 4-bit LayerFit | Apache 2.0 | Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M | 8-bit | Apache 2.0 | Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso | 1M | GGUF (varias) | Apache 2.0 | llama.cpp |

La build LayerFit 4-bit ofrece mejor fidelidad (KL 0,086 frente a 0,133) a cambio de 0,9 GB más de tamaño. La build 8-bit es la más fiel (KL 0,011) pero duplica el espacio en disco. La versión GGUF amplía la compatibilidad a llama.cpp fuera de Apple Silicon.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card.
- La build está restringida a Apple Silicon con MLX; no es portable a GPUs NVIDIA sin usar la versión GGUF.
- La cuantización 4-bit introduce divergencia respecto al BF16 (KL 0,133 en documentos, 84,4% de coincidencia en siguiente token sobre documentos), lo que puede afectar tareas sensibles a precisión.
- Meta desaconseja re-cuantizar los pesos INT4 a grupos más pequeños por pérdida de precisión.
- Idiomas soportados no documentados.
- Requiere una versión concreta de MLX-VLM (commit fe418e09) para el procesamiento de imágenes; la corrección del token de inicio duplicado está pendiente de release.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 2-bit LayerFit TCQ texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Versión GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Perfil del autor: https://huggingface.co/netprojects
- PR de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/pull/3026
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
