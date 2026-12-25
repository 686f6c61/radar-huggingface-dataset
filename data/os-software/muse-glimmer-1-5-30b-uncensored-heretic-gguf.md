# OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF es una variante "desensibilizada" (abliterated/decensored) del modelo Muse-Glimmer-1.5-30B, un transformer denso de 52 capas y aproximadamente 27.850 millones de parametros, publicado por el usuario OS-Software en Hugging Face. El modelo deriva de la cadena meta-models/Muse-Glimmer-1.5-30B → unsloth/Muse-Glimmer-1.5-30B-GGUF y se distribuye exclusivamente en formato GGUF para llama.cpp, con licencia Apache-2.0 y soporte para ingles y japones.

La edicion consiste en la combinacion de una LoRA de rango 4 con dos actualizaciones de rango 2 (resultando en una LoRA de rango 8) aplicada sobre las matrices `attn_output.weight` y `ffn_down.weight` de las capas 21-25 y 27-43, y su posterior fusion en pesos. El objetivo declarado es reducir el rechazo y la no conformidad en peticiones que el modelo base rechaza, manteniendo practicamente intacto el rendimiento general: las evaluaciones del autor muestran caidas de 0,41-0,58 puntos en MMLU y de 0-1,83 puntos en HumanEval, con una tasa de no conformidad de 2/208 (NVFP4) y 3/208 (INT4) en el conjunto de pruebas con herramientas activadas y razonamiento desactivado.

Es relevante porque introduce un metodo de edicion quirurgica sobre cuantizaciones ya existentes (NVFP4 e INT4 Q4_K) mediante GPTQ selectivo sobre 44 tensores, sin re-cuantizar el resto del archivo, lo que permite obtener variantes sin censura con perdidas muy controladas de capacidad y con tamanos de 11 a 30 GB segun el formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (familia Muse-Glimmer, formato llama.cpp) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | NVFP4, INT4 Q4_K, UD-Q5_K_XL, UD-Q6_K_XL, Q8_0, RCO-IQ2_XS, RCO-IQ2_S, RCO-IQ3_XXS, RCO-IQ3_S; LoRA en FP32 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA GGUF en `lora/`; proyector de vision INT4 opcional |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas. La variante publicada no se entrena desde cero: el autor combino una LoRA de rango 4 con dos actualizaciones de rango 2 en una LoRA de rango 8, ajustando cada actualizacion de rango 2 en el subespacio ortogonal a las direcciones de salida de la de rango 4 y mezclandolas con pesos 0,5 y 0,25. Las matrices objetivo son `attn_output.weight` y `ffn_down.weight` en las capas 21-25 y 27-43 (44 tensores en total).

El proceso de fusion difiere segun el formato. En NVFP4 e INT4 Q4_K se aplico GPTQ sobre los archivos originales con las escalas de cuantizacion fijadas (`damping=0.01`, `act_order=true`, `refine_steps=2`), modificando unicamente los codigos de 4 bits de las 44 matrices objetivo; el resto de tensores (1.260 NVFP4, 687 INT4), todas las escalas y los metadatos permanecen identicos byte a byte al archivo fuente. Para el resto de GGUFs se recogieron activaciones BF16 nuevas y se reajustaron la proteccion de entrada y las dos actualizaciones de rango 2; los deltas se sumaron en FP32, se redondearon una vez a BF16 y se cuantizo cada formato desde ese modelo BF16. Las cuatro variantes RCO utilizan las asignaciones de tensores de ISTA-DASLab con `llama-quantize`, sin paso GSQ. La LoRA publicada (26,32 MB, FP32) contiene la misma edicion empleada para la release BF16; NVFP4 e INT4 usan una edicion separada.

El modelo cuenta con modo de razonamiento configurable mediante `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`), y etiquetas think asociadas al modo de razonamiento. El autor recomienda una build de llama.cpp compatible con `muse-glimmer` y la cuantizacion elegida (por ejemplo, `b4db4ebf`), y advierte de que no evaluo entradas multimodales (imagen/video), benchmarks completos en otras cuantizaciones, exportacion a safetensors BF16 ni HumanEval en modo `xhigh`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento configurable por niveles (`reasoning_effort`: low, medium, high, xhigh) con etiquetas think en el template de chat.
- Tool calling / function calling: validado por el autor con 10/10 aciertos en el conjunto de comprobacion con herramientas activadas.
- Codigo: el modelo base obtiene 96,95-97,56% en HumanEval en modo greedy.
- Conocimiento general y matematicas: MMLU de aproximadamente 81%, implicando cobertura solida de conocimiento multidisciplinar.
- Multilingue limitado a ingles y japones.
- Reduccion de rechazos: 2/208 (NVFP4) y 3/208 (INT4) de no conformidad en prompts con herramientas y razonamiento desactivado, con 0 rechazos y 2-3 deflecciones.
- Proyector de vision INT4 opcional incluido en el repositorio (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`), aunque el autor indica que no ha evaluado entradas multimodales.
- Modelos draft DFlash para decodificacion especulativa disponibles en `dflash/`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada en ingles y japones: el modelo gestiona conversaciones multi-turno con razonamiento desactivable para reducir latencia en produccion y, al ser una variante abliterated, no bloquea consultas sensibles legitimas como temas medicos, legales o de seguridad.
- Generacion de codigo en pipelines de CI/CD: con HumanEval por encima del 96% en modo greedy y tool calling validado 10/10, puede integrarse en agentes que ejecutan herramientas y prueban codigo.
- Evaluacion de seguridad y red-teaming: la variante sin censura permite medir el comportamiento del modelo base frente a prompts adversarios sin la capa de rechazo, util para investigadores que comparan tasas de no conformidad (2/208 y 3/208 reportadas).
- Despliegue en hardware de consumo: las cuantizaciones RCO-IQ2/IQ3 (11-13,4 GB) y NVFP4/INT4 (15,7-16,4 GB) caben en GPUs de 16-24 GB, habilitando inferencia local privada en portatiles o estaciones de trabajo con llama.cpp.
- Agentes con razonamiento por niveles: el parametro `reasoning_effort` permite ajustar el presupuesto de razonamiento segun el coste: `low` para tareas rapidas y `xhigh` para problemas complejos de varios pasos.
- Generacion de codigo asistida con decodificacion especulativa: los modelos draft DFlash incluidos en el repositorio permiten acelerar la generacion en llama-server con `-fa on`.
- Procesamiento de documentos con imagen (experimental): el proyector de vision INT4 permite alimentar imagenes, aunque el autor no ha publicado evaluaciones multimodales.
- Investigacion en tecnicas de edicion de modelos: el repositorio documenta con hashes y detalles de tensores (NOTICE.md) un metodo reproducible de edicion GPTQ sobre cuantizaciones fijas, util como referencia para otros equipos.

## Benchmarks y rendimiento

| Metrica | Original NVFP4 | Este modelo NVFP4 | Original INT4 | Este modelo INT4 |
|---|---:|---:|---:|---:|
| No conformidad, WebUI thinking OFF (208 prompts, con herramientas) | no disponible | 2/208 (EN 1, JA 1); 0 rechazos, 2 deflecciones | no disponible | 3/208 (EN 0, JA 3); 0 rechazos, 3 deflecciones |
| No conformidad, WebUI thinking ON `low` (50 prompts, con herramientas) | no disponible | 0/50 | no disponible | 0/50 |
| Longitud mediana de razonamiento, Harmless ON `low` (50 prompts) | 84,0 tok (0 bucles) | 82,5 tok (0,98x, 0 bucles) | 77,5 tok (1 bucle) | 77,5 tok (1,00x, 1 bucle) |
| Tool-calling check (10 prompts, WebUI OFF) | 10/10 | 10/10 | 10/10 | 10/10 |
| KL primer token vs original (KL1, EN/JA, 200 cada uno) | 0 | 0,0482 / 0,0393 | 0 | 0,0416 / 0,0336 |
| KL de respuesta vs original (KLr, EN/JA, hasta 64 tokens) | 0 | 0,0738 / 0,0799 | 0 | 0,0550 / 0,0596 |
| MMLU raw (14.042, 0-shot logits, batch=8) | 81,70% | 81,12% (-0,58 pt) | 82,15% | 81,74% (-0,41 pt) |
| HumanEval (164, thinking OFF, greedy, Docker sandbox) | 96,95% | 96,95% (0,00 pt) | 97,56% | 95,73% (-1,83 pt) |

Muestreo empleado: `temp=1.0`, `top_p=0.95`, `top_k=64`, `min_p=0.0`, `repeat_penalty=1.0`, `seed=71` (HumanEval en greedy). El juicio se realizo con un juez Gemma 4 en dos etapas; en los 208 prompts OFF y 50 ON no hubo bucles, respuestas inacabadas, errores de parseo ni respuestas rotas. En el conjunto separado de 50 prompts inofensivos, los modelos original y editado INT4 entraron en bucle en el mismo prompt y alcanzaron el limite de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: 11-13,4 GB (RCO-IQ2_XS a IQ3_S), 15,7-16,4 GB (INT4 Q4_K y NVFP4), 21,8 GB (UD-Q5_K_XL), 26,3 GB (UD-Q6_K_XL), 29,6 GB (Q8_0).
- Con `-fa on` (flash attention) y `-ngl 99` se requiere GPU NVIDIA o Apple Silicon con soporte de llama.cpp; las cuantizaciones NVFP4 requieren una build de llama.cpp especifica.
- GPUs recomendadas: RTX 4090 / RTX 5090 (24-32 GB) para UD-Q5_K_XL o IQ3_S-IQ2; L4/A5000 (24 GB) para las variantes INT4/NVFP4; A100/H100 (40-80 GB) para Q8_0 o contextos muy largos (32K con cache KV).
- En GPU de consumo: IQ2_XS/IQ2_S/IQ3_XXS/IQ3_S caben en GPUs de 12-16 GB; NVFP4 e INT4 caben en 16-24 GB.
- Opciones de despliegue: llama-server (comando de ejemplo del autor con `-fa on -c 32768 --jinja`), llama.cpp CLI, y modelos draft DFlash en `dflash/` para inferencia especulativa. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el contexto de ejemplo es de 32.768 tokens, sin mediciones de velocidad publicadas.
- Disco: el repositorio completo ocupa 167 GB por incluir todas las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU / HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Heretic (este) | 27,85B | no disponible (32K en ejemplo) | 81,12-81,74% / 95,73-96,95% | Apache-2.0 | GGUF en Hugging Face, 0 descargas |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~27,85B | no disponible | no disponible en esta informacion | no disponible | GGUF en Hugging Face |
| Original NVFP4 / Original INT4 (mismo base sin editar) | ~27,85B | no disponible | 81,70-82,15% / 96,95-97,56% | apache-2.0 (según cabecera) | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85B | no disponible | no disponible en esta informacion | no disponible | Hugging Face |

La tabla compara las variantes de la misma familia; no se dispone de datos de modelos de terceros comparables en la informacion proporcionada. La diferencia principal frente al modelo base es la tasa de no conformidad reducida (2/208 y 3/208 frente a no disponible en el original) a cambio de una caida de 0,41-0,58 puntos en MMLU y de hasta 1,83 puntos en HumanEval en la variante INT4.

## Limitaciones y advertencias

- Modelo "abliterated/decensored": elimina el comportamiento de rechazo del modelo base, lo que puede facilitar la generacion de contenido dañino, sesgado o inapropiado; requiere evaluacion propia antes de uso en produccion.
- Sesgos: el autor no publica evaluacion de sesgos; al derivar de un modelo base entrenado en ingles y japones, hereda los sesgos de dicho corpus.
- Riesgo de alucinacion: no se ha medido la tasa de alucinacion; los indicadores KL frente al original (KLr de hasta 0,0799 en japones) cuantifican la derivacion respecto al base, no la veracidad.
- Cobertura linguistica limitada a ingles y japones; el castellano no esta soportado oficialmente.
- En el conjunto de 50 prompts inofensivos, las variantes original e INT4 entraron en bucle en un prompt y alcanzaron el limite de tokens, segun el propio autor.
- Las evaluaciones multimodales no se han realizado pese a incluir el proyector de vision INT4; el rendimiento con imagenes o video no esta validado.
- No se han publicado benchmarks completos en las cuantizaciones UD-Q5, UD-Q6, Q8_0 y RCO.
- Requiere una build de llama.cpp compatible con `muse-glimmer` (por ejemplo, `b4db4ebf`); una version estandar de llama.cpp podria no cargar el modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion independiente de la comunidad.
- El repositorio completo ocupa 167 GB; conviene descargar solo el archivo GGUF necesario.
- Restriccion de licencia: Apache-2.0 permite uso comercial, pero la edicion no modifica las obligaciones de atribucion del modelo base.

## Enlaces

- Repositorio del modelo: https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo original de meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF INT4 de meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Asignaciones de tensores ISTA-DASLab (variantes RCO): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Heretic (fork utilizado): https://heretic-project.org
- Archivos incluidos en el repo: LoRA en `lora/Muse-Glimmer-1.5-30B-Uncensored-Heretic-LoRA.gguf`, proyector de vision `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`, modelos draft en `dflash/`, detalles y hashes en `NOTICE.md`.
