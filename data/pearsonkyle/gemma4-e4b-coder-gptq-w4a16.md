# pearsonkyle/gemma4-e4b-coder-gptq-w4a16

## Resumen

`pearsonkyle/gemma4-e4b-coder-gptq-w4a16` es una version cuantizada a 4 bits (GPTQ, esquema W4A16) del modelo `gemma4-e4b-coder`, un fine-tune de Gemma 4 E4B de Google orientado a agentes que invocan herramientas a traves del Model Context Protocol (MCP). El autor, pearsonkyle, publica esta build v8 como alternativa de menor huella de memoria: los pesos pasan de 16 bits a 4 bits, reduciendo la descarga de 14,9 GiB a 9,6 GiB.

El modelo resuelve el problema de desplegar un agente de codigo y tool calling con requisitos de VRAM moderados, manteniendo el rendimiento del modelo en precision completa en las pruebas de aplicacion reportadas por el autor. Es relevante ahora porque el ecosistema MCP y los flujos agenticos exigen modelos capaces de encadenar llamadas a herramientas con pocas repeticiones, y esta build se sirve directamente con vLLM sin pasos de conversion adicionales.

La cuantizacion se realizo con `llm-compressor` y el formato `compressed-tensors`, con soporte de speculative decoding (MTP) y un drafter pendiente de publicacion para esta version v8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles de capas y atencion no disponibles |
| Parametros totales | no disponible (el autor no publica el recuento; el tamano del repo es de 20,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de despliegue con `--max-model-len 131072`) |
| Tipos de cuantizacion | GPTQ W4A16 (int4, 4-bit, pesos de 4 bits con activaciones de 16 bits); build GGUF separada para llama.cpp |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Gemma 4 E4B de Google, especializado en agentes que llaman a herramientas sobre MCP. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta build es la cuantizacion GPTQ W4A16 realizada con `llm-compressor`, que comprime los pesos de 16 a 4 bits manteniendo las activaciones en 16 bits. El autor reporta que el rendimiento en pruebas de aplicacion se mantiene a nivel de la version en precision completa. Ademas, el modelo soporta speculative decoding mediante MTP (multi-token prediction): un drafter pequeno propone varios tokens que el modelo principal confirma en paralelo, sin cambiar la salida. Para esta release v8 no se incluye drafter propio (el de v5 se retiro por estar entrenado contra pesos v5); hasta que se publique uno para v8, puede usarse el `gemma-4-E4B-it-assistant` de Google.

El modelo puede emitir un paso de razonamiento privado antes de responder, mediante etiquetas think, y el despliegue con vLLM habilita `--reasoning-parser gemma4` para gestionarlo.

## Capacidades

- Generacion de texto conversacional y de codigo, con enfasis en coding harnesses y flujos agenticos.
- Tool calling y function calling nativos, con parser especifico `gemma4` y plugin de argumentos tipados (`gemma4_typed_args.py`).
- Soporte de agentes y razonamiento multi-paso, orientado a reducir llamadas repetidas a herramientas.
- Integracion con Model Context Protocol (MCP) para invocar herramientas en vivo.
- Modo de razonamiento privado mediante etiquetas think, con parser dedicado en vLLM.
- Soporte de speculative decoding (MTP) para acelerar la generacion.
- Capacidad multimodal declarada en los tags (`image-text-to-text`), aunque la model card se centra en texto y tool use.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Agentes de codigo con MCP: el modelo puede actuar como cerebro de un agente que invoca herramientas de edicion, ejecucion y busqueda via MCP, con parser de tool calls integrado en vLLM y un contexto de 131.072 tokens para mantener el estado de la sesion.
- Asistentes de desarrollo integrados en IDE: con function calling nativo y argumentos tipados, puede generar y aplicar parches, consultar documentacion o ejecutar tests desde el editor.
- Automatizacion de pipelines CI/CD: el modelo puede interpretar errores de build, proponer correcciones y llamar a herramientas de despliegue, beneficiandose de la reduccion de llamadas repetidas que el autor destaca en su fine-tune.
- Orquestacion de herramientas en produccion con vLLM: al cargarse directamente con `vllm serve` y `--enable-auto-tool-choice`, encaja en infraestructura existente de serving sin conversion de pesos.
- Despliegue en GPU de gama media: con 9,6 GiB de pesos en 4 bits, es viable en tarjetas consumer de 12-16 GB para prototipado de agentes y pruebas de integracion MCP.
- Evaluacion de agentes sobre MCP: util como modelo de referencia para comparar el efecto de la cuantizacion frente a la version en precision completa en tareas de aplicacion (el autor reporta resultados casi identicos en Deck Doctor MCP y Exoplanet Science Lab MCP).
- Generacion de codigo asistida con contexto largo: la ventana de 131.072 tokens permite incluir repositorios o ficheros extensos en el prompt para tareas de refactorizacion o revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta resultados de pruebas de aplicacion propias:

| Prueba | Esta build (W4A16) | Precision completa |
|---|---|---|
| Deck Doctor MCP, llamada unica | 0,943 | 0,939 |
| Exoplanet Science Lab MCP (thinking off) | 0,684 | 0,700 |

El autor indica que los tests de coding y del benchmark de bucle no se midieron en esta build para v8.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 4 bits ocupan 9,6 GiB; con cache KV en `fp8_e4m3` y contexto largo, el consumo total depende de la longitud de contexto configurada (hasta 131.072 tokens).
- GPU recomendadas: no disponibles de forma explicita en la informacion; por tamano de pesos, encaja en GPU con 16 GB o mas de VRAM.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores (por ejemplo, RTX 4080/4090) para contextos moderados; en 12 GB solo con contextos reducidos.
- Opciones de despliegue: vLLM (soportado directamente, version recomendada `vllm==0.31.0` con `transformers==5.17.0`); para llama.cpp existe una build GGUF separada (`pearsonkyle/gemma4-e4b-coder-gguf`).
- Latencia y throughput estimados: no disponibles; el autor menciona que el speculative decoding con drafter (pendiente para v8) reduce la latencia sin cambiar la salida.
- Parametros de muestreo recomendados: temperature 0.6, top_k 64, top_p 0.95, sin penalizacion de repeticion (valores por defecto en `generation_config.json`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-e4b-coder-gptq-w4a16 (este) | no disponible | 131.072 | GPTQ W4A16 (4 bits) | Gemma | Hugging Face, vLLM directo |
| pearsonkyle/gemma4-e4b-coder (base, precision completa) | no disponible | no disponible | 16 bits | Gemma | Hugging Face |
| pearsonkyle/gemma4-e4b-coder-gguf | no disponible | no disponible | GGUF | Gemma | Hugging Face, llama.cpp |
| gemma-4-E4B-it-assistant (drafter de Google) | no disponible | no disponible | no disponible | Gemma | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un fine-tune de Gemma 4, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; en tareas de tool calling, una llamada mal formada puede fallar aunque el parser tipado reduce el riesgo.
- Limitaciones de idioma: solo ingles (`language: en`); el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: licencia Gemma de Google, con terminos de uso y politica de uso prohibido que deben revisarse antes de uso comercial.
- Caveats para produccion: la cuantizacion W4A16 puede degradar tareas no medidas (coding y loop benchmark no se evaluaron en v8); el drafter para speculative decoding no esta incluido en esta release; el modelo tiene un uso muy bajo en Hugging Face (28 descargas, 0 likes), por lo que la validacion comunitaria es escasa.
- El recuento de parametros no esta verificado por el autor y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gptq-w4a16
- Modelo base (precision completa): https://huggingface.co/pearsonkyle/gemma4-e4b-coder
- Build GGUF para llama.cpp: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gguf
- Drafter de Google Gemma 4 E4B: `gemma-4-E4B-it-assistant` (referenciado en la model card, sin URL directa en la informacion disponible)
