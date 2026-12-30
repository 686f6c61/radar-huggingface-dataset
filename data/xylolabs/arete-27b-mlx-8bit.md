# Xylolabs/Arete-27B-MLX-8bit

## Resumen

Arete-27B-MLX-8bit es una cuantizacion en 8 bits del modelo NousResearch/Arete-27B, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. La publica Xylolabs y es la variante de mayor fidelidad de la pareja que el autor ofrece junto a la version de 4 bits (OBS). El modelo base pertenece a la familia Qwen3.5 (etiqueta `qwen3_5`), con 27B parametros nominales, y esta pensado para generacion de texto y conversacion.

El problema que resuelve es doble: permitir ejecutar un modelo de 27B en hardware Apple con memoria unificada de 48 GB o superior, y hacerlo con una degradacion numerica minima respecto al BF16 de referencia. Segun las mediciones del autor, la cuantizacion 8-bit affine con grupos de 64 mantiene una KL media de 0,00110 en WikiText-2 y un 98,30 % de coincidencia top-1, frente a 0,01964 y 93,39 % de la variante 4-bit. El repo ocupa 28,58 GB.

Su relevancia actual es practica: la licencia Apache 2.0 y el soporte de `mlx-lm` permiten desplegar el modelo en local en macOS sin GPU dedicada, con una ventana de contexto de 32K declarada por el autor en su tabla de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27B (nominal, segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor |
| Tipos de cuantizacion | 8-bit affine con grupos de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento nuevo. Se parte del checkpoint NousResearch/Arete-27B en la revision `108f0afb` y se aplica una cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo en BF16 las normas, escalas y sesgos. El resultado se serializa en safetensors para el runtime MLX de Apple. La arquitectura subyacente corresponde a la familia Qwen3.5, aunque la model card no detalla numero de capas, cabezas de atencion ni si hay mezcla de expertos.

No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens, si hubo etapas de RLHF o DPO, ni sobre tecnicas especificas como decodificacion especulativa. Si se documenta el metodo de evaluacion de la cuantizacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16, medidos sobre WikiText-2 y sobre prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat no documentada en la ficha.
- Generacion de codigo: el autor propone el modelo explicitamente para agentes de programacion (prompt de ejemplo para `mlx-lm`).
- Razonamiento y matematicas: no disponible como capacidad verificada en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline declarado es unicamente `text-generation`.
- Tool calling y function calling: no disponible (no se documenta en la model card).
- Ejecucion como agente: parcialmente soportado, ya que la guia de inicio rapido esta orientada a agentes de codigo, pero sin detalle de protocolos.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 27B en un MacBook Pro, Mac mini o Mac Studio con 48 GB o mas de memoria unificada usando `mlx-lm generate`, sin depender de la nube y con aproximadamente 32K de contexto.
- Agentes de programacion en escritorio: el modelo cabe en equipos Apple de 64 GB, lo que permite integrarlo en flujos de asistencia al desarrollo donde el codigo no debe salir de la maquina.
- Prototipado de productos de chat: la licencia Apache 2.0 facilita iterar sobre una interfaz conversacional sin negociar permisos ni liberar pesos derivados.
- Evaluacion comparativa de cuantizaciones: su tabla de KL y top-1 frente a la version 4-bit lo convierte en una referencia util para decidir el equilibrio memoria/calidad en un pipeline propio.
- Investigacion sobre degradacion numerica: permite medir el efecto de 8 bits frente a BF16 en un modelo de 27B con un coste de memoria de aproximadamente 28,58 GB.
- Despliegue en estaciones de trabajo de laboratorio: con 128 o 256 GB de memoria unificada se puede servir el modelo junto a otros procesos sin recurrir a GPU dedicada.

## Benchmarks y rendimiento

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 en normas/escalas/sesgos) | 28,58 GB | 0,00110 | 98,30 % | 0,00138 | 98,72 % |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,01964 | 93,39 % | 0,03444 | 93,48 % |

## Requisitos de hardware

- Memoria: 28,58 GB solo para los pesos en 8 bits; con cache KV y activaciones se recomienda al menos 48 GB de memoria unificada.
- Equipos Apple recomendados segun el autor: MacBook Pro y Mac mini con 48 GB, MacBook Pro y Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- Consumer GPU dedicada (NVIDIA/AMD): no es la ruta de despliegue prevista; el formato es MLX y requiere toolchain de Apple.
- Opciones de despliegue: `mlx-lm` (unica libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, y tampoco existen pesos GGUF publicados en este repo.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-MLX-8bit | 27B | 32K | Apache 2.0 | safetensors MLX | KL en WikiText-2 de 0,00110 y top-1 de 98,30 % |
| Xylolabs/Arete-27B-MLX-4bit | 27B | 32K segun misma guia | Apache 2.0 | safetensors MLX | 15,49 GB; KL de 0,01964 y top-1 de 93,39 % |
| NousResearch/Arete-27B | 27B | no disponible | no disponible | safetensors | Modelo base, referencia BF16; sin cuantizar |

No se han identificado en la informacion proporcionada otros modelos comparables de terceros con estas caracteristicas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; siendo un derivado de Qwen3.5 heredara los sesgos del modelo base, pero la ficha no los documenta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idioma: la lista de idiomas no se declara, por lo que no hay garantia documentada de calidad en castellano.
- Contexto: los 32K figuran en la tabla de hardware del autor, no en una especificacion tecnica verificada del modelo base.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene verificar la licencia del modelo base NousResearch/Arete-27B, que no se indica en esta ficha.
- Hardware: el artefacto es MLX, por lo que no se puede cargar directamente en vLLM, llama.cpp ni Ollama sin reconvertirlo.
- Recuento de parametros: la plataforma advierte de que el numero de parametros no esta verificado; deduce el tamano de memoria del peso del repo (28,58 GB), no del identificador "27B".
- Comunidad: con 494 descargas y 1 like, hay poca validacion externa sobre el comportamiento real del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/arete-27b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
