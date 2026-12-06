# nkmyeti-lab/yetipure-qwen38-27b-ja-v1-lora

## Resumen

yetipure-qwen38-27b-ja-v1-lora es un adaptador LoRA desarrollado por nkmyeti-lab que especializa el modelo Qwen3.8-27B en instrucciones y conversacion en japones. El autor parte de la premisa de corregir las debilidades del japones mediante ajuste supervisado (SFT) con datos nativos, en lugar de recurrir a trucos de temperatura o prompts compensatorios. El repositorio contiene unicamente los pesos del adaptador (PEFT safetensors y LoRA en formato GGUF para llama.cpp), no los pesos del modelo base.

El adaptador se entrena sobre la variante cuantizada en 4 bits de Unsloth (`unsloth/Qwen3.8-27B-unsloth-bnb-4bit`) mediante QLoRA con rango 16 y alpha 32, durante 600 pasos y una epoca sobre 2.400 ejemplos. Los parametros entrenables ascienden a 79,7 millones, distribuidos en 512 tensores LoRA que cubren las proyecciones de atencion y MLP.

La relevancia de esta ficha es doble: por un lado, documenta una receta reproducible de especializacion linguistica de bajo coste (entrenamiento en Kaggle T4 x2); por otro, introduce una evaluacion propia de 26 preguntas y 130 puntos en la que el adaptador supera al base en 8 puntos (127 frente a 119). El modelo base Qwen3.8-27B, del que no se aportan mas especificaciones en la informacion disponible, se distribuye como GGUF a traves de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; 512 tensores LoRA en proyecciones de atencion y MLP |
| Parametros totales | 79.691.776 (parametros entrenables del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (contexto de evaluacion configurado en llama.cpp) |
| Tipos de cuantizacion | Adaptador en safetensors (FP) y LoRA GGUF; modelo base evaluado en UD-Q4_K_S; se anuncia un GGUF fusionado Q4_K_M |
| Idiomas soportados | Japones (ja); el modelo base soporta otros idiomas, no detallados |
| Licencia | CC BY-SA 4.0 (adaptador); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador emplea QLoRA sobre el modelo base cuantizado en 4 bits, con rango 16, alpha 32, tasa de aprendizaje 5e-5, 600 pasos y una epoca sobre 2.400 ejemplos. Los 512 tensores LoRA se aplican a las proyecciones de atencion y MLP, sumando 79,7 millones de parametros entrenables. El entrenamiento se ejecuto en Kaggle T4 x2, lo que situa la receta en un rango de coste muy contenido.

Los datos de entrenamiento son 2.230 ejemplos en japones procedentes de la familia llm-jp: magpie-sft-v1.0 (1.130), oasst2-33k-ja (500), oasst1-21k-ja (300) y databricks-dolly-15k-ja (300), mas 170 ejemplos de lastre de FineTome. El filtrado fue mecanico: exigencia de presencia de hiragana, exclusion de caracteres exclusivos del chino simplificado, limite de proporcion de caracteres latinos, limites de longitud, lista negra de temas del examen y eliminacion de solapamiento por n-gramas, ademas de deduplicacion frente a datasets previos de yetipure. Se descarto deliberadamente llm-jp-4.1-thinking-sft-data por conflicto entre su formato de canales (analisis en ingles, respuesta final en japones) y la plantilla de razonamiento de Qwen3.8. La reconstruccion del dataset en el kernel se verifico byte a byte contra la version validada localmente (SHA-256 `d29ad012…4799c`).

## Capacidades

- Generacion de texto conversacional en japones con formato de instrucciones.
- Razonamiento con plantilla de pensamiento del modelo base (etiquetas think) y esfuerzo de razonamiento configurable (`reasoning_effort`).
- Reduccion de mezcla de caracteres latinos en respuestas a temperatura alta: del 4,8% al 2,8% con temperatura 0,8.
- Ausencia total de caracteres exclusivos del chino simplificado en contenido y razonamiento, tanto a temperatura 0 como 0,8.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al japones en el adaptador; el resto de idiomas depende del modelo base.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en japones: el adaptador mantiene respuestas coherentes en conversaciones multi-turno con hasta 32.768 tokens de contexto, y el filtrado de caracteres chinos simplificados reduce el riesgo de respuestas con grafia incorrecta para usuarios japoneses.
- Generacion de documentacion tecnica en japones: la mejora medida en el examen propio (127/130) sugiere mayor consistencia en respuestas estructuradas; se puede desplegar con llama.cpp y el LoRA GGUF sobre el base cuantizado en Q4_K_S.
- Asistentes de soporte interno con razonamiento: el modelo conserva la plantilla de pensamiento del base y permite ajustar `reasoning_effort`, util para tareas de clasificacion y respuesta con justificacion en japones.
- Prototipado en hardware modesto: el adaptador GGUF ocupa 159,4 MB y el base UD-Q4_K_S 15,36 GB, por lo que el conjunto cabe en dos GPU T4 o en una GPU consumer con 16 GB o mas de VRAM en cuantizaciones bajas.
- Traduccion y adaptacion de contenido al japones: el entrenamiento con datos nativos (magpie, oasst, dolly-ja) favorece un registro conversacional natural, adecuado para localizacion de textos de producto.
- Evaluacion comparativa de metodos de especializacion linguistica: la receta QLoRA con filtrado mecanico y examen propio sirve como referencia reproducible para equipos que quieran adaptar modelos abiertos a un idioma concreto sin reentrenar el modelo completo.
- Filtrado de calidad en pipelines editoriales: el adaptador puede emplearse como generador de borradores en japones que luego se revisan, dado su bajo coste de despliegue y su comportamiento estable a temperatura 0.

## Benchmarks y rendimiento

| Prueba | yetipure-qwen38-27b-ja-v1 | Qwen3.8-27B base (UD-Q4_K_S) |
|---|---|---|
| Examen propio (26 preguntas / 130 puntos) | 127 / 130 | 119 / 130 |
| Desglose M / L / K / C / R / I / P / S | 19 / 20 / 18 / 20 / 10 / 15 / 15 / 10 | 18 / 16 / 17 / 20 / 10 / 15 / 14 / 9 |
| Caracteres chinos simplificados (sonda de 12 prompts) | 0 | 0 |
| Proporcion de caracteres latinos, temp 0,8 | 2,8% | 4,8% |
| Proporcion de caracteres latinos, temp 0 | 2,2% | 2,1% |
| Velocidad de decodificacion (mediana, run del adaptador) | 11,86 tok/s | no disponible |

Condiciones de medida: llama.cpp mainline (commit 7f6ead10), contexto 32.768, KV q8_0, temperatura 0, `reasoning_effort` bajo, mismo archivo base UD-Q4_K_S para ambas ejecuciones, reparto por capas en Kaggle T4 x2. Las respuestas limitadas por longitud (8 de 26) se repitieron con tope de 2.048 tokens; 6 de 8 terminaron limpiamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base UD-Q4_K_S ocupa 15,36 GB en disco; con contexto 32.768 y KV q8_0 se recomienda al menos 16-18 GB de VRAM. El adaptador LoRA GGUF anade 159,4 MB.
- GPU recomendadas: A100, H100 o L40S para produccion con contexto completo; RTX 4090 (24 GB) para uso individual con el base Q4_K_S.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizaciones mas agresivas, en GPU de 12-16 GB; el autor lo ejecuto en Kaggle T4 x2 con reparto por capas.
- Opciones de despliegue: llama.cpp con `llama-server` y `--lora` (probado), PEFT con `adapter_model.safetensors` sobre el base en 4 bits de Unsloth. No se menciona soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: mediana de decodificacion de 11,86 tok/s en el run del adaptador sobre T4 x2; no se aportan datos de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yetipure-qwen38-27b-ja-v1-lora | 79,7 M entrenables (adaptador) | 32.768 | 127/130 en examen propio | CC BY-SA 4.0 | Hugging Face |
| Qwen3.8-27B base (UD-Q4_K_S) | no disponible | 32.768 (configurado) | 119/130 en el mismo examen | la del modelo base | Hugging Face via Unsloth |
| Alternativas de especializacion en japones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros adaptadores japoneses o modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El examen de evaluacion es privado: preguntas y rubrica no se publican, por lo que el resultado de 127/130 no es verificable de forma independiente.
- El adaptador solo contiene pesos LoRA; requiere el modelo base Qwen3.8-27B y su cuantizacion correspondiente para funcionar.
- La sonda de mezcla de idiomas no pudo medir una mejora real de mezcla porque el base ya estaba limpio en esa prueba; el autor lo reconoce explicitamente.
- Las respuestas a prompts abiertos se alargaron ligeramente (finalizaciones por longitud de 4 a 5 a temperatura 0 y de 5 a 6 a temperatura 0,8).
- Un prompt de autopresentacion no alcanzo respuesta final dentro del tope, antes y despues del ajuste.
- El modelo esta orientado al japones; su comportamiento en castellano u otros idiomas no se ha evaluado y depende del base.
- Licencia CC BY-SA 4.0 en el adaptador: impone compartir igual cualquier obra derivada, lo que puede condicionar su uso comercial en productos cerrados.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible; se heredan los del modelo base.
- El GGUF fusionado Q4_K_M esta anunciado pero no confirmado como publicado en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-qwen38-27b-ja-v1-lora
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Base de entrenamiento en 4 bits: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Dataset magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset databricks-dolly-15k-ja: https://huggingface.co/datasets/databricks/databricks-dolly-15k-ja
- Dataset oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset oasst1-21k-ja: https://huggingface.co/datasets/llm-jp/oasst1-21k-ja
- Dataset FineTome: https://huggingface.co/datasets/mlabonne/FineTome-100k
- llama.cpp: https://github.com/ggml-org/llama.cpp
