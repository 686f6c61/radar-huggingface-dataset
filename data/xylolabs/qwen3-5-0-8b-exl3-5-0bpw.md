# Xylolabs/Qwen3.5-0.8B-EXL3-5.0bpw

## Resumen
Xylolabs/Qwen3.5-0.8B-EXL3-5.0bpw es una version cuantizada del modelo Qwen/Qwen3.5-0.8B publicada por Xylolabs. El checkpoint aplica una cuantizacion EXL3 de 5 bits por peso (5.0 bpw) mediante la libreria exllamav3, pensada para reducir el espacio en disco y la VRAM que necesita el modelo original de 0,8 mil millones de parametros manteniendo alta fidelidad frente a los pesos BF16.

El modelo base Qwen3.5-0.8B pertenece a la familia Qwen3.5 y cuenta con 573,16 millones de parametros almacenados en el checkpoint, capacidades conversacionales y de generacion de texto, y una rama de vision cuyos pesos elegibles se cuantizan a 6 bpw segun indica la model card. El repositorio ocupa 1,2 GB, con un unico archivo `model.safetensors` de 1,146 GB.

Es relevante ahora porque permite ejecutar un modelo chat con vision en GPUs de gama media o incluso consumer con tan solo ~1,2 GB de pesos, con una fidelidad medida frente a BF16 de un 94,05% de acuerdo top-1 y una divergencia KL media de 0,0112 sobre 160 ventanas evaluadas. La licencia Apache-2.0 facilita su uso comercial y despliegue en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, con rama de vision); detalles no disponibles |
| Parametros totales | 573.158.976 (segun metadatos Hub del modelo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de 5.0 bpw (EXL3 5-bit por peso); capas de vision elegibles a 6 bpw |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint Qwen/Qwen3.5-0.8B (revision `2fc0636471`), realizada por Xylolabs con herramientas de su repositorio tensix-bfp-gptq y formato EXL3. El formato EXL3 almacena los pesos con precision reducida (5 bits por peso de media) y descodificacion en kernel mediante exllamav3; las capas de vision elegibles se mantienen a 6 bpw para reducir perdida de calidad en la rama visual.

La evaluacion reportada compara el modelo cuantizado con el BF16 original en 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, ejecutadas con ExLlamaV3 1.7.5 sobre una NVIDIA H200. La divergencia KL media ponderada es de 0,01124 y el acuerdo top-1 medio alcanza el 94,05% (WikiText-2: KL 0,00859; chat: KL 0,01309; held-out: KL 0,01205). No se documenta el proceso de entrenamiento del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto conversacional y completado de texto (pipeline `text-generation`).
- Razonamiento y dialogos multi-turno propios del modelo base Qwen3.5.
- Capacidades de vision derivadas de la rama multimodal preservada a 6 bpw.
- Soporte de etiquetas think del modelo base (segun la familia Qwen3.5; la model card no las menciona explicitamente).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion especializada en EXL3/exllamav3 con decodificacion en GPU.

## Casos de uso
- Asistentes conversacionales ligeros en portatil: el checkpoint ocupa 1,2 GB y cabe en GPUs consumer con 4 GB o mas de VRAM, lo que permite ejecutar un chat local con el modelo cargado mediante TabbyAPI y exllamav3.
- Procesamiento de imagenes con preguntas en lenguaje natural: la rama de vision se mantiene a 6 bpw, por lo que es posible usar el modelo como VLM ligero para describir imagenes o extraer informacion en servidores modestos.
- Pipelines de generacion de texto a gran volumen: por su tamano reducido, un unico servidor con GPU consumer o H100 puede atender peticiones de completado y reescritura en paralelo con buena densidad.
- Clasificacion y etiquetado de texto offline: usar el modelo como generador de etiquetas para corpus grandes en entornos sin GPU de gama alta, ahorrando VRAM y ancho de banda frente al modelo BF16.
- Prototipado de aplicaciones RAG: el modelo puede servir como componente generativo en busquedas aumentadas mientras el retriever aporta el contexto externo, ya que la model card no documenta la longitud de contexto.
- Investigacion sobre cuantizacion EXL3: comparar divulgaciones KL y acuerdo top-1 respecto a BF16 en distintos tamanos de peso, usando los CSV y graficas del repositorio como referencia.
- Despliegue en edge o en contenedores: el unico archivo de 1,146 GB simplifica el empaquetado en imagenes Docker y su carga via TabbyAPI o inferencia directa con exllamav3.

## Benchmarks y rendimiento
Los datos publicados miden fidelidad de cuantizacion frente al modelo BF16 en NVIDIA H200 con ExLlamaV3 1.7.5:

| Metrica | Valor |
|---|---:|
| Tamano del archivo | 1,146473 GB |
| WikiText-2 KL (80 ventanas) | 0,008588143 |
| Chat KL (40 ventanas) | 0,013094619 |
| Held-out KL (40 ventanas) | 0,012045631 |
| KL media | 0,011242798 |
| Acuerdo top-1 medio | 94,0503% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantizacion EXL3 5.0 bpw y overhead de cache; los pesos en disco suman 1,146 GB.
- GPUs recomendadas: NVIDIA H200 fue la usada en la evaluacion de precision; cualquier GPU NVIDIA Ampere o superior (RTX 3060 12 GB, RTX 3090, RTX 4090, A100, H100) es adecuada para inferencia.
- Consumer GPU: cabe holgadamente en GPUs con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 3060, RTX 4060 Ti) siempre que el runtime exllamav3 soporte la arquitectura.
- Opciones de despliegue: TabbyAPI (recomendado en la model card) y exllamav3 como libreria principal; llama.cpp, Ollama o TGI no soportan el formato EXL3 segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-0.8B-EXL3-5.0bpw | 573,16 M (checkpoint cuantizado) | no disponible | EXL3 safetensors | Apache-2.0 | Hugging Face, exllamav3 |
| Qwen/Qwen3.5-0.8B | 0,8 M totales declarados para el base | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face |
| No disponible | - | - | - | - | - |

No se han identificado otros modelos comparables EXL3 del mismo tamano en la informacion disponible.

## Limitaciones y advertencias
- La model card no documenta sesgos, idiomas soportados ni longitud de contexto; estos extremos deben verificarse en el repositorio del modelo base.
- La cuantizacion introduce perdida frente a BF16: el acuerdo top-1 medio es 94,05% y la KL media 0,0112, mayor en chat y held-out que en WikiText-2, lo que puede degradar tareas sensibles a matices.
- La rama de vision se cuantiza a 6 bpw, no a 5 bpw; conviene validar tareas visuales frente al modelo base.
- Riesgo de alucinacion heredado del modelo base de 0,8 B parametros, especialmente en tareas abiertas o contextos largos.
- El modelo solo es utilizable con exllamav3/TabbyAPI; no es portable a llama.cpp, Ollama o TGI sin reconversion.
- La licencia Apache-2.0 permite uso comercial y modificaciones, pero exige conservar LICENSE y NOTICE; verificar los terminos del modelo base Qwen3.5-0.8B antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de validacion comunitaria bajo; conviene ejecutar las pruebas de calidad propias antes de usar en produccion.
- El autor del checkpoint es Xylolabs Inc. y el copyright corresponde a Jiyong Youn (hletrd) y Xylolabs Inc. (2026).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`)
- TabbyAPI (runtime recomendado): https://github.com/theroyallab/tabbyAPI
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark referenciados en la model card: BENCHMARKS.md, accuracy-by-size.csv y accuracy-kl-dark.png dentro del propio repositorio de Hugging Face.
