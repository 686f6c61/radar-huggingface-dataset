# VillanovaAI/Villanova2-15B-A3B-VL

## Resumen

Villanova2-15B-A3B-VL es un modelo vision-language de mezcla dispersa de expertos (MoE) desarrollado por Villanova.AI, construido sobre el modelo de lenguaje Villanova2-15B-A3B-Base y disenado para leer, comprender y transformar documentos en ingles, italiano, aleman, espanol y frances. El modelo combina un language model de 15.50B parametros totales (3.94B activos) con un codificador visual Qwen3.5 ViT de 0.306B parametros, lo que da un total de 15,829,953,984 parametros y 4,269,403,584 parametros activos por token.

El modelo resuelve tareas de document understanding y OCR multilingue en cinco idiomas europeos, con un enfoque declarado de "open weight & data": pesos bajo Apache 2.0 y datos de entrenamiento documentados fuente por fuente. Se entreno en 3 fases sobre 12,267,371 ejemplos y 7,360,035 imagenes unicas, acumulando 20.5B tokens, partiendo de un language model preentrenado desde cero sobre 4.7T tokens.

Su relevancia actual radica en la combinacion de arquitectura hibrida (solo 7 de sus 28 capas mantienen KV cache, las 21 restantes son capas recurrentes Gated DeltaNet de estado fijo), eficiencia de parametros activos y cobertura de cinco idiomas europeos con licencia permisiva, lo que lo hace atractivo para despliegues on-premise en entornos con requisitos de soberania de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language MoE hibrida: Qwen3.5-MoE (`Qwen3_5MoeForConditionalGeneration`) con 28 capas, 7 con KV cache y 21 Gated DeltaNet recurrentes; vision encoder Qwen3.5 ViT de 0.306B parametros |
| Parametros totales | 15,829,953,984 (15.83B) |
| Parametros activos | 4,269,403,584 (4.27B: 3.94B language model + 0.33B vision encoder y proyector) |
| Longitud de contexto | 32,768 tokens (valor indicado en el ejemplo de despliegue con vLLM: `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, italiano, aleman, espanol, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: el language model base es Villanova2-15B-A3B-Base (15.50B totales / 3.94B activos, preentrenado desde cero sobre 4.7T tokens); el codificador visual se inicializo desde Qwen3.5-4B (Apache 2.0); entradas texto e imagen, salida texto; tamano del repositorio 31.7 GB.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5-MoE en su variante vision-language (`Qwen3_5MoeForConditionalGeneration`). El language model es hibrido: de sus 28 capas, solo 7 almacenan KV cache y las otras 21 son capas recurrentes Gated DeltaNet con estado de tamano fijo, lo que reduce el coste de memoria en prompts largos y multipagina. La rama visual es un ViT de Qwen3.5 con 0.306B parametros inicializado desde Qwen3.5-4B. El procesador codifica cada imagen entre 2,304 y 3,328 tokens visuales (un token por cada 32x32 pixeles tras el merge 2x2; las imagenes pequenas se reescalan al alza).

El entrenamiento se estructuro en 3 fases sobre 12,267,371 ejemplos, 7,360,035 imagenes unicas y 20.5B tokens. No se detalla en la informacion disponible la composicion exacta del dataset ni si se aplico RLHF o DPO, aunque la model card declara "open weight & data" con los datos de entrenamiento documentados fuente por fuente. Todas las evaluaciones citadas usan decodificacion greedy (el valor por defecto de `generation_config.json`). Cuando no se proporciona mensaje de sistema, la chat template anade uno por defecto: "You are Villanova, a helpful AI assistant built by Villanova.AI."

## Capacidades

- Generacion de texto e interaccion conversacional multimodal (entrada texto e imagen, salida texto).
- Comprension de documentos y OCR en ingles, italiano, aleman, espanol y frances.
- Extraccion estructurada de informacion (por ejemplo, conversion de facturas a JSON).
- Razonamiento visual sobre imagenes con hasta 3,328 tokens visuales por imagen.
- Procesamiento de prompts largos y multipagina con coste de memoria reducido gracias a la arquitectura hibrida recurrente.
- Integracion con tool calling y agentes: no se documenta explicitamente en la informacion disponible.
- Modo de razonamiento extendido o thinking mode: no se documenta en la informacion disponible.
- Capacidades de audio: no se documenta en la informacion disponible.

## Casos de uso

- Procesamiento de facturas y documentos administrativos: extraccion de numero, fecha y total en JSON en los cinco idiomas soportados, como ilustra el ejemplo de quick start de la model card, util para automatizar la contabilidad en pymes europeas.
- Digitalizacion de archivos historicos europeos: el soporte simultaneo de ingles, italiano, aleman, espanol y frances permite abordar colecciones multilingues con un unico modelo, reduciendo la complejidad de pipelines de OCR.
- Gestion documental on-premise para el sector publico y legal: la licencia Apache 2.0 y los pesos abiertos permiten desplegar el modelo en infraestructura propia cumpliendo requisitos de soberania de datos, en linea con el enfoque "Built in EU, for EU".
- Chat asistencial sobre documentos escaneados: atencion al cliente automatizada que interpreta capturas o documentos enviados por el usuario y responde en su idioma nativo en conversaciones multiturno.
- Extraccion de informacion de formularios y tickets: con 2,304 a 3,328 tokens visuales por imagen, el modelo puede procesar documentos densos con tablas y campos estructurados.
- Analisis de documentos multipagina: la arquitectura hibrida (21 capas recurrentes Gated DeltaNet sin KV cache) abarata el procesamiento de prompts largos, adecuado para informes extensos con muchas paginas.
- Clasificacion y transcripcion de correspondencia empresarial: procesamiento de cartas o emails escaneados en distintos idiomas europeos con salida de texto estructurado.

## Benchmarks y rendimiento

La model card cita un resultado: MDU-18 (benchmark de document understanding) con 67.0. No se han publicado en la informacion disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, ni tablas comparativas con modelos similares.

| Benchmark | Resultado |
|---|---|
| MDU-18 | 67.0 |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 31.7 GB en pesos (tamano del repo) mas overhead de activaciones; con 4.27B parametros activos, el coste por token de calculo es inferior a un modelo denso de 15.8B, pero los pesos completos del MoE deben residir en memoria.
- GPU recomendadas: H100, A100 80GB u otras GPUs con 40-80 GB de VRAM para ejecucion sin cuantizar.
- GPU de consumo: el tamano de 15.83B parametros requiere cuantizacion para caber en GPUs de 24 GB (por ejemplo, RTX 4090 o RTX 3090); no se publican formatos de cuantizacion (GGUF, AWQ, GPTQ) en la informacion disponible, por lo que la disponibilidad practica para consumer GPU no esta confirmada.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`) y vLLM 0.32 (comando `vllm serve` documentado con `--max-model-len 32768` y `--limit-mm-per-prompt '{"image": 8}'`). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

Advertencia critica y relevante para despliegue: la model card advierte de que, desde transformers 5.18, `AutoTokenizer` y `AutoProcessor` ignoran el `tokenizer.json` incluido para el tipo `qwen3_5_moe` y construyen un tokenizer distinto (`Qwen3_5Tokenizer`), lo que degrada la calidad de forma silenciosa; vLLM se ve afectado igualmente. La solucion documentada es usar transformers 5.17, o bien transformers 5.19/5.20 y vLLM cargando el tokenizer desde la subcarpeta `tokenizer_plain/` del repositorio. transformers 4.x no soporta la arquitectura Qwen3.5-MoE.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | MDU-18 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Villanova2-15B-A3B-VL | 15.83B totales / 4.27B activos | 32,768 | 67.0 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Advertencia de tokenizer: con transformers >= 5.18 la carga por defecto del tokenizer degrada la calidad del modelo de forma silenciosa (los numeros se dividen digito a digito y cambian los espacios). Es imprescindible usar transformers 5.17 o cargar el tokenizer desde `tokenizer_plain/`.
- transformers 4.x no es compatible con la arquitectura Qwen3.5-MoE.
- La model card indica cinco idiomas (EN, IT, DE, ES, FR), pero los metadatos del Hub no listan idiomas; el soporte fuera de esos cinco idiomas no esta garantizado. Los tags del Hub mencionan `es` y el campo de idiomas de metadatos dice "no disponibles".
- Riesgo de alucinacion en OCR y extraccion de informacion: no se han publicado tasas de error por idioma o tipo de documento en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 en pesos; los datos de entrenamiento estan documentados fuente por fuente y cada dataset tiene sus propios terminos, que deben respetarse en caso de reentrenamiento o redistribucion.
- El procesador reescala imagenes pequenas y codifica cada imagen entre 2,304 y 3,328 tokens visuales, lo que implica un coste de contexto importante al procesar muchas imagenes por prompt (maximo documentado de 8 imagenes por prompt con `--limit-mm-per-prompt`).
- Condicionamiento de la evaluacion: todos los resultados citados usan decodificacion greedy; resultados con sampling pueden variar.
- Popularidad limitada hasta la fecha: 29 descargas y 14 likes en el momento de la consulta, lo que dificulta validar el modelo de forma independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
- Vision encoder de referencia: https://huggingface.co/Qwen/Qwen3.5-4B
- Technical report: https://arxiv.org/abs/2612.35911
- Papers adicionales referenciados en tags: https://arxiv.org/abs/2610.22086 y https://arxiv.org/abs/2604.18347
- Issue de transformers sobre el tokenizer: https://github.com/huggingface/transformers/issues/49578
- Pull request de correccion: https://github.com/huggingface/transformers/pull/49579
- Logo del autor: https://huggingface.co/spaces/VillanovaAI/README/resolve/main/Logo_VILLANOVA_colore.svg
