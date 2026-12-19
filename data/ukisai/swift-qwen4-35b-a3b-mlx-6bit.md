# ukisai/Swift-Qwen4-35B-A3B-MLX-6bit

## Resumen

Swift Qwen4-35B-A3B-MLX-6bit es una cuantizacion en formato MLX de 6 bits (cuantizacion afin, group size 64) del modelo Swift Qwen4-35B-A3B, un derivado de Qwen4-35B-A3B desarrollado por UkisAI. El modelo base es un transformer MoE de tipo híbrido (atención híbrida) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, orientado a razonamiento eficiente en tokens, codigo, matematicas y tareas agénticas.

La propuesta de valor de Swift es reducir el "sobrepensamiento" del modelo base: segun la model card, consume un 54,2 % menos de tokens de pensamiento (mediana en Terminal-Bench 2.1) y un 48,2 % menos de media, manteniendo o mejorando el rendimiento en coding, matematicas, seguimiento de instrucciones y benchmarks agénticos. Esta version concreta esta pensada para ejecucion en Apple Silicon mediante MLX, con pesos de 6 bits que reducen la huella de memoria respecto a BF16.

El pipeline declarado es image-text-to-text, por lo que el modelo soporta entrada multimodal de imagen y texto. La licencia es Apache 2.0 y el acceso al repositorio esta restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (hybrid-attention MoE) |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (group size 64), formato MLX; el repo tambien incluye etiqueta GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6-bit affine) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tamano del repo | 96,4 GB |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Acceso | gated (restringido) |
| Descargas | 1820 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con atencion hibrida y 35B de parametros totales de los que se activan 3B por token. Sobre esa base, UkisAI aplica un proceso de destilacion on-policy contextual combinada con "adaptive entropy-sparing" para razonamiento eficiente (referencias arXiv:2608.07935 y arXiv:2611.11901). El objetivo declarado es identificar tokens de alta entropia asociados a sobrepensamiento patologico y penalizarlos sin recompensar directamente una longitud de razonamiento mas corta.

Ademas, se introduce una destilacion on-policy desacoplada por modulos adaptada a la arquitectura MoE de atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y ganancias en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar la precision agéntica de largo horizonte. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

Esta version MLX-6bit aplica cuantizacion afin de 6 bits con group size 64 sobre los pesos del modelo Swift, manteniendo el formato nativo de MLX para inferencia en hardware Apple.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con reduccion declarada de tokens de razonamiento frente al base.
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench, Terminal-Bench, DeepSWE).
- Razonamiento matematico (AIME 2026).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Seguimiento de instrucciones y tareas agénticas de multiples pasos.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede operar en entornos de terminal y resolver tareas de ingenieria de software de multiples pasos, con una reduccion del 54,2 % en tokens de pensamiento que abarata el coste por tarea en pipelines agénticos.
- Asistente de codigo en IDE local en Apple Silicon: la cuantizacion MLX de 6 bits permite ejecutar un MoE de 35B en equipos con memoria unificada, ofreciendo autocompletado y refactorizacion sin depender de la nube.
- Resolucion de problemas matematicos: adecuado para tutoria o generacion de soluciones paso a paso gracias a su rendimiento en AIME 2026 y su modo de razonamiento eficiente.
- Automatizacion de tareas de terminal y CI/CD: su buen resultado en Terminal-Bench 2.1 lo hace util para agentes que ejecutan comandos y validan resultados en pipelines.
- Procesamiento de documentos con imagen y texto: al soportar entrada image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Evaluacion de modelos de razonamiento eficiente: util como referencia para investigacion en reduccion de tokens de pensamiento sin perdida de precision.

## Benchmarks y rendimiento

La model card compara Swift Qwen4-35B-A3B (BF16) con el base Qwen4-35B-A3B. Los datos disponibles en la informacion proporcionada son incrementos relativos, no puntuaciones absolutas:

| Benchmark | Cambio frente al base | Reduccion de tokens de pensamiento |
|---|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp | 54,2 % (mediana) / 48,2 % (media) |
| LiveCodeBench | +7,1 pp | no disponible |
| AIME 2026 | +1,3 pp | no disponible |
| DeepSWE v1.1 | +1,2 pp | no disponible |

Las puntuaciones absolutas de cada benchmark no estan disponibles en la informacion proporcionada. Los resultados de la tabla principal corresponden a BF16; no se reportan metricas especificas para la version MLX-6bit.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma oficial. El repo ocupa 96,4 GB, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M-series con memoria unificada); no se especifican modelos concretos.
- Compatibilidad con GPU consumer NVIDIA: no confirmada; el repo incluye etiqueta GGUF, lo que podria permitir despliegue en llama.cpp, pero no hay datos de rendimiento.
- Opciones de despliegue: MLX (libreria declarada); GGUF potencialmente via llama.cpp; vLLM, TGI y Ollama no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | Apache 2.0 | Cuantizacion MLX 6-bit, razonamiento eficiente en tokens |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Modelo base; Swift reduce tokens de pensamiento y mejora benchmarks |
| Swift Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Version sin cuantizar del mismo derivado |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso al repositorio esta restringido (gated): es necesario solicitar acceso antes de descargar los pesos.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion especifico del modelo.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- La longitud de contexto no esta disponible, lo que limita la planificacion de cargas de trabajo con ventanas largas.
- La cuantizacion de 6 bits puede introducir degradacion respecto a BF16; no se publican metricas de la version cuantizada.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse del mismo.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los terminos del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-6bit
- Modelo base en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Paper destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-6bit/blob/main/LICENSE
