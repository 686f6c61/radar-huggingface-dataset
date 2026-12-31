# netprojects/Qwen3.8-27B-pi-MLX-bf16

## Resumen

Qwen3.8-27B-pi-MLX-bf16 es una conversión a formato MLX (bf16) del modelo Qwen3.8-27B con el adaptador LoRA de harness-hub fusionado, orientado a su uso como modelo base del agente de programación pi sobre Apple Silicon. El modelo original Qwen3.8-27B pertenece a la familia Qwen y tiene 27.000 millones de parámetros nominales; el adaptador fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) por harness-hub para tareas de ingeniería de software y terminal. Esta build concreta la publica el usuario netprojects como referencia sin cuantizar (55,6 GB).

La relevancia de esta versión radica en que permite ejecutar localmente en Mac un agente de código con mejoras medidas frente al modelo base: Terminal-Bench 2.1 pasa de 39,5 % a 55,8 % y SWE-bench Pro (hard 51) de 29,4 % a 62,7 %, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea. Incluye el codificador de visión y la capa MTP de Qwen, por lo que soporta entrada de imagen y texto mediante mlx-vlm. Está pensada como build de referencia para equipos con 128 GB de memoria unificada; el autor recomienda la variante de 6 bits (23,1 GB) para la mayoría de Macs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8) con capa MTP y codificador de visión; conversión MLX |
| Parámetros totales | 27B (nominal, según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (esta build); el autor publica además 8-bit, 6-bit, 4-bit, 3-bit y 2.5-bit en MLX, y variantes GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16) |
| Tamaño del repositorio | 55,6 GB |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revisión e786f84) sobre Qwen/Qwen3.8-27B (revisión 3756181) |
| Librería | mlx (compatible con mlx-lm, mlx-vlm y LM Studio MLX) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La build parte de Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parámetros, y le fusiona el adaptador LoRA de harness-hub/Qwen3.8-27B-pi-adapted. Ese adaptador se entrenó con aprendizaje por refuerzo mediante AsyncGRPO en TRL, con el objetivo de convertir el modelo en el motor del agente pi (earendil-works) para tareas de ingeniería de software y operación de terminal. La conversión a MLX se realizó con mlx-vlm e incluye el codificador de visión y la capa MTP (multi-token prediction) de Qwen. Los pesos se mantienen en bf16 sin cuantizar, lo que convierte esta build en la referencia de fidelidad frente a las versiones cuantizadas del mismo autor.

El entrenamiento y la evaluación del adaptador se hicieron con el modo de razonamiento desactivado (etiquetas think desactivadas), por lo que el autor recomienda mantenerlo así en producción. El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin cambios, con el mismo vocabulario y formato de llamada a herramientas que Qwen3.8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el resto de detalles del pipeline de RL.

## Capacidades

- Generación de texto y razonamiento en modo sin etiquetas think (modo recomendado por el autor).
- Agente de programación: resolución de tareas de software y terminal, con reducción medida de llamadas a herramientas.
- Soporte de tool calling / function calling con el formato de Qwen3.8, compatible con la API Chat Completions de OpenAI.
- Razonamiento multi-paso y uso de agentes (integrado con el harness pi).
- Entrada multimodal imagen-texto mediante mlx-vlm (codificador de visión incluido).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think) disponible en la plantilla, pero desaconsejado para este adaptador.

## Casos de uso

- Agente de código local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a pi mediante `~/.pi/agent/models.json` con `"api": "openai-completions"`; el adaptador fue entrenado y evaluado en ese flujo, con mejoras de 16,3 puntos en Terminal-Bench 2.1 y 33,3 puntos en SWE-bench Pro frente al base.
- Depuración de tests y corrección de bugs: el ejemplo del autor (`pi --print "Find out why the tests in tests/test_parser.py fail and fix the bug."`) muestra el uso típico; el modelo reduce un 55-64 % las llamadas a herramientas, lo que abarata cada tarea en latencia y tokens.
- Automatización de terminal: tareas de shell, inspección de ficheros y ejecución de comandos encadenados, aprovechando el entrenamiento específico en Terminal-Bench.
- Análisis de capturas de terminal o pantallas: con mlx-vlm se puede pasar una imagen (`--image screenshot.png`) y preguntar por el error mostrado, útil para diagnóstico asistido.
- Asistente de programación en LM Studio: la build es compatible con LM Studio MLX y con las variantes cuantizadas del mismo autor para equipos de 16-64 GB.
- Generación de código en Python desde scripts: carga con `mlx_lm.load` y `generate`, con plantilla de chat y `enable_thinking=False`, para tareas puntuales de parseo o transformación de datos.
- Evaluación de adaptadores LoRA: la build bf16 sirve como referencia para medir la fidelidad de las cuantizaciones (la de 6 bits conserva el 99,0 % del siguiente token y KL 0,0015 frente a bf16).

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador bajo pi, con etiquetas think desactivadas:

| Benchmark | Base Qwen3.8-27B | Con adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 pp |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 pp |
| Llamadas a herramientas por tarea | referencia | 55-64 % menos | reducción |

Fidelidad de las cuantizaciones MLX del mismo autor frente a esta build bf16:

| Build | Tamaño | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| 8-bit | 30,0 GB | 99,1 % | 0,0004 |
| 6-bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| 4-bit | 16,3 GB | 95,6 % | 0,0201 |
| 3-bit | 13,8 GB | 91,4 % | 0,0884 |
| 2.5-bit (solo texto) | 11,8 GB | 85,5 % | 0,2363 |
| bf16 (esta build) | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 55,6 GB de pesos en bf16; el autor la sitúa en equipos de 128 GB de memoria unificada como build de referencia. La descarga debe ocupar como máximo en torno al 60 % de la memoria del equipo.
- GPU recomendadas: Apple Silicon con 128 GB (M-series Ultra o equivalentes); para 64 GB o más, el autor recomienda la build de 8 bits (30,0 GB); para 48 GB, la de 6 bits (23,1 GB); para 32 GB, la de 4 bits (16,5 GB); para 24 GB, la de 3 bits (13,1 GB); para 16 GB, la de 2.5 bits (11,5 GB) o GGUF IQ2_M (10,2 GB) en modo "stretch".
- GPU NVIDIA/AMD: no aplica; esta build es MLX y requiere Apple Silicon. Existen variantes GGUF del mismo autor para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: `mlx_lm.server` (servidor compatible con OpenAI), mlx-lm, mlx-vlm, LM Studio MLX; para GGUF, llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-MLX-bf16 (esta build) | 27B | no disponible | Terminal-Bench 2.1 55,8 %; SWE-bench Pro 62,7 % (con adaptador) | apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Terminal-Bench 2.1 39,5 %; SWE-bench Pro 29,4 % | no disponible | Hugging Face |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27B | no disponible | 99,0 % de coincidencia de siguiente token con bf16; KL 0,0015 | apache-2.0 | Hugging Face, MLX |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit | 27B | no disponible | 99,1 % de coincidencia; KL 0,0004 | apache-2.0 | Hugging Face, MLX |

No se dispone de datos de otros modelos de la misma categoría (por ejemplo, alternativas de 27B orientadas a agentes de código) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con etiquetas think desactivadas; activar el modo de pensamiento puede degradar el comportamiento esperado del agente pi.
- Debe usarse la API Chat Completions (`"api": "openai-completions"`), no la API Responses, porque el adaptador se entrenó con ese formato.
- Esta build bf16 ocupa 55,6 GB y solo es viable en equipos con 128 GB de memoria unificada; en Macs más pequeños hay que usar las variantes cuantizadas, con la pérdida de fidelidad indicada en la tabla (la de 2.5 bits solo conserva el 85,5 % del siguiente token).
- La build de 2.5 bits es solo texto: no incluye visión.
- Los resultados de benchmarks proceden del autor del adaptador (harness-hub) y no se han reproducido de forma independiente en la información disponible.
- El recuento de parámetros de 27B proviene del nombre del modelo y no está verificado.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la plantilla de chat es la original de Qwen3.8.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; conviene revisar la licencia del modelo base Qwen3.8-27B, que no figura en la información disponible.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-bf16
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6-bit (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build MLX 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Adaptador LoRA MLX (638 MB): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Variantes GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Variantes LayerFit MLX (2.5/3/4-bit): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
