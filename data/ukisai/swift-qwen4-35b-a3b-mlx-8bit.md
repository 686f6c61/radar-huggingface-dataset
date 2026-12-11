# ukisai/Swift-Qwen4-35B-A3B-MLX-8bit

## Resumen

Swift Qwen4-35B-A3B es un derivado de razonamiento eficiente del modelo Qwen4-35B-A3B, desarrollado por UkisAI. Su objetivo es reducir de forma drastica la verbosidad en el razonamiento (los tokens de pensamiento) sin sacrificar, e incluso mejorando, la precision en tareas de codigo, matematicas, seguimiento de instrucciones y uso de agentes. Segun la model card, consigue un 54,2 % menos de tokens de pensamiento en mediana (48,2 % menos en media) en Terminal-Bench 2.1, a la vez que supera al modelo base en varios benchmarks.

La version aqui descrita es la cuantizacion MLX de 8 bits con pesos afines y tamano de grupo 64, pensada para ejecucion nativa en hardware Apple mediante la libreria MLX. El modelo base es un MoE de la familia Qwen4 con arquitectura de atencion hibrida, del que se derivan 56.823.261.843 parametros totales almacenados en safetensors, aunque el nombre comercial indica 35B con 3B activos.

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes en coste de inferencia, razonamiento con presupuesto controlado de tokens y despliegue local en Apple Silicon mediante cuantizacion MLX. La licencia Apache 2.0 facilita su adopcion comercial, aunque el repositorio esta marcado como `gated`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (familia Qwen4) |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine MLX, group size 64 (esta version); existen variantes GGUF y safetensors en el ecosistema |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8-bit); el repo incluye tag gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida. Sobre ella, UkisAI aplica destilacion on-policy contextual combinada con "adaptive entropy-sparing" para razonamiento eficiente, segun los papers referenciados (arXiv:2608.07935 y arXiv:2611.11901). La innovacion clave es identificar tokens de alta entropia asociados a sobrepensamiento patologico y penalizarlos sin recompensar directamente la brevedad del razonamiento.

Ademas, esta version introduce destilacion on-policy desacoplada por modulos, adaptada a la arquitectura MoE con atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y ganancias en matematicas y codigo, mientras que las capas de atencion se anclan con KL respecto al modelo base para preservar la precision agentica de horizonte largo. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento con etiquetas think.
- Razonamiento eficiente en tokens: reduce la verbosidad del pensamiento manteniendo o mejorando la precision.
- Codigo: mejoras reportadas en LiveCodeBench (+7,1 pp) y DeepSWE v1.1 (+1,2 pp) frente al base.
- Matematicas: mejora de +1,3 pp en AIME 2026.
- Seguimiento de instrucciones y tareas agenticas: +7,0 pp en Terminal-Bench 2.1.
- Capacidad multimodal imagen-texto a texto (pipeline image-text-to-text).
- Uso en entornos con tool calling y razonamiento multi-paso (implicito en los benchmarks agenticos).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo destaca en Terminal-Bench 2.1, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucles multi-paso.
- Generacion de codigo en produccion: con mejoras en LiveCodeBench, puede integrarse en pipelines de revision y generacion de parches donde el coste por token de razonamiento importa.
- Razonamiento matematico asistido: util en tutoria o verificacion de problemas tipo competicion (AIME), donde la reduccion de tokens de pensamiento baja la latencia sin perder acierto.
- Despliegue local en Apple Silicon: la cuantizacion MLX 8-bit permite ejecutar el modelo en equipos Mac con memoria unificada amplia, para prototipado y uso personal o de equipo.
- Analisis de documentos con imagen y texto: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados en flujos conversacionales.
- Asistentes de codigo con presupuesto de tokens ajustado: la eficiencia en tokens de pensamiento reduce coste y latencia en entornos con limites estrictos de tiempo o facturacion.
- Evaluacion comparativa de estrategias de razonamiento: util como referencia para investigar tecnicas de destilacion y control de entropia en modelos MoE.

## Benchmarks y rendimiento

Resultados reportados en la model card (BF16, comparando base frente a Swift):

| Benchmark | Base | Swift | Reduccion media de tokens |
|---|---|---|---|
| Terminal-Bench 2.1 | referencia | +7,0 pp | 48,2 % (media), 54,2 % (mediana) |
| LiveCodeBench | referencia | +7,1 pp | no disponible por benchmark |
| AIME 2026 | referencia | +1,3 pp | no disponible por benchmark |
| DeepSWE v1.1 | referencia | +1,2 pp | no disponible por benchmark |

Los valores absolutos de cada benchmark no se detallan en la informacion proporcionada; solo se indican las diferencias respecto al modelo base. Las puntuaciones de un solo turno son medias de cinco semillas (0-4).

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 124,1 GB, aunque el peso efectivo en 8-bit ronda los 56,8 GB de parametros mas overhead; se recomienda memoria unificada o VRAM de al menos 64-80 GB para cargar la version 8-bit completa.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (series M2/M3/M4 Max y Ultra) por el formato MLX; en CUDA, A100 80 GB o H100 para la version BF16.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB en 8-bit; requeriria cuantizaciones mas agresivas (4-bit) no incluidas en esta version.
- Opciones de despliegue: MLX (libreria nativa de esta version); el ecosistema dispone de variantes GGUF para llama.cpp/Ollama y safetensors para vLLM/TGI, aunque no se confirman en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B (esta version MLX 8-bit) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Razonamiento eficiente, mejoras sobre el base |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 (segun base) | Modelo de referencia; mas tokens de pensamiento |
| Otras alternativas | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- El repositorio esta marcado como `gated`: puede requerir aceptar condiciones de acceso.
- No se detallan idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- La evaluacion se centra en benchmarks concretos (codigo, matematicas, agentes); el comportamiento en dominios abiertos no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de mitigacion.
- La cuantizacion 8-bit MLX puede degradar ligeramente la precision frente a BF16; los benchmarks reportados son en BF16.
- El modelo esta optimizado para hardware Apple; en CUDA requiere conversion o variantes alternativas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Producto: https://ukisai.com/products/swift
- Paper destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit/blob/main/LICENSE
