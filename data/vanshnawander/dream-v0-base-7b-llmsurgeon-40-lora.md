# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40-LoRA

## Resumen

Dream-v0-Base-7B-LLMSurgeon-40-LoRA es un adaptador LoRA entrenado de forma secuencial sobre el checkpoint podado `vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40`, a su vez derivado del modelo de difusion para texto Dream-v0-Base-7B. El autor es `vanshnawander` y el repositorio se publica en Hugging Face con la libreria `transformers` mediante `trust_remote_code=True`. El entrenamiento del adaptador sigue el orden WikiText-2 y luego C4, y los factores LoRA se enmascaran para que las filas y columnas podadas permanezcan exactamente a cero, manteniendo la coherencia con el esquema de LoRA de LLM Surgeon.

El modelo resuelve un problema muy concreto de investigacion: permitir la recuperacion o el ajuste fino de capacidad en un checkpoint al que se ha aplicado poda estructurada (LLM Surgeon) sin destruir la estructura dispersa resultante. Se trata de un artefacto experimental de investigacion sobre modelos de difusion para generacion de texto, no de un modelo generalista listo para produccion. El repositorio ocupa 15,4 GB e incluye tanto el adaptador final fusionado como adaptadores intermedios en la carpeta `adapters/`.

La relevancia actual reside en que Dream-v0-Base-7B pertenece a la familia de modelos de difusion discreta para texto (alternativa a los transformers autorregresivos, en la linea de LLaDA), y este repositorio documenta un flujo reproducible de poda mas LoRA con evaluacion estructurada publicada en JSON. No obstante, la informacion disponible sobre licencia, idiomas y arquitectura interna es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texto (familia Dream), con adaptador LoRA; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica 7B, dato no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Dream de modelos de difusion para generacion de texto, una aproximacion no autorregresiva en la que la secuencia se genera mediante un proceso de denoising iterativo. El checkpoint intermedio `Dream-v0-Base-7B-LLMSurgeon-40` ha sido sometido a poda estructurada con la tecnica LLM Surgeon, que elimina filas y columnas de los pesos manteniendo un patron de dispersia. Sobre ese checkpoint se entrena un adaptador LoRA de forma secuencial, primero con el split de entrenamiento de WikiText-2 y despues con C4.

Los factores LoRA se enmascaran de modo que las filas y columnas podadas quedan exactamente a cero, replicando el comportamiento del LoRA propio de LLM Surgeon. El adaptador final se fusiona en el checkpoint podado; los adaptadores intermedios y finales se conservan en `adapters/`. La configuracion de entrenamiento y las revisiones de codigo fuente se registran en `finetune_manifest.json`. El autor indica que la verificacion de recarga y forward pass fue satisfactoria. La evaluacion se realiza en BF16 con semilla 42, MC=128 y tamano de lote 32, en modo zero-shot salvo GSM8K/tinyGSM8k, que usan 5-shot integrado. HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising (en LLaDA se usa un unico bloque de 512 tokens).

## Capacidades

- Generacion de texto mediante difusion discreta (denoising iterativo), no autorregresiva.
- Evaluacion en tareas de comprension y sentido comun: ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA y WinoGrande.
- Evaluacion en razonamiento matematico basico mediante tinyGSM8k en modo 5-shot.
- Capacidad de evaluacion en generacion de codigo mediante HumanEval (512 tokens, 512 pasos de denoising).
- Soporte de carga con `transformers.AutoModel.from_pretrained` usando `trust_remote_code=True`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre poda y recuperacion de capacidad: el repositorio sirve para reproducir experimentos de LLM Surgeon seguidos de ajuste LoRA enmascarado, comparando el rendimiento antes y despues de la poda mediante los JSON de evaluacion publicados.
- Estudio de modelos de difusion para texto: permite analizar el comportamiento de Dream-v0-Base-7B en tareas de comprension (ARC, BoolQ, PIQA) y comparar su perfil de rendimiento con modelos autorregresivos de tamano similar.
- Evaluacion de tecnicas de adaptacion eficiente: los adaptadores intermedios en `adapters/` permiten estudiar el efecto del entrenamiento secuencial WikiText-2 a C4 sobre un checkpoint podado.
- Banco de pruebas de generacion no autorregresiva: util para medir perplexity en C4 (30,42) y WikiText-2 (17,31) y analizar la calidad del denoising con distintos numeros de pasos.
- Analisis de dispersia estructural: el enmascaramiento de factores LoRA para preservar ceros en filas y columnas podadas es un caso de estudio para tecnicas de compresion que combinan poda y adaptadores de bajo rango.
- Docencia e investigacion academica: como ejemplo reproducible de flujo completo (poda, LoRA, evaluacion estructurada con procedencia de pesos fijada por revision) para cursos de eficiencia en LLM.

## Benchmarks y rendimiento

Resultados publicados por el autor (BF16, semilla 42, MC=128, batch 32; zero-shot salvo tinyGSM8k en 5-shot; HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 30,416403 |
| ppl:wikitext2 | perplexity | 17,312816 |
| arc_challenge | acc | 0,342150 |
| arc_challenge | acc_norm | 0,383106 |
| arc_easy | acc | 0,628788 |
| arc_easy | acc_norm | 0,626684 |
| boolq | acc | 0,652905 |
| openbookqa | acc | 0,230000 |
| openbookqa | acc_norm | 0,316000 |
| piqa | acc | 0,637650 |
| piqa | acc_norm | 0,633841 |
| tinyGSM8k | exact_match (strict) | 0,033586 |
| tinyGSM8k | exact_match (flexible) | 0,054078 |
| winogrande | acc | 0,571429 |

El autor indica que los benchmarks ausentes estan pendientes, no que valgan cero. No se proporcionan resultados de HumanEval en la informacion disponible, pese a que la configuracion de evaluacion lo menciona.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El nombre del modelo sugiere 7B parametros, pero el autor advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cabe senalar que la generacion por difusion con 512 pasos de denoising (como en la evaluacion de HumanEval y tinyGSM8k) implica un coste computacional muy superior al de una decodificacion autorregresiva equivalente, aunque no se publican cifras concretas.
- Tamano del repositorio: 15,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-40-LoRA | No disponible (nombre indica 7B) | No disponible | Difusion + poda LLM Surgeon + LoRA | No disponible | Hugging Face, 163 descargas |
| LLaDA | No disponible en la informacion | No disponible | Difusion para texto | No disponible | Mencionado en la model card |
| Dream-v0-Base-7B (base) | No disponible | No disponible | Difusion para texto | No disponible | Referenciado como base |

No se dispone de datos comparativos de rendimiento frente a LLaDA ni frente al modelo base sin podar en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- Modelo de investigacion experimental sobre un checkpoint podado; los resultados (por ejemplo, tinyGSM8k con exact_match estricto de 0,0336 y openbookqa acc de 0,23) son bajos y no aptos para tareas de produccion exigentes.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de memoria a partir del nombre "7B".
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; debe revisarse antes de usarlo en entornos de produccion.
- Idiomas soportados no documentados; no hay garantia de rendimiento en castellano ni en otros idiomas distintos del ingles de los benchmarks.
- Riesgo de alucinacion no cuantificado; al ser un modelo de difusion para texto, la generacion con pocos pasos de denoising puede degradar la coherencia.
- Los benchmarks pendientes no equivalen a cero, pero tampoco hay resultados publicados de HumanEval.
- El coste de inferencia con muchos pasos de denoising (512 pasos en la configuracion de evaluacion) puede ser prohibitivo en comparacion con modelos autorregresivos.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40-LoRA
- Modelo base de poda: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40
- Resultados de evaluacion (JSON): disponibles en la carpeta `eval/` del repositorio (por ejemplo, `eval/81ff6677d486596922d02ae14defa28743120b66/fcd7a3a2c0cc/ppl_c4.json`).
- Configuracion de entrenamiento: `finetune_manifest.json` en el repositorio.
- Adaptadores intermedios y finales: carpeta `adapters/` del repositorio.
