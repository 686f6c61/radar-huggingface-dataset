# Xylolabs/Qwen3-1.7B-MLX-8bit

## Resumen

Qwen3-1.7B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs y orientada especificamente al framework MLX de Apple Silicon. El modelo base Qwen3-1.7B es un transformer denso de 1.720.574.976 parametros con modo de razonamiento explicito (etiquetas think) y una ventana de contexto nativa de 32K tokens. Esta version cuantizada reduce el peso a 1,83 GB, lo que permite ejecutarlo en equipos Mac con 16 GB de memoria unificada.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones 8-bit afinadas para MLX que reportan metricas de fidelidad frente al modelo BF16 de referencia. Segun la model card, la divergencia KL media en WikiText-2 es de 0,003355 con un 97,28% de coincidencia top-1, lo que la situa muy cerca del original sin perder apenas calidad. Se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones de escritorio.

El modelo esta pensado para desarrolladores que quieren desplegar un LLM conversacional y de razonamiento en local sobre hardware Apple, sin depender de GPUs dedicadas ni de servicios en la nube. Al ser una cuantizacion, hereda todas las capacidades del Qwen3-1.7B original: generacion de texto, razonamiento multi-paso, codigo y soporte multilingue, con la salvedad de que la model card de esta version no documenta explicitamente los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizacion afina de 8 bits (g=64) sobre MLX |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen3-1.7B es un transformer denso decoder-only de la familia Qwen3. Esta version concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento en 8 bits con esquema affine y tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. El resultado es un checkpoint de 1,83 GB compatible con la libreria MLX de Apple, que aprovecha la memoria unificada de los chips de la serie M.

La model card menciona que la calibracion de la variante 4-bit hermana emplea OBS (Optimal Brain Surgeon) con informacion de Hessiano, pero para esta version de 8 bits no se detalla el metodo de calibracion mas alla del esquema affine. La evaluacion de fidelidad se realiza calculando la divergencia KL media y la coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. No se documentan en la informacion disponible los datos de entrenamiento originales del Qwen3-1.7B (numero de tokens, composicion del dataset, fases de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3-1.7B.
- Razonamiento explicito mediante modo thinking (etiquetas think) y conmutacion a modo no-thinking para respuestas directas.
- Generacion de codigo y resolucion de problemas matematicos, capacidades nativas de la familia Qwen3.
- Soporte multilingue heredado del modelo base, aunque la model card no detalla la lista de idiomas.
- Inferencia local en Apple Silicon mediante MLX, con integracion en scripts y aplicaciones de escritorio.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, vision ni audio para esta cuantizacion.

## Casos de uso

- Asistente de escritorio en Mac: el modelo cabe en 16 GB de memoria unificada y ocupa 1,83 GB, por lo que puede ejecutarse de forma persistente en un MacBook Air o Mac mini como asistente personal sin conexion a internet.
- Prototipado rapido de aplicaciones LLM en local: con `mlx_lm.generate` se puede iterar sobre prompts y flujos conversacionales en minutos, sin configurar infraestructura de GPU ni contenedores.
- Generacion de codigo en entornos de desarrollo sobre macOS: al heredar las capacidades de Qwen3, sirve para autocompletar, explicar y refactorizar fragmentos de codigo dentro de editores o scripts locales.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de articulos, informes o transcripciones que no caben en modelos de contexto corto.
- Educacion y tutoria offline: el modo de razonamiento explicito permite mostrar el proceso de resolucion de problemas matematicos o logicos paso a paso, util en herramientas de aprendizaje sin conexion.
- Evaluacion de cuantizaciones: al publicar metricas KL y top-1 frente a BF16, el checkpoint sirve como referencia para comparar estrategias de cuantizacion en MLX dentro de pipelines de investigacion.
- Filtrado y clasificacion de texto en local: para tareas de etiquetado, moderacion o extraccion de entidades en lotes pequenos donde la privacidad impide enviar datos a la nube.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia:

| Metrica | WikiText-2 | Held-out prose |
|---|---:|---:|
| Divergencia KL media | 0,003355 | 0,003280 |
| Coincidencia top-1 | 97,28% | 97,24% |
| Tamano del checkpoint | 1,83 GB | — |

Como referencia, la variante 4-bit del mismo autor (Xylolabs MLX 4-bit OBS) obtiene una KL de 0,0898 y un top-1 del 86,99% en WikiText-2, con un tamano de 0,99 GB. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,83 GB de pesos mas overhead de contexto y KV cache; la model card indica que funciona con 16 GB de memoria unificada a 32K de contexto.
- Equipos compatibles segun la model card: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- GPU dedicadas: no aplica; MLX esta disenado para Apple Silicon (serie M). No se documenta soporte para A100, H100 ni RTX 4090 en esta version.
- Cabe en hardware de consumo: si, en cualquier Mac con chip de la serie M y al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,72 B | 32K | 1,83 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,72 B | 32K | 0,99 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-1.7B (BF16) | 1,72 B | 32K | ~3,4 GB (estimado) | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible. No se dispone de datos de rendimiento de benchmarks de capacidad para comparar con otros modelos de tamano similar como Llama 3.2 1B o Gemma 3 1B.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: 97,28% de coincidencia top-1 en WikiText-2 implica que aproximadamente 1 de cada 37 tokens predichos difiere del modelo BF16, lo que puede acumularse en generaciones largas.
- Al ser una cuantizacion, hereda los sesgos y riesgos de alucinacion del Qwen3-1.7B original, que no se documentan en detalle en la model card.
- La model card no especifica la lista de idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- El checkpoint esta atado al framework MLX y a Apple Silicon; no es portable directamente a CUDA, vLLM o llama.cpp sin conversion adicional.
- No se documenta soporte de tool calling ni function calling en esta version, lo que limita su uso en pipelines de agentes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3-1.7B para confirmar terminos adicionales.
- El modelo tiene solo 1,72 B de parametros: su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos de mayor tamano, y no debe usarse como fuente de verdad sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
