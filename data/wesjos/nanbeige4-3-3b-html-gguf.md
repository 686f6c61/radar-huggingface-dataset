# wesjos/Nanbeige4.3-3B-HTML-GGUF

## Resumen

Nanbeige4.3-3B-HTML-GGUF es una cuantizacion Q4_K_M en formato GGUF del fine-tune *Nanbeige4.3-3B-HTML* (nombre interno de entrenamiento *Mario-HTML*), publicado por el usuario wesjos. Se trata de un ajuste supervisado (SFT) sobre el modelo base Nanbeige/Nanbeige4.3-3B, un transformer con mecanismo de capas repetidas (looped transformer) de aproximadamente 4.170 millones de parametros. La particularidad del modelo es que genera respuestas como tarjetas HTML estructuradas en lugar de Markdown, usando un vocabulario de componentes fijo (`<div class="ai-view">` con clases como `.card`, `.callout`, `.stepper`, `.metric-group`, `.badge` y `.code-block`).

El modelo incorpora un modo de razonamiento (chain of thought en ingles) activado por defecto, que se emite por un canal separado (`reasoning_content`) respecto a la respuesta visible. Esta separacion permite que un cliente compatible con la API de OpenAI consuma el razonamiento y el HTML final de forma independiente. El ajuste se realizo mediante LoRA con rango 64 y alpha 128, fusionado en el modelo base antes de la cuantizacion.

La relevancia de este modelo es acotada y muy especifica: no compite en benchmarks generales de razonamiento o codigo, sino que resuelve un problema de formato de salida para interfaces conversacionales que quieren renderizar respuestas enriquecidas sin post-procesado. Su licencia Apache-2.0 y su tamano contenido (2,6 GB en el repositorio) lo hacen desplegable en hardware modesto, aunque su utilidad practica depende de disponer de un renderizador HTML/CSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (looped transformer) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens segun metadatos del GGUF |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (Q4_K_M, 2.452 MiB, 4,93 BPW, 201 tensores) |
| Capas / hidden / vocabulario | 22 / 3.072 / 166.144 |
| Tokenizer y chat template | Embebidos en los metadatos del GGUF |
| Fine-tuning | SFT sobre wesjos/mario-html-sft, LoRA r=64, alpha=128 (fusionado) |
| Parametros de generacion por defecto | temp 0.6 / top_p 0.95 / top_k 20 |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas repetidas (looped transformer), en la que un bloque de capas se reutiliza varias veces a lo largo del calculo. El GGUF declara 22 capas, una dimension oculta de 3.072 y un vocabulario de 166.144 tokens. Sobre este base se aplico un ajuste supervisado (SFT) con el dataset wesjos/mario-html-sft, orientado a que el modelo aprenda a emitir el arbol de componentes HTML de las tarjetas, con un vocabulario de clases cerrado y fijo por entrenamiento.

El ajuste se realizo mediante LoRA con rango 64 y alpha 128, cuyos pesos se fusionaron en el modelo base antes de la cuantizacion a Q4_K_M. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modo de razonamiento (chain of thought en ingles) esta activado por defecto y que se emite por un canal separado, lo que constituye la innovacion tecnica mas destacable del paquete junto con el formato de salida HTML estructurado.

## Capacidades

- Generacion de texto conversacional con salida en formato de tarjetas HTML estructuradas, usando un vocabulario fijo de componentes (`.card`, `.callout`, `.stepper`, `.metric-group`, `.badge`, `.code-block`).
- Razonamiento en modo chain of thought en ingles, emitido por un canal `reasoning_content` separado de la respuesta visible.
- Composicion de desgloses visuales para matematicas: pasos numerados, grupos de metricas y bloques de codigo dentro de la tarjeta.
- Generacion de tarjetas de estado o pequenos dialogos con estructura de dos columnas, chips de estado y callouts de cierre.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo emite CoT pero no se detalla comportamiento agentico.
- Capacidades multilingues limitadas a ingles y chino; el vocabulario de tarjetas esta fijado en entrenamiento.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Interfaces conversacionales con respuestas enriquecidas: el modelo genera directamente tarjetas HTML que un frontend puede renderizar con una hoja de estilos propia, evitando el post-procesado de Markdown a HTML. Es adecuado cuando se controla el renderizador y se quiere una salida visual consistente.
- Desgloses matematicos paso a paso: para consultas como calculos con varios operandos, el modelo produce un `.stepper` con los pasos y un `.metric-group` con los valores intermedios, util en asistentes educativos o de calculo.
- Paneles de estado en asistentes personales: ante saludos o preguntas de estado, genera tarjetas con chips y callouts, apropiado para dashboards conversacionales o widgets de bienvenida.
- Documentacion tecnica con bloques de codigo: la clase `.code-block` permite incrustar fragmentos de codigo formateados dentro de la respuesta, util en asistentes de soporte a desarrolladores que ya renderizan HTML.
- Prototipado rapido de UI conversacional: el paquete incluye una WebUI (FastAPI + HTML de un solo archivo) con streaming SSE y separacion de pensamiento y contenido, lo que permite montar una demo funcional en local sin desarrollo adicional.
- Despliegue en hardware modesto: con 2.452 MiB en Q4_K_M y 22 capas, el modelo puede servirse en una unica GPU de consumo o incluso en CPU, adecuado para entornos de desarrollo, demos y pruebas de concepto.
- Integracion via API compatible con OpenAI: el servidor llama-server expone `/v1/chat/completions`, de modo que el modelo puede insertarse en pipelines existentes que ya consumen esa interfaz, separando `content` (HTML) y `reasoning_content` (CoT).

## Benchmarks y rendimiento

La model card solo reporta entropia cruzada (cross-entropy) sobre un split supervisado de 51 filas, medida sobre el modelo fusionado sin cuantizar:

| Modelo | Entropia cruzada |
|---|---|
| Base Nanbeige4.3-3B | 0,757 |
| Este fine-tune | 0,444 |
| Este fine-tune, forma think / forma directa | 0,378 / 0,350 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de latencia que aparecen en las capturas de la model card (4,46 s, 137 tok/s, 611 tokens) corresponden a una ejecucion concreta en la WebUI y no constituyen una medicion sistematica de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3 GB para el archivo Q4_K_M (2.452 MiB) mas el overhead de contexto; con contexto largo la KV cache crece de forma significativa.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; una RTX 3060, RTX 4060 o RTX 4090 son suficientes. En entornos de servidor, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado con `--jinja`, `-ngl 99`, `-fa on` y `--reasoning-format deepseek`), y cualquier runtime compatible con GGUF. La WebUI incluida usa FastAPI y SSE.
- Latencia y throughput estimados: no disponibles de forma sistematica; la unica referencia es la captura de la model card (137 tok/s en una ejecucion concreta, hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-HTML-GGUF | 4.170 M | 524.288 (metadatos GGUF) | Tarjetas HTML + CoT separado | Apache-2.0 | Hugging Face (GGUF) |
| Nanbeige4.3-3B (base) | 4.170 M | no disponible | Texto plano / Markdown | Apache-2.0 | ModelScope, Hugging Face |
| Modelos chat de ~3B en GGUF (familia generica) | ~3.000-4.000 M | variable | Markdown | variable | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de datos de benchmarks comparables en la informacion proporcionada. Frente al modelo base, la diferencia principal es el formato de salida y el modo de razonamiento separado, no una mejora medible en capacidades generales. Frente a otros modelos chat de ~3B en GGUF, la ventaja es la salida HTML estructurada y la desventaja es el soporte idiomatico restringido a ingles y chino.

## Limitaciones y advertencias

- La salida es HTML: sin un renderizador HTML/CSS el usuario vera el marcado en crudo, no una tarjeta. La model card lo advierte explicitamente.
- La cuantizacion Q4_K_M es algo mas lossy que el modelo fusionado en fp16 sobre el que se midieron las cifras de entropia cruzada, por lo que el rendimiento real puede diferir.
- El vocabulario de componentes de tarjeta esta fijado por entrenamiento; el modelo no inventara de forma fiable tipos de componente nuevos fuera de los aprendidos.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano ni de otras lenguas.
- No esta sometido a ajuste de seguridad (safety tuning); debe tratarse como cualquier derivado de un modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un fine-tune de formato sobre un base de 3B, la fiabilidad factica es la del modelo base.
- El contexto declarado en metadatos (524.288 tokens) es muy superior al que se usa en la practica; el comando de ejemplo limita a 16.384 tokens y la KV cache a esa longitud condiciona la VRAM.
- El nombre del archivo GGUF conserva el codename interno (`Mario-HTML`); es el mismo peso, sin recuantizar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML-GGUF
- Modelo base (ModelScope): https://modelscope.cn/models/Nanbeige/Nanbeige4.3-3B
- Dataset de SFT: wesjos/mario-html-sft (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Repositorio del modelo base en Hugging Face: Nanbeige/Nanbeige4.3-3B (referenciado como `base_model`, sin URL directa en la informacion proporcionada)
