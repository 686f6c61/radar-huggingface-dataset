# Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit

## Resumen

Llama-3.2-3B-Instruct-MLX-6bit es una version cuantizada a 6 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer autorregresivo de Meta, ajustado con SFT y RLHF para dialogos multilingues y tareas de recuperacion agentica y resumen. El repositorio pesa 2,8 GB y contiene pesos en safetensors compatibles con la libreria mlx-lm.

La cuantizacion a 6 bits reduce el tamano de pesos un 13,6 % frente a la variante de 8 bits y un 33,2 % frente al modelo en BF16, manteniendo una divergencia KL media de 0,001929 frente a la referencia BF16 en WikiText-2 y una coincidencia top-1 del 97,65 %. Segun la model card del autor, el modelo pasa las 7 pruebas de la verificacion funcional ("Answer check 7/7").

Es relevante ahora porque permite ejecutar un modelo multilingue de 3,21 millones de parametros en portatiles con cpu unificada de Apple Silicon (chips M1/M2/M3/M4) con una fidelidad numerica cercana a la de la referencia BF16, sin necesidad de GPUs dedicadas ni de modelos remotos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Llama 3.2), atencion Grouped-Query (GQA), embeddings compartidos |
| Parametros totales | 3,21 B (base Llama 3.2 3B, sin verificar por el autor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128k en la version BF16; 8k en las versiones cuantizadas segun Meta |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (soporte oficial de Llama 3.2) |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada, con Acceptable Use Policy) |
| Formato de pesos | Safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

Arquitectura transformer autorregresiva de la familia Llama 3.2, con Grouped-Query Attention (GQA) y embeddings compartidos entre la capa de entrada y la de salida. El modelo base fue entrenado por Meta sobre una mezcla de datos publicos en linea con hasta 9 billones (9T) de tokens y fecha de corte de conocimiento en diciembre de 2023. La version instruct se alineo con supervisado (SFT) y aprendizaje por refuerzo con feedback humano (RLHF) para mejorar la utilidad y la seguridad en conversaciones multilingues, incluyendo tareas de recuperacion agentica y resumen.

Sobre este base, Xylolabs ha aplicado una cuantizacion de 6 bits en el ecosistema MLX. La model card documenta 7 pruebas funcionales superadas (7/7), y compara la fidelidad numerica frente al modelo BF16 de referencia en WikiText-2, en el conjunto de chat y en un conjunto held-out. No se detalla el metodo exacto de cuantizacion (grupos, clipping, calibracion) ni el dataset de calibracion: esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat instruct.
- Razonamiento multilingue basico (8 idiomas oficiales) y generacion de codigo.
- Soporte de tareas de recuperacion agentica y resumen de documentos largos (segun Meta).
- Uso compatible con mlx-lm para generacion y servidor local de chat.
- Perfil de cuantizacion que conserva el 97,65 % de coincidencia top-1 con BF16 en WikiText-2.
- No se ha documentado soporte de tool calling/function calling, vision, audio ni modo "thinking" en la informacion disponible.
- Etiquetas de chat: la model card no describe etiquetas de razonamiento del estilo "think" para este modelo.

## Casos de uso

- Aplicaciones locales en Mac: ejecucion de un asistente de chat en portatil Apple Silicon sin GPU dedicada gracias a los 2,77 GB de pesos en MLX 6 bits y la cpu unificada del chip.
- Atencion al cliente automatizada en espanol: dialogo multi-turno con plantilla instruct y una ventana util de hasta 8k tokens en la version cuantizada, suficiente para conversaciones con historial extenso.
- Resumen de documentos: el modelo base esta optimizado para resumen y extraccion de informacion en varios idiomas, por lo que sirve para resumir articulos, actas o hilos largos dentro de 8k tokens.
- Prototipado de agentes conversacionales: la familia Llama 3.2 incluye optimizacion para tareas agenticas de recuperacion, util para probar pipelines RAG locales con latencia baja.
- Generacion de codigo asistida en un IDE: el modelo maneja texto y codigo y puede integrarse via mlx-lm o un servidor local HTTP para autocompletar snippets.
- Traduccion y asistencia multilingue: los 8 idiomas oficiales permiten tareas de parafraseo y traduccion en espanol, portugues, frances, aleman, italiano, hindi y tailandes dentro de prototipos.
- Entrenamiento de fine-tuning ligero: al estar los pesos en safetensors y ser un modelo de 3,21 mil millones de parametros, es una base razonable para LoRA/QLoRA en Apple Silicon con mlx.

## Benchmarks y rendimiento

La model card de Xylolabs no publica MMLU, HumanEval ni GSM8K; publica una tabla interna de fidelidad frente al modelo BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| Xylolabs MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | No disponible |
| Xylolabs MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | No disponible |
| Xylolabs MLX 3-bit | 1,68 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Los pesos ocupan 2,77 GB (tamano de repo 2,8 GB); la VRAM o memoria unificada necesaria para inferencia debe sumar el peso de los pesos mas las cachas KV, que depende de la secuencia solicitada y no esta documentada en la informacion disponible.
- Requiere hardware Apple Silicon con soporte MLX (chips de la serie M1/M2/M3/M4) o, alternativamente, la libreria mlx en Linux con backend compatible con Metal.
- No cabe en GPUs consumer NVIDIA con la libreria MLX; para GPUs NVIDIA seria necesario usar otra version del modelo base (por ejemplo, en GGUF o safetensors estandar).
- Opciones de despliegue oficiales: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit --prompt "Hello"`) y la guia de Model Zoo del autor.
- El modelo base, no cuantizado, se despliega normalmente en vLLM, TGI, llama.cpp y Ollama; no hay estatus documentado de estas herramientas para el paquete MLX concreto.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs Llama-3.2-3B-Instruct MLX 6-bit | 3,21 B | 8k (cuantizado) | 2,77 GB | Llama 3.2 Community | HF, descargas: 475 |
| Xylolabs Llama-3.2-3B-Instruct MLX 8-bit | 3,21 B | 8k (cuantizado) | 3,41 GB | Llama 3.2 Community | HF |
| Xylolabs Llama-3.2-3B-Instruct MLX 4-bit | 3,21 B | 8k (cuantizado) | 1,85 GB | Llama 3.2 Community | HF |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21 B | 128k | No disponible | Llama 3.2 Community | HF |

La variante de 6 bits se situa entre la de 8 bits (mayor fidelidad numerica, 47 % mas de peso) y la de 4 bits (mucho menor fidelidad: KL de 0,037574 frente a 0,001929). No hay datos comparativos con modelos de otros proveedores.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 3B parametros: es adecuado para prototipos y asistencia ligera, no para tareas de alta precision sin verificacion.
- Ventana de contexto reducida a 8k tokens en la version cuantizada frente a los 128k de la version BF16; esto invalida casos de uso que requieran documentos muy largos.
- Sesgos no cuantificados: no se han publicado analisis de sesgo especificos para esta cuantizacion.
- Licencia Llama 3.2 Community: es comercial pero personalizada, incluye una Acceptable Use Policy y umbrales de uso (por ejemplo, necesidades de atribucion "Built with Llama"); revisar los terminos antes de produccion.
- Compatibilidad limitada al ecosistema MLX: no es directamente usable en vLLM, TGI o llama.cpp sin conversion previa.
- Los recuentos de parametros no han sido verificados por el autor; no inferir VRAM a partir del tamano de repo.
- La cuantizacion puede degradar tareas no supervisadas por los tests de fidelidad (WikiText-2, chat, held-out); no se han publicado metricas de codigo, matematicas ni agentes.
- No hay documentado soporte de tool calling formal en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia Model Zoo del autor: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Llama recipes: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arxiv): https://arxiv.org/abs/2204.05149
- Paper referenciado (arxiv): https://arxiv.org/abs/2405.16406
