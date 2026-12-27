# Renesas/Ministral-3-3B-GGUF

## Resumen

Renesas/Ministral-3-3B-GGUF es una conversión a formato GGUF del modelo multimodal Ministral-3-3B-Instruct-2512 de Mistral AI, empaquetada por Renesas para su ejecución sobre la NPU NPX6 del SoC R-Car X5H mediante el SDK NPX_Toolkit (una variante de llama.cpp con backend de NPU). El repositorio incluye el GGUF en FP16, el proyector multimodal (mmproj) para entrada de imagen y texto, y una variante W8A8 con cuantización por filas (Q8_0 row-scale) pensada para mejorar la velocidad de decodificación en la NPU.

El modelo cuenta con 3.429.006.336 parámetros según los metadatos del Hub y un tamaño de repositorio de 12,1 GB. Su relevancia radica en que permite ejecutar un modelo de visión-lenguaje de 3B dentro de un SoC automotriz o embebido, con una API compatible con OpenAI a través de llama-server, y con métricas medidas en placa (8,48 tok/s en decodificación FP16 y 12,0 tok/s en W8A8 con un único núcleo NPX6 de 12 cores a 1066 MHz).

La licencia Apache 2.0 y la disponibilidad de los binarios verificables por SHA-256 facilitan su evaluación en entornos de producción embebidos, aunque el SDK de Renesas requiere acceso al portal seguro myRenesas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: mistralai/Ministral-3-3B-Instruct-2512); no se detalla en la información disponible |
| Parámetros totales | 3.429.006.336 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada de forma nativa; los ejemplos de ejecución usan `-c 4096` y el benchmark reporta 2048 tokens en caché |
| Tipos de cuantización | FP16 y W8A8 (Q8_0 con row-scale, tensor ffn_down en F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16) + mmproj GGUF (F16) + GGUF W8A8 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es mistralai/Ministral-3-3B-Instruct-2512, un modelo multimodal de tipo image-text-to-text (VLM) de Mistral AI. Renesas no publica detalles sobre la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni sobre el proceso de entrenamiento, el número de tokens de entrenamiento, la composición del dataset o el uso de RLHF/DPO. Tampoco se detalla si el modelo base utiliza una innovación técnica específica más allá de la propia arquitectura de Ministral.

Lo que sí documenta el repositorio es el proceso de adaptación: conversión a GGUF, generación de un mmproj para el codificador de visión y una cuantización W8A8 construida con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` sobre el fichero FP16. La variante W8A8 también puede generarse al vuelo con `NPX_W8A8=1` desde el fichero FP16. El repositorio no describe datos de entrenamiento ni refinamiento adicional por parte de Renesas.

## Capacidades

- Generación de texto conversacional en pipeline image-text-to-text.
- Comprensión de imágenes: el fichero mmproj habilita entrada de imagen junto al texto (por ejemplo, describir una fotografía).
- Soporte de API compatible con OpenAI mediante llama-server (según la model card).
- Ejecución en modo CLI (`llama-cli`, `llama-mtmd-cli`), servidor (`llama-server`) y benchmarking (`llama-bench`).
- Contexto configurable hasta al menos 4096 tokens según los ejemplos.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni un listado explícito de idiomas soportados.

## Casos de uso

- Asistentes visuales en cabina o vehículo: el modelo puede describir imágenes capturadas por cámaras del vehículo (por ejemplo, paneles, señales o el entorno) y responder en lenguaje natural, aprovechando el mmproj y la ejecución local en el SoC R-Car X5H sin depender de la nube.
- Inspección visual en el borde (edge): análisis de fotos de componentes, etiquetas o pantallas en entornos industriales, con respuesta en texto y latencia medida en placa.
- Asistentes de accesibilidad en dispositivos embebidos: descripción de imágenes a demanda con un modelo de 3B que cabe en memoria de NPU con `NPX_MEMORY_MB=18432`.
- Prototipado de aplicaciones VLM sobre R-Car X5H: la API compatible con OpenAI de llama-server permite integrar el modelo en aplicaciones existentes con llamadas de tipo `chat/completions`.
- Servidor local de descripción de imágenes: con prefill de 427 tok/s en FP16 para prompts de 512 tokens, es viable atender peticiones de descripción de imagen en entornos de borde.
- Evaluación comparativa de modelos en la plataforma Renesas: el repositorio y el AI Dashboard están orientados a comparar rendimiento y precisión (KL divergence) frente a la ejecución en CPU F32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Lo que sí se publican son métricas de rendimiento en la NPU NPX6 del R-Car X5H (1 instancia, 12 cores, 1066 MHz, batch 1):

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL divergence vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 8,48 | 427 | 0,00032 | 99,6 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 12,0 | 409 | 0,012 | 96,3 % |

Con 2048 tokens ya en caché: FP16 alcanza 312 tok/s de prefill y 5,95 tok/s de decode; W8A8 alcanza 301 tok/s y 7,45 tok/s respectivamente. La precisión se midió con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens). El fichero W8A8 verificado en placa muestra una perplejidad dentro del 2 % o inferior respecto a la ejecución con cuantización al vuelo.

## Requisitos de hardware

- VRAM o memoria de NPU: los ejemplos fijan `NPX_MEMORY_MB=18432` (18 GB) para FP16 y W8A8 en la NPU NPX6; el W8A8 reduce el peso del modelo pero el SDK reserva un bloque de memoria configurable.
- Hardware objetivo: NPU NPX6 (12 cores, 1066 MHz) del SoC Renesas R-Car X5H con xOS v4.32 y driver de NPU cargado.
- GPU consumer: no se documenta ejecución en GPU consumer; el enfoque es ejecución en la NPU del R-Car X5H.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (llama-cli, llama-mtmd-cli, llama-server con API OpenAI-compatible, llama-bench); el SDK se obtiene del portal seguro myRenesas.
- Latencia y throughput: medidos en placa a batch 1; FP16 8,48 tok/s decode / 427 tok/s prefill; W8A8 12,0 tok/s decode / 409 tok/s prefill (prompt de 512 tokens). Con 2048 tokens en caché el decode baja a 5,95 tok/s (FP16) y 7,45 tok/s (W8A8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Renesas/Ministral-3-3B-GGUF | 3,43B | configurable (ejemplos con 4096) | Apache 2.0 | GGUF + mmproj + W8A8 en Hugging Face; SDK vía myRenesas |
| mistralai/Ministral-3-3B-Instruct-2512 | 3,43B (base) | no disponible en la información | no disponible en la información | Hugging Face (modelo base citado) |

No se dispone en la información proporcionada de resultados de benchmarks comparativos con otros modelos de 3B ni con otros VLM, por lo que no es posible una comparación cuantitativa de rendimiento. Las únicas métricas comparativas son las de precisión numérica (KL divergence) frente a la ejecución de referencia en CPU F32.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica; el modelo es de 3B parámetros y su uso en descripción de imágenes debería validarse en el dominio concreto.
- Idiomas: no se especifica la lista de idiomas soportados; la información disponible no permite confirmar cobertura multilingüe.
- Licencia: Apache 2.0 sobre el empaquetado de Renesas; no se detalla el texto completo de la licencia del modelo base en la información disponible, por lo que conviene revisar la licencia de mistralai/Ministral-3-3B-Instruct-2512 antes de uso comercial.
- Restricción de acceso: el SDK NPX_Toolkit 1.0-rc5 se distribuye a través del portal seguro myRenesas con login; no es una descarga abierta sin registro.
- Dependencia de hardware: los comandos y métricas están orientados a la NPU NPX6 del R-Car X5H con xOS v4.32; el rendimiento en otro hardware no está documentado.
- Cuantización W8A8: reduce la fidelidad numérica (KL divergence 0,012 y 96,3 % de coincidencia en el top token frente a 0,00032 y 99,6 % en FP16), lo que puede afectar a tareas sensibles a la precisión.
- Verificación de integridad: se recomienda comprobar los SHA-256 publicados y fijar revisiones concretas del repositorio, ya que los comandos de descarga de la model card apuntan a revisiones específicas.
- Contexto: el máximo no está declarado; los ejemplos usan 4096 tokens, por lo que no debe asumirse una ventana mayor sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/Ministral-3-3B-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Documentación getting started: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
