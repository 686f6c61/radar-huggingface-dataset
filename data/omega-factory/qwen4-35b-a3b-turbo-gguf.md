# Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-GGUF es una compilacion comprimida y cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por Omega-Factory bajo licencia Apache 2.0. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 40 capas y una arquitectura hibrida que combina atencion lineal con atencion dispersa, ademas de incorporar un codificador visual que lo convierte en un modelo multimodal. El build Turbo reduce el tamano en disco de 111,09 GB a 40,92 GB (un 63,2 % menos) mediante la poda de expertos enrutados (de 256 a 216) y la cuantizacion a Q4_K_M.

La relevancia de esta ficha radica en que documenta de forma transparente el coste de calidad de la compresion, algo poco habitual en el ecosistema de modelos cuantizados. El autor publica una matriz de precision con intervalos de confianza al 95 % y un analisis de McNemar a nivel de item, lo que permite al desarrollador decidir con datos si la perdida de rendimiento es aceptable para su caso de uso. El modelo esta pensado para despliegue local y en servidores mediante llama.cpp, con soporte para inferencia multimodal a traves del proyector mmproj.

El contexto declarado es de 1.048.576 tokens y el repositorio incluye pesos en formato GGUF Q4_K_M junto con un proyector multimodal BF16 de 0,90 GB. El modelo base figura con 50.481.624.192 parametros en safetensors, aunque la model card menciona 51.786.820.243 parametros, una discrepancia que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa + codificador visual) |
| Parametros totales | 50.481.624.192 (safetensors); la model card cita 51.786.820.243 |
| Parametros activos | top-8 expertos enrutados por token (mas experto compartido); numero exacto de parametros activos no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unico nivel publicado en este repo) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M para el modelo principal; BF16 para el proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados originalmente, de los cuales se activan los top-8 por token, junto con un experto compartido y un mecanismo N-gram PLE. La arquitectura es hibrida: combina capas de atencion lineal con capas de atencion dispersa, lo que permite manejar contextos muy largos (hasta 1.048.576 tokens) con un coste computacional mas contenido que un transformer denso equivalente. Ademas, integra un codificador visual que habilita la entrada de imagenes, gestionada mediante un proyector multimodal separado en formato BF16.

Este build concreto no ha sido reentrenado: es una derivacion por poda y cuantizacion. Omega-Factory redujo los expertos enrutados de 256 a 216, preservando el experto compartido y el mecanismo N-gram PLE, y posteriormente cuantizo el resultado a Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card de esta derivacion no los detalla. La revision base empleada es `c06f0c19d9411aba77f8d5948f69ae825c7161cb`.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con modo de razonamiento configurable (la model card recomienda modo zero-thinking mediante `--reasoning-budget 0`).
- Razonamiento matematico: los benchmarks reportados incluyen GSM8K y MATH-500, con resultados cercanos al modelo base.
- Capacidades multimodales: procesamiento de imagenes mediante el proyector `mmproj-Qwen4-35B-A3B-Turbo-BF16.gguf` y el binario `llama-mtmd-cli`.
- Soporte de contexto largo: hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`); no hay evidencia publicada de soporte para otros idiomas en esta derivacion.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructuras de inferencia tipo API.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada, algo inviable en modelos con ventanas de 8K o 32K.
- Asistencia conversacional multi-turno: el contexto largo permite mantener historiales de conversacion muy prolongados sin truncamiento, util en atencion al cliente o tutoria.
- Procesamiento de imagenes en local: mediante `llama-mtmd-cli` y el proyector mmproj, se pueden describir imagenes, extraer texto de capturas o interpretar diagramas en entornos sin conexion a la nube.
- Razonamiento matematico asistido: los resultados en GSM8K (97,00 %) y MATH-500 (61,50 %) lo hacen adecuado para resolver problemas aritmeticos y algebraicos de nivel escolar y competicion basica en pipelines automatizados.
- Despliegue en servidores con VRAM limitada: al ocupar 40,92 GB en disco frente a los 111,09 GB del BF16, permite servir el modelo en GPUs de 48 GB o en configuraciones multi-GPU mas modestas que las requeridas por el original.
- Evaluacion de calidad de cuantizacion: la matriz de precision publicada y el analisis de McNemar convierten este repo en una referencia para investigadores que estudian el impacto de la poda de expertos y la cuantizacion Q4_K_M en modelos MoE.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/Omega-Factory/...` facilita probar el modelo en estaciones de trabajo sin configuracion manual de llama.cpp.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el build Q4_K_M con el base BF16. Las cifras se midieron sobre 200 items por categoria.

| Benchmark | Base BF16 | Q4_K_M | Delta | IC 95 % |
|---|---:|---:|---:|---|
| ARC-MC | 98,00 % | 98,50 % | +0,50 pp | [-1,70, 2,70] |
| GSM8K | 97,50 % | 97,00 % | -0,50 pp | [-1,48, 0,48] |
| MATH-500 | 64,00 % | 61,50 % | -2,50 pp | [-8,47, 3,47] |

Analisis de McNemar a nivel de item (Q4_K_M frente a base):

| Categoria | Aciertos Q4_K_M | Aciertos base | Total | Rotos | Arreglados | Delta neto |
|---|---:|---:|---:|---:|---:|---:|
| arc_challenge | 197 | 196 | 200 | 2 | 3 | +0,50 pp |
| gsm8k | 194 | 195 | 200 | 1 | 0 | -0,50 pp |
| math500 | 123 | 128 | 200 | 21 | 16 | -2,50 pp |

La mayor perdida se concentra en MATH-500, con 21 items que el modelo base resolvia y este build falla, frente a 16 en sentido contrario. Todos los intervalos de confianza incluyen el cero, por lo que las diferencias no son estadisticamente concluyentes con el tamano de muestra empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida ni cualificada por el autor. El tamano en disco del artefacto Q4_K_M es de 40,92 GB, pero la VRAM real depende de la arquitectura MoE, del backend, del batch y de la longitud de contexto (la KV cache a 1M de tokens puede ser muy elevada).
- GPU recomendadas: el autor no cualifica ninguna clase de GPU. Por tamano, cabria esperar ejecucion en GPUs de 48 GB (A6000, L40S) o en configuraciones multi-GPU (2x A100 40 GB, 2x H100). El modelo base BF16 (111,09 GB) requeriria al menos 4x A100 80 GB o equivalente.
- GPU de consumo: no confirmado. Un unico modelo de 40,92 GB no cabe en GPUs de 24 GB (RTX 4090, 3090) sin offloading a RAM o CPU, lo que degradaria notablemente el throughput.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/Omega-Factory/...`) y `llama-mtmd-cli` para uso multimodal. No se menciona soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica explicitamente que la memoria en tiempo de ejecucion no se ha medido y recomienda validar el despliegue con perfilado de memoria pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF | ~50,5 B (MoE, podado) | 1.048.576 | GGUF Q4_K_M | Apache 2.0 | Build comprimido con matriz de calidad publicada |
| Qwen/Qwen4-35B-A3B (base) | ~50,5 B (MoE) | 1.048.576 | safetensors / GGUF BF16 | Apache 2.0 | Modelo original sin poda ni cuantizacion; 111,09 GB en BF16 |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos MoE de ~50 B con contexto de 1M en la informacion proporcionada |

La comparativa directa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; la unica referencia solida es el propio modelo base.

## Limitaciones y advertencias

- Perdida de capacidad por compresion: el autor advierte que "esto es compresion, no mejora" y que no se reclama que la capacidad perdida pueda recuperarse. La poda de 40 expertos (de 256 a 216) puede degradar tareas no cubiertas por los benchmarks publicados.
- Perdida medible en matematicas: MATH-500 cae 2,50 pp, con 21 items rotos frente a 16 arreglados. Aunque el IC incluye el cero, es la senal mas clara de degradacion.
- Riesgo de alucinacion: no cuantificado en la model card. Como en cualquier LLM, existe riesgo, y la cuantizacion puede amplificarlo en tareas de razonamiento largo.
- Idiomas: los metadatos solo declaran ingles. No hay evidencia de rendimiento en castellano ni en otros idiomas; su uso en produccion multilingue requeriria evaluacion propia.
- Contexto largo: aunque se declaran 1.048.576 tokens, no se han publicado mediciones de calidad en contextos extremos (needle-in-a-haystack, etc.) para este build.
- VRAM no cualificada: el autor no ha medido ni validado requisitos de memoria en tiempo de ejecucion. El tamano en disco no equivale a VRAM; la KV cache a contexto maximo puede exceder con creces los 40,92 GB.
- Tool calling y agentes: no hay soporte documentado en la informacion disponible; no asumir su funcionamiento en produccion sin validacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que la model card declara tambien como Apache 2.0.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- Discrepancia de parametros: safetensors indica 50.481.624.192 y la model card 51.786.820.243; conviene tratarlo como dato a verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de release de Omega Factory: https://omega-factory.ai/models/qwen4-35b-a3b-turbo-gguf-v1
- Organizacion Omega Factory en Hugging Face: https://huggingface.co/Omega-Factory
- Sitio de Omega Factory: https://omega-factory.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
