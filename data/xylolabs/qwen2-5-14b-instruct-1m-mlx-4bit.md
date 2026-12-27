# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct-1M, preparada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un transformer decoder-only de 14.000 millones de parametros con una ventana de contexto nativa de 1 millon de tokens, ajustado para instrucciones y conversacion.

La version cuantizada aplica una cuantizacion mixta afina de 4, 6 y 8 bits (grupo de 64, normas, escalas y sesgos en BF16) con un tamano de repositorio de 8,54 GB, lo que reduce a la practica el requisito de memoria unificada a partir de 16 GB. Frente al checkpoint BF16 de referencia mantiene un 90,77 % de acuerdo top-1 y una divergencia KL media de 0,0566 en WikiText-2, lo que la hace util como alternativa ligera para despliegue local en MacBook Air, Mac mini y equipos Apple Silicon de sobremesa.

Su relevancia radica en que permite ejecutar un modelo de 14B con contexto muy largo en hardware de consumo de cuantia moderada, sin salir del ecosistema MLX y con soporte nativo en mlx-lm. El repo tiene 319 descargas y 0 likes en el momento de la ficha, lo que indica un uso incipiente y poca validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, Qwen2.5-14B-Instruct-1M) |
| Parametros totales | No disponible en la informacion proporcionada (el campo de recuento no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; la model card reporta 8K en equipos de 16 GB y 32K en el resto de configuraciones de la tabla de hardware |
| Tipos de cuantizacion | 4 bits mixta (4/6/8 bits, affine, grupo de 64; normas, escalas y sesgos en BF16); existe una variante 8 bits del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, pipeline text-generation) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen2.5-14B-Instruct-1M (commit 620fad32): un transformer decoder-only de la familia Qwen2.5, ajustado para instrucciones y capaz de procesar hasta 1 millon de tokens de contexto. No se detallan en la informacion disponible el numero de capas, dimension de las cabezas, composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

El trabajo especifico de esta ficha es la cuantizacion. La model card describe una cuantizacion de precision mixta (4, 6 y 8 bits) con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16, y etiqueta la dosis como "OBS". Frente al registro BF16, la cuantizacion obtiene 0,056638 de KL media y 90,77 % de acuerdo top-1 en WikiText-2, y 0,019256 de KL media y 93,36 % de acuerdo top-1 en texto inedito (held-out prose). La variante hermana de 8 bits, con 15,69 GB, alcanza 0,001633 de KL y 97,735 % de agreement top-1 en WikiText-2.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen2.5-14B-Instruct-1M; no se reportan evaluaciones especificas tras la cuantizacion.
- Procesamiento de contexto largo: el checkpoint base llega a 1 millon de tokens; en esta cuantizacion la model card reporta ventanas de 8K (16 GB) y 32K (32 GB o mas).
- Ejecucion en Apple Silicon (Metal) via la libreria MLX y el paquete mlx-lm.
- Capacidades multilingues: la model card no lista idiomas; no disponible.
- Tool calling, uso de agentes o modos de razonamiento especificos no se documentan en la informacion proporcionada.
- La model card ofrece un "prompt para agentes" de codificacion que guia la descarga y ejecucion en mlx-lm, orientado a automatizar el primer arranque.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini de 16 GB: ejecutar el modelo con una ventana de 8K en un portatil o mini-PC Apple Silicon, usando MLX como backend sin depender de CUDA ni de GPU dedicada.
- Prototipado en MacBook Pro de 24-48 GB: levantar un asistente conversacional con 32K de contexto para tareas de desarrollo, resumiendo repositorios o documentos extensos localmente.
- Analisis de documentos extensos en maquina local: aprovechar la ventana de 32K (o mayor en equipos con mucha memoria unificada) para resumir, extraer entidades y responder preguntas sobre informes o manuales tecnicos sin exfiltrar datos a servicios externos.
- Generacion de codigo offline: integrar mlx-lm en un flujo local de desarrollo (por ejemplo, un asistente de linea de comandos) para autocompletar, explicar o refactorizar codigo sin conexion.
- Evaluacion de cuantizaciones por parte de investigadores: usar este checkpoint junto a la variante 8 bits para medir el impacto de la cuantizacion en tareas concretas (la model card ya publica KL y acuerdo top-1 en dos corpus).
- Automatizacion de agentes de codificacion: la model card incluye un prompt listo para que un agente de codigo descargue y ejecute el modelo en mlx-lm, adecuado para entornos de CI o pipelines de evaluacion en macOS.
- Experimentos de investigacion con contexto largo en hardware de consumo: comparar comportamiento con ventanas de 8K o 32K frente al BF16, manteniendo el coste de memoria por debajo de los 9 GB.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (divergencia KL media y acuerdo top-1), no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Quant | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8 bits, grupo 64, BF16 en normas/escalas/sesgos) | 8,54 GB | 0,056638 | 90,77 % | 0,019256 | 93,36 % |
| Xylolabs MLX 8-bit | 15,69 GB | 0,001633 | 97,735 % | 0,000921 | 98,206 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 16 GB permiten ejecutar el modelo con 8K de contexto; 24, 36, 48, 64 y 128 GB con 32K de contexto (tabla de hardware de la model card; los valores para Mac Studio Ultra de 256 GB quedan fuera de la ventana escalonada).
- GPU: no requiere GPU discreta; esta pensado para Apple Silicon (chips M1/M2/M3/M4 de MacBook y Mac Studio). No es un formato ejecutable en CUDA con vLLM o TGI.
- Tamano en disco: 8,54 GB de pesos, dentro de un repositorio de 8,5 GB en safetensors MLX.
- Despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit --prompt "Hello"`), más el runbook de Model Zoo de Xylolabs.
- Latencia y throughput: no disponible en la informacion proporcionada.
- En cuanto a comparaciones dentro de Apple Silicon, la variante 8 bits de 15,69 GB necesita mas memoria unificada y no existe una version GGUF publicada por este autor; para plataformas con CUDA o x86 habria que recurrir al modelo base o a otras cuantizaciones.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Libreria / formato | Licencia | Observaciones |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 8,54 GB | 1M (base); 8K-32K segun memoria unificada | MLX / safetensors | Apache 2.0 | 4-bit mixto, OBS, MLX 4-bit OBS |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 15,69 GB | 1M (base); 32K en 24 GB+ | MLX / safetensors | Apache 2.0 | Variante 8 bits, KL 0,001633 en WikiText-2 |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | No disponible en la informacion | 1M | Hugging Face / BF16 | Apache 2.0 | Referencia BF16 de la cuantizacion |
| Modelos de 14B de otros proveedores (p. ej. familia Llama o Mistral) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No se dispone de datos para comparar en esta ficha |

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo generativo, la cuantizacion a 4 bits puede introducir artefactos; la propia model card documenta un acuerdo top-1 del 90,77 % en WikiText-2, es decir, aproximadamente 9 de cada 100 tokens predichos difieren de la referencia BF16.
- Contexto efectivo: aunque el modelo base soporta 1M, en esta cuantizacion la tabla de hardware limita el uso practico a 8K (16 GB) o 32K (24 GB o mas); no se reportan pruebas por encima de 32K.
- Idiomas no documentados: la model card no lista idiomas soportados; conviene validar la calidad multilingue antes de usar el modelo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existen obligaciones de atribucion y de licencia del modelo base; consultar los terminos del repo base Qwen/Qwen2.5-14B-Instruct-1M.
- Portabilidad: el formato MLX solo se ejecuta en Apple Silicon; en Linux con GPU NVIDIA o en CPU x86 no se puede usar directamente, y no se ha publicado equivalente GGUF por este autor.
- Validacion comunitaria escasa: 319 descargas y 0 likes; no hay evaluaciones independientes publicadas del checkpoint.
- Recuento de parametros no verificado: el campo de parametros del repo no esta validado, por lo que las cifras de memoria deben tomarse de la tabla de hardware del autor y del tamano de archivos (8,54 GB), no de un calculo sobre parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks detallados (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit/blob/main/BENCHMARKS.md
