# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit

## Resumen
Mistral-7B-Instruct-v0.3-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. El objetivo es ofrecer una version del modelo clasico de 7.248 millones de parametros que quepa comodamente en configuraciones de Apple Silicon con memoria unificada limitada, manteniendo una fidelidad razonable respecto al original en BF16. El repositorio ocupa 3.4 GB y los pesos cuantizados pesan 3.390 GB con una media de 3.74 bits por peso.

El modelo base es un transformer decoder-only de Mistral AI con 7.248.023.552 parametros, vocabulario extendido a 32768 tokens y soporte de function calling introducido en la version v0.3. La cuantizacion aplica una estrategia de precision mixta: las proyecciones `v_proj` de las 32 capas se protegen a 6 bits, los embeddings y el LM head se mantienen a 8 bits, y el resto de proyecciones de atencion y MLP se comprimen a 3 bits con reconstruccion por bloques y OBS de Hessiano completo en dos pasadas.

La relevancia de esta ficha radica en que documenta una de las pocas alternativas de 3 bits por debajo de 4.5 bpw pensadas explicitamente para equipos con poca memoria, con una evaluacion de divergencia KL frente al BF16 original que permite cuantificar la perdida de calidad antes de desplegarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta 32k tokens, pero la model card no lo confirma para esta cuantizacion) |
| Tipos de cuantizacion | MLX affine de 3 bits con precision mixta: 3 bits (q/k/o_proj y MLP), 6 bits (v_proj), 8 bits (embeddings y LM head), BF16 (RMSNorms); group size 64; 3.74 bpw de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo `model.safetensors`, 3.390 GB |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer decoder-only denso de Mistral AI con 7.248 millones de parametros, derivado de Mistral-7B-v0.3 y afinado por instrucciones. La version v0.3 amplia el vocabulario a 32768 tokens, incorpora el tokenizador v3 y anade soporte nativo de function calling. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas por Mistral AI.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reconstruccion por bloques, aplicado sobre pesos del commit `c170c708c41d` del modelo base. La asignacion de precision no es uniforme: las proyecciones de valor de atencion se elevan a 6 bits por su sensibilidad, los embeddings y el LM head se mantienen a 8 bits, y el resto del cuerpo se comprime a 3 bits. El resultado son 3.74 bits por peso y un archivo de 3.390 GB. La model card reporta divergencia KL y acuerdo top-1 frente al BF16 original, lo que permite estimar la degradacion introducida por la cuantizacion.

## Capacidades
- Generacion de texto conversacional e instruccional en formato chat.
- Razonamiento general y respuesta a preguntas.
- Generacion de codigo y matematicas basicas, heredadas del modelo base.
- Soporte de function calling y tool calling, segun la model card upstream de Mistral-7B-Instruct-v0.3.
- Capacidades multilingues del modelo base, aunque los idiomas concretos no se detallan en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking en esta cuantizacion.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm`.

## Casos de uso
- Asistente conversacional local en Mac: el modelo cabe en 3.390 GB de pesos y puede ejecutarse con `mlx-lm` en equipos Apple Silicon con 8-16 GB de memoria unificada, ideal para prototipos de chat sin conexion.
- Generacion de codigo en entornos con recursos limitados: al heredar el soporte de function calling del modelo base, puede integrarse en asistentes de edicion que invoquen herramientas locales en un portatil.
- Automatizacion de tareas de texto en portatiles: resumen, reescritura y clasificacion de documentos en local, evitando enviar datos a APIs externas.
- Desarrollo y evaluacion de pipelines MLX: sirve como referencia para comparar la calidad de cuantizaciones de 3 bits frente a las de 4, 6 y 8 bits del mismo autor antes de fijar una configuracion de produccion.
- Educacion e investigacion: permite experimentar con un LLM de 7B en hardware de consumo, util para docencia y pruebas de concepto sin GPU dedicada.
- Backend de agentes ligeros: con soporte de tool calling, puede orquestar llamadas a funciones en flujos multi-paso de baja latencia en un Mac Studio o MacBook Pro.

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad frente al BF16 original (WikiText-2: 80 fragmentos de 512 tokens; texto held-out: 40 fragmentos de 512 tokens; token inicial ID 1 por fragmento). No se reportan resultados de MMLU, HumanEval ni GSM8K para esta cuantizacion.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7.701 | 0.000540 | 98.60 | 0.000732 | 98.65 | 6/7 |
| Xylolabs MLX 6-bit | 5.957 | 0.001894 | 97.90 | 0.002579 | 97.77 | 6/7 |
| Xylolabs MLX 4-bit | 4.203 | 0.021049 | 93.50 | 0.025143 | 93.57 | 6/7 |
| Xylolabs MLX 3-bit (esta ficha) | 3.390 | 0.102687 | 86.45 | 0.133357 | 84.07 | 6/7 |

La 3-bit multiplica por cinco la divergencia KL de la 4-bit y baja el acuerdo top-1 del 93.5% al 86.45% en WikiText-2, lo que refleja el coste de bajar de 4.5 bpw.

## Requisitos de hardware
- VRAM/memoria unificada estimada: los pesos ocupan 3.390 GB; con overhead de runtime MLX y cache KV, un Mac con 8 GB de memoria unificada es el minimo practico, y 16 GB es recomendable para contextos largos.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4). No esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria oficial), con `mlx_lm.generate` como punto de entrada documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que la comparativa se limita a caracteristicas estructurales y a las metricas de fidelidad publicadas por el mismo autor.

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 3-bit | 7.248 M | no disponible | 3.390 GB | Apache 2.0 | Hugging Face |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7.248 M | no disponible | 4.203 GB | Apache 2.0 | Hugging Face |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | 7.248 M | no disponible | 5.957 GB | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7.248 M | 32k (segun model card upstream) | ~14.5 GB | Apache 2.0 | Hugging Face |

Frente a la version BF16, la 3-bit reduce el tamano aproximadamente un 77% a costa de una divergencia KL de 0.103 en WikiText-2. La 4-bit del mismo autor ofrece un mejor equilibrio calidad/tamano (KL 0.021, 4.203 GB) y es la alternativa natural si la memoria lo permite.

## Limitaciones y advertencias
- La divergencia KL de 0.103 y el acuerdo top-1 del 86.45% implican una perdida de calidad perceptible frente al BF16; no es recomendable para tareas que exijan alta fidelidad factual.
- Riesgo de alucinacion heredado del modelo base, potencialmente amplificado por la cuantizacion agresiva a 3 bits.
- La proteccion selectiva de `v_proj` a 6 bits mitiga pero no elimina la degradacion en atencion; el resto de proyecciones opera a 3 bits.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA sin reconversion.
- No se detallan los idiomas soportados; el rendimiento multilingue puede degradarse mas que el ingles tras la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar la calidad en el dominio concreto antes de desplegar.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Libreria mistral-inference: https://github.com/mistralai/mistral-inference
