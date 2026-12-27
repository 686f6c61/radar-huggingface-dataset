# Xylolabs/Qwen2.5-14B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen2.5-14B (commit `97e1e763`), empaquetada en formato MLX para su ejecucion en Apple Silicon mediante mlx-lm. La desarrolla el usuario Xylolabs y se publica en Hugging Face con licencia Apache 2.0, sin fecha de disponibilidad adicional. El repo ocupa 15,7 GB y el peso cuantizado se documenta en 15,69 GB, lo que exige equipos con 24 GB o mas de memoria unificada para contextos de 8K y 36 GB en adelante para 32K.

El modelo resuelve el problema de ejecutar un transformer de 14 mil millones de parametros de la familia Qwen2.5 en Mac con aceleracion nativa de Apple (Metal/MLX) manteniendo una fidelidad muy alta respecto al original en BF16: KL media de 0,001686 y 97,65% de coincidencia top-1 en WikiText-2. El autor lo publica como pareja del modelo 4 bits (OBS), ofreciendo una alternativa mas fiel pero de mayor huella de memoria.

La relevancia actual estriba en la adopcion creciente de Apple Silicon para inferencia local de modelos open source y en la necesidad de variantes cuantizadas verificadas numericamente. La arquitectura subyacente es Qwen2 transformer decoder-only (no MoE) con atencion por ventanas y RoPE, base de Qwen2.5. El contexto nativo de Qwen2.5-14B asciende a 131.072 tokens en la variante oficial, aunque la model card de esta ficha solo documenta exploracion de hasta 32K en funcion de la memoria del equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion MLX 8-bit affine g=64, normas/escalas/sesgos en BF16 |
| Parametros totales | 14 mil millones (heredados de Qwen/Qwen2.5-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32K segun hardware documentado (8K con 24 GB) |
| Tipos de cuantizacion | 8-bit MLX (disponible variante hermana 4-bit OBS) |
| Idiomas soportados | no disponible en la model card (Qwen2.5 declara soporte multilingue en su modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`), repo de 15,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente Qwen/Qwen2.5-14B es un transformer decoder-only con atencion por ventanas (sliding window) y RoPE, desarrollado por Alibaba Qwen. Esta ficha no reentrena el modelo: aplica una cuantizacion post-entrenamiento en 8 bits mediante MLX, con cuantizacion affine de grupo 64 y manteniendo normas, escalas y sesgos en BF16. El commit base es `97e1e763` de Qwen/Qwen2.5-14B.

El autor ha validado la fidelidad frente al BF16 midiendo divergencia KL media y concordancia top-1 en WikiText-2 y prosa reservada. Los detalles de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) no se reproducen en la model card de esta cuantizacion y constan bajo la responsabilidad del modelo base; por tanto se consideran "no disponibles" a efectos de esta ficha.

## Capacidades

- Generacion de texto en modo chat y completion, heredada de Qwen2.5-14B.
- Razonamiento y comprension de lenguaje natural.
- Generacion de codigo (capacidad conocida de la familia Qwen2.5, no verificada en esta cuantizacion).
- Matematicas y tareas de conocimiento general (capacidades del modelo base, no testeadas en la model card).
- Soporte multilingue heredado (la model card no detalla idiomas concretos).
- No consta soporte explicito de tool calling, function calling ni modo de razonamiento en la documentacion de esta cuantizacion.
- Compatible con el ecosistema mlx-lm para inferencia local en Apple Silicon.

## Casos de uso

- Inferencia local en MacBook Pro o Mac mini: ejecutar chat interactivo con el modelo en equipos de 24 GB mediante `mlx_lm.generate`, aprovechando la aceleracion nativa de MLX y la fidelidad de 97,65% de coincidencia top-1 respecto al BF16.
- Prototipado en portatil sin GPU NVIDIA: servir el modelo como servicio experimental para generar texto, resumenes o codigo en un entorno de desarrollo macOS, con la ventaja de trabajar sin conexion a la nube.
- Evaluacion de calidad de cuantizaciones: usar este modelo como referencia frente a la variante 4-bit OBS (8,54 GB) del mismo autor para decidir compromisos entre memoria y fidelidad.
- Generacion de codigo asistida en editores sobre Apple Silicon: integrar el modelo en flujos locales tipo completado de codigo o chat con archivos, con hasta 32K de contexto en Mac de 36 GB o superiores.
- Analisis de documentos largos en local: aprovechar los 32K de contexto documentados en equipos de 48 GB o mas para tareas de resumen, extraccion y Q&A sobre textos corporativos con requisitos de privacidad.
- Educacion e investigacion sobre cuantizacion: estudiar la tecnica MLX 8-bit affine g=64 y sus metricas de divergencia KL frente al BF16 como material didactico reproducible.
- Automatizacion de tareas de procesamiento de lenguaje en lotes: completar prompts en scripts Python con mlx-lm sin dependencia de infraestructura en la nube, siempre que el hardware lo permita.

## Benchmarks y rendimiento

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64) | 15,69 GB | 0,001686 | 97,65% | 0,000745 | 98,23% |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,0688 | 90,77% | 0,01517 | 94,10% |

Estos datos provienen de la model card del autor y miden fidelidad respecto al modelo BF16 de referencia, no rendimiento en benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima documentada: 24 GB para 8K de contexto (MacBook Pro / Mac mini).
- 36, 48, 64, 128 y 256 GB de memoria unificada: 32K de contexto segun tabla del autor.
- Tamaño del peso cuantizado: 15,69 GB, por lo que es inviable en equipos con menos de 24 GB.
- GPU NVIDIA/A100/H100: no aplica directamente; esta cuantizacion esta orientada a Apple Silicon con MLX. Alternativa: usar Qwen/Qwen2.5-14B con vLLM, TGI o llama.cpp sobre CUDA.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), compatible con el ecosistema MLX; no se documentan integraciones con vLLM, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14B | hasta 32K segun hardware | MLX safetensors | Apache 2.0 | Foco en Apple Silicon, 15,69 GB, top-1 97,65% WikiText-2 |
| Xylolabs/Qwen2.5-14B-MLX-4bit (OBS) | 14B | no documentado | MLX safetensors | Apache 2.0 | 8,54 GB, top-1 90,77% WikiText-2 |
| Qwen/Qwen2.5-14B (BF16 original) | 14B | 131.072 tokens (oficial Qwen2.5) | safetensors BF16 | Apache 2.0 | Referencia; requiere ~28 GB+ en BF16 |

No se dispone de datos comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha validado en Apple Silicon con MLX; el uso en CUDA requeriria recurrir al modelo base o a otra cuantizacion.
- La fidelidad se evalua respecto al BF16 en WikiText-2 y prosa; no se han testado tareas de codigo, razonamiento, matematica ni benchmarks estandar, por lo que la calidad final en esos dominios puede degradarse frente al original.
- Los sesgos y la tendencia a alucinar heredados de Qwen2.5-14B no se mitigan con la cuantizacion; el modelo puede generar contenido falso o sesgado.
- La model card no detalla idiomas ni su calidad relativa; el soporte multilingue es el del modelo base, no verificado aqui.
- El contexto documentado se limita a 32K en funcion de memoria; no se confirma en esta variante la ventana de 131.072 tokens que declara Qwen2.5 oficial.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar los terminos del modelo base Qwen2.5-14B para obligaciones adicionales de atribucion.
- El repo tiene 15,7 GB, lo que exige espacio en disco y ancho de banda de descarga considerables; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el.
- No se ha documentado soporte de tool calling ni de agentes, por lo que integrarlo en flujos complejos puede requerir validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Repositorio base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Variante 4 bits hermana: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Guia del autor en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
