# roman220220/granite-4.2-3b-gptq-mlx-jang-small

## Resumen

Granite 4.2 3B es un modelo de lenguaje pequeno de IBM disenado para generacion de texto con soporte opcional de modo de razonamiento (etiquetas think) y llamadas a herramientas. Esta ficha cubre la conversion cuantizada a MLX realizada por roman220220 (IPSupport LLC), que reduce los pesos originales en BF16 (7,3 GB) a un repositorio de 2,6 GB mediante GPTQ mixto: 6 bits en atencion, 5 bits en MLP, embeddings a 4 bits y matriz de salida a 6 bits.

La conversion mantiene la licencia Apache 2.0 del modelo base y esta pensada para ejecucion local en Apple Silicon mediante mlx-lm. Segun las mediciones del autor, la perplejidad sobre wikitext-2 empeora solo un 2,3 % respecto al BF16, y en codigo Python la perplejidad incluso mejora ligeramente (-0,2 %), con un 92-96 % de coincidencia en el token superior.

Su relevancia practica es que permite ejecutar un modelo de 3B parametros con 128K tokens de contexto y 12 idiomas soportados en equipos con memoria unificada modesta, con una perdida de calidad medible y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 3B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GPTQ mixto: 6 bits atencion, 5 bits MLP, 4 bits embeddings, 6 bits matriz de salida; grupo de 64; escalas y sesgos en BF16 |
| Idiomas soportados | 12: en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-4.2-3b, un modelo de texto de 3B parametros con modo de pensamiento opcional, soporte de llamadas a herramientas y 128K tokens de contexto. La informacion disponible no detalla la arquitectura interna, la composicion del dataset de entrenamiento ni si se aplico RLHF o DPO; esos datos corresponden al modelo base de IBM y no aparecen en la model card de esta conversion.

La innovacion de esta version es el proceso de cuantizacion. Se aplica GPTQ con 6 bits para atencion y 5 bits para MLP, grupo de 64. Los embeddings se redondean directamente a 4 bits y la matriz de salida a 6 bits. Las escalas y sesgos se redondean a BF16 antes de elegir los codigos, de modo que GPTQ corrige tambien ese redondeo. El calibrado usa 384 secuencias de 512 tokens: un cuarto de wikitext-2, un cuarto de codigo Python y la mitad de prompts y respuestas humanas del dataset Aya en ingles, ruso, chino, japones y cinco idiomas europeos, en el formato de chat del modelo. El pipeline utilizado es quant-ternary (github.com/rromenskyi/quant-ternary). El autor indica que el redondeo directo a 6 bits en atencion y 4 bits en MLP es mucho peor (KL 0,17 / 0,07 / 0,13 frente a 0,0331 / 0,0149 / 0,0203).

## Capacidades

- Generacion de texto conversacional en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable con el parametro chat_template_kwargs enable_thinking.
- Llamadas a herramientas (tool use), verificadas con mlx-lm 0.32.2.
- Resolucion de tareas de codigo, aritmetica, SQL, generacion y validacion de JSON y resumenes, segun las pruebas cualitativas del autor.
- Diagnostico de logs.
- Contexto de hasta 128K tokens para conversaciones largas y documentos extensos.
- Inferencia local en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera y revisa codigo Python y SQL, y puede ejecutarse con mlx-lm.server exponiendo una API compatible con OpenAI para integrarse en editores o scripts de desarrollo.
- Atencion al cliente multilingue: con 12 idiomas y 128K de contexto puede mantener conversaciones multi-turno largas y consultar historial extenso sin truncar.
- Agentes con llamadas a herramientas: el soporte de tool calling permite conectar el modelo a funciones externas (consultas a bases de datos, APIs) en flujos de varios pasos ejecutados en local.
- Procesamiento de documentos largos: resumen y extraccion de datos de contratos, informes o logs de hasta 128K tokens, sin enviar datos a la nube.
- Generacion y validacion de JSON estructurado: util en pipelines de extraccion de informacion donde se requiere salida parseable.
- Diagnostico de logs y errores en sistemas: el modelo puede recibir un log y proponer causas, como se comprobo en las pruebas cualitativas del autor.
- Prototipado de bajo coste en investigacion: al ocupar 2,6 GB en disco y ejecutarse en memoria unificada, permite experimentar con cuantizacion agresiva y medir degradacion de calidad.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad y divergencia KL frente al modelo BF16 en el mismo codigo MLX, con 20 secuencias de 512 tokens por conjunto:

| Conjunto | PPL BF16 | PPL esta build | KL | Mismo token superior |
|---|---|---|---|---|
| wikitext-2 | 13,442 | 13,756 (+2,3 %) | 0,0331 | 92,3 % |
| codigo Python | 3,919 | 3,911 (-0,2 %) | 0,0149 | 96,3 % |
| seis idiomas (WMT24++) | 10,331 | 10,485 (+1,5 %) | 0,0203 | 93,3 % |

Ademas, mlx-lm se comparo con el codigo de Transformers sobre los pesos BF16 con 4096 tokens en fp32, obteniendo una KL media de 6e-5. El autor indica explicitamente que estas pruebas son una comprobacion rapida y no un benchmark, y que la velocidad en Mac no se ha medido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 2,6 GB para esta build de 6/5 bits; 3,3 GB para la variante mas grande granite-4.2-3b-gptq-mlx-jang; 7,3 GB para los pesos BF16.
- VRAM o memoria unificada: el autor no indica cifras de VRAM. El diseno apunta a Apple Silicon con memoria unificada, donde la libreria MLX reseva la memoria de los tensores mas el overhead del runtime.
- GPU recomendadas: no disponible para CUDA; esta build usa MLX y por tanto esta orientada a Apple Silicon (M1 y posteriores). El autor no especifica modelos concretos de chip ni de memoria.
- Opciones de despliegue: mlx-lm con mlx_lm.server (verificado con 0.32.2), que expone una API compatible con OpenAI. Existe una version GGUF del mismo autor (granite-4.2-3b-GGUF-jang-imatrix) para llama.cpp.
- Parametros de muestreo recomendados: --temp 1.0 --top-p 0.95 --top-k 40 --min-p 0.05. El autor advierte que sin top-k y min-p pueden aparecer palabras y simbolos espurios, sobre todo en idiomas debiles del modelo.
- Latencia y throughput: no medidos segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-gptq-mlx-jang-small (esta build) | 3B | 128K | MLX safetensors, 2,6 GB | Apache 2.0 | 6 bits atencion, 5 bits MLP |
| granite-4.2-3b-gptq-mlx-jang | 3B | 128K | MLX safetensors, 3,3 GB | Apache 2.0 | Build mayor y mas fiel al original |
| granite-4.2-3b-GGUF-jang-imatrix | 3B | 128K | GGUF | Apache 2.0 | Para llama.cpp y Ollama |
| ibm-granite/granite-4.2-3b (base) | 3B | 128K | BF16, 7,3 GB | Apache 2.0 | Modelo de referencia, multiplataforma |

No se dispone de datos de otros modelos de 3B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modo de pensamiento puede ser muy largo incluso en BF16: en las pruebas del autor, con limite de 8000 tokens, BF16 consumio entre 769 y 7853 tokens; esta build no alcanzo el limite en ninguna de las ocho peticiones, pero se recomienda fijar un limite de tokens.
- La cuantizacion introduce una degradacion medida de perplejidad de un 2,3 % en wikitext-2 y un 1,5 % en el conjunto multilingue; puede afectar mas a idiomas debiles del modelo.
- Sin los parametros top-k y min-p en el muestreo aparecen palabras y simbolos espurios, especialmente en idiomas con menor cobertura.
- En las pruebas cualitativas del autor, un acertijo logico sencillo se respondio incorrectamente y en un prompt el modelo seguia razonando a los 12000 tokens.
- El modelo base no ha sido entrenado por el autor de la conversion; los sesgos y tasas de alucinacion del base no se evaluan en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara el repositorio "as is", sin garantia, y responsabiliza al usuario de evaluar el modelo y cumplir la ley y los terminos del modelo base.
- La longitud de contexto de 128K es una especificacion del modelo base; el autor no reporta mediciones de rendimiento en contextos largos de esta build.
- No hay datos de velocidad, latencia ni throughput medidos en Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/roman220220/granite-4.2-3b-gptq-mlx-jang-small
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Build MLX mayor (3,3 GB): https://huggingface.co/roman220220/granite-4.2-3b-gptq-mlx-jang
- Build GGUF: https://huggingface.co/roman220220/granite-4.2-3b-GGUF-jang-imatrix
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary
- Dataset de calibracion Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
