# netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-6bit es una cuantizacion en 6 bits, empaquetada para Apple Silicon con el framework MLX, del modelo Qwen4-35B-A3B de Qwen con el adaptador dsh de Harness Hub ya fusionado en los pesos. Lo publica netprojects el 29 de diciembre de 2026 bajo licencia Apache 2.0. El adaptador dsh entrena al modelo para operar como backend de DeepSeek Harness (dsh), el entorno de agentes de DeepSeek, en los niveles de esfuerzo de razonamiento `low`, `high` y `xhigh`.

El modelo resuelve un problema concreto: aligerar el coste de inferencia en tareas de agentes, con entre un 33\% y un 41\% menos de tokens de salida por intento resuelto en los niveles `low` y `high` sobre Terminal-Bench 2.1 y SWE-bench Pro, y entre un 11\% y un 24\% menos de llamadas a herramientas. La arquitectura es MoE (qwen4\_moe) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del identificador, aunque el autor no publica el desglose exacto en la model card.

La relevancia practica de esta build radica en que el adaptador va fusionado (no requiere LoRA aparte), el paquete ocupa 48,7 GB, incluye entrada de imagen, tool calling y la cabeza MTP, y se ejecuta mediante el servidor oMLX en Macs con Apple Silicon. Ademas incorpora escalado por capas (LayerFit) que mantiene a 8 bits las rutas siempre activas y degrada los expertos enrutados y la tabla n-gram (17,9 GB) a 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con attention lineal, hyper-connections y cabeza MTP (tag `qwen4_moe`) |
| Parametros totales | ~35B segun el identificador; no disponible el desglose exacto |
| Parametros activos | ~3B segun el identificador; no disponible el desglose exacto |
| Longitud de contexto | 262.144 tokens segun la configuracion YAML de ejemplo |
| Tipos de cuantizacion | 6 bits (LayerFit MLX: 8 bits en rutas activas, 6 bits en expertos enrutados y tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 48,7 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen4-35B-A3B-dsh-adapted (revision fba17da0) sobre Qwen/Qwen4-35B-A3B (revision e45bb952) |
| Esfuerzo de razonamiento | low, high, xhigh (tambien medium, max por configuracion dsh) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo `qwen4_moe` con mecanismos de attention lineal, hyper-connections y una cabeza MTP (multi-token prediction) incluida en la build. LayerFit, la receta de cuantizacion de netprojects, asigna mas bits donde la sensibilidad medida es mayor: rutas siempre activas (atención, attention lineal, expertos compartidos, hyper-connections) permanecen a 8 bits mientras que los expertos enrutados van a 6 bits. La tabla n-gram de 17,9 GB tambien se ha cuantizado a 6 bits y puede mapearse en memoria para reducir el pico de RAM.

En cuanto al entrenamiento, la model card no detalla los datos de preentrenamiento ni si hubo RLHF o DPO. El adaptador dsh se fusiono en los pesos BF16 del modelo base como W + (alpha/... (formula truncada en la model card). Segun Harness Hub, el adaptador se entrena con busqueda y descarga web desactivadas y para ser usado en los tres niveles de esfuerzo mencionados. La cuantizacion LayerFit se valido frente a los pesos BF16 fusionados: coincidencia del 92,6\% en el siguiente token sobre 7.488 posiciones de texto y codigo (KL media 0,022 sobre top-64) y 94,5\% en respuestas de chat sobre 451 posiciones (KL 0,041).

## Capacidades

- Generacion de texto y conversaciones multi-turno.
- Entrada de imagen (pipeline image-text-to-text), verificada en la build con una pregunta de imagen.
- Tool calling y function calling estructurados, verificados con una llamada y su resultado.
- Operacion como agente multi-paso dentro de DeepSeek Harness (dsh 0.2.2-rc.1), con niveles de esfuerzo `low`, `high` y `xhigh`.
- Razonamiento con modo thinking controlado por `reasoning_effort` en el chat template (etiquetas think presentes en la plantilla del modelo Qwen4).
- Matemáticas basicas en modo sin thinking: 48 de 50 preguntas correctas en GSM8K.
- Capacidad nativa de prediccion multi-token via cabeza MTP incluida en el paquete.
- Multilingue: no disponible.

## Casos de uso

- Agentes de codigo en macOS: desplegar dsh en local con `omlx serve` para que el agente edite repositorios y resuelva tareas SWE-bench sin enviar codigo a terceros. La build fusiona el adaptador que reduce llamadas a herramientas y tokens de salida.
- Automatizacion de desarrollo en portatiles Apple Silicon: con 48,7 GB de pesos y cuantizacion 6 bits, un Mac Studio con memoria unificada alta puede ejecutar el modelo completo offline mediante `run_qwen4.py` o el servidor oMLX.
- Atencion al cliente multimodal: la pipeline image-text-to-text permite recibir capturas o imagenes junto al texto en conversaciones con ventana de 262.144 tokens, adecuada para historiales largos.
- Asistencia de terminal y operaciones (Terminal-Bench 2.1): usar el modelo con `reasoning_effort` ajustado al nivel `low` o `high` para tareas de shell que requieren menos tokens y menos tool calls por intento resuelto.
- Prototipado de sistemas RAG con imagenes: el contexto de 262.144 tokens permite incluir miles de documentos y capturas en una misma sesion, siempre que la memoria del Mac lo permita.
- Evaluacion y benchmarking de adaptadores: el paquete incluye `run_qwen4.py` para medir KL y coincidencia de tokens contra BF16 antes de decidir un despliegue en produccion.
- Orquestacion de agentes via API compatible OpenAI: dsh se configura con `baseURL: http://localhost:8000/v1` y llama al servidor oMLX como proveedor local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card incluye unicamente comparativas de fidelidad frente a BF16 y una prueba pequena de matemáticas:

| Prueba | Tamano | Resultado | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 posiciones | 92,6\% mismo siguiente token | 0,022 |
| Respuestas de chat (12 prompts) | 451 posiciones | 94,5\% mismo siguiente token | 0,041 |
| Matematicas (GSM8K, thinking off) | 50 preguntas | 48 correctas | - |

Estos datos miden la cuantizacion, no el rendimiento del modelo. Ademas la model card indica que la prueba de matematicas es demasiado pequena para sacar conclusiones.

Del adaptador dsh (adaptado por Harness Hub, medido sobre el modelo sin cuantizar con dsh 0.2.2-rc.1) se reportan las siguientes variaciones frente al base:

| Metrica | Low | High | Xhigh |
|---|---|---|---|
| Tokens de salida por intento resuelto | -33\% a -41\% | -33\% a -41\% | ~-10\% |
| Llamadas a herramientas por intento resuelto | -11\% a -24\% | -11\% a -24\% | -11\% a -24\% |
| Exactitud SWE-bench Pro | -7,3 puntos (IC95\% -14,7 a -0,7) | sin diferencia significativa | sin diferencia significativa |
| Exactitud Terminal-Bench 2.1 | sin diferencia significativa | sin diferencia significativa | -6,1 puntos (IC95\% -11,3 a -0,8) |

## Requisitos de hardware

- Dispositivo objetivo: Apple Silicon (MLX). El paquete requiere el runtime Qwen4 de la instalacion Homebrew de oMLX (probado con oMLX 0.8.7).
- Memoria unificada: los pesos ocupan 48,7 GB; el runner offline y el servidor necesitan holgura adicional para el KV cache y el procesador (transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2).
- Macs con menos RAM: la model card menciona las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX para soportar el modelo en equipos mas pequenos, y recomienda reducir `contextWindow` respecto a los 262.144 tokens.
- GPU Nvidia: no soportado oficialmente, ya que los pesos estan en formato MLX, no en GGUF ni safetensors estandar compatibles con vLLM o llama.cpp.
- Formato alternativo: el autor referencia una pagina GGUF de la familia Qwen4 LayerFit (KL no comparable por distinta medicion), pero no se proporciona la URL exacta.
- Opciones de despliegue: oMLX (`omlx serve`) como servidor compatible OpenAI y `run_qwen4.py` como runner offline incluido en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-6bit | ~35B (3B activos), MoE | 262.144 | Apache 2.0 | MLX / Apple Silicon | Adaptador dsh fusionado, 48,7 GB |
| harness-hub/Qwen4-35B-A3B-dsh-adapted | ~35B (3B activos), MoE | no disponible | no disponible | BF16 | Modelo base cuantizado aqui; sin fidelidad medida publicada |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit | ~35B (3B activos), MoE | no disponible | no disponible | MLX / Apple Silicon | La misma receta LayerFit sin adaptador dsh |
| Qwen/Qwen4-35B-A3B | ~35B (3B activos), MoE | no disponible | no disponible | BF16 | Modelo base sin adaptar |

## Limitaciones y advertencias

- La licencia es Apache 2.0 pero la model card hereda condiciones del modelo base Qwen4 y del adaptador de Harness Hub; el modelo base figura como "no disponible" en licencia y conviene verificar terminos de uso comercial de Qwen4 antes de produccion.
- La exactitud del adaptador dsh empeora en dos configuraciones: -7,3 puntos en SWE-bench Pro con esfuerzo `low` y -6,1 puntos en Terminal-Bench 2.1 con `xhigh`. El ahorro de tokens no siempre viene acompanado de la misma exactitud.
- La fidelidad de la cuantizacion 6 bits es alta (KL 0,022-0,041) pero no nula; la prueba de GSM8K con thinking off (48/50) es demasiado pequena para conclusiones firmes.
- La configuracion dsh usa `supportsDeveloperRole: false` para enviar el prompt de sistema como mensaje de sistema, y desactiva busqueda y descarga web, alineado con el entrenamiento del adaptador.
- El modelo no admite entrada de audio; la pipeline es image-text-to-text.
- No hay datos sobre sesgos, alucinacion ni cobertura de idiomas en la model card; los riesgos habituales de un modelo MoE cuantizado se aplican sin cuantificar.
- La ejecucion esta limitada a Apple Silicon; a pesar de la cuantizacion 6 bits, 48,7 GB de pesos excluyen Macs consumer de 16-32 GB sin offload a SSD y contexto reducido.
- Sin descargas ni likes en el momento de publicar la ficha; el modelo tiene horas de vida y no cuenta con validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-6bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BuildLayerFit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Repositorio oMLX: https://github.com/jundot/omlx
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Paquete dsh (npm): https://www.npmjs.com/package/@deepseek-ai/dsh
- Web de netprojects: https://netprojects.com
