# Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo Qwen/Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs. Se trata de una version pensada para ejecutarse en Apple Silicon mediante la libreria ml-explore/mlx-lm, con el objetivo de reducir el espacio en disco y el consumo de memoria unificada manteniendo una fidelidad muy alta respecto al modelo original en BF16.

El modelo es de tipo text-generation conversacional y conserva el modo de razonamiento prolongado del 2507, que el autor describe como emparejado con sus variantes de 6, 4 y 3 bits. El repositorio ocupa 4.3 GB y los pesos se distribuyen en safetensors en formato MLX. La licencia es Apache 2.0, igual que la del modelo base.

Su relevancia ahora es practica: permite usar un modelo de 4B con modo de razonamiento en portatiles y equipos de escritorio de Apple sin depender de GPU dedicadas, y el autor publica metricas de divergencia KL frente a la referencia BF16 que cuantifican el coste de cada nivel de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, variante Thinking del snapshot 2507); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | Repo de 4.3 GB y nombre 4B; el recuento oficial de parametros no esta verificado en la informacion proporcionada |
| Parametros activos | No aplica; no se indica que sea un modelo MoE |
| Longitud de contexto | 32K segun la tabla de hardware del autor |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el autor publica tambien variantes de 6, 4 y 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3-4B-Thinking-2507, identificado en la model card mediante el hash del snapshot `768f209d`. La arquitectura subyacente corresponde a la familia Qwen3 en su variante Thinking, orientada a generar cadenas de razonamiento prolongadas antes de la respuesta final; la model card no detalla capas, atencion ni dimensiones del modelo base, por lo que esos datos no estan disponibles en la informacion proporcionada.

El proceso de cuantizacion es el elemento diferencial: Xylolabs aplica una cuantizacion de 8 bits en formato MLX y valida el resultado frente a una referencia BF16 en tres conjuntos (WikiText-2, chat y prosa retenida). Segun sus propias mediciones, el nivel 8-bit alcanza una divergencia KL media de 0.001442 en WikiText-2, 0.002618 en chat y 0.001809 en prosa retenida, con una concordancia top-1 del 98.27 %, 98.65 % y 97.86 % respectivamente. Para el nivel 4-bit y 3-bit, el autor anota que estan por debajo de 4.5 bpw y destinados a entornos con memoria limitada. No se indica si la cuantizacion fue calibrada con un dataset concreto ni que metodo exacto de cuantizacion MLX se aplico.

## Capacidades

- Generacion de texto y conversacion multi-turno con el pipeline text-generation.
- Modo de razonamiento (Thinking) heredado del modelo base, con proceso de pensamiento extenso antes de responder; la model card menciona las etiquetas think propias de Qwen3.
- Razonamiento matematico y resolucion de problemas por descomposicion paso a paso, atribuible al modo Thinking del modelo base; no se publican benchmarks en la informacion proporcionada.
- Generacion de codigo, capacidad esperable de la familia Qwen3 aunque no se acredita con datos en esta ficha.
- Soporte de tool calling y uso como agente: no disponible en la informacion proporcionada para esta cuantizacion.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Ejecucion local en Apple Silicon mediante MLX, incluyendo carga directa con `mlx_lm.generate`.

## Casos de uso

- Asistente local en portatiles Apple: cargar la version 8-bit con mlx_lm en un MacBook Air o Mac mini de 16 GB de memoria unificada y ofrecer respuestas con razonamiento paso a paso sin conexion a la nube, gracias a que el autor documenta que cabe con contexto de 32K en esa configuracion.
- Prototipado de razonadores en aplicaciones de escritorio mac: integrar el modelo en herramientas nativas de macOS para tareas de analisis, resumen o explicacion de conceptos, aprovechando la fidelidad de 98.27 % top-1 frente a BF16 para no rehacer evaluaciones al migrar del modelo original.
- Evaluacion comparativa de cuantizaciones: usar el 8-bit como referencia de calidad frente a las variantes de 6, 4 y 3 bits del mismo autor, que publica metricas de KL y top-1 comparables para decidir el nivel de compresion segun la memoria disponible.
- Generacion de codigo y scripts en un entorno de desarrollo local: el modelo base Qwen3 destaca en tareas de codigo; la version 8-bit permite autocompletado y explicacion de fragmentos en editores locales, con la ventaja de que todos los datos permanecen en el equipo.
- Investigacion sobre cuantizacion de modelos de razonamiento: como material reproducible para estudiar el impacto del 8-bit en la calidad de cadenas de razonamiento largas, comparando las metricas del autor con las propias en tareas de matemáticas o logica.
- Educacion y tutoria particular: desplegar un tutor que muestre el proceso de razonamiento (etiquetas think) antes de la respuesta final, util para explicar algebra, fisica o programacion en un entorno sin coste de API.
- Despliegue en estaciones Mac Studio para inferencia batch de textos largos: con 64-256 GB de memoria unificada, el contexto de 32K permite procesar documentos extensos en lote, segun la tabla de hardware del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al modelo BF16:

| Version | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Prosa retenida KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.274 | 0.001442 | 98.27 % | 0.002618 | 98.65 % | 0.001809 | 97.86 % | no disponible |
| Xylolabs MLX 6-bit | 3.269 | 0.003970 | 96.81 % | 0.004281 | 97.10 % | 0.004056 | 96.84 % | 7/7 |
| Xylolabs MLX 4-bit | 2.318 | 0.055407 | 88.86 % | 0.061059 | 89.20 % | 0.067007 | 87.63 % | no disponible |
| Xylolabs MLX 3-bit | 2.061 | 0.101756 | 87.28 % | 0.104437 | 87.78 % | 0.087469 | 86.24 % | 7/7 |

## Requisitos de hardware

- Memoria unificada: el autor documenta que la version 8-bit (4.274 GB de pesos) funciona con contexto de 32K en equipos Apple Silicon desde 16 GB de memoria unificada (MacBook Air, Mac mini).
- Equipos soportados segun la tabla del autor: MacBook Air y Mac mini de 16 GB; MacBook Pro y Mac mini de 24 GB, 36 GB y 48 GB; MacBook Pro y Mac Studio de 64 GB; Mac Studio de 128 GB; Mac Studio Ultra de 256 GB.
- GPU dedicadas (NVIDIA/AMD): no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; no hay datos de despliegue en CUDA en la informacion proporcionada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit --prompt "Hello"`) y, segun la model card, la guia del Model Zoo de Xylolabs. vLLM, llama.cpp, Ollama o TGI no estan indicados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4B (recuento no verificado) | 32K | MLX 8-bit | Apache 2.0 | KL 0.001442 en WikiText-2, top-1 98.27 % |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit | 4B | 32K | MLX 6-bit | Apache 2.0 | KL 0.003970, top-1 96.81 % |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4B | 32K (no disponible en la informacion proporcionada para esta variante) | MLX 4-bit (< 4.5 bpw) | Apache 2.0 | KL 0.055407, top-1 88.86 % |
| Qwen/Qwen3-4B-Thinking-2507 (modelo base) | 4B | No disponible | Safetensors BF16 | Apache 2.0 | Referencia BF16 contra la que se mide la cuantizacion |

## Limitaciones y advertencias

- La etiqueta de parametros del repositorio se marca como "recuento sin verificar" en la informacion de Hugging Face; no debemos inferir tamano de pesos ni requisitos de memoria a partir de ella, solo del tamano de repositorio indicado.
- La model card no documenta sesgos, idiomas soportados ni comportamiento fuera del ingles; el uso multilingue debe validarse por el usuario.
- Como cuantizacion de 8 bits, introduce una pequena deriva frente al BF16: el 1.73 % de desacuerdo top-1 en WikiText-2 y el 2.14 % en prosa retenida pueden afectar a tareas sensibles a tokens raros o precision numerica.
- El modo de razonamiento genera cadenas largas antes de responder, lo que aumenta el numero de tokens de salida y la latencia; en tareas simples puede ser innecesario.
- Riesgo de alucinacion propio de un modelo de 4B: no hay evaluaciones de factualidad ni de robustez en la informacion proporcionada.
- La cuantizacion esta especificamente orientada a Apple Silicon con MLX; no es directamente desplegable en entornos CUDA sin reconvertir a otro formato.
- Licencia Apache 2.0 sin restricciones adicionales conocidas para uso comercial, pero conviene revisar la licencia y los terminos del modelo base Qwen/Qwen3-4B-Thinking-2507.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
