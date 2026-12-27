# Xylolabs/Arete-27B-MLX-4bit

## Resumen

Arete-27B-MLX-4bit es una cuantizacion en 4 bits del modelo NousResearch/Arete-27B (revision `108f0afb`), realizada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un modelo de lenguaje de 27.000 millones de parametros orientado a generacion de texto y conversacion, publicado por NousResearch bajo licencia Apache 2.0.

Esta version cuantizada reduce el peso del repositorio a 15,49 GB (frente a los 28,58 GB de la variante de 8 bits del mismo autor), lo que permite ejecutar un modelo de 27B en equipos con unificacion de memoria de 24 GB, como un MacBook Pro o un Mac mini, a cambio de una degradacion medible de la precision: una divergencia KL media de 0,019636 y un 93,39% de coincidencia top-1 con la referencia BF16 en WikiText-2.

Su relevancia actual radica en que permite inferencia local de un modelo de 27B en hardware de consumo de Apple sin depender de GPU dedicadas ni de servicios en la nube, con un esquema de cuantizacion mixta (4/6/8 bits) optimizado por el autor y con metricas de fidelidad publicadas frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5 segun las etiquetas del repositorio; detalles no disponibles) |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K con 24 GB de memoria unificada; 32K con 36 GB o mas (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4/6/8 bits mixtos, afin con grupo g=64 (OBS), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (ejecucion con `mlx-lm`) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. El modelo original, NousResearch/Arete-27B, es un transformer de 27B de parametros; las etiquetas del repositorio lo asocian a la familia `qwen3_5`, aunque la arquitectura exacta, el numero de capas, las dimensiones internas y el contexto nativo no estan detallados en la informacion proporcionada.

El trabajo de Xylolabs consiste en una cuantizacion afin de 4 bits con asignacion mixta de precision (4, 6 y 8 bits por matriz segun su sensibilidad, con metodo OBS), escalas, sesgos y normas mantenidos en BF16, y tamano de grupo 64. El resultado se distribuye en el formato nativo de MLX. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF o DPO, ni de innovaciones tecnicas adicionales del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de texto largo, sujeto al archivo de contexto de 8K-32K segun la memoria disponible.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Cuantizacion con precision mixta: las capas sensibles se mantienen en 6 u 8 bits para limitar la perdida de calidad.
- Soporte de tool calling, modo pensamiento, vision, audio, capacidades agenticas o multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un Mac: un Mac mini con 24 GB puede cargar el modelo con 8K de contexto y servir un chat privado sin conexion, con la fidelidad del 93,39% top-1 respecto al BF16.
- Prototipado de aplicaciones de generacion de texto en desarrollo: `mlx_lm.generate` permite validar prompts y flujos conversacionales antes de escalar a GPU o a la nube.
- Generacion de texto en lote sin coste por token: con 32K de contexto en equipos de 36 GB o mas se pueden procesar documentos medianos en local.
- Investigacion sobre cuantizacion: las metricas publicadas (KL 0,019636 frente a BF16 en WikiText-2) sirven como referencia para evaluar estrategias de cuantizacion mixta en modelos de 27B.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, el modelo es adecuado para procesar texto sensible que no puede salir del equipo.
- Integracion en agentes de programacion: la model card incluye un prompt para que un agente de codigo lance el modelo con `mlx-lm`, facilitando su uso como backend en herramientas de desarrollo.
- Comparativa de precision y tamano: permite elegir entre la variante de 4 bits (15,49 GB) y la de 8 bits (28,58 GB) segun la memoria unificada disponible y la exigencia de calidad requerida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 15,49 GB | 0,019636 | 93,39% | 0,034444 | 93,48% |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001099 | 98,30% | 0,001382 | 98,72% |

## Requisitos de hardware

- Memoria unificada: 24 GB como minimo (MacBook Pro, Mac mini) con contexto de 8K; 36, 48, 64, 128 y 256 GB permiten 32K de contexto segun la tabla del autor.
- GPU: el modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no se indica compatibilidad con NVIDIA (A100, H100, RTX 4090) ni con otras plataformas.
- Cabe en hardware de consumo de Apple: si, en MacBook Pro y Mac mini desde 24 GB de memoria unificada.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Arete-27B-MLX-4bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Fidelidad vs BF16 | Licencia | Formato |
|---|---:|---:|---:|---|---|---|
| Xylolabs/Arete-27B-MLX-4bit | 27B | 15,49 GB | 8K-32K | KL 0,0196, top-1 93,39% | Apache 2.0 | MLX, safetensors |
| Xylolabs/Arete-27B-MLX-8bit | 27B | 28,58 GB | 8K-32K | KL 0,0011, top-1 98,30% | Apache 2.0 | MLX, safetensors |
| NousResearch/Arete-27B | 27B | no disponible | no disponible | referencia BF16 | Apache 2.0 | no disponible |

Alternativas de otros autores en la misma categoria (por ejemplo, cuantizaciones GGUF o AWQ de modelos de 27B): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion en 4 bits introduce una degradacion medible: 93,39% de coincidencia top-1 en WikiText-2 y 93,48% en held-out, frente al 98,30%/98,72% de la variante de 8 bits. La KL de 0,0196 es aproximadamente 18 veces mayor que la de 8 bits.
- Con 24 GB de memoria unificada el contexto maximo practico se limita a 8K tokens.
- El modelo esta empaquetado solo para MLX y Apple Silicon; no es desplegable en infraestructura NVIDIA ni en servidores convencionales sin reconversion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible; debe validarse antes de usar en produccion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no hay garantia de calidad en castellano.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero la cuantizacion hereda las obligaciones de atribucion del modelo base.
- El recuento de parametros del repositorio no esta verificado; el tamano de 27B procede del nombre del modelo.
- El modelo tiene un uso reducido (299 descargas, 0 likes) y la model card no documenta evaluaciones de calidad en tareas reales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/arete-27b-mlx-4bit/
- Libreria de ejecucion: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit/BENCHMARKS.md
