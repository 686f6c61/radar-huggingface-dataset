# shbeebAI/shbeeb-600m-chat

## Resumen

Shbeeb 600M Chat v1 es un modelo de lenguaje conversacional de aproximadamente 596 millones de parámetros, entrenado desde cero por el proyecto Shbeeb. Sigue un diseño de tipo Llama (decoder transformer) y está pensado como modelo ligero para ejecución en dispositivo (on-device), sirviendo como motor gratuito de la aplicación Shbeeb AI y como primer modelo de inferencia previsto para Shbeeb Coin.

El modelo se ha entrenado en una GPU en la nube alquilada, no mediante la red de minería de Shbeeb Coin. Emplea FineWeb-Edu (muestra sample-10BT) para el preentrenamiento y conversaciones de smoltalk, junto con lecciones breves generadas por gpt-oss-20b, para el ajuste conversacional. Su ventana de contexto es reducida (1.024 tokens) y solo soporta inglés.

Es relevante por su tamaño compacto y su licencia MIT, que permiten desplegarlo en hardware muy modesto mediante GGUF y llama.cpp. No obstante, se trata de un modelo pequeño con capacidades limitadas: no soporta uso de herramientas y presenta riesgo de alucinación, incluida la invención de datos sobre sí mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Llama: 20 capas, anchura 1536, 16 cabezas de atencion con 8 cabezas clave/valor (grouped-query), feed-forward SwiGLU de 4096, RMSNorm, RoPE |
| Parametros totales | 596.307.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | q8_0 (8 bits, recomendada) y bf16 (precision completa) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (q8_0 y bf16) |
| Tokenizer | BPE de GPT-2 mas tokens de chat (vocabulario 50.260) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de estilo Llama con 20 capas, anchura de 1.536, 16 cabezas de atencion y 8 cabezas clave/valor (atencion grouped-query), feed-forward SwiGLU de dimension 4.096, normalizacion RMSNorm y embeddings posicionales rotatorios (RoPE). El tokenizer parte del BPE de GPT-2 y anade tokens especificos de chat, con un vocabulario de 50.260 entradas.

El preentrenamiento consistio en 70.000 pasos sobre la muestra sample-10BT de FineWeb-Edu (licencia ODC-By). El ajuste conversacional se realizo con conversaciones de smoltalk (Apache-2.0) mas lecciones breves escritas por gpt-oss-20b (Apache-2.0). No se documenta el uso de RLHF ni DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El entrenamiento se llevo a cabo en una GPU en la nube alquilada.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas simples.
- Dialogo de un solo turno o multi-turno dentro de una ventana de 1.024 tokens.
- No soporta tool calling ni function calling (la model card indica "plain chat, no tool use").
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- El formato de chat esta integrado en el propio archivo GGUF.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede integrarse en aplicaciones moviles o de escritorio para respuestas basicas de chat sin conexion, gracias a su tamano reducido y su ejecucion en llama.cpp.
- Prototipado rapido de interfaces de chat: util para desarrolladores que necesitan un modelo ligero con licencia MIT para validar flujos de conversacion antes de migrar a modelos mayores.
- Educacion y demostraciones: sirve para ilustrar el funcionamiento de un LLM entrenado desde cero en charlas, cursos o entornos academicos con hardware limitado.
- Pruebas de infraestructura de inferencia: su tamano permite validar pipelines con llama.cpp o llama-server en equipos modestos antes de desplegar modelos de mayor escala.
- Aplicaciones de bajo consumo en portatiles: con unos 60 tokens por segundo en un Apple M4, es adecuado para tareas de generacion de texto breve en entornos con recursos restringidos.
- Base para ajuste fino experimental: al estar entrenado desde cero y con licencia MIT, puede servir como punto de partida para experimentos de fine-tuning en dominios concretos de habla inglesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6-0,7 GB con cuantizacion q8_0 (archivo de 636 MB) y unos 1,2 GB en bf16 (archivo de 1,19 GB).
- Cabe en GPU de consumo: cualquier GPU con 2 GB o mas de memoria puede ejecutarlo; tambien funciona en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU moderna de consumo es suficiente.
- Despliegue: llama.cpp mediante llama-server (comando indicado en la model card: `llama-server -m shbeeb-600m-q8_0.gguf -c 1024 --jinja`). No se documentan opciones con vLLM, TGI u Ollama.
- Rendimiento: aproximadamente 60 tokens por segundo en un portatil Apple M4 (dato de la model card). No hay datos de latencia ni throughput para otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, modelos de tamano similar de la familia Llama o SmolLM podrian ser alternativas, pero no se aportan datos comparativos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shbeeb 600M Chat v1 | 596 M | 1.024 | MIT | GGUF en Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeno: se esperan respuestas simples y errores; es necesario verificar los hechos que genere.
- Riesgo de alucinacion, incluida la invencion de informacion sobre si mismo (puede inventarse un nombre si se le pregunta).
- Ventana de contexto muy reducida (1.024 tokens), lo que limita conversaciones largas y documentos extensos.
- Solo soporta ingles; no hay capacidades multilingues.
- No soporta tool calling ni uso de agentes.
- No se documentan sesgos conocidos, pero al entrenarse con FineWeb-Edu y smoltalk puede heredar sesgos de esos corpus.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento citados (ODC-By y Apache-2.0).
- Proyecto con cero descargas y cero likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/shbeebAI/shbeeb-600m-chat
- Shbeeb Coin: https://shbeebcoin.com
- Codigo: https://github.com/shbeebsloan-cyber/shbeeb-chain
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
