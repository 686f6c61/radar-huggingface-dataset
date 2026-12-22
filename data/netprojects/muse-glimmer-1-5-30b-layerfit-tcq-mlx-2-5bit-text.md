# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text es una cuantización de 2,5 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para ejecución en Macs con Apple Silicon. El modelo base está orientado a programación y flujos de agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de hasta 1 millón de tokens. Esta variante concreta es solo de texto: omite el codificador de visión del modelo original y reduce el peso de descarga a 9,1 GB (10,7 GB de memoria pico medida en pruebas con prompt de 4.096 tokens).

La técnica empleada es TCQ (trellis-coded quantization), un formato LayerFit con su propio decodificador incluido en el repositorio (`glimmer_trellis.py`), lo que obliga a cargar el modelo con `--trust-remote-code`. Frente a otras cuantizaciones del mismo modelo base, este build busca el mínimo consumo de memoria manteniendo una fidelidad razonable: según las mediciones del autor, conserva el 89,0 % del siguiente token en las respuestas propias del modelo BF16 y obtiene 192/200 en GSM8K, con una KL de 0,207 sobre documentos.

Es relevante ahora porque permite ejecutar un modelo de 30B en equipos Apple Silicon con 16 GB o menos de memoria unificada, algo inviable con pesos de 8 bits (33,4 GB) o BF16, a costa de una degradación medible en calidad y de la pérdida de capacidades de visión salvo que se añada el complemento opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B); cuantización TCQ con decodificador propio |
| Parametros totales | 30B (modelo base; recuento de parámetros del repo sin verificar) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | 2,5 bits TCQ LayerFit (este build); el repositorio ofrece 8, 6, 5, 4, 3 y 2 bits en variantes LayerFit y TCQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con código personalizado `glimmer_trellis.py` |
| Tamano del repo | 9,1 GB |
| Libreria | mlx / mlx-lm (0.32.2 probado) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Descargas / likes | 227 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros desarrollado por Meta, diseñado para tareas de programación y agentes, con razonamiento de esfuerzo configurable (`reasoning_effort`) y contexto de 1M tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación de esta publicación es la cuantización: TCQ (trellis-coded quantization) combina un esquema LayerFit con codificación de trellis, lo que permite pesos de 2,5 bits con un decodificador específico incluido en el repo. El autor reporta mediciones contra el BF16 original ejecutado en MLX: 89,0 % de coincidencia en el siguiente token sobre 5.142 tokens generados por el propio modelo para 32 prompts de chat, 81,3 % sobre 13.845 posiciones de documentos ajenos al proceso de cuantización, y KL de 0,207 en esos documentos. En GSM8K (200 preguntas, decodificación greedy sin razonamiento privado) obtiene 192/200. Este build elimina el codificador de visión; las capacidades de imagen requieren un complemento opcional de 1,7 GB (Muse-Glimmer-1.5-30B-Vision-MLX) y ejecutarse con MLX-VLM.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (`reasoning_effort` en la plantilla de chat); el modelo devuelve razonamiento y respuesta juntos, separados por la etiqueta `to=user<|message|>`.
- Programación: el modelo base está orientado a código y tareas de ingeniería.
- Tool calling / function calling: confirmado por el autor ("tool calls work").
- Flujos de agentes y razonamiento multi-paso: el modelo base está diseñado para trabajo de agentes.
- Contexto largo de hasta 1M tokens en el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no incluida en este build; disponible mediante complemento opcional de 1,7 GB para MLX-VLM.
- Servidor compatible con OpenAI mediante `python -m mlx_lm server`.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar y revisar código en un portátil Apple Silicon sin GPU dedicada, con 9,1 GB de descarga y 10,7 GB de memoria pico, usando mlx-lm con `--trust-remote-code`.
- Agentes con tool calling en local: el soporte de function calling permite integrar el modelo en flujos de agentes que invocan herramientas (búsqueda, ejecución, APIs) sin salir del equipo.
- Procesamiento de documentos largos: con la ventana de 1M tokens del modelo base, se pueden analizar repositorios completos o contratos extensos, aunque la cuantización a 2,5 bits reduce la fidelidad (81,3 % de coincidencia en documentos, KL 0,207).
- Servidor local compatible con OpenAI: `mlx_lm server` expone una API OpenAI-compatible en el puerto 8000, útil para prototipos de aplicaciones que ya usan ese formato.
- Razonamiento matemático básico: 192/200 en GSM8K con decodificación greedy sin razonamiento privado, adecuado para problemas aritméticos de nivel escolar en entornos con poca memoria.
- Integración en oMLX: la aplicación oMLX puede ejecutar este build para texto activando Trust Remote Code, útil para usuarios que prefieren interfaz gráfica en lugar de CLI.
- Evaluación de cuantizaciones: el repositorio incluye una tabla comparativa de 11 builds (8 bits a 2 bits) con métricas de fidelidad, útil para elegir el equilibrio tamaño/calidad en un proyecto concreto.

## Benchmarks y rendimiento

Datos medidos por el autor en un MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026, contra el BF16 de Meta ejecutado en MLX. Este build comparte pesos de texto con el 2.5-bit LayerFit TCQ completo, por lo que hereda sus métricas.

| Metrica | Valor (2,5-bit TCQ texto) | Referencia 8-bit | Referencia 2-bit TCQ texto |
|---|---|---|---|
| Mismo siguiente token (respuestas propias) | 89,0 % | 99,1 % | 83,5 % |
| Mismo siguiente token (documentos) | 81,3 % | 97,1 % | 76,6 % |
| KL en documentos | 0,207 | 0,011 | 0,322 |
| GSM8K (200 preguntas) | 192/200 | 193/200 | 187/200 |
| Memoria pico (prompt 4.096 tokens) | 10,7 GB | 34,6 GB | 9,1 GB |
| Tamano de descarga | 9,1 GB | 33,4 GB | 7,5 GB |

"Respuestas propias" son 5.142 tokens generados por el BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de prosa, código, matemáticas y otros idiomas no usados en la cuantización. GSM8K con decodificación greedy y respuesta directa sin razonamiento privado.

## Requisitos de hardware

- Memoria pico medida: 10,7 GB con prompt de 4.096 tokens en mlx-lm; descarga de 9,1 GB.
- Cabe en Macs Apple Silicon con 16 GB de memoria unificada o más; con 12 GB el margen es muy ajustado.
- Probado en MacBook Pro M5 Max (128 GB); no se reportan pruebas en M1/M2/M3/M4.
- No aplica a GPU NVIDIA/AMD: es un formato MLX exclusivo para Apple Silicon.
- Despliegue: mlx-lm (CLI, Python y servidor OpenAI-compatible), oMLX (activando Trust Remote Code). Para visión, MLX-VLM con el complemento de 1,7 GB.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere `--trust-remote-code` para cargar `glimmer_trellis.py`.

## Comparativa con modelos similares

Comparativa dentro de la familia de cuantizaciones del mismo modelo base (datos del autor):

| Build | Tamano | Mismo token (respuestas) | Mismo token (docs) | KL docs | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ (completo) | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2,5-bit LayerFit TCQ texto (este) | 9,1 GB | igual | igual | igual | igual | 10,7 GB |
| 2-bit LayerFit TCQ texto | 7,5 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 9,1 GB |

Frente a modelos de otros fabricantes no se dispone de comparativa en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad notable: 89,0 % de coincidencia en respuestas propias y 81,3 % en documentos frente al BF16; KL de 0,207. No es equivalente al modelo original.
- Sin visión en este build: las tareas de imagen requieren el complemento de 1,7 GB y MLX-VLM.
- Requiere `--trust-remote-code`: ejecuta código personalizado (`glimmer_trellis.py`) del repositorio; evaluar el riesgo de seguridad antes de usarlo en producción.
- Exclusivo de Apple Silicon y MLX: no ejecutable en CUDA, llama.cpp, vLLM ni Ollama.
- Idiomas soportados no declarados; el rendimiento multilingüe no está verificado.
- Riesgo de alucinación inherente a modelos de 30B cuantizados agresivamente; la degradación medida sugiere mayor probabilidad de errores en tareas sensibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el código personalizado deben revisarse por separado.
- El recuento de parámetros del repo está sin verificar; no inferir tamaño de pesos ni VRAM a partir de él.
- Fecha de creación del repo (diciembre de 2026) y métricas medidas por el propio autor; no hay validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 2.5-bit completo (con visión): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 2-bit completo: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- MLX-VLM (fork referenciado): https://github.com/Blaizzy/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
