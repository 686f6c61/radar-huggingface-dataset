# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text es una cuantización de 2,5 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para ejecución en Macs con Apple Silicon. El modelo base tiene 30.000 millones de parámetros, está orientado a código y tareas de agente, admite un esfuerzo de razonamiento ajustable y una ventana de contexto de 1 millón de tokens. Esta variante elimina el codificador de visión para reducir el tamaño de descarga a 9,1 GB y el pico de memoria a 10,7 GB en las pruebas del autor.

La cuantización emplea TCQ (trellis-coded quantization) sobre un formato LayerFit propio, con un decodificador incluido en el repositorio (`glimmer_trellis.py`) que requiere `--trust-remote-code` al cargarse en mlx-lm. Según las mediciones del autor frente a la versión BF16 en MLX, esta build mantiene el 89,0 % de coincidencia en el siguiente token sobre respuestas del propio modelo y el 81,3 % sobre documentos, con una divergencia KL de 0,207 y 192/200 aciertos en GSM8K. Es relevante porque permite ejecutar un modelo de 30B con tool calling en equipos de consumo con memoria unificada moderada, a costa de una pérdida de fidelidad notable frente a cuantizaciones de 4 bits o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B); cuantización MLX con decodificador TCQ propio |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | 2,5 bits, LayerFit TCQ (trellis-coded quantization) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con código personalizado (`glimmer_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros desarrollado por Meta, diseñado para programación y flujos de agente, con un mecanismo de esfuerzo de razonamiento configurable (`reasoning_effort`) y contexto de 1M de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación de esta build es la cuantización: LayerFit TCQ combina una asignación por capas con trellis-coded quantization, un esquema de codificación en rejilla que reduce el error de reconstrucción respecto a la cuantización uniforme a igual número de bits. El decodificador propietario se distribuye en el repositorio y debe habilitarse con `trust_remote_code=True` en mlx-lm. La variante text-only omite el codificador de visión; las capacidades de imagen se recuperan mediante un add-on separado de 1,7 GB (`Muse-Glimmer-1.5-30B-Vision-MLX`) que se ejecuta en MLX-VLM en lugar de mlx-lm.

## Capacidades

- Generación de texto en modo conversacional, con plantilla de chat y etiquetas think para separar razonamiento de respuesta.
- Razonamiento con esfuerzo ajustable (`reasoning_effort`), según la model card.
- Programación y tareas de agente, según la descripción del modelo base.
- Tool calling / function calling operativo en esta build, verificado por el autor en mlx-lm.
- Contexto largo de hasta 1M de tokens en el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no incluida en esta build; disponible como add-on separado de 1,7 GB.
- Compatibilidad con servidor OpenAI-compatible mediante `mlx_lm server`.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código en un flujo de chat con hasta 1M de tokens de contexto, útil para analizar repositorios completos sin fragmentar el prompt, siempre que se acepte la pérdida de fidelidad de la cuantización de 2,5 bits.
- Agentes con tool calling en estación de trabajo: la build mantiene operativo el function calling en mlx-lm, lo que permite orquestar herramientas locales (lectura de ficheros, ejecución de comandos) desde un servidor OpenAI-compatible en el puerto 8000.
- Automatización de tareas de razonamiento con presupuesto de memoria ajustado: con 10,7 GB de pico de memoria en un prompt de 4.096 tokens, cabe en Macs de 16 GB o 24 GB de memoria unificada donde una build de 4 bits (18,2 GB de pico) no entraría.
- Procesamiento de documentos largos: la ventana de 1M de tokens permite resumir, extraer y consultar documentación extensa, aunque el autor advierte de una coincidencia del 81,3 % en el siguiente token sobre documentos, por lo que conviene validar las salidas.
- Servidor de inferencia local para prototipado: `mlx_lm server` expone una API compatible con OpenAI, adecuada para integrar el modelo en scripts de evaluación o demos sin depender de la nube.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de fidelidad (coincidencia de siguiente token, KL, GSM8K) para todas las builds, lo que permite usar esta variante como referencia de baja memoria en estudios de degradación por cuantización.
- Razonamiento matemático básico: la build obtiene 192/200 en GSM8K con decodificación greedy y respuesta directa sin razonamiento privado, suficiente para tareas aritméticas de complejidad media.

## Benchmarks y rendimiento

Datos publicados por el autor para esta build (equivalentes a la build 2.5-bit LayerFit TCQ completa, según la model card), medidos en un MacBook Pro M5 Max de 128 GB el 21 de diciembre de 2026 frente a la versión BF16 de Meta en MLX:

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token en respuestas propias (5.142 tokens) | 89,0 % |
| Coincidencia de siguiente token en documentos (13.845 posiciones) | 81,3 % |
| Divergencia KL en documentos | 0,207 |
| GSM8K (200 preguntas, greedy, sin razonamiento privado) | 192/200 |
| Pico de memoria (prompt de 4.096 tokens en mlx-lm) | 10,7 GB |
| Tamano de descarga | 9,1 GB |

Comparación con otras builds del mismo modelo publicadas por el autor:

| Build | Tamano | Coincidencia en respuestas propias | Coincidencia en documentos | KL en documentos | GSM8K |
|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 |
| 2,5-bit LayerFit TCQ (esta build, text only) | 9,1 GB | 89,0 % | 81,3 % | 0,207 | 192/200 |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,7 GB de pico para un prompt de 4.096 tokens en mlx-lm, según las mediciones del autor; el peso descargado ocupa 9,1 GB.
- GPU recomendadas: Apple Silicon exclusivamente (MLX); probado en un MacBook Pro M5 Max de 128 GB. No hay soporte documentado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y al menos 16 GB de memoria unificada; también en equipos de 24 GB y superiores con margen para contexto más largo.
- Opciones de despliegue: mlx-lm 0.32.2 con `--trust-remote-code` (CLI, API Python y servidor OpenAI-compatible), y oMLX para texto activando Trust Remote Code. Para visión hay que usar MLX-VLM con la build completa o el add-on de visión.
- Latencia y throughput: no disponibles; el autor no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text (esta build) | 30B denso | 1M (base) | Apache 2.0 | Hugging Face, MLX | 9,1 GB, 89,0 % de coincidencia en respuestas propias, 192/200 GSM8K |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit | 30B denso | 1M (base) | Apache 2.0 | Hugging Face, MLX | 16,2 GB, 96,0 % de coincidencia, KL 0,061, 194/200 GSM8K |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M (base) | Apache 2.0 | Hugging Face, MLX | 33,4 GB, 99,1 % de coincidencia, KL 0,011, 193/200 GSM8K |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text | 30B denso | 1M (base) | Apache 2.0 | Hugging Face, MLX | 7,5 GB, métricas de la build 2-bit: 83,5 % de coincidencia, 187/200 GSM8K |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 2,5 bits degrada la fidelidad de forma apreciable: 89,0 % de coincidencia en respuestas propias y 81,3 % en documentos, con KL de 0,207 frente a 0,011 en la build de 8 bits.
- El autor recomienda builds LayerFit de 4 bits para nuevas descargas, por estar más cerca del modelo a precisión completa.
- Requiere `trust_remote_code=True` para cargar el decodificador `glimmer_trellis.py`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar.
- Esta build no incluye visión; las tareas de imagen necesitan el add-on de 1,7 GB y MLX-VLM.
- Exclusiva de Apple Silicon: no funciona en CUDA ni en CPU genérica mediante MLX.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Las métricas proceden de un único equipo (MacBook Pro M5 Max) y de pruebas del propio autor; no hay validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2-bit LayerFit TCQ, text only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
