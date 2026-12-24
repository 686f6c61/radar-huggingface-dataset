# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen2.5-7B-Instruct-1M, pensada para ejecutarse en Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio). El modelo base es un transformer denso de la familia Qwen2.5, ajustado para instrucciones y con una ventana de contexto extendida de hasta 1 millon de tokens segun su denominacion "1M". Xylolabs aplica una cuantizacion mixta de 4/6/8 bits con escalas y bias en BF16, manteniendo una divergencia KL media de 0,028 frente a la referencia BF16 en WikiText-2 (91,71 % de acuerdo top-1).

La relevancia practica de esta ficha es que permite ejecutar un modelo de proposito general de 7B con ventana de contexto muy larga en memoria unificada de 16 GB o mas, algo que en BF16 seria inviable en esos equipos. El repositorio ocupa 4,4 GB y la inferencia se realiza con `mlx_lm` de Apple, por lo que el uso esta restringido al ecosistema MLX. Se publica bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), cuantizado en MLX |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo base (etiqueta "1M"); en las tablas de hardware del autor se recomienda 32K de contexto para esta cuantizacion |
| Tipos de cuantizacion | 4 bits con pesos mixtos 4/6/8 bits, cuantizacion affine con grupo g=64, normas, escalas y bias en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de aproximadamente 7.000 millones de parametros (sin recuento verificado en esta ficha) con la atencion por ventanas y RoPE caracteristicas de Qwen2. El "1M" hace referencia a la extension de la ventana de contexto hasta 1.000.000 de tokens realizada por el equipo de Qwen sobre la version Instruct, con un ajuste especifico para manejar secuencias muy largas. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

La diferencia de esta variante respecto al modelo original es la cuantizacion. Xylolabs emplea un esquema de pesos mixtos (4/6/8 bits) con cuantizacion affine de grupo 64 y parametros de normalizacion y escalas en BF16. En la model card se reportan metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,028371 en WikiText-2 y 0,021682 en prosa reservada, con un acuerdo top-1 del 91,71 % y 93,14 % respectivamente. El repo tambien enlaza una variante de 8 bits del mismo autor, con KL de 0,00133 y acuerdo top-1 del 97,58 % en WikiText-2, util como alternativa de mayor precision cuando la memoria lo permite.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas no especificados en la ficha; el modelo base Qwen2.5 es multilingue).
- Razonamiento, matematicas y generacion de codigo heredados del modelo base Qwen2.5-7B-Instruct-1M.
- Ventana de contexto muy larga (hasta 1M de tokens en el modelo base), adecuada para documentos extensos y conversaciones multi-turno largas.
- Soporte de modo de razonamiento con etiquetas think heredado del modelo base.
- Compatibilidad con el ecosistema MLX (`mlx_lm`), lo que permite generar con un comando `mlx_lm.generate`.
- Capacidades de instruccion verificadas por la ficha del modelo base, pero no documentadas de forma especifica en esta cuantizacion.
- Soporte de tool calling no documentado explicitamente en la model card de esta variante.

## Casos de uso

- Analisis de documentos largos en local en un Mac: el modelo base admite hasta 1M de tokens de contexto, por lo que se puede cargar un libro o un informe extenso y hacer preguntas sobre el en un MacBook Pro con 24 GB o mas; la cuantizacion a 4 bits mantiene la memoria manejable.
- Asistentes conversacionales privados en Apple Silicon: al ejecutarse en MLX sobre memoria unificada, no requieren servicios en la nube ni GPU dedicada, lo que resulta util para prototipos con requisitos de privacidad.
- Resumen y extraccion de informacion de contratos o papers: se procesan en una sola pasada gracias a la ventana extendida, sin necesidad de trocear el texto en fragmentos.
- Evaluacion de cuantizaciones en I+D: las metricas KL y top-1 publicadas permiten comparar el impacto de la cuantizacion 4-bit frente a BF16 y frente a la variante 8-bit del mismo autor, como referencia para investigacion sobre compresion de modelos.
- Generacion de codigo en portatiles Mac: el modelo base tiene buen desempeno en programacion, y la cuantizacion reduce la huella a 4,39 GB de pesos, lo que permite tener margen de memoria para el entorno de desarrollo.
- Chat multi-turno con memoria larga en clientes o asistentes: el contexto de 32K recomendado por el autor para esta variante permite conversaciones extensas con historial completo sin truncar.
- Prototipado de agentes locales: aunque la model card no documenta tool calling en esta cuantizacion, el modelo base Qwen2.5-Instruct soporta function calling, por lo que puede integrarse en flujos de agentes ejecutados en local.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de MMLU, HumanEval o GSM8K en esta variante. Se transcriben los datos disponibles:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---|---|---|---|---|
| Xylolabs MLX 4-bit (mixta 4/6/8) | 4,39 GB | 0,028371 | 91,71 % | 0,021682 | 93,14 % |
| Xylolabs MLX 8-bit | 8,09 GB | 0,00133 | 97,58 % | 0,00109 | 98,08 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini, segun la tabla del autor; con 16 GB el modelo cabe pero deja poco margen, por lo que conviene vigilar el contexto.
- Hardware probado por el autor: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada; en todas las configuraciones listadas la ventana de contexto recomendada es de 32K.
- Tamano en disco: 4,4 GB de repositorio; los pesos cuantizados ocupan 4,39 GB.
- No cabe en GPU consumer NVIDIA via MLX; para usar en esas GPU habria que recurrir a otro formato (GGUF o safetensors estandar) del modelo base.
- Despliegue: `mlx_lm.generate` (Apple MLX); tambien es posible usar `mlx-lm` como libreria Python. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan soportados por este formato de pesos.
- Latencia y throughput: no se proporcionan datos en la informacion disponible.
- Contexto efectivo recomendado: 32K segun la tabla de hardware del autor, muy por debajo del maximo de 1M del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | no disponible (base ~7B) | 1M (32K recomendado) | MLX safetensors, 4-bit mixto | Apache 2.0 | Hugging Face, 282 descargas |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | no disponible (base ~7B) | 1M (32K recomendado) | MLX safetensors, 8-bit | Apache 2.0 | Hugging Face (enlazado en la model card) |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | ~7B | 1M | safetensors BF16 | Apache 2.0 | Hugging Face oficial Qwen |
| Qwen/Qwen2.5-7B-Instruct (sin 1M) | ~7B | 128K aprox. (no disponible en esta ficha) | safetensors | Apache 2.0 | Hugging Face |

La variante 4-bit sacrifica fidelidad (KL 0,028 frente a 0,0013 de la 8-bit) a cambio de reducir el peso de 8,09 GB a 4,39 GB, lo que permite ejecutarla en Macs de 16 GB. Frente al modelo base en BF16, la ventaja es la memoria unificada necesaria; el modelo base requeriria aproximadamente el doble de espacio y no cabria en configuraciones de 16 GB.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: divergencia KL media de 0,028 y 91,71 % de acuerdo top-1 en WikiText-2 frente a BF16; para tareas sensibles a la precision conviene usar la variante 8-bit.
- El formato esta limitado al ecosistema MLX de Apple; no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI.
- El contexto recomendado por el autor para esta variante es 32K, considerablemente inferior al maximo de 1M del modelo base; en Macs con poca memoria unificado, usar contexto mas largo puede provocar errores de memoria.
- La model card no documenta sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma; al heredar del modelo base Qwen2.5-7B-Instruct-1M, se aplican los caveats de este.
- Idiomas soportados: no disponibles; aunque Qwen2.5 es multilingue, no se especifica la lista en esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar tambien las condiciones del modelo base Qwen2.5-7B-Instruct-1M.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Recomendado para prototipos y desarrollo en local, no para despliegues de alta concurrencia sin un runtime compatible y datos de throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Guia de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-4bit/
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- Repositorio de utilidades de cuantizacion (enlazado en la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Documento BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit/blob/main/BENCHMARKS.md
