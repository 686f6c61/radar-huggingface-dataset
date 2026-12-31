# vanshnawander/LLaDA-8B-Base-LLMSurgeon-40-LoRA

## Resumen

LLaDA-8B-Base-LLMSurgeon-40-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado LLaDA-8B-Base-LLMSurgeon-40. El modelo subyacente pertenece a la familia LLaDA, un modelo de difusion discreta para generacion de texto de 8.000 millones de parametros, y el checkpoint base ha sido comprimido con LLM Surgeon, una tecnica de poda estructurada. El adaptador se ha entrenado de forma secuencial sobre los splits de entrenamiento de WikiText-2 y C4, y ha quedado fusionado en el checkpoint podado; ademas, las matrices LoRA se enmascararon para que las filas y columnas eliminadas por la poda permanezcan exactamente a cero.

La relevancia de esta ficha es doble: en primer lugar, documenta un pipeline reproducible de poda estructurada mas adaptacion LoRA sobre un modelo de difusion de texto; en segundo lugar, ofrece un punto de referencia empirico (perplejidad y tareas zero-shot) para evaluar cuanto rendimiento se pierde tras la poda y la re-adaptacion. El repositorio ocupa 16,2 GB y se carga con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`.

No hay informacion publicada sobre licencia, idiomas soportados ni dimension exacta del checkpoint podado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion discreta para texto (LLaDA, transformer con enmascaramiento tipo difusion) mas adaptador LoRA fusionado |
| Parametros totales | no disponible (el nombre sugiere 8B de origen; el alcance del recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la evaluacion genera bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible (evaluado en BF16; no se documentan GGUF ni cuantizaciones de 4/8 bits) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, con `custom_code` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaDA de difusion discreta: la generacion se realiza mediante un proceso de denoising iterativo sobre tokens enmascarados, en lugar de la decodificacion autorregresiva clasica. Segun los ajustes de evaluacion de la model card, HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising, y en LLaDA esa generacion corresponde a un unico bloque de 512 tokens.

El checkpoint de partida es `vanshnawander/LLaDA-8B-Base-LLMSurgeon-40`, resultante de aplicar la poda estructurada de LLM Surgeon. Sobre el se ha entrenado un unico adaptador LoRA de forma secuencial sobre WikiText-2 y C4 (en ese orden). El adaptador final se fusiono en el checkpoint podado, con las matrices LoRA enmascaradas para preservar los ceros exactos en filas y columnas podadas, coherente con el enfoque LoRA del propio LLM Surgeon. Los adaptadores intermedios y finales se conservan en `adapters/`, y la configuracion y las revisiones de origen se registran en `finetune_manifest.json`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con paradigma de difusion discreta (denoising iterativo), no autorregresivo.
- Evaluacion en tareas de comprension y sentido comun: ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA y WinoGrande.
- Evaluacion en razonamiento aritmetico basico con tinyGSM8k en modo few-shot (5-shot integrado).
- Evaluacion en generacion de codigo con HumanEval (512 tokens, 512 pasos de denoising), aunque no se publican cifras en la model card.
- Modelado de lenguaje con perplejidad medida en WikiText-2 y C4.
- No se documentan soporte de tool calling, function calling, agentes, capacidades multilingues especificas, vision, audio ni modo thinking.

## Casos de uso

- Investigacion en poda estructurada y re-adaptacion: el repositorio permite reproducir el efecto de LLM Surgeon sobre LLaDA y medir la recuperacion de capacidad con LoRA, usando los manifiestos (`finetune_manifest.json`) y los JSON de evaluacion como referencia.
- Estudio de modelos de difusion de texto en entornos academicos: apto para experimentos con generacion por denoising, comparando perplejidad frente al modelo original sin podar.
- Evaluacion de perdida de calidad tras compresion: los datos de perplejidad en WikiText-2 (11,68) y C4 (24,34) sirven como linea base para cuantificar el coste de la poda en tareas de modelado de lenguaje.
- Punto de partida para fine-tuning adicional: al ser un checkpoint ya adaptado y con `trust_remote_code`, puede usarse como inicializacion para tareas especificas de investigacion, siempre que se asuma la incertidumbre de licencia.
- Analisis de tecnicas de enmascarado en LoRA: el repositorio conserva los adaptadores intermedios en `adapters/`, lo que facilita estudiar el efecto de mantener a cero las filas y columnas podadas.
- Pruebas de inferencia de referencia en pipeline de investigacion: util para validar la carga en `transformers` con codigo personalizado y comprobar reproducibilidad en BF16, semilla 42, MC=128 y tamano de lote 32.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint evaluado con pesos de revision `c1165b0bd39c`, en BF16, semilla 42, MC=128, batch size 32.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 24,343252 |
| ppl:wikitext2 | perplexity | 11,679218 |
| arc_challenge | acc | 0,363481 |
| arc_challenge | acc_norm | 0,398464 |
| arc_easy | acc | 0,665825 |
| arc_easy | acc_norm | 0,653199 |
| boolq | acc | 0,636086 |
| openbookqa | acc | 0,238000 |
| openbookqa | acc_norm | 0,370000 |
| piqa | acc | 0,673558 |
| piqa | acc_norm | 0,683896 |
| tinyGSM8k | exact_match, strict-match | 0,038938 |
| tinyGSM8k | exact_match, flexible-extract | 0,038938 |
| winogrande | acc | 0,631413 |

No se publican en la model card resultados de comparacion con modelos similares; los benchmarks ausentes estan pendientes, no valen cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 16,2 GB y la evaluacion se hizo en BF16; el recuento de parametros del checkpoint podado no esta verificado.
- GPU recomendadas: no disponible en la informacion proporcionada. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible. Dependera del tamano efectivo del checkpoint podado, que no se indica.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el repositorio no incluye pesos GGUF.
- Latencia y throughput estimados: no disponibles. Si se documenta que HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising, lo que sugiere un coste iterativo alto por generacion.

## Comparativa con modelos similares

No se dispone de datos publicados en la informacion proporcionada sobre modelos comparables (ni resultados de LLaDA sin podar, ni de otros checkpoints podados con LLM Surgeon). Por tanto, la comparativa no esta disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin verificar los terminos del modelo base y del checkpoint intermedio.
- Idiomas no documentados: no hay garantia de rendimiento fuera del ingles, dados los datasets de entrenamiento citados (WikiText-2 y C4).
- Riesgo de alucinacion propio de un modelo de 8B base podado y no alineado con RLHF/DPO (no se documenta alineamiento), con calidad degradada previsiblemente por la poda.
- Resultados bajos en razonamiento aritmetico (tinyGSM8k en torno al 3,9 %) y en OpenBookQA (acc 0,238), lo que limita su uso en tareas de razonamiento complejo.
- Requiere `trust_remote_code=True` y codigo personalizado, con el riesgo de seguridad y de mantenimiento que ello implica.
- La poda puede haber reducido dimensiones internas y la longitud de contexto efectiva; no se documentan estos valores.
- El adaptador se ha entrenado de forma secuencial sobre WikiText-2 y C4, por lo que puede haber olvido catastrofico respecto al modelo original en otras tareas.
- Los pesos evaluados estan fijados a la revision `c1165b0bd39c`; actualizaciones de la model card no cambian los pesos evaluados.
- El alcance del recuento de parametros del repositorio no esta verificado, por lo que no debe inferirse tamano ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40-LoRA
- Modelo base (checkpoint podado): https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40
- Resultados brutos de evaluacion (ejemplo, perplejidad C4): https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40-LoRA/blob/main/eval/c1165b0bd39c2ba22d724bb452bf09a075a5b4c3/fcd7a3a2c0cc/ppl_c4.json
- Otros enlaces (paper de LLaDA, LLM Surgeon, blog del autor): no disponibles en la informacion proporcionada.
