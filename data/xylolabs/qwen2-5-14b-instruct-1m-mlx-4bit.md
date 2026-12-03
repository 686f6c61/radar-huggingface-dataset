# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, optimizada para ejecucion sobre Apple Silicon. El modelo base es un transformer decoder-only denso de 14.770.033.664 parametros (aproximadamente 14,8 mil millones), con una ventana de contexto extendida de hasta 1 millon de tokens en su version original, disenado para generacion de texto, razonamiento e instrucciones conversacionales. Esta variante concreta reduce el peso a 8,5 GB mediante cuantizacion afina mixta (4/6/8 bits) con calibracion OBS (Hessian-based), lo que permite desplegarlo en equipos con memoria unificada de 16 GB o superior.

La relevancia de esta ficha reside en que combina dos factores poco habituales: por un lado, el contexto nominal de 1M tokens del modelo base, orientado a tareas de recuperacion y analisis sobre documentos extensos; por otro, una cuantizacion agresiva pero calibrada que conserva, segun el autor, un 90,77 % de acuerdo top-1 con la referencia BF16 en WikiText-2 y un 93,36 % en prosa reservada. Es, por tanto, una opcion practica para desarrolladores que trabajan en macOS y necesitan un modelo instructivo de gama media-alta sin depender de GPUs dedicadas.

El repositorio es de diciembre de 2026, cuenta con licencia Apache 2.0 y se distribuye en safetensors para la libreria MLX. No se han publicado datos sobre idiomas soportados en la informacion disponible, aunque el modelo base Qwen2.5 es conocido por su cobertura multilingue; se indica como "no disponible" al no poder verificarse en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens en el modelo base; el autor limita a 8K-32K segun memoria en esta cuantizacion |
| Tipos de cuantizacion | 4 bits mixto (4/6/8 bits) afina con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only denso de aproximadamente 14,8 mil millones de parametros, sucesor de la familia Qwen2. La variante "1M" amplia la ventana de contexto hasta 1 millon de tokens mediante ajuste especifico, lo que la orienta a tareas de comprension de documentos largos, recuperacion aumentada y analisis de repositorios completos. El modelo original fue entrenado con datos multilingues y posteriormente alineado con instrucciones (SFT y preferencia), si bien la informacion proporcionada no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset.

Esta version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre los pesos del checkpoint `620fad32` de Qwen. La innovacion tecnica esta en el esquema de cuantizacion: cuantizacion afina mixta con precisiones de 4, 6 y 8 bits por bloque, grupo de 64, y calibracion basada en la matriz Hessiana (OBS, Optimal Brain Surgeon) para minimizar la divergencia KL respecto a la referencia BF16. Las normas, escalas y sesgos se mantienen en BF16. El autor publica una variante paralela de 8 bits (15,69 GB) como referencia de mayor fidelidad.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat instructivo.
- Razonamiento y resolucion de problemas de varios pasos, incluyendo matematicas.
- Generacion y explicacion de codigo en multiples lenguajes (heredado del modelo base).
- Comprension de documentos largos gracias al contexto extendido del modelo base (hasta 1M tokens teoricos; en esta cuantizacion el autor recomienda 8K-32K segun memoria).
- Capacidades multilingues del modelo base (no verificadas en la informacion disponible para esta variante).
- Soporte de tool calling / function calling heredado de Qwen2.5-Instruct (no documentado explicitamente en esta model card).
- Ejecucion local en Apple Silicon mediante la libreria MLX y `mlx_lm`.

## Casos de uso

- Analisis de documentos extensos en local: con 32K tokens de contexto practico en equipos de 24 GB o mas, el modelo puede resumir contratos, informes o articulos largos sin enviar datos a la nube, algo relevante para sectores con requisitos de privacidad.
- Asistente de programacion en macOS: integrado en editores o terminales via `mlx_lm`, permite autocompletar, explicar y refactorizar codigo sin GPU dedicada, aprovechando la memoria unificada del Mac.
- Procesamiento por lotes de textos en portatiles: la cuantizacion de 8,5 GB permite ejecutar tareas de clasificacion, extraccion de entidades o resumen en un MacBook con 16 GB, con un throughput adecuado para volumenes moderados.
- Prototipado de agentes conversacionales: su formato instructivo y su capacidad de seguir instrucciones complejas lo hacen util para probar flujos de agente multi-paso antes de migrar a infraestructura mayor.
- Generacion de documentacion tecnica: a partir de fragmentos de codigo o especificaciones, el modelo puede redactar guias y comentarios, con la ventaja de ejecutarse offline.
- Investigacion en eficiencia de cuantizacion: el repositorio incluye metricas de KL y acuerdo top-1 frente a BF16, por lo que sirve como referencia para estudiar el impacto de la cuantizacion mixta OBS en modelos de ~14B.
- Educacion y experimentacion: al ser Apache 2.0 y ejecutable en hardware de consumo Apple, es adecuado para cursos y laboratorios que no disponen de GPUs NVIDIA.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 15,69 GB | 8,54 GB |
| KL WikiText-2 | 0,001633 | 0,056638 |
| Top-1 WikiText-2 | 97,74 % | 90,77 % |
| KL held-out | 0,000921 | 0,019256 |
| Top-1 held-out | 98,21 % | 93,36 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,5 GB de pesos; en la practica el autor indica que cabe en 16 GB de memoria unificada con contexto de 8K.
- Equipos recomendados por el autor: MacBook Air o Mac mini con 16 GB (contexto 8K); MacBook Pro o Mac mini con 24 GB o mas (contexto 32K); Mac Studio con 64-256 GB (contexto 32K).
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon. No se documenta soporte para CUDA.
- Cabe en GPU de consumo Apple (M1/M2/M3/M4 con 16 GB o mas); no se indica compatibilidad con RTX 4090 u otras GPUs NVIDIA.
- Despliegue: libreria MLX (`mlx_lm.generate`, `mlx_lm.server`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14,77 B | 1M (base); 8K-32K practico | 4 bits mixto MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14,77 B | 1M (base); 32K practico | 8 bits MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M (BF16) | 14,77 B | 1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (sin 1M) | ~14,7 B | 32K | BF16 y GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento en tareas que permitan contrastar con alternativas de otros autores. El modelo MLX-8bit del mismo autor ofrece mayor fidelidad (top-1 98,21 % en held-out) a costa de casi el doble de memoria.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una perdida medible de fidelidad: 90,77 % de acuerdo top-1 en WikiText-2 y 93,36 % en held-out, con KL de 0,0566 y 0,0193 respectivamente. Para tareas sensibles a la precision (matematicas, codigo critico) puede ser preferible la variante de 8 bits.
- El contexto practico queda limitado a 8K-32K segun la memoria del equipo, muy por debajo del 1M nominal del modelo base; no debe asumirse soporte real de 1M tokens en esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta variante.
- Sesgos: no se publica informacion sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Idiomas: no se especifican en la model card; la cobertura multilingue debe validarse empiricamente antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento ni sobre el cumplimiento normativo en dominios regulados.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a servidores x86 sin reconversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
