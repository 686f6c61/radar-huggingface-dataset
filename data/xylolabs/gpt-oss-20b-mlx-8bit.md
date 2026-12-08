# Xylolabs/gpt-oss-20b-MLX-8bit

## Resumen

gpt-oss-20b-MLX-8bit es una cuantización en 8 bits del modelo openai/gpt-oss-20b, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en hardware de Apple silicon mediante la librería mlx-lm. El modelo original es un transformer de 20.914.755.648 parámetros (aproximadamente 20,9 mil millones) desarrollado por OpenAI, y esta versión preserva la arquitectura y los pesos del modelo base, sustituyendo la representación numérica de los mismos por una cuantización de 8 bits.

El problema que resuelve esta ficha es el de la eficiencia de despliegue: el repositorio ocupa 12,1 GB, lo que permite ejecutar un modelo de casi 21 mil millones de parámetros en equipos Apple silicon con memoria unificada de 128 GB o superior, sin necesidad de GPUs dedicadas. La model card declara una ventana de contexto de 32K tokens para esta variante y ofrece métricas de fidelidad frente a los pesos originales (divergencia KL y top-1 agreement) sobre WikiText-2, un conjunto de chat y un conjunto held-out.

La relevancia actual radica en que es una de las pocas alternativas cuantizadas en 8 bits disponibles en formato MLX para el ecosistema gpt-oss, con licencia Apache 2.0 y una tabla comparativa explícita frente a su variante de 4 bits. No obstante, la información pública proporcionada es escasa: no hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K), no se detallan los idiomas soportados y la model card no describe el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base openai/gpt-oss-20b; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.755.648 (aproximadamente 20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 8 bits (esta variante); existe una variante de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del openai/gpt-oss-20b. La model card indica que los pesos originales emplean expertos en formato MXFP4 y el resto de pesos en BF16, y que esta version los reemplaza por una cuantizacion uniforme de 8 bits ejecutable con mlx-lm 0.32.2 sobre MLX. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; esos datos corresponden a la model card del modelo original, que no forma parte de la informacion suministrada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion y su evaluacion de fidelidad. El autor reporta metricas de divergencia KL y de acuerdo top-1 frente a los pesos originales en tres conjuntos: WikiText-2, un conjunto de chat y un conjunto held-out. Para esta variante de 8 bits, la tabla de la model card muestra KL de 0,069925 en WikiText-2 con top-1 del 85,13%, KL de 0,103656 en chat con top-1 del 89,75% y KL de 0,074301 en held-out con top-1 del 83,04%. La variante de 4 bits del mismo autor obtiene valores peores (KL de 0,114787, 0,145192 y 0,115458 respectivamente), lo que sugiere que el salto de 4 a 8 bits mejora la fidelidad de forma medible a costa de un mayor tamano de archivo.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation y la etiqueta conversational indica uso en dialogos multi-turno.
- Razonamiento y codigo: no hay evidencia especifica en la informacion proporcionada sobre rendimiento en tareas de codigo o matematicas; las capacidades heredadas del modelo base no estan documentadas en esta ficha.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local en Apple silicon: capacidad operativa confirmada mediante mlx-lm y el comando `mlx_lm.generate`.

## Casos de uso

- Prototipado local en Mac: un desarrollador con un Mac de 128 GB de memoria unificada puede descargar el repositorio de 12,1 GB y ejecutar generacion de texto con `mlx_lm.generate`, sin GPU dedicada ni servicios en la nube, lo que acelera la iteracion sobre prompts y plantillas.
- Asistentes conversacionales de escritorio: la etiqueta conversational y la ventana de 32K permiten mantener dialogos multi-turno con historial extenso en una aplicacion nativa de macOS que integre mlx-lm.
- Evaluacion de fidelidad de cuantizaciones: los datos de KL y top-1 de la model card sirven como referencia para comparar pipelines de cuantizacion propios frente a los pesos originales en WikiText-2 y conjuntos de chat.
- Procesamiento de documentos largos en local: con 32K tokens de contexto, el modelo puede resumir o extraer informacion de documentos de decenas de paginas sin salir del equipo del usuario, util en entornos con requisitos de privacidad.
- Experimentacion academica con modelos de ~20B en hardware de consumo: investigadores sin acceso a clústeres pueden reproducir experimentos de prompting y analisis de comportamiento sobre una variante de 8 bits con licencia Apache 2.0.
- Integracion en herramientas de desarrollo para macOS: al estar empaquetado para MLX, encaja en scripts y aplicaciones Swift o Python que ya usan el stack de Apple para inferencia local, evitando dependencias de CUDA.
- Base para ajuste fino ligero: al ser pesos safetensors con licencia permisiva, puede servir como punto de partida para experimentos de adaptacion, aunque no se documenta soporte oficial de fine-tuning en la model card.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion, no benchmarks de tareas estandar. Se reproducen a continuacion:

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit |
|---|---:|---:|
| Tamano | 12,08 GB | 11,468136 GB |
| WikiText-2 KL | 0,069925 | 0,114787 |
| WikiText-2 top-1 | 85,13% | 78,069% |
| Chat KL | 0,103656 | 0,145192 |
| Chat top-1 | 89,75% | 77,137% |
| Held-out KL | 0,074301 | 0,115458 |
| Held-out top-1 | 83,04% | 77,765% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 12,1 GB; la model card recomienda Apple silicon con 128 GB de memoria unificada (y lista tambien 256 GB y 512 GB como compatibles).
- GPU recomendadas: no se documentan GPU NVIDIA ni AMD; el formato MLX esta orientado a chips de Apple (series M).
- Cabe en GPU de consumo: no hay informacion sobre ejecucion en GPUs de consumo tipo RTX 4090; el soporte declarado es Apple silicon.
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-8bit | ~20,9B | 32K | 8 bits | Apache 2.0 | safetensors MLX | Hugging Face |
| Xylolabs/gpt-oss-20b-MLX-4bit | ~20,9B (base) | no disponible | 4 bits | Apache 2.0 | safetensors MLX | Hugging Face |
| openai/gpt-oss-20b (original) | ~20,9B | no disponible en esta ficha | MXFP4 en expertos, BF16 en el resto | Apache 2.0 | safetensors | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos alternativos de otros autores. No se dispone de comparaciones de rendimiento en tareas frente a modelos de tamano similar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de esta cuantizacion; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo, puede producir contenido incorrecto con apariencia de veracidad.
- La cuantizacion de 8 bits introduce una divergencia medible frente a los pesos originales (KL de 0,069925 en WikiText-2, top-1 del 85,13%), por lo que no es equivalente bit a bit al modelo base.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado fuera del ingles sin evaluacion previa.
- La licencia Apache 2.0 es permisiva para uso comercial, pero la model card remite a los archivos `LICENSE`, `USAGE_POLICY` y `NOTICE`, que deben revisarse antes de desplegar en produccion.
- El formato MLX limita el despliegue a hardware Apple; no es portable a servidores con GPU NVIDIA sin conversion adicional.
- No hay informacion sobre tool calling, modo thinking ni soporte de agentes, lo que impide asumir estas capacidades en produccion.
- No se publican datos de latencia ni throughput, por lo que el dimensionamiento de un servicio requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del proceso de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/blob/main/BENCHMARKS.md
