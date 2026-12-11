# xceptn/xceptn-Bilge-9B-base-GGUF

## Resumen

xceptn-Bilge-9B-base-GGUF es una cuantizacion comunitaria no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, el centro de investigacion en tecnologias de la informacion y comunicaciones del consejo cientifico y tecnologico de Turquia. El modelo original es un transformer decoder-only de 9.031.693.312 parametros (aproximadamente 9B) disenado como modelo base "Turkish-first": prioriza el turco sobre el ingles en su entrenamiento y tokenizacion. Esta version concreta ha sido convertida a formato GGUF y cuantizada a Q4_K_M por el usuario xceptn, sin ningun tipo de entrenamiento o fine-tuning adicional.

La relevancia de esta ficha radica en dos factores. Primero, Bilge representa el primer esfuerzo conocido de un organismo publico turco por publicar una familia de LLM con licencia propia (bilge-community-1.0) y tokenizador adaptado al turco. Segundo, la cuantizacion Q4_K_M reduce el peso de 5.5 GB, lo que permite ejecutar un modelo de 9B en GPUs de consumo como una RTX 4060 Laptop de 8 GB. No obstante, el modelo requiere una version de llama.cpp con soporte para el pre-tokenizador "bilge", que a fecha de publicacion de la model card no esta integrada en la rama principal.

Es importante subrayar que se trata de un modelo base, no de un modelo de chat: no sigue instrucciones ni dispone de plantilla de conversacion. Genera continuaciones de texto a partir de un prompt. Esta orientado principalmente al turco, con soporte secundario de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card cita pruebas con 8.192 tokens de contexto en llama-server, pero no confirma el maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4.89 bits por peso); el repo solo incluye este archivo |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, basada en Apache 2.0 con terminos adicionales de uso aceptable y politica de marca) |
| Formato de pesos | GGUF (archivo `xceptn-Bilge-9B-base-Q4_K_M.gguf`, 5.53 GB) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo original es un transformer decoder-only de aproximadamente 9B parametros, pero no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni innovaciones arquitectonicas especificas. El tokenizador es un aspecto destacable: Bilge emplea un patron de division de texto basado en el de Llama 3 pero eliminando el grupo de contracciones inglesas, de modo que los sufijos con apostrofo del turco permanecen unidos al token principal (por ejemplo, "Ankara'da" se divide en "Ankara" + "'da"). Esta decision refleja el enfoque "Turkish-first" del modelo y exige un pre-tokenizador propio (`tokenizer.ggml.pre = "bilge"`).

Respecto al entrenamiento, no se dispone del numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al ser un modelo base, es probable que no incluyera alineacion conversacional, pero este dato no esta confirmado en la informacion proporcionada. La cuantizacion Q4_K_M se realizo con `llama-quantize` a partir del GGUF en bf16, sin importance matrix, usando el conversor `convert_hf_to_gguf.py` de la PR #34397 de llama.cpp y transformers 5.27.0 (el tokenizer config requiere transformers 5 o superior). No hubo entrenamiento ni fine-tuning: las diferencias con el original son solo de formato, cuantizacion y los campos `general.name` / `general.description` del GGUF.

## Capacidades

- Generacion de texto por continuacion (text completion): el modelo completa un prompt dado, sin seguir instrucciones ni mantener estructura de chat.
- Razonamiento y conocimiento general en turco: al ser un modelo base entrenado con enfoque Turkish-first, su dominio principal es la generacion de texto coherente en turco.
- Generacion de codigo: la model card menciona pruebas del tokenizador con codigo Python, lo que sugiere capacidad de continuar codigo, aunque no se documentan benchmarks.
- Capacidades multilingues limitadas: turco como idioma principal e ingles como secundario.
- Tokenizacion adaptada al turco: manejo correcto de apostrofos y letras turcas (i con y sin punto), verificado contra el tokenizador original de Hugging Face en 7 cadenas de prueba.
- No soporta tool calling ni function calling de forma nativa (es un modelo base sin alineacion para ello).
- No soporta agentes ni razonamiento multi-paso estructurado.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de texto en turco para medios y editorial: el modelo puede completar parrafos, titulares o articulos a partir de un inicio de texto, aprovechando su entrenamiento Turkish-first y su tokenizador adaptado a las particularidades morfologicas del turco.
- Prototipado de aplicaciones de autocompletado: integrado en un editor o formulario, el modelo puede sugerir continuaciones de texto en turco con latencia baja (37.6 tokens/s en una RTX 4060 Laptop), adecuado para pruebas de concepto en local.
- Investigacion sobre tokenizacion y morfologia turca: util para estudiar como un tokenizador con patron Llama 3 modificado maneja sufijos y apostrofos, comparando salidas con el modelo original en bf16.
- Generacion de datos sinteticos en turco: un modelo base puede producir texto diverso para aumentar datasets de entrenamiento o evaluacion, siempre con revision humana posterior.
- Educacion e investigacion academica: permite a universidades sin acceso a GPUs de datacenter experimentar con un modelo de 9B en hardware de consumo (8 GB de VRAM), gracias a la cuantizacion Q4_K_M.
- Evaluacion de infraestructura llama.cpp: sirve como caso de prueba para el soporte del pre-tokenizador "bilge" en llama.cpp, util para desarrolladores que contribuyan a esa integracion.
- Traduccion asistida turco-ingles (experimental): aunque no es su funcion principal, la continuacion de texto bilingue puede emplearse en tareas de traduccion con prompts few-shot, con calidad limitada por ser un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta mediciones de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| VRAM (llama-server, todas las capas en GPU, contexto 8.192, KV cache f16, flash attention) | 6.3 GB |
| Generacion en RTX 4060 Laptop (8 GB) | 37.6 tokens/s |
| Procesamiento de prompt (1.642 tokens) | 1.584 tokens/s |
| Generacion solo CPU (8 hilos) | 6.1 tokens/s |

Medido con la build de llama.cpp PR #34397 (`e37320d22ea5`), CUDA 12.8 y driver 580.

## Requisitos de hardware

- VRAM estimada: 6.3 GB para el archivo Q4_K_M con contexto de 8.192 tokens, KV cache en f16 y flash attention activado.
- GPU recomendadas: RTX 4060 Laptop (8 GB) verificada; cualquier GPU con 8 GB o mas de VRAM deberia funcionar (RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores, con margen para el escritorio segun la model card.
- Opciones de despliegue: llama.cpp (obligatorio, build de la PR #34397 con soporte del pre-tokenizador "bilge"); llama-server con `/completion` o `/v1/completions`; CLI con `-no-cnv`. Ollama y LM Studio no lo cargan todavia.
- Latencia y throughput: 37.6 tokens/s en RTX 4060 Laptop; 6.1 tokens/s solo CPU con 8 hilos; procesamiento de prompt de 1.584 tokens/s en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de modelos comparables directos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de tamano similar, marcando como "no disponible" los datos que no se conocen:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| xceptn-Bilge-9B-base-GGUF | 9B | no disponible | tr, en | bilge-community-1.0 | GGUF Q4_K_M |
| BILGEM-AI/Bilge-9B-base (original) | 9B | no disponible | tr, en | bilge-community-1.0 | safetensors bf16 |
| Alternativas de tamano similar (p. ej. Gemma 2 9B, Llama 3.1 8B) | 8-9B | 8K-128K | multilingue | licencias propias | safetensors, GGUF |

La comparativa de rendimiento con esas alternativas no esta disponible porque no se han publicado benchmarks de Bilge-9B en la informacion proporcionada. La diferencia clave de Bilge frente a modelos multilingues genericos es su enfoque Turkish-first y su tokenizador adaptado al turco.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no tiene plantilla de chat y no debe usarse como asistente conversacional sin fine-tuning.
- Riesgo de alucinacion: como cualquier modelo base, puede afirmar hechos incorrectos; la model card recomienda verificar sus salidas.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse principalmente con datos en turco, puede reflejar sesgos culturales y linguisticos de ese corpus.
- Limitaciones de idioma: el rendimiento en idiomas distintos del turco y el ingles no esta garantizado.
- Restricciones de licencia: la licencia bilge-community-1.0 incorpora Apache 2.0 con terminos adicionales de uso aceptable y una politica de marca de TÜBİTAK Bilge; es necesario revisar el LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- Compatibilidad de despliegue: stock llama.cpp, Ollama y LM Studio rechazaran el archivo hasta que se integre la PR #34397; en produccion esto implica compilar una build especifica.
- Cuantizacion sin importance matrix: la Q4_K_M se genero sin imatrix, lo que puede degradar ligeramente la calidad frente a cuantizaciones con calibracion.
- Caracter no oficial: la cuantizacion no esta creada, probada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/xceptn/xceptn-Bilge-9B-base-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Pull request de llama.cpp con soporte del pre-tokenizador Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
