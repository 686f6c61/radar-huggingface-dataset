# qualcomm-ai-hub-community/Qwen3.5-9B-NPU-fraQtl

## Resumen

Qwen3.5-9B-NPU-fraQtl es una cuantización Q4_0 del modelo Qwen3.5-9B de Alibaba Qwen, publicada por el usuario fraQtl a través de la organización qualcomm-ai-hub-community. El objetivo no es otro que producir un archivo GGUF que corra íntegramente en la NPU Hexagon de los SoC Snapdragon (concretamente validado en el Snapdragon 8 Elite Gen 6, SM8975) usando el backend Hexagon de llama.cpp, sin sacrificar precisión respecto a otras cuantizaciones Q4_0 de referencia.

El modelo base es un transformer denso de 8.953.803.264 parámetros (unos 9B), orientado a generación de texto, razonamiento y tool calling. Esta versión cuantizada ocupa 5.375.223.008 bytes (aproximadamente 5,4 GB) y emplea una combinación de redondeo GPTQ ponderado por Hessiano, un mapa de tipos heredado de unsloth con los tensores Q5_K degradados a Q4_0 (para que todas las matmuls caigan en la NPU) y cinco tensores elevados a Q8_0 seleccionados por error medido por tensor.

La relevancia actual es doble: por un lado demuestra que es posible ejecutar un modelo de 9B con tool calling en un teléfono a velocidades de decodificación de unos 15 tok/s, y por otro introduce una metodología de selección de tensores a promover que supera a la regla por defecto de llama.cpp (`use_more_bits`) en métricas objetivas como KL frente al original y número de respuestas alteradas en MMLU-Pro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B); pesos en GGUF cuantizado Q4_0 |
| Parámetros totales | 8.953.803.264 (modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_0 mayoritario con 5 tensores en Q8_0; mapa de tipos de unsloth con Q5_K convertidos a Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5.375.223.008 bytes; repo de 5,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de aproximadamente 9B parámetros desarrollado por Qwen (Alibaba). La información disponible no detalla la composición del dataset de preentrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; tampoco se especifican innovaciones de atención (linear, sliding window, etc.) más allá de lo que corresponde al modelo base. Lo que sí está documentado es el proceso de cuantización, que constituye la aportación técnica de esta ficha.

El pipeline de cuantización consta de tres decisiones. Primero, redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar de round-to-nearest, con una importance matrix construida a partir de una mezcla de calibración de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat propia de Qwen. Segundo, se parte del mapa de tipos de unsloth Q4_0 pero se convierten sus tensores Q5_K a Q4_0 para garantizar que todas las matmuls se ejecuten en la NPU Hexagon. Tercero, se elevan cinco tensores a Q8_0 seleccionados por error medido por tensor, en lugar de aplicar la regla `use_more_bits` de llama.cpp. El resultado es un archivo que, según el autor, queda más cerca del modelo original en KL (0,0816 frente a 0,0877 del control con la regla de llama.cpp) y altera menos respuestas en MMLU-Pro (2.092 frente a 2.186), pese a que el control recibe un 9 % más de bytes de mejora.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat de Qwen.
- Tool calling / function calling: evaluado en BFCL v4 live (2.251 prompts), incluyendo llamadas simples, múltiples, paralelas y paralelas múltiples, además de detección de irrelevancia (saber cuándo no llamar a una herramienta).
- Razonamiento y conocimiento general: evaluado en MMLU-Pro (12.032 preguntas).
- Razonamiento matemático: evaluado en GSM8K (1.319 problemas).
- Seguimiento de instrucciones: evaluado en IFEval strict (541 prompts).
- Generación de código: evaluado en EvalPlus (563 tareas).
- Ejecución en dispositivo: inferencia en NPU Hexagon de Snapdragon vía backend de llama.cpp; también ejecutable en CPU y GPU.
- Modo thinking: la model card indica que las evaluaciones se realizaron con "thinking off"; el modelo base dispone de etiquetas think, pero no se documenta su comportamiento en esta cuantización.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de voz o chat en dispositivo móvil: el archivo corre en la NPU Hexagon de un Snapdragon 8 Elite Gen 6 a 15,33 tok/s de decodificación y 1.031 tok/s de prefill (pp512), lo que permite conversaciones fluidas sin conexión a la nube y sin coste de API.
- Automatización de tareas del sistema operativo móvil mediante tool calling: con una puntuación BFCL v4 live de 1.721 sobre 2.251 prompts y una tasa de acierto en "saber cuándo no llamar" de 633, es adecuado para agentes que deciden entre invocar APIs del dispositivo (calendario, contactos, ajustes) o responder directamente.
- Asistencia de código en editores de escritorio o portátiles: el rendimiento en EvalPlus (366 sobre 563) y el soporte de tool calling permiten integrarlo en flujos de autocompletado y generación de parches donde no se quiera enviar código a un servicio remoto.
- Procesamiento de documentos y resumen en el borde: al ejecutarse localmente en CPU/GPU/NPU, sirve para resumir correos, notas o transcripciones en dispositivos con recursos limitados sin exponer datos sensibles.
- Prototipado de agentes multi-paso en hardware de consumo: la combinación de tool calling fiable y bajo consumo permite validar pipelines de agentes (planificación, invocación, verificación) en un teléfono antes de desplegarlos en servidores.
- Aplicaciones de atención al cliente embebidas en quioscos o terminales de punto de venta con SoC Snapdragon: el modelo puede gestionar diálogos multi-turno y consultar sistemas locales mediante function calling, con latencia de prefill de ~1.000 tok/s que reduce el tiempo hasta la primera respuesta.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye métricas reproducibles (KL, MMLU-Pro, BFCL) que lo convierten en un caso de estudio útil para investigadores que diseñen sus propios mapas de tipos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Todas las evaluaciones con thinking off, greedy, misma ejecución para cada archivo.

| Benchmark | fraQtl NPU Q4_0 | unsloth Q4_0 | Original bf16 | Diferencia (Holm p) |
|---|---|---|---|---|
| MMLU-Pro (12.032) | 6.303 | 6.165 | 6.434 | +1,15 pt (0,001) |
| GSM8K (1.319) | 1.249 | 1.232 | no disponible | +1,29 pt (0,13) |
| IFEval strict (541) | 453 | 455 | no disponible | −0,37 pt (1,0) |
| EvalPlus (563) | 366 | 355 | no disponible | +1,95 pt (1,0) |
| BFCL v4 live total (2.251) | 1.721 | 1.685 | 1.761 | +36 [+15,2] |
| BFCL tool calls | 1.074 | 1.076 | 1.062 | −2 [−17,1] |
| BFCL sabe cuándo no llamar | 633 | 594 | 686 | +39 [+24,9] |
| Respuestas BFCL rotas vs original | 88 | 141 | — | — |

Comparación de selección de tensores (mismo archivo base, solo cambia la elección de los 5 tensores a Q8_0):

| Archivo | Bytes | KL held-out vs original | MMLU-Pro respuestas alteradas | MMLU-Pro aciertos | BFCL total |
|---|---|---|---|---|---|
| Control con regla llama.cpp use_more_bits | 5.379.417.312 | 0,0877 | 2.186 | 6.314 | 1.709 |
| Este archivo | 5.375.223.008 | 0,0816 | 2.092 | 6.303 | 1.721 |

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp, media de dos ejecuciones):

| Archivo | Decode tok/s (tg128) | Prefill tok/s (pp512) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| unsloth Q4_0 | 15,24 | 1.029 | 0 |
| fraQtl NPU Q4_0 | 15,33 | 1.031 | 0 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,4 GB de pesos más overhead de contexto y estado; en la práctica conviene reservar 6-7 GB de memoria unificada o de sistema.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para carga completa en Q4_0; A100, H100 y RTX 4090 lo ejecutan con holgura y permiten contextos largos.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y en GPUs de portátil con 8 GB o más.
- Despliegue: llama.cpp (CPU, CUDA, Metal y backend Hexagon para NPU Snapdragon), Ollama, y servidores compatibles con GGUF como llama-server. vLLM y TGI no se documentan para este archivo en la información disponible.
- Latencia y throughput: en Snapdragon 8 Elite Gen 6 vía NPU Hexagon, 15,33 tok/s de decodificación (tg128) y 1.031 tok/s de prefill (pp512), idénticos dentro del ruido a la cuantización de unsloth. En GPU de escritorio no se publican cifras; a título orientativo, un modelo denso de 9B en Q4_0 suele superar holgadamente el centenar de tok/s en una RTX 4090, pero no se dispone de medición del autor.
- Almacenamiento: el archivo GGUF pesa 5.375.223.008 bytes; el repo completo ocupa 5,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-NPU-fraQtl (este) | 8,95B | no disponible | Apache 2.0 | GGUF Q4_0 + Q8_0 | Optimizado para NPU Hexagon; BFCL 1.721; MMLU-Pro 6.303 |
| unsloth/Qwen3.5-9B-GGUF (Q4_0) | 8,95B | no disponible | Apache 2.0 | GGUF Q4_0 | Referencia de comparación; BFCL 1.685; MMLU-Pro 6.165; 5.379.417.312 bytes |
| Qwen/Qwen3.5-9B (bf16) | 8,95B | no disponible | Apache 2.0 | safetensors | Modelo original; BFCL 1.761; MMLU-Pro 6.434 |

No se dispone de datos de otros modelos de la misma categoría (por ejemplo, Llama 3.x 8B o Gemma 2 9B) en la información proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce pérdida de precisión respecto al bf16: en MMLU-Pro el original obtiene 6.434 frente a 6.303 de este archivo, y en BFCL 1.761 frente a 1.721.
- El autor reconoce que la ventaja en tool calls sobre unsloth Q4_0 se concentra en la detección de irrelevancia (+39), mientras que el número de llamadas está empatado (−2); en la mitad par de los prompts el límite inferior del intervalo de confianza para llamadas (−16,4) no alcanza la línea del −2 % (−10,9), lo que matiza la significación del resultado.
- Las mejoras en GSM8K, IFEval y EvalPlus no son estadísticamente significativas tras corrección de Holm.
- El modelo base puede alucinar y reproducir sesgos de sus datos de entrenamiento; no se documentan evaluaciones de sesgo o toxicidad en la información disponible.
- No se especifican los idiomas soportados ni el comportamiento multilingüe de esta cuantización; conviene validar el idioma objetivo antes de desplegar.
- La longitud de contexto no está documentada en la ficha; debe consultarse la model card del modelo base Qwen3.5-9B.
- El rendimiento en NPU se ha validado únicamente en Snapdragon 8 Elite Gen 6 (SM8975) con el backend Hexagon de llama.cpp; otros SoC Snapdragon pueden requerir ajustes y no se garantiza la misma velocidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-9B tiene sus propios términos; verificar la licencia del modelo original antes de producción.
- El campo `inference: false` en la model card indica que el repo no está pensado para inferencia remota en Hugging Face, sino para descarga y ejecución local.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-9B-NPU-fraQtl
- Repo canónico del autor: https://huggingface.co/fraQtl/Qwen3.5-9B-NPU-GGUF
- Imagen del proyecto: https://huggingface.co/fraQtl/Qwen3.5-9B-NPU-GGUF/resolve/main/Qwen3.5-9B-NPU-GGUF.png
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización de referencia unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- llama.cpp (backend Hexagon): https://github.com/ggml-org/llama.cpp
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
