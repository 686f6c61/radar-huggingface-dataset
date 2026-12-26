# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Muse Glimmer 1.5 30B LayerFit TCQ MLX 2.5bit es una cuantización de 2,5 bits por peso del modelo denso Muse-Glimmer-1.5-30B de Meta, empaquetada en formato MLX para su ejecución en Macs con Apple Silicon. El autor de la conversión es netprojects, que publica una familia completa de builds (desde 8 bits hasta 2 bits, con y sin decodificador trellis) orientada a reducir el peso en disco y el consumo de memoria manteniendo la fidelidad respecto al modelo original en BF16.

El modelo base es un transformer denso de 30.000 millones de parámetros diseñado para programación y flujos agénticos, con ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta build concreta ocupa 10,8 GB en disco (frente a los 33,4 GB de la versión de 8 bits) y conserva entrada de imagen y tool calling, lo que la hace relevante para desarrolladores que quieren ejecutar un modelo multimodal de 30B en un portátil Apple con memoria unificada moderada.

La innovación principal es LayerFit TCQ: una cuantización con codificación trellis que agrupa los pesos de cada capa de lenguaje a lo largo de una retícula y reajusta las escalas contra el modelo original. Requiere cargar código remoto (`glimmer_trellis.py`) y ejecutarse en una versión concreta de MLX-VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (modelo base; recuento sin verificar en este repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2,5 bits por peso con LayerFit TCQ (trellis-coded quantization) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con decodificador personalizado `glimmer_trellis.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros orientado a código y tareas agénticas, con ventana de contexto de 1M tokens y un parámetro `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La cuantización LayerFit TCQ codifica conjuntamente los pesos de todas las capas de lenguaje a lo largo de una retícula trellis a 2,5 bits por peso y posteriormente ajusta las escalas contra los pesos originales en BF16. El decodificador trellis se incluye en el repositorio (`glimmer_trellis.py`) y exige `--trust-remote-code`. Según las mediciones del autor, esta build mantiene el siguiente token idéntico en un 89,0 % de los casos sobre las respuestas propias del modelo y un 81,3 % sobre documentos, con una KL de 0,207 sobre documentos y 192/200 aciertos en GSM8K (200 preguntas, decodificación greedy, respuesta directa sin razonamiento privado). Las mediciones se realizaron en un MacBook Pro M5 Max de 128 GB el 21 de diciembre de 2026, comparando contra la release BF16 de Meta ejecutada en MLX.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo ajustable (`low`, `medium`, `high`, `xhigh`).
- Generación y edición de código, con el modelo base diseñado específicamente para programación.
- Entrada de imagen (pipeline `image-text-to-text`); el procesador de imagen usa PyTorch y torchvision.
- Tool calling y function calling.
- Flujos agénticos y razonamiento multi-paso.
- Ventana de contexto de 1M tokens para documentos extensos y conversaciones largas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento privado configurable mediante `reasoning_effort` (etiquetas think gestionadas por la plantilla de chat).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código en un portátil Apple Silicon sin conexión, con 10,8 GB de descarga y 12,1 GB de pico de memoria medido, usando `reasoning_effort` bajo para autocompletado rápido y alto para depuración compleja.
- Agente de desarrollo con tool calling: integrado en un servidor compatible con OpenAI (`python -m mlx_vlm server`), puede invocar herramientas para leer ficheros, ejecutar tests o consultar APIs dentro de un pipeline de CI local.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar repositorios completos, contratos o informes largos en una sola pasada, aunque con la pérdida de fidelidad propia de 2,5 bits (81,3 % de coincidencia en el siguiente token sobre documentos).
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o documentos escaneados, con tool calling para consultar sistemas internos.
- Prototipado de agentes en investigación: permite validar arquitecturas agénticas y prompts de razonamiento en hardware de consumo antes de escalar a GPUs, gracias a los cuatro niveles de `reasoning_effort`.
- Extracción de información de imágenes y texto combinados: clasificación y resumen de capturas, formularios o diagramas en flujos internos, con la ventaja de que el add-on de visión (1,7 GB) se descarga bajo demanda al enviar la primera imagen.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de fidelidad (KL, coincidencia de siguiente token, GSM8K) para once builds, útil para decidir el compromiso entre memoria y calidad en un despliegue concreto.

## Benchmarks y rendimiento

Datos publicados por el autor para esta build (2,5-bit LayerFit TCQ) y builds comparables de la misma familia, medidos en MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026 contra la release BF16 de Meta en MLX:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| **2,5-bit LayerFit TCQ (esta build)** | **10,8 GB** | **89,0 %** | **81,3 %** | **0,207** | **192/200** | **12,1 GB** |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Pico de memoria medido para esta build: 12,1 GB (10,8 GB de pesos en disco). La versión solo texto equivalente (2,5-bit TCQ text only) baja a 10,7 GB de pico.
- Hardware objetivo: Apple Silicon (MLX). El autor midió en un MacBook Pro M5 Max de 128 GB; no se especifican mínimos oficiales, pero 12,1 GB de pico encaja en Macs con 16 GB de memoria unificada o más.
- No ejecutable en GPUs NVIDIA/AMD con CUDA o ROCm: el formato es MLX y requiere el decodificador trellis incluido en el repo.
- Despliegue: MLX-VLM (versión concreta del commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`), servidor compatible con OpenAI mediante `python -m mlx_vlm server --trust-remote-code`, y oMLX con la opción Trust Remote Code activada. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para imágenes, el add-on de visión (1,7 GB) se descarga y carga al enviar la primera imagen; para uso solo texto, las builds text-only corren en mlx-lm con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B LayerFit TCQ MLX 2.5bit (esta build) | 30B denso | 1M tokens | MLX, 2,5 bits TCQ, 10,8 GB | Apache 2.0 | Hugging Face, Apple Silicon |
| Muse-Glimmer-1.5-30B MLX 4bit (INT4 de Meta, misma familia) | 30B denso | 1M tokens | MLX, 4 bits, 16,5 GB | Apache 2.0 | Hugging Face, Apple Silicon |
| Muse-Glimmer-1.5-30B LayerFit MLX 3bit (misma familia) | 30B denso | 1M tokens | MLX, 3 bits sin decodificador extra, 13,9 GB | Apache 2.0 | Hugging Face, Apple Silicon |
| Muse-Glimmer-1.5-30B BF16 (modelo base de Meta) | 30B denso | 1M tokens | safetensors BF16 | Apache 2.0 | Hugging Face |

Frente a la build de 3 bits LayerFit (13,9 GB), esta de 2,5 bits TCQ ahorra 3,1 GB con fidelidad comparable (89,0 % frente a 88,2 % en respuestas propias; KL 0,207 frente a 0,220 en documentos). Frente a la 3-bit TCQ (12,7 GB), esta ocupa 1,9 GB menos pero pierde bastante fidelidad (89,0 % frente a 92,5 %, KL 0,207 frente a 0,129). El autor recomienda la 3-bit LayerFit si hay 24 GB o más, porque no necesita código extra.

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce una pérdida apreciable de fidelidad: solo el 89,0 % de coincidencia en el siguiente token sobre respuestas propias y el 81,3 % sobre documentos, con KL de 0,207. Para tareas sensibles a la precisión (código en producción, matemáticas complejas), las builds de 4 bits o superiores son más adecuadas.
- Requiere `--trust-remote-code` y ejecuta código Python incluido en el repositorio (`glimmer_trellis.py`); es un riesgo de seguridad que debe evaluarse antes de usar en entornos compartidos.
- Dependencia de una versión concreta y no publicada en PyPI de MLX-VLM (instalación desde commit de GitHub), lo que complica la reproducibilidad y el mantenimiento.
- Solo compatible con Apple Silicon y MLX; no hay ruta de despliegue en GPUs NVIDIA, servidores Linux con CUDA ni en motores estándar como vLLM o llama.cpp.
- Idiomas soportados no disponibles en la información; no se puede garantizar calidad multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es de 30B denso y las builds de baja precisión tienden a amplificar errores en tareas de razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta enlazado por el autor.
- El recuento de parámetros de 30B proviene del nombre y del modelo base; el repositorio indica que el recuento de parámetros no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- MLX-VLM (commit de referencia): https://github.com/Blaizzy/mlx-vlm/tree/fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
