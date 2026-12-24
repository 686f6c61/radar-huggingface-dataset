# wallawalla47/Mistral-5-Nano-95B-A7B-Infernix

## Resumen

Mistral-5-Nano-95B-A7B-Infernix es un artefacto de cuantizacion y empaquetado del modelo Mistral 5 Nano (NemoChonk Nano 95B-A7B Preview) para el motor de inferencia Infernix, un runtime C++/CUDA creado por wallawalla47. El modelo base es un Mixture-of-Experts de 95 mil millones de parametros totales con unos 7 mil millones activos por token, desarrollado por Mistral AI, y esta version lo reempaqueta en dos ficheros propietarios del formato `.infernix` para ejecutarlo en una unica GPU RTX 5090 de 32 GB manteniendo los expertos en memoria del sistema.

La relevancia de esta ficha es practica: demuestra que un MoE de 95B puede servirse en hardware de consumo de gama alta (Blackwell, 32 GB de VRAM + 64 GB de RAM) con un stack de inferencia especializado que soporta contexto de hasta 1M tokens, vision por imagenes, decodificacion especulativa mediante capa MTP y KV cache en INT8. No obstante, es trabajo de aficionado, no revisado por Mistral, con licencia propia del autor y con requisitos de version de motor muy especificos.

El modelo se publica con etiquetas de generacion image-text-to-text (multimodal), razonamiento con etiquetas think y modo conversacional. Tiene 81 descargas y 1 like en el momento de la consulta, lo que refleja su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con vision encoder y capa MTP para decodificacion especulativa |
| Parametros totales | 95B (95 mil millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 262.144 tokens configurados por defecto; probado con prompts de hasta 1.039.413 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, publicado por Mistral); matrices densas en BF16 o INT8 (seleccionable en carga); KV cache INT8; drafter cuantizado adicionalmente |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Formato propietario `.infernix` (dos ficheros), con `config.json` auxiliar; safetensors solo para el gate y el adaptador LoRA |

## Arquitectura y entrenamiento

El modelo base, Mistralai/NemoChonk-Nano-95B-A7B-Preview, es un transformer de arquitectura Mixture-of-Experts con 95B parametros totales y aproximadamente 7B activos por token. Incluye un encoder de vision para entradas de imagen y una capa MTP (Multi-Token Prediction) que el motor Infernix utiliza como drafter para decodificacion especulativa; la verificacion completa la realiza el modelo grande, de modo que el drafting no altera el resultado (greedy o muestreado). Los expertos enrutados se conservan en los codigos y escalas MXFP4 originales de Mistral; las matrices densas se almacenan en BF16 y el motor decide la precision (BF16 o INT8) en tiempo de carga. Solo el drafter recibe una cuantizacion adicional, que afecta a la velocidad y no a la salida.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo RLHF o DPO: la model card solo indica que el artefacto es una conversion y empaquetado, no un entrenamiento nuevo, y que la propia conversion y la card se generaron con asistencia de IA (Claude Opus 5.5, segun el autor). El modelo dispone de niveles de esfuerzo de razonamiento (`low`, `high` por defecto y `max`) y aplica una temperatura de muestreo por defecto de 1.0, top-p 1.0 y min-p 0.005.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de contexto largo (hasta 1M tokens en pruebas).
- Razonamiento explicito en modo `low`, `high` y `max`, gestionado mediante etiquetas think.
- Capacidades multimodales de image-text-to-text: el paquete incluye el encoder de vision y se activa con la opcion `--vision`.
- Generacion de codigo y transformacion de texto a JSON (destaca en throughput segun la tabla del autor).
- Resumen de documentos extensos y explicaciones con trazas de razonamiento.
- Decodificacion especulativa MTP integrada y compatible con muestreo, sin perdida de calidad.
- Servidores compatibles con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Concurrencia configurable (`--max-concurrency` entre 1 y 8).
- Soporte experimental de Dynamic LoRA con gate de deteccion de refusals para ablacion condicional.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: al servirse mediante la API de Chat Completions compatible con OpenAI, el modelo puede gestionar conversaciones multi-turno con hasta 262K tokens de contexto, lo que permite adjuntar historiales largos y documentacion del cliente sin perder referencias.
- Generacion de codigo asistida en local: con un pico de 403 tok/s en generacion de codigo nuevo sobre una RTX 5090, el modelo es viable para autocompletado y generacion de bloques de codigo en un entorno de desarrollo individual sin depender de servicios en la nube.
- Extraccion estructurada a JSON: los 533 tok/s reportados en conversion de texto a JSON lo hacen adecuado para pipelines de ETL que normalizan documentos o emisiones hacia esquemas fijos.
- Resumen de documentos largos con vision: el encoder de vision y el contexto de 262K permiten resumir informes extensos con figuras o diagramas, aunque el rendimiento cae con el contexto.
- Razonamiento asequible con trazas: los niveles `low`/`high`/`max` permiten elegir el coste computacional en tareas de analisis, auditoria o explicaciones tecnicas donde se necesita ver el proceso de razonamiento.
- Despliegue de un MoE grande en un solo equipo de gama alta: sirve como referencia para demos internas de investigacion que requieran un modelo de 95B activando 7B, con un coste de hardware de una RTX 5090 y 64 GB de RAM en vez de un nodo multi-GPU.
- Ablacion condicional con adaptadores: el sistema Dynamic LoRA con gate de refusals permite evaluar el efecto de adaptadores de seguridad en investigacion de alineamiento, aunque el propio autor advierte de limitaciones del gate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

El autor si reporta mediciones de rendimiento de inferencia en RTX 5090 (PCIe Gen5 x8, Windows 11, KV INT8, una peticion):

| Metrica | Resultado |
|---|---|
| Primer token, prompt de 4.096 tokens | 1,54 s |
| Primer token, prompt de 16.384 tokens | 1,75 s |
| Primer token, prompt de 1.039.413 tokens | 6 min 51 s |
| Decode, texto a JSON (contexto 8K) | 533 tok/s |
| Decode, codigo nuevo | 403 tok/s |
| Decode, resumen | 360 tok/s |
| Decode, explicacion con thinking | 303 tok/s |

## Requisitos de hardware

- VRAM: una NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB) es el unico hardware validado; los expertos permanecen en RAM del sistema, por lo que la VRAM se usa para matrices densas, KV cache y buffers del motor.
- RAM: 46,1 GiB de memoria bloqueada en paginas para expertos y embeddings; minimo practico de 64 GB. Con menos RAM, el motor lee parte de los expertos desde disco, con penalizacion de velocidad.
- Disco: 62,9 GB en NVMe.
- GPU: solo se ha probado en RTX 5090. No hay datos sobre A100, H100, RTX 4090 u otras tarjetas.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con 64 GB de RAM; no hay informacion para GPUs de 24 GB o menos.
- Motores de despliegue: Infernix exclusivamente (build de GitHub `main` del 20 de diciembre de 2026 o posterior, o release de Windows posterior a `windows-2026.12.15`). No compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Sistema operativo: probado en Windows; Linux no verificado por el autor.
- Throughput: entre 303 y 533 tok/s en decode segun tarea (contexto 8K); latencia de primer token de 1,54 s para 4K.
- Servidor: CLI `infernix-serve.exe` con API compatible OpenAI y Anthropic; launcher grafico disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Formato | Motor | Licencia | Notas |
|---|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Infernix | 95B / 7B | 262K (probado 1M) | `.infernix` | Infernix | mistral-5-ecosystem-open-weight-license | Conversion de aficionado; 1 GPU 5090 |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | safetensors (modelo base) | no especificado | licencia Mistral 5 | Modelo original de Mistral, sin cuantizar por terceros |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA | adaptador LoRA sobre base | depende del base | safetensors (adaptador) | depende del base | depende | Adaptador sugerido por el autor para ablacion; no comparable en rendimiento bruto |

No se dispone de datos suficientes para comparar con alternativas de arquitectura o tamano similares (por ejemplo, otros MoE de 7B activos) porque no se ha proporcionado informacion de benchmarks ni de sus especificaciones.

## Limitaciones y advertencias

- El artefacto es trabajo de aficionado, generado con asistencia de IA, y no ha sido revisado por Mistral AI; puede contener imprecisiones o estar incompleto.
- La licencia `mistral-5-ecosystem-open-weight-license` debe consultarse antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Solo validado en RTX 5090 con Windows; no hay pruebas en Linux ni en otras GPUs.
- Requiere una version concreta de Infernix (build posterior a 20 de diciembre de 2026); versiones anteriores no soportan el modelo.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados no disponibles: no se puede assumir cobertura multilingue completa sin verificacion.
- La evaluacion del gate de Dynamic LoRA fallo aproximadamente la mitad de los prompts de desafio de XSTest, segun el propio autor.
- El adaptador de ablacion sugerido apunta a una cuantizacion distinta (EXL3 3.02bpw), por lo que su comportamiento con esta conversion puede diferir.
- Contexto muy largo (1M) ya requiere 6 min 51 s para el primer token, lo que invalida su uso interactivo en ese regimen.
- El modelo siempre razona (no hay modo sin trazas de pensamiento), lo que incrementa el coste por respuesta.
- No se han publicado datos de sesgo, seguridad ni evaluacion etica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Mistral-5-Nano-95B-A7B-Infernix
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor Infernix: https://github.com/Wallawalla47/Infernix
- Guia de Mistral 5 Nano en Infernix: https://github.com/Wallawalla47/Infernix/blob/main/docs/mistral5-nano.md
- Documentacion de Dynamic LoRA: https://github.com/Wallawalla47/Infernix/blob/d01979a7e143792b63ed996825db8ad0be472927/docs/lora.md#dynamic-lora
- Gate de ablacion v1: https://huggingface.co/wallawalla47/Mistral-5-Nano-95B-A7B-Infernix/resolve/main/ablation/gate-v1/gate.safetensors
- Adaptador de ablacion sugerido: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
