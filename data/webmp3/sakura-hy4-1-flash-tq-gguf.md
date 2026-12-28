# webmp3/Sakura-Hy4.1-flash-TQ-GGUF

## Resumen

Sakura Hy4.1-flash TQK7 es una cuantización experimental en formato GGUF del modelo Tencent Hy4.1-flash, un transformer de tipo mezcla de expertos (MoE) con 155.577.737.805 parámetros totales y aproximadamente 11.000 millones de parámetros activos por token. La publica el usuario de Hugging Face webmp3 como lanzamiento comunitario independiente, no como versión oficial de Tencent, y comprime el modelo completo en un único archivo de 39,9 GB (37,2 GiB) mediante códigos de trellis a 1,875 bits por peso para los expertos.

El problema que resuelve es ejecutar un modelo MoE de más de 155.000 millones de parámetros en máquinas con unos 40 GiB de memoria de GPU, incluida la AMD Strix Halo con 64 GB, un objetivo inalcanzable con las cuantizaciones estándar del repositorio principal (la más pequeña, Q2_K, ocupa 56,8 GB). Es relevante ahora porque demuestra una técnica de cuantización extrema fuera de los tipos convencionales de GGUF y porque llega con un runtime parcheado para hacerla funcionar.

Hay dos dependencias críticas que condicionan su uso: no carga en llama.cpp estándar, LM Studio ni Ollama, sino solo con el llama.cpp parcheado que añade el tipo de tensor TQK7, y requiere una tabla de n-gramas compartida de 35,6 GB almacenada aparte en el repositorio principal y leída desde SSD. Es un modelo solo de texto, con soporte de inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); más detalles del backbone no disponibles |
| Parametros totales | 155.577.737.805 |
| Parametros activos | Aproximadamente 11.000 millones por token |
| Longitud de contexto | Hasta 64k documentados en la tabla de memoria del loader (32k: 0,6 GiB de caché; 64k: 1,3 GiB); contexto máximo oficial del modelo base no disponible |
| Tipos de cuantizacion | TQK7 con codigos de trellis a 1,875 bits por peso para los expertos; tabla de n-gramas auxiliar en IQ4_NL |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | tencent-hy-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (archivo único de 39,9 GB / 37,2 GiB) más tabla de n-gramas GGUF de 35,6 GB |

## Arquitectura y entrenamiento

El modelo base es Tencent Hy4.1-flash, un transformer con mezcla de expertos de 155,5B parámetros totales y unos 11B activos por token. Esta versión concreta no es un modelo entrenado sino una cuantización post-entrenamiento: los expertos se almacenan en códigos de trellis de 1,875 bits por peso (tipo de tensor TQK7), una técnica que va más allá de las cuantizaciones escalares habituales de GGUF. El paquete se completa con una tabla de n-gramas en IQ4_NL que actúa como componente auxiliar compartido entre todos los tamaños del repositorio principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta la model card es que el modelo base soporta ajuste de esfuerzo de razonamiento con dos valores, `high` (por defecto) y `no_think`, configurables mediante `chat_template_kwargs`. La model card menciona etiquetas think en ese contexto, sin detalles sobre el esquema de razonamiento interno. El autor no ha medido la degradación de calidad introducida por la cuantización.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat compatible con el servidor llama.cpp.
- Razonamiento configurable: esfuerzo `high` por defecto y modo `no_think` para respuestas directas sin cadena de razonamiento.
- Uso de computadora (computer use) heredado del modelo base: la variante instruct de Tencent Hy4.1-flash alcanza 74,9 % de éxito de tarea en OSWorld 2.1.
- Conocimiento general, razonamiento y matemáticas según los benchmarks del modelo base (MMLU, MMLU-Pro, SuperGPQA, SimpleQA, HellaSwag, ARC-Challenge, KOR-Bench, U-MATH, OCW Courses).
- Generación de código evaluada en el modelo base (MBPP-plus, resultado no disponible en la información proporcionada).
- API compatible con OpenAI en `http://127.0.0.1:8080/v1` mediante `llama-server`, lo que facilita integrarla en clientes existentes.
- Solo texto: no hay capacidades de visión, audio ni multimodalidad documentadas.
- Soporte de tool calling y agentes: no documentado explícitamente en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 155B en Strix Halo: el archivo está diseñado para equipos AMD Strix Halo con 64 GB asignando unos 40 GiB a la GPU, lo que permite ejecutar localmente un modelo que en formato original no cabe en una APU.
- Asistente conversacional multiusuario en un servidor con 48 GB de VRAM: `llama-server` con `-np 1` y contexto de 32k sirve una API compatible con OpenAI para un único usuario concurrente con margen de memoria.
- Servicio con contexto extenso: con 48 GB o más se puede ampliar la ventana hasta 64k (1,3 GiB de caché) para tareas de resumen de documentos largos o análisis de conversaciones extensas en inglés o chino.
- Modo de razonamiento selectivo: usar `reasoning_effort: high` para problemas complejos de matemáticas o lógica y `no_think` para consultas triviales, reduciendo coste de generación en la misma infraestructura.
- Evaluación e investigación de cuantización: como referencia reproducible de cuantización trellis a 1,875 bits por peso para estudiar la degradación de calidad frente a los archivos estándar desde Q2_K (56,8 GB).
- Automatización de tareas de escritorio moderada: heredando el desempeño en computer use del modelo base, servir de motor de decisión en flujos agente-navegador cuando la tarea no requiere latencia baja (el autor no ha medido velocidad).
- Despliegue en entorno Windows con Vulkan: el runtime precompilado `llama-b13683-tq-windows-vulkan.zip` de 25 MB permite arrancar el modelo con `start-hy41.bat` sin compilar.

## Benchmarks y rendimiento

Resultados publicados por Tencent para el modelo base sin cuantizar. No describen estos archivos GGUF: la model card advierte de que las cuantizaciones puntúan más bajo y que el autor no ha medido cuánto.

Uso de computadora (modelo instruct, mayor es mejor):

| Benchmark | Hy4.1 flash | Hy4 flash |
|---|---:|---:|
| OSWorld 2.1, éxito de tarea | 74,9 % | 68,1 % |

Modelo base preentrenado, few-shot (mayor es mejor):

| Área | Benchmark | Hy4.1 flash Base | Hy4 Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---:|---:|---:|---:|---:|
| Conocimiento | MMLU | 88,7 | 91,6 | 87,5 | 89,7 | 91,1 |
| | MMLU-Pro | 71,1 | 73,9 | 65,8 | 68,6 | 73,4 |
| | SuperGPQA | 57,8 | 62,7 | 52,3 | 52,5 | 54,8 |
| | SimpleQA | 37,5 | 57,2 | 26,4 | 31,3 | 52,1 |
| Razonamiento | HellaSwag (subset) | 85,2 | 87,1 | 85,7 | 85,1 | 86,8 |
| | ARC-Challenge | 95,0 | 97,3 | 96,0 | 97,3 | 97,0 |
| | KOR-Bench | 54,7 | 57,6 | 54,6 | 53,4 | 55,4 |
| Matemáticas | U-MATH | 69,8 | 71,6 | 60,9 | 57,4 | 64,8 |
| | OCW Courses | 64,0 | 66,7 | 62,6 | 63,3 | 68,2 |
| Código | MBPP-plus | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria de GPU estimada: 37,2 GiB solo en pesos, más 0,6 GiB de caché para 32k de contexto (37,8 GiB sin búferes de cómputo) o 1,3 GiB para 64k (38,4 GiB). Los búferes de cómputo suman desde unos cientos de MB hasta aproximadamente 2 GB.
- 32 GB de GPU: no es suficiente, los pesos por sí solos ya lo superan.
- 40 GiB: funciona al límite, con muy poco margen para contexto o búferes.
- 48 GB (una tarjeta o 2× 24 GB): sí, con espacio para más contexto.
- AMD Strix Halo con 64 GB: sí, asignando unos 40 GiB a la GPU; es el hardware para el que se creó el archivo.
- GPU específicas (A100, H100, RTX 4090, etc.): no documentadas en la información disponible.
- Latencia y throughput: no medidos por el autor; recomienda `-lzm on` para evitar que el runtime cargue la tabla de n-gramas entera en RAM, lo que en un equipo de 64 GB ralentiza notablemente la generación y alarga la carga.
- Opciones de despliegue: exclusivamente el llama.cpp parcheado del directorio `runtime/` (binario precompilado Windows Vulkan de 25 MB; en Linux compilar desde el parche). No funciona en llama.cpp estándar, LM Studio ni Ollama.
- Almacenamiento: 39,9 GB para el modelo en GPU y 35,6 GB de tabla de n-gramas en SSD, que debe permanecer en disco y leerse bajo demanda.
- Comando de referencia: `llama-server -m hy41/Sakura-Hy4.1-flash-TQK7-40GB.gguf --ple hy41/Sakura-Hy4.1-flash-NGRAM-IQ4_NL.gguf -ngl 999 -fa on -lzm on --jinja -c 32768 -np 1 --temp 0.9 --top-p 1.0`

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakura Hy4.1-flash TQK7 (esta ficha) | 155,5B totales, ~11B activos | TQK7 trellis 1,875 bits + n-gramas IQ4_NL | 39,9 GB + 35,6 GB de tabla | Hasta 64k documentado | tencent-hy-license | Hugging Face, runtime parcheado obligatorio |
| Sakura Hy4.1-flash GGUF estándar (mismo autor) | 155,5B totales, ~11B activos | Desde Q2_K | 56,8 GB (Q2_K) en adelante | No disponible | tencent-hy-license | Hugging Face, llama.cpp estándar |
| Tencent Hy4.1-flash original | 155,5B totales, ~11B activos | Pesos sin cuantizar | No disponible | No disponible | tencent-hy-license | Hugging Face |
| Hy4 flash Base (generación anterior) | No disponible | No disponible | No disponible | No disponible | No disponible | Referenciado en benchmarks de Tencent |

Frente a los archivos estándar del propio autor, esta cuantización reduce el requisito de memoria de 56,8 GB a 39,9 GB a costa de un runtime parcheado, una tabla auxiliar de 35,6 GB y calidad sin medir. Los resultados de benchmarks del modelo base muestran que Hy4.1-flash Base queda por detrás de Hy4 Base en la mayoría de las pruebas de conocimiento y razonamiento, pero supera a DeepSeek-V4-flash-Base en MMLU (88,7 frente a 89,7 es inferior) y está por delante de DeepSeek-V4-Pro-Base solo en SimpleQA no, en ARC-Challenge y algunas otras; en computer use mejora a su predecesor en 6,8 puntos (74,9 % frente a 68,1 %).

## Limitaciones y advertencias

- No es un lanzamiento oficial de Tencent: es una cuantización comunitaria independiente sujeta a la licencia tencent-hy-license, cuyos términos completos están en el archivo LICENSE del repositorio; revisar las restricciones de uso comercial antes de producción.
- No carga en llama.cpp estándar, LM Studio ni Ollama: requiere el runtime parcheado con soporte TQK7 y la tabla de n-gramas de 35,6 GB en SSD junto al modelo; sin ambos archivos no arranca.
- El script `start-hy41.bat` del zip actual no activa `-lzm on`; hay que añadirlo a la última línea o la carga y la generación se degradan en Windows con Vulkan.
- La calidad tras la cuantización a 1,875 bits por peso no ha sido medida; se espera inferior a la del modelo original, que es el que reflejan los benchmarks publicados.
- Solo inglés y chino: no hay soporte documentado de otros idiomas, incluido el español.
- Solo texto: no hay visión ni audio.
- Sesgos, riesgo de alucinación y comportamiento en dominios sensibles no documentados en la información disponible.
- El autor no ha probado las máquinas objetivo ni medido velocidad; los requisitos de 40 y 48 GB son estimaciones del loader, no resultados medidos.
- Con concurrencia superior a un usuario (`-np 1`) no hay datos de memoria ni de rendimiento; puede exceder los presupuestos indicados.
- El modelo base obtiene 37,5 en SimpleQA frente a 57,2 de su predecesor, lo que sugiere mayor debilidad en conocimiento factual preciso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/webmp3/Sakura-Hy4.1-flash-TQ-GGUF
- Runtime parcheado y pasos de compilación: https://huggingface.co/webmp3/Sakura-Hy4.1-flash-TQ-GGUF/tree/main/runtime
- Repositorio principal con la tabla de n-gramas y archivos estándar: https://huggingface.co/webmp3/Sakura-Hy4.1-flash-GGUF/tree/main
- Modelo base Tencent Hy4.1-flash: https://huggingface.co/tencent/Hy4.1-flash
