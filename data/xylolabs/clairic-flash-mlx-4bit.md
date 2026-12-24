# Xylolabs/clairic-flash-MLX-4bit

## Resumen

clairic-flash-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo multimodal Cloudflare/clairic-flash (revision `36ad68b9`), realizada por Xylolabs para ejecucion en Apple Silicon. El modelo base es de tipo image-text-to-text, es decir, recibe imagenes y texto y genera texto conversacional; esta version cuantizada conserva ese pipeline y anade soporte nativo para la libreria ml-explore/mlx-lm.

La relevancia de esta variante es practica: reduce el modelo base a un repositorio de 5,2 GB (frente a los pesos BF16 de referencia) mediante cuantizacion mixta 4/6/8 bits con escalas y sesgos en BF16, de modo que un equipo con 16 GB de memoria unificada puede ejecutarlo con una ventana de contexto de 32K. La cuantizacion se ha validado frente a la referencia BF16 con metricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada.

La ficha se centra en los datos publicados en la model card y en los metadatos de Hugging Face; los detalles de arquitectura interna del modelo base que no aparecen en esa informacion se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia: qwen3_5; multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit en cuantizacion mixta afina con grupo g=64 (OBS); normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Cloudflare/clairic-flash, ni el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico disponible es la etiqueta `qwen3_5` en los metadatos de Hugging Face, que apunta a la familia Qwen 3.5, y la etiqueta de pipeline `image-text-to-text`, que confirma que el modelo procesa imagenes y texto de forma conjunta.

Sobre el proceso de cuantizacion aplicado por Xylolabs si hay informacion concreta: se trata de una cuantizacion denominada "Xylolabs MLX 4-bit OBS" con precisiones mixtas (4, 6 y 8 bits), bloques de grupo g=64, y normas, escalas y sesgos mantenidos en BF16. El peso resultante ocupa 5,14 GB. La calidad frente a BF16 se mide con divergencia KL media y acuerdo top-1 por token: 0,028139 de KL y 92,67 % de top-1 en WikiText-2, y 0,029051 de KL y 92,46 % de top-1 en prosa reservada.

## Capacidades

- Generacion de texto conversacional multi-turno, con el rol de asistente indicado en la etiqueta `conversational`.
- Comprension de imagenes combinadas con texto (image-text-to-text): descripcion de imagenes, preguntas sobre contenido visual y razonamiento sobre entradas mixtas.
- Cuantizacion mixta que privilegia las capas mas sensibles (4/6/8 bits) para reducir la perdida de precision respecto a BF16.
- Ejecucion nativa en Apple Silicon mediante MLX, con la instruccion `mlx_lm.generate`.
- Ventana de contexto de 32K en todos los equipos listados por el autor.
- Tool calling, razonamiento matemático, uso de agentes y modo "thinking": no disponible en la informacion publicada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Clasificacion y resumen de imagenes en local: un desarrollador puede pasar capturas, documentos escaneados o fotos al modelo y obtener descripciones o extraccion de texto sin salir del portatil, gracias a los 5,14 GB de peso y al soporte MLX.
- Asistentes conversacionales en escritorio para macOS: integracion con la libreria ml-explore/mlx-lm para construir un chat multi-turno ofline con contexto de 32K, aprovechando que el modelo cabe en equipos de 16 GB de memoria unificada.
- Prototipado rapido de aplicaciones multimodales: validar pipelines de vision-lenguaje antes de depurar el modelo base BF16 o moverlos a servidores, con una perdida de calidad medible (92,67 % de acuerdo top-1 en WikiText-2).
- Privacidad en el tratamiento de documentos: al ejecutarse en local, permite analizar imagenes confidenciales (facturas, informes medicos, contratos) sin enviar datos a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el par 4-bit y 8-bit del mismo autor permite estudiar el compromiso entre tamano (5,14 GB) y calidad percibida en tareas concretas de vision y texto.
- Preseleccion de modelos en pipelines de investigacion: usar la variante 4-bit como filtro economico para descartar modelos antes de invertir tiempo en el base con pesos BF16.
- Generacion de codigo, atencion al cliente automatizada y agentes: no hay evidencia publicada en la informacion disponible que permita recomendarlos con este modelo.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo incluye metricas de fidelidad de la cuantizacion frente a la referencia BF16.

| Metrica | Valor |
|---|---|
| Tamano de la cuantizacion | 5,14 GB |
| WikiText-2 KL (media) | 0,028139 |
| WikiText-2 top-1 | 92,67 % |
| Prosa reservada KL (media) | 0,029051 |
| Prosa reservada top-1 | 92,46 % |

Latencia y throughput: no disponibles.

## Requisitos de hardware

- Memoria unificada recomendada: segun la model card, el modelo cabe en equipos Apple Silicon con 16 GB y superiores, con contexto de 32K en todos los casos listados (16, 24, 36, 48, 64, 128 y 256 GB).
- Equipos de referencia: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con chip de la serie Apple M.
- GPU dedicadas (NVIDIA, AMD): el formato es MLX, especifico de Apple Silicon; para tarjetas dedicadas se necesitaria una conversion a otro formato, no disponible en esta informacion.
- Opciones de despliegue: ml-explore/mlx-lm (`mlx_lm.generate`). vLLM, llama.cpp, Ollama y TGI no estan mencionados; el formato safetensors + MLX sugiere su uso exclusivo en el ecosistema MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados sobre modelos comparables en la informacion proporcionada. El unico pariente documentado es la variante de 8 bits del mismo autor.

| Modelo | Precision | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-MLX-4bit | 4-bit (mixta 4/6/8) | 5,14 GB | 32K | apache-2.0 | Publicado |
| Xylolabs/clairic-flash-MLX-8bit | 8-bit | no disponible | no disponible (misma familia) | apache-2.0 | Publicado |
| Cloudflare/clairic-flash | BF16 | no disponible (mayor) | no disponible | apache-2.0 | Modelo base |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: 92,67 % de acuerdo top-1 en WikiText-2 implica que aproximadamente 1 de cada 14 tokens se desvia del modelo BF16 en promedio.
- El modelo base no documenta su dataset de entrenamiento ni si hubo alineacion (RLHF/DPO), por lo que los sesgos y la calidad de las respuestas en dominios sensibles no son verificables con la informacion disponible.
- Riesgo de alucinacion en tareas visuales y de texto: no se han publicado evaluaciones de factualidad.
- Idiomas soportados: no disponibles. No se puede garantizar un rendimiento correcto en castellano u otros idiomas sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial con obligaciones de preservar avisos y la declaracion de cambios; conviene revisar la licencia del modelo base, que tambien es apache-2.0, por si impone condiciones adicionales.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente portable a servidores x86 con GPU NVIDIA o AMD sin una conversion adicional.
- El contexto declarado (32K) esta vinculado a la tabla de hardware de la model card, no a una especificacion oficial del modelo base.
- El tamano del repositorio (5,2 GB) es superior al peso cuantizado (5,14 GB) por los archivos auxiliares; prevea ese espacio en disco.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Variante 8-bit: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/clairic-flash-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de la organizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
