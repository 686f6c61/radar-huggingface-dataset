# qualcomm-ai-hub-community/Qwen3.5-0.8B-NPU-fraQtl

## Resumen

Qwen3.5-0.8B-NPU-fraQtl es una cuantización Q4_0 en formato GGUF del modelo Qwen3.5-0.8B de Alibaba Qwen, publicada por el usuario fraQtl a través de la organización qualcomm-ai-hub-community. El objetivo del artefacto es ofrecer una versión de 0,8 mil millones de parámetros optimizada para ejecutarse en la NPU Hexagon de los SoC Snapdragon de Qualcomm mediante el backend Hexagon de llama.cpp, manteniendo al mismo tiempo la mayor fidelidad posible al modelo original en bf16. El modelo base cuenta con 752.393.024 parámetros reales en safetensors y una ventana de contexto que no se detalla en la información disponible.

La relevancia de esta ficha reside en su método de cuantización: en lugar de un redondeo round-to-nearest convencional, aplica redondeo GPTQ ponderado por Hessiana con una importance matrix construida a partir de conversaciones de chat y tool use renderizadas con la plantilla de chat de Qwen, y además incorpora una corrección de escalas plegada en los factores almacenados sin incrementar el tamaño del fichero. El resultado es un GGUF de 507.154.336 bytes (aproximadamente 0,5 GB) que, según el autor, mejora los resultados de otras cuantizaciones Q4_0 del mismo modelo en el benchmark oficial BFCL v4 live y reduce la divergencia KL respecto al original.

El modelo está pensado para despliegue en dispositivo (on-device) y escenarios edge con tool calling, y se distribuye bajo licencia Apache 2.0. La model card es explícita al señalar que se trata únicamente de un modelo de texto y que la inferencia no está habilitada en el Hub (`inference: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B); cuantización GGUF Q4_0 para backend Hexagon NPU de llama.cpp |
| Parametros totales | 752.393.024 (modelo base en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (único fichero publicado); mapa de tipos fijado al de unsloth Q4_0, todos soportados por Hexagon |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.5-0.8B-fraQtl-NPU-Q4_0.gguf, 507.154.336 bytes) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: es una cuantización del Qwen3.5-0.8B original, un transformer denso de 0,8 mil millones de parámetros. El proceso de cuantización consta de tres pasos según la model card. Primero, redondeo GPTQ ponderado por Hessiana (Frantar et al., 2022) en lugar de round-to-nearest, con una importance matrix derivada de una mezcla de calibración de conversaciones de chat y de tool use renderizadas con la plantilla de chat propia de Qwen. Segundo, todos los tensores se fijan al mapa de tipos Q4_0 de unsloth, garantizando que cada tensor sea compatible con el backend Hexagon. Tercero, se aplica una corrección de escalas hacia el modelo original, plegada en las escalas almacenadas, de modo que el tamaño en bytes y los tipos permanecen idénticos.

El autor reporta métricas de fidelidad respecto al modelo original en bf16 sobre 144 ventanas de texto congeladas (tarea = instrucciones y tool calling; general = conocimiento y razonamiento), con bootstrap emparejado e intervalos de confianza al 95 %. Frente a la cuantización Q4_0 de unsloth, este fichero reduce la KL de tarea un 54,8 % (0,03112 frente a 0,06881) y la KL general un 38,4 % (0,03365 frente a 0,05460), con ventanas de KL inferior en 80/80 y 64/64 casos respectivamente. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base ni la composición de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el modelo base es de tipo text-generation y la cuantización conserva la plantilla de chat de Qwen empleada en la calibración.
- Tool calling y function calling: capacidad central del artefacto, evaluada con el benchmark oficial BFCL v4 live (2.251 prompts) en las categorías simple, multiple, parallel, parallel-multiple, irrelevance y relevance.
- Razonamiento multi-paso y agentes: la model card menciona modo thinking (etiquetas think) en el modelo base, aunque las evaluaciones de este fichero se realizaron con thinking desactivado.
- Conocimiento y razonamiento general: evaluado indirectamente mediante MMLU-Pro, GSM8K, IFEval y EvalPlus en la sección de alcance.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no soportados; la model card indica explícitamente "Text model only".

## Casos de uso

- Asistentes de voz y chat en dispositivo: el modelo cabe en aproximadamente 348 MB de memoria pico y decodifica a unos 80 tok/s en la NPU Hexagon del Snapdragon 8 Elite Gen 6, lo que permite conversaciones multi-turno fluidas sin conexión a la nube.
- Tool calling en aplicaciones móviles: con una puntuación BFCL v4 live de 1.367 sobre 2.251 prompts, es adecuado para invocar APIs locales (calendario, contactos, ajustes del sistema) y decidir cuándo no llamar a una herramienta (596 aciertos en irrelevance).
- Automatización de tareas del sistema operativo: el soporte de function calling y razonamiento multi-paso permite encadenar llamadas a herramientas en asistentes de escritorio o móviles con latencia baja.
- Enrutamiento y clasificación de intenciones en el edge: su tamaño reducido y su velocidad de prefill (4.521 tok/s en pp512) lo hacen apto para clasificar consultas y decidir el modelo o servicio que debe atenderlas.
- Prototipado de agentes en hardware de consumo: al ejecutarse con llama.cpp y el backend Hexagon, permite validar pipelines de agentes en teléfonos y dispositivos embebidos antes de escalar a modelos mayores.
- Extracción de información estructurada en local: generación de JSON y llamadas a funciones con la plantilla de chat de Qwen, útil en aplicaciones de privacidad estricta donde los datos no pueden salir del dispositivo.
- Evaluación comparativa de cuantizaciones: el fichero sirve como referencia reproducible (sha256 publicado) para medir el impacto de distintas técnicas de cuantización en tareas de tool calling.

## Benchmarks y rendimiento

Resultados de tool use en BFCL v4 live (2.251 prompts, greedy, thinking off, misma ejecución):

| Fichero | Bytes | Total | Tool calls | Sabe cuándo no llamar | Respuestas correctas rotas vs original |
|---|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-0.8B) | No disponible | 1.457 | 769 | 676 | — |
| unsloth Q4_0 | 507.154.688 | 1.250 | 669 | 574 | 336 |
| bartowski Q4_0 | 537.517.152 | 1.193 | 738 | 442 | 395 |
| fraQtl NPU Q4_0 (este repo) | 507.154.336 | 1.367 | 760 | 596 | 201 |

Diferencias emparejadas frente a unsloth Q4_0 (cota inferior unilateral al 95 % entre corchetes): total +117 [+82,1], llamadas +91 [+63,9], rechazos +22 [+0,3]. El autor advierte que la cota de rechazos es fina y que, sobre la mitad par de los prompts (1.126), la cota de rechazos (−11,1) no supera la guarda del −2 %.

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp, media de dos ejecuciones):

| Fichero | Decode tok/s (tg128) | Prefill tok/s (pp512) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| unsloth Q4_0 | 79,5 | 4.416 | 0 |
| bartowski Q4_0 | 81,6 | 4.365 | 0 |
| fraQtl NPU Q4_0 | 80,0 | 4.521 | 0 |

La dispersión entre ejecuciones es de hasta ±3,9 tok/s en decodificación, por lo que el autor concluye que los tres ficheros decodifican a la misma velocidad. La memoria pico es igual en los tres (aproximadamente 348 MB).

Pruebas de precisión (MMLU-Pro 12.032, GSM8K, IFEval, EvalPlus; thinking off): sin diferencias significativas frente a unsloth Q4_0 en ningún benchmark. En MMLU-Pro, las respuestas que cambian respecto al modelo original son 4.584 frente a 6.777 de unsloth Q4_0, y las respuestas correctas rotas son 793 frente a 1.149.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 348 MB de memoria pico en el Snapdragon 8 Elite Gen 6; el fichero ocupa 507.154.336 bytes en disco.
- GPU/NPU recomendadas: NPU Hexagon de Qualcomm Snapdragon con el backend Hexagon de llama.cpp; también funciona en CPU y GPU convencionales mediante llama.cpp.
- GPU de consumo: al tratarse de un modelo de 0,8B cuantizado a Q4_0, cabe holgadamente en cualquier GPU de consumo con al menos 1 GB de memoria libre, aunque la model card no publica cifras específicas para GPU de escritorio.
- Opciones de despliegue: llama.cpp (backend Hexagon para NPU, o CPU/GPU estándar); el ejemplo de la model card usa `llama-cli -hf fraQtl/Qwen3.5-0.8B-NPU-GGUF:Q4_0`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 80,0 tok/s de decodificación (tg128) y 4.521 tok/s de prefill (pp512) en la NPU del Snapdragon 8 Elite Gen 6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 live (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fraQtl NPU Q4_0 (este repo) | 0,75B (Q4_0) | No disponible | 1.367 | Apache 2.0 | GGUF en HF |
| unsloth Q4_0 | 0,75B (Q4_0) | No disponible | 1.250 | Apache 2.0 | GGUF en HF |
| bartowski Q4_0 | 0,75B (Q4_0) | No disponible | 1.193 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-0.8B (bf16) | 0,75B | No disponible | 1.457 | Apache 2.0 | Safetensors en HF |

## Limitaciones y advertencias

- Modelo solo de texto: no soporta visión ni audio.
- La ventana de contexto del modelo base no se detalla en la información disponible; conviene consultar la model card de Qwen/Qwen3.5-0.8B antes de usarlo en producción.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación inherente a un modelo de 0,8B parámetros; el benchmark BFCL muestra que el original bf16 obtiene 1.457 y esta cuantización 1.367, por lo que la cuantización degrada ligeramente el rendimiento en tool calling.
- La cota inferior de la mejora en rechazos (+0,3) es fina y falla la guarda del −2 % en la mitad par de los prompts; el autor lo reconoce explícitamente.
- El artefacto está optimizado para la NPU Hexagon de Snapdragon; en otras plataformas funciona vía llama.cpp pero sin las ventajas del backend Hexagon.
- La inferencia no está habilitada en el Hub (`inference: false`), por lo que debe descargarse y ejecutarse localmente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de las herramientas de cuantización empleadas.
- El repositorio canónico con las "receipts" completas es el de fraQtl, no el de qualcomm-ai-hub-community; este último actúa como espejo comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-0.8B-NPU-fraQtl
- Repositorio canónico de fraQtl: https://huggingface.co/fraQtl/Qwen3.5-0.8B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantización de comparación (unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- llama.cpp (formato GGUF y backend Hexagon): no disponible en la información proporcionada
- Paper de GPTQ (Frantar et al., 2022): no disponible en la información proporcionada
- Benchmark BFCL v4: no disponible en la información proporcionada
