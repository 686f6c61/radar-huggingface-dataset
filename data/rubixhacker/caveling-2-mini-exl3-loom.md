# rubixhacker/caveling-2-mini-exl3-loom

## Resumen

Caveling-2-mini-exl3-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido por el usuario rubixhacker sobre el checkpoint de safetensors sin modificar `caveling-2-mini-exl3-3.60bpw`. No se trata de un modelo entrenado desde cero, sino de una empaquetación optimizada para ejecutar ese checkpoint en GPUs de AMD, concretamente en el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y en la AMD Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete se ha generado con el flujo de trabajo loom-skills y se distribuye bajo licencia MIT.

El modelo subyacente es multimodal (pipeline image-text-to-text), con capacidades de visión y etiquetas think para razonamiento opcional, y admite decodificación especulativa mediante un mecanismo propio denominado DFlash. La innovación principal del paquete no está en los pesos, sino en el motor de inferencia Loom, que según las mediciones del autor supera a llama.cpp ROCm en throughput de decodificación y, sobre todo, en prefill sobre Strix Halo.

Es relevante ahora porque ofrece una vía nativa para servir modelos multimodales en hardware AMD de consumo y profesional, un nicho tradicionalmente dominado por CUDA, con cifras de rendimiento publicadas frente a llama.cpp y una integración directa con Lemonade y loom-serve. El tamaño del repositorio es de solo 0,1 GB, lo que sugiere que contiene los artefactos de despliegue y no los pesos completos del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint multimodal image-text-to-text; motor de inferencia Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; hasta 262.144 tokens por petición en el preset de R9700 |
| Tipos de cuantizacion | checkpoint base en 3.60 bpw (exl3); el paquete Loom no declara cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint base) y paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del checkpoint base `caveling-2-mini-exl3-3.60bpw`: la model card del paquete Loom no detalla si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros, tokens de entrenamiento o composición del dataset. El sufijo "exl3" y la cuantización a 3.60 bits por peso indican que el checkpoint base es una versión cuantizada de un modelo mayor, presumiblemente orientada a reducir huella de memoria para caber en GPUs de 32 GB o en memoria unificada.

La contribución técnica del paquete es el motor Loom: soporta decodificación especulativa con un drafter DFlash de profundidad 7, espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de asignación fija (`--pool_backing=fixed`). El modelo admite un modo de razonamiento opcional controlado mediante `chat_template_kwargs` con `enable_thinking`, y expone una API compatible con OpenAI en `/v1/chat/completions`.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (hasta 1.048.576 tokens nativos).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada de imágenes junto a prompts textuales.
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable por petición.
- Decodificación especulativa integrada en el motor Loom (DFlash, profundidad 7), con tasas de aceptación medidas del 58 % en carga de 4 streams.
- Servicio concurrente: el preset soporta 4 slots o streams en paralelo.
- API compatible con OpenAI para chat completions.
- Integración con Lemonade mediante `lemonade pull`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional con documentos largos: el modelo puede ingerir prompts de hasta 262.144 tokens por petición en el preset de R9700, lo que permite resumir o consultar manuales técnicos, expedientes o bases de código extensas en una sola llamada.
- Análisis de imágenes en flujos de inspección: al ser un modelo image-text-to-text, puede recibir capturas, diagramas o fotografías y generar descripciones o extraer información estructurada, integrándose en pipelines de control de calidad visual.
- Despliegue en estaciones de trabajo AMD: equipos con Ryzen AI Max+ 395 o Radeon AI PRO R9700 pueden servir el modelo localmente sin depender de CUDA, útil en entornos con requisitos de soberanía del dato.
- Razonamiento con modo think para tareas analíticas: activando `enable_thinking` en la petición, el modelo puede emplearse en resolución de problemas paso a paso donde se prioriza la precisión sobre la latencia.
- Servicio multi-usuario ligero: con 4 streams concurrentes y un throughput agregado medido de 114,8 tok/s en Strix Halo, es adecuado para pequeños equipos internos que consultan el modelo simultáneamente.
- Prototipado rápido con Lemonade: el comando `lemonade pull rubixhacker/caveling-2-mini-exl3-loom` permite levantar el servicio en minutos para pruebas de concepto y evaluación de calidad antes de invertir en infraestructura mayor.
- Procesamiento por lotes de documentos con prefill rápido: los 1.815,9 tok/s de prefill a 32k tokens en Strix Halo lo hacen viable para indexar o clasificar lotes de textos largos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Strix Halo (Framework Desktop, perfil de energía por defecto), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1384` con el mismo GGUF y las mismas máquinas y prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 71,9 | +196 % | 39 % |
| Decode tok/s, contexto 2k | 60,7 | +237 % | 34 % |
| Decode tok/s, contexto 32k | 58,6 | +316 % | 32 % |
| Prefill tok/s, documento 1k | 1.539,9 | +690 % | 16 % |
| Prefill tok/s, documento 2k | 1.699,8 | +934 % | 18 % |
| Prefill tok/s, documento 8k | 1.919,8 | +877 % | 21 % |
| Prefill tok/s, documento 16k | 1.873,9 | +1.377 % | 22 % |
| Prefill tok/s, documento 32k | 1.815,9 | +1.753 % | 23 % |
| 4 streams, decode agregado tok/s | 114,8 | +152 % | 5 % |
| Tokens draft aceptados (spec decoding) | 58 % de aceptación en 4 streams | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPUs soportadas oficialmente por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explícita; el checkpoint base está cuantizado a 3,60 bpw y el preset de R9700 dimensiona el pool de memoria para servir hasta 262.144 tokens por petición en 32 GB.
- GPU de consumo: no se documenta soporte para GPUs consumer tipo RTX 4090 ni para ROCm en tarjetas de gama de escritorio distintas de las listadas.
- Opciones de despliegue: `loom-serve` (instalación vía `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`).
- Throughput medido en Strix Halo: 71,9 tok/s en decodificación de prompt corto, 58,6 tok/s a 32k de contexto y 114,8 tok/s agregados con 4 streams.
- El paquete requiere `--pool_backing=fixed` para comprometer el pool de memoria por adelantado y `completion_spin_ns=4294967295` para la espera activa de finalizaciones de GPU, ajuste con el que se midieron las cifras de rendimiento.
- Latencia: no disponible de forma desagregada; el autor reporta medianas de 2 sesiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| caveling-2-mini-exl3-loom | no disponible | 1.048.576 nativo | MIT | AMD Strix Halo, R9700 | Paquete Loom con DFlash; +196 % a +1.753 % frente a llama.cpp en las métricas medidas |
| caveling-2-mini-exl3-3.60bpw | no disponible | no disponible | no disponible | genérico (safetensors) | Checkpoint base sin empaquetar; requiere motor propio para servir |
| llama.cpp ROCm (b1384) | n/a (motor) | configurable (`-c 38000` en la prueba) | MIT | AMD ROCm | Referencia de comparación del autor; sin decodificación especulativa en la prueba |

No se dispone de datos de modelos de pesos abiertos comparables en tamaño y tarea dentro de la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinación ni evaluaciones de calidad del modelo base.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- El contexto nativo es de 1.048.576 tokens, pero el preset de R9700 limita cada petición a 262.144 tokens; superar ese límite requiere reconfigurar el pool de memoria.
- Las cifras de rendimiento proceden de una única máquina (AMD Ryzen AI Max+ 395, Bazzite 45) y de dos sesiones; no deben extrapolarse sin verificación propia.
- La comparación con llama.cpp no usa la misma configuración de decodificación especulativa en ambos motores (Loom con DFlash profundidad 7, llama.cpp sin drafting), lo que favorece estructuralmente a Loom en las filas de un solo stream.
- El paquete solo está validado para dos GPUs AMD concretas; no hay garantía de funcionamiento en otras arquitecturas.
- El repositorio (0,1 GB) no contiene los pesos completos; es necesario descargar el checkpoint base por separado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo base tiene 54 descargas y 0 likes, por lo que no cuenta con validación comunitaria significativa.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/rubixhacker/caveling-2-mini-exl3-loom
- Checkpoint base: https://huggingface.co/rubixhacker/caveling-2-mini-exl3-3.60bpw
- Repositorio del sistema Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
