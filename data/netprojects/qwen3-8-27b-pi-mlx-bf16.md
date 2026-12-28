# netprojects/Qwen3.8-27B-pi-MLX-bf16

## Resumen

Qwen3.8-27B-pi-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo Qwen3.8-27B con el adaptador LoRA de harness-hub fusionado, publicada por el usuario netprojects. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como motor del agente de programación pi en tareas de ingeniería de software y terminal. La conversión incluye el codificador de visión y la capa MTP de Qwen, y está pensada para ejecutarse en Apple Silicon mediante mlx-lm y mlx-vlm.

El modelo resuelve un problema concreto: los agentes de código locales necesitan reducir el número de llamadas a herramientas y mejorar la tasa de éxito en tareas de terminal y reparación de bugs. Según los resultados publicados por el autor del adaptador, con thinking desactivado, Terminal-Bench 2.1 pasa del 39,5 % al 55,8 % y SWE-bench Pro (hard 51) del 29,4 % al 62,7 %, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea respecto al modelo base.

Esta build bf16 (55,6 GB) es la referencia de fidelidad de la familia de cuantizaciones MLX de netprojects: el autor recomienda la variante de 6 bits (23,1 GB) para uso general y reserva bf16 para Macs de 128 GB o más. La licencia es Apache 2.0 y el repositorio tiene 114 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.8) con capa MTP y codificador de vision incluido; adaptador LoRA fusionado |
| Parametros totales | 27B segun el nombre del modelo; el recuento de parametros no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en esta build; la familia incluye otras builds MLX de 8, 6, 4, 3 y 2,5 bits, ademas de GGUF en el ecosistema del autor |
| Idiomas soportados | no disponible (el tokenizador y la plantilla de chat son los de Qwen3.8-27B) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (library mlx), 55,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revision 3756181) al que se fusiona el adaptador LoRA de harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84), entrenado con AsyncGRPO en TRL sobre tareas de software engineering y terminal. La conversión a MLX se realizó con mlx-vlm e incluye el codificador de visión y la capa MTP (multi-token prediction) de Qwen. Los pesos se mantienen en bf16, sin cuantizar, lo que convierte esta build en la referencia frente a la que el autor mide el resto.

El adaptador se entrenó y evaluó con thinking desactivado, de modo que el modo de razonamiento explícito no forma parte de su configuración recomendada. El tokenizador y la plantilla de chat son los originales de harness-hub, sin cambios: mismo vocabulario y mismo formato de llamadas a herramientas que Qwen3.8-27B (XML de Qwen, según la model card). El adaptador está diseñado para la API Chat Completions y no para la API Responses.

## Capacidades

- Generación de texto con soporte multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Uso como agente de programación: interactúa con el agente pi en tareas de terminal y software engineering mediante tool calling.
- Llamadas a herramientas en formato XML de Qwen, compatibles con la plantilla de chat original.
- Razonamiento multi-paso orientado a agentes: resolución de bugs, ejecución de comandos y ciclos de comprobación.
- Comprensión de imágenes y capturas, incluidas capturas de terminal, mediante mlx-vlm.
- Capacidad de predicción multi-token (capa MTP) incluida en la conversión.
- Modo thinking desactivado por defecto en los ejemplos de la model card; el adaptador fue entrenado y evaluado en esa configuración.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación en local sobre Apple Silicon: servir el modelo con `mlx_lm.server` con `enable_thinking: false` y conectarlo a pi mediante `~/.pi/agent/models.json` con `api: openai-completions`. El modelo está entrenado específicamente para este flujo y reduce las llamadas a herramientas entre un 55 % y un 64 %.
- Reparación de bugs en repositorios: el modelo puede recibir el fallo, inspeccionar archivos y ejecutar pruebas para localizar y corregir el error, escenario medido en SWE-bench Pro (hard 51) con un 62,7 % de éxito según el autor.
- Automatización de tareas de terminal: Terminal-Bench 2.1 evalúa exactamente este uso; el modelo alcanza el 55,8 % frente al 39,5 % del base, lo cual lo hace adecuado para pipelines de operaciones ejecutados localmente.
- Depuración de errores a partir de capturas: con mlx-vlm es posible pasar una captura de terminal y preguntar por el error mostrado, útil en asistentes de soporte técnico interactivos.
- Asistente de código integrado con el editor: el modelo puede generar funciones y responder preguntas de programación desde Python con mlx-lm, como en el ejemplo de la model card orientado a parsear unidades como `'1.5M'`.
- Referencia para validar cuantizaciones: al ser la build bf16 de referencia, sirve para comparar fidelidad (porcentaje de mismo siguiente token y divergencia KL) frente a las variantes de 8, 6, 4, 3 y 2,5 bits antes de elegir una build para producción.
- Evaluación visual de código en pantalla: al incluir codificador de visión, puede analizar diagramas o interfaces junto a preguntas de programación, aunque no hay benchmarks publicados de este uso.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador, bajo el agente pi y con thinking desactivado, comparando el adaptador con el modelo base Qwen3.8-27B:

| Benchmark | Base | Adaptador pi | Reducción de llamadas a herramientas |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | 55-64 % menos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | 55-64 % menos |

Fidelidad de las builds MLX de netprojects frente a esta bf16:

| Build | Tamano | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX-4bit | 16,3 GB | 95,6 % | 0,0201 |
| MLX-3bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX-2.5bit (solo texto) | 11,8 GB | 85,5 % | 0,2363 |
| MLX-bf16 (esta build) | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Esta build bf16 ocupa 55,6 GB, por lo que el autor la destina a Macs de 128 GB como build de referencia.
- Ajuste por memoria según el selector del autor: 16 GB con la build 2,5-bit (11,5 GB, uso forzado), 24 GB con 3-bit (13,1 GB), 32 GB con 4-bit (16,5 GB), 48 GB con 6-bit (23,1 GB, recomendada), 64 GB o más con 8-bit (30,0 GB) y 128 GB con bf16.
- Alternativas GGUF para llama.cpp, Ollama y LM Studio: IQ2_M (10,2 GB), Q3_K_M (13,5 GB), Q4_K_M (16,8 GB), Q6_K (22,4 GB) y Q8_0 (29,0 GB).
- Despliegue MLX: mlx-lm (versión igual o superior a 0.32.2) para texto y servidor compatible con OpenAI; mlx-vlm (0.7.11 o superior) para visión; también LM Studio con MLX.
- No aplicable a GPU CUDA: el formato MLX está orientado a Apple Silicon; para NVIDIA o AMD habría que usar las builds GGUF o los pesos originales.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Build | Tamano | Mismo siguiente token que bf16 | KL |
|---|---|---|---|
| MLX-bf16 (esta) | 55,6 GB | referencia | referencia |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX-6bit | 23,1 GB | 99,0 % | 0,0015 |
| MLX-4bit | 16,3 GB | 95,6 % | 0,0201 |
| MLX-3bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX-2.5bit | 11,8 GB | 85,5 % | 0,2363 |

Comparativa con otros modelos de la misma categoría (27B para agentes de código): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con thinking desactivado; activar el modo de razonamiento puede degradar el comportamiento esperado.
- Está entrenado para la API Chat Completions; usar la API Responses puede romper el formato de llamadas a herramientas.
- El formato MLX limita su uso a Apple Silicon; no se ejecuta en GPUs NVIDIA o AMD.
- Requiere 55,6 GB en disco y memoria; una Mac de 128 GB es el mínimo razonable para usar esta build con prompts largos.
- La cuantización a 2,5 bits solo cubre texto y pierde cerca del 14,5 % de fidelidad de siguiente token, además de que el adaptador de visión no está presente en esa build; 3 bits pierde un 8,6 %.
- Los resultados de Terminal-Bench y SWE-bench provienen del autor del adaptador y no han sido replicados de forma independiente.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador imponen las condiciones de sus respectivas fichas, que conviene revisar.
- El recuento de parámetros del nombre (27B) no está verificado; no debe usarse para estimar VRAM.
- Idiomas soportados no documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-bf16
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Build MLX de 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build MLX de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build MLX de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build MLX de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build MLX de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Adaptador MLX (solo LoRA): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Perfil del autor con selector de builds por Mac: https://huggingface.co/netprojects
