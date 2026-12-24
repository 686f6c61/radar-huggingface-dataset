# Xylolabs/gpt-oss-20b-MLX-8bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-8bit es una cuantizacion en 8 bits del modelo openai/gpt-oss-20b, empaquetada en formato MLX y safetensors para su ejecucion con la libreria mlx-lm sobre el framework MLX de Apple. El trabajo lo publica Xylolabs, no OpenAI: se trata de una conversion de los pesos originales (expertos en MXFP4 y resto en BF16) a un formato de 8 bits que ocupa 12,076 GB en disco y mantiene una fidelidad alta frente al modelo de referencia. Se distribuye bajo licencia Apache 2.0, la misma del modelo base.

El valor practico de esta ficha es que permite ejecutar un modelo de arquitectura de mezcla de expertos (MoE) de 20.000 millones de parametros en Apple Silicon con memoria unificada, algo que en BF16 completo no cabria con comodidad. La cuantizacion reportada mantiene una divergencia KL media de 0,050752 en WikiText-2 y una coincidencia top-1 del 86,03 %, ademas de superar 7 de 7 comprobaciones de respuesta en el conjunto de evaluacion del autor. Es relevante ahora porque MLX se ha consolidado como la via principal para inferencia local en Mac y porque la comunidad necesita variantes cuantizadas verificadas de modelos abiertos recientes, mas alla de las conversiones a GGUF.

La ficha cubre la variante de 8 bits; el autor publica tambien variantes de 6, 4 y 3 bits en el mismo espacio de nombres de Hugging Face, con tablas comparativas de fidelidad y tamanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de openai/gpt-oss-20b; la model card no detalla la configuracion interna |
| Parametros totales | 20.000 millones (segun el nombre del modelo base openai/gpt-oss-20b); recuento sin verificar en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K, segun la tabla de recomendaciones de hardware de la model card |
| Tipos de cuantizacion | 8 bits (esta variante); el autor ofrece tambien 6, 4 y 3 bits en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con ficheros LICENSE, USAGE_POLICY y NOTICE en el repositorio) |
| Formato de pesos | MLX + safetensors |
| Tamano en disco | 12,076 GB |
| Libreria de inferencia | mlx-lm (probado con la version 0.32.2) |
| Pipeline | text-generation (conversacional) |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada, no un entrenamiento nuevo. Los pesos proceden de openai/gpt-oss-20b, un modelo de mezcla de expertos cuyo checkpoint original almacena los expertos en MXFP4 y el resto de pesos en BF16. Xylolabs reempaqueta esos pesos en 8 bits para MLX, de modo que el resultado se carga con mlx-lm y se ejecuta de forma nativa en Apple Silicon.

No hay informacion disponible sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos, la composicion del dataset ni sobre procesos de RLHF o DPO. Tampoco se describe en la informacion proporcionada ninguna innovacion tecnica adicional del modelo base, como decodificacion especulativa o mecanismos de atencion especificos. La contribucion tecnica documentada por el autor se limita al proceso de cuantizacion y a su evaluacion de fidelidad: el modelo de 8 bits alcanza una KL media de 0,050752 en WikiText-2 con un 86,03 % de coincidencia top-1 frente a los pesos originales, y 0,051645 de KL con 88,58 % de top-1 en el conjunto held-out.

En el modo conversacional la KL sube a 0,070100 con un 85,93 % de top-1, lo que indica que la cuantizacion afecta algo mas a las distribuciones en formato de chat que en texto continuo. En todas las variantes evaluadas, el autor reporta 7 de 7 aciertos en la comprobacion de respuestas.

## Capacidades

- Generacion de texto en modo conversacional y de completado, segun el pipeline declarado (text-generation) y el etiquetado como modelo conversacional.
- Razonamiento y generacion de codigo o matematicas: no hay documentacion especifica en la informacion disponible; las capacidades concretas del modelo base openai/gpt-oss-20b no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio aparece vacio.
- Modo de pensamiento con etiquetas think: no se menciona en la model card.
- Vision o audio: no disponible; el pipeline es exclusivamente de texto.
- Ejecucion local en Apple Silicon mediante mlx-lm sobre MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con mlx-lm y responde en modo chat con hasta 32K de contexto, lo que permite mantener conversaciones largas sin salir del equipo ni enviar datos a la nube.
- Prototipado de aplicaciones de IA en equipos Apple: al usar el mismo stack MLX que el resto del ecosistema ml-explore, sirve para desarrollar y depurar prompts o pipelines antes de llevarlos a produccion en otros entornos.
- Procesamiento de documentos largos en local: con 32K de contexto y 12,1 GB de pesos, cabe procesar informes, contratos o articulos completos en un Mac con 128 GB de memoria unificada o superior, segun la tabla de hardware del autor.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y top-1 para 8, 6, 4 y 3 bits, lo que convierte esta variante en una referencia para medir el coste de fidelidad de reducir precision en despliegues propios.
- Generacion de texto por lotes en local sin GPU dedicada: al ejecutarse sobre Metal en Apple Silicon, permite automatizar tareas de redaccion o resumen en un portatil o en un Mac mini sin depender de tarjetas graficas NVIDIA.
- Uso educativo e investigacion reproducible: el repositorio incluye LICENSE, USAGE_POLICY y NOTICE bajo Apache 2.0, lo que facilita su inclusion en cursos, talleres o trabajos academicos que necesiten un modelo abierto ejecutable en hardware asequible.
- Base para fine-tuneo o destilacion: el formato safetensors cuantizado permitiria reutilizarlo como punto de partida en flujos con mlx-lm, si bien la informacion proporcionada no documenta recetas de ajuste.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a los pesos originales (expertos en MXFP4, resto en BF16), no benchmarks de tareas como MMLU o HumanEval. La tabla siguiente reproduce los datos disponibles:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- Memoria: el fichero de 8 bits ocupa 12,076 GB; el autor recomienda esta variante para Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, con una ventana de contexto de 32K.
- GPU recomendadas: el modelo esta preparado para Apple Silicon (M-series) a traves de MLX; no hay informacion sobre ejecucion en GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: es ejecutable en equipos Apple Silicon con memoria unificada suficiente para 12,1 GB de pesos mas la cache de clave-valor del contexto; la model card solo documenta configuraciones desde 128 GB.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate con la version 0.32.2), y el resto del ecosistema MLX/MLX-LM. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX de forma nativa.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 12,1 GB en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato / ejecucion |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-8bit | 20.000 M (recuento sin verificar) | 32K | 12,076 GB | Apache 2.0 | MLX + safetensors (mlx-lm) |
| Xylolabs/gpt-oss-20b-MLX-6bit | 20.000 M (recuento sin verificar) | 32K | 11,772 GB | Apache 2.0 | MLX + safetensors (mlx-lm) |
| Xylolabs/gpt-oss-20b-MLX-4bit | 20.000 M (recuento sin verificar) | 32K | 11,468 GB | Apache 2.0 | MLX + safetensors (mlx-lm) |
| Xylolabs/gpt-oss-20b-MLX-3bit | 20.000 M (recuento sin verificar) | 32K | 9,981 GB | Apache 2.0 | MLX + safetensors (mlx-lm) |
| openai/gpt-oss-20b (original) | 20.000 M (recuento sin verificar) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | safetensors, expertos en MXFP4 y resto en BF16 |

No se dispone de datos de rendimiento en tareas estandar para comparar con otros modelos de 20.000 millones de parametros o de la misma categoria; la informacion proporcionada solo permite comparar fidelidad entre las cuantizaciones de Xylolabs y frente a los pesos originales.

## Limitaciones y advertencias

- Al ser una cuantizacion de 8 bits, existe degradacion medible frente a los pesos originales: KL media de 0,050752 en WikiText-2 y de 0,070100 en modo chat.
- El etiquetado del repositorio indica "4-bit" ademas de "quantized", pese a que el nombre del modelo y la documentacion describen una cuantizacion de 8 bits; conviene verificar la configuracion real antes de desplegarlo.
- El recuento de parametros de 20.000 millones procede del nombre del modelo base y no esta verificado en la ficha; no se deben inferir tamanos de pesos o de VRAM a partir de el.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos del modelo.
- No hay datos de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K), por lo que la calidad real frente a otros modelos de su clase no esta acreditada en la informacion disponible.
- El alcance de despliegue esta limitado a MLX/mlx-lm y a Apple Silicon; no hay soporte documentado para servidores Linux con GPU NVIDIA.
- Aunque la licencia es Apache 2.0, el repositorio incluye ademas un fichero USAGE_POLICY que conviene revisar antes de usar el modelo en produccion o en casos de uso comercial concretos.
- La model card solo documenta configuraciones de Apple Silicon con 128 GB o mas de memoria unificada; el comportamiento en equipos con menos memoria no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante de 6 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Tabla completa de benchmarks del autor: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
