# theideaisthere/Qwen4-35B-A3B-Unbound-Swift-MLX-Serve-4.9bpw

## Resumen

Qwen4-35B-A3B-Unbound-Swift-MLX-Serve-4.9bpw es un checkpoint cuantizado del modelo Qwen4-35B-A3B-Unbound, publicado por el usuario theideaisthere. Se trata de un empaquetado en formato mlx-serve con cuantizacion de 4 bits calibrada mediante imatrix (4,5 bits por peso en los expertos enrutados y 4,91 bits ponderados sobre el conjunto de la masa cuantizada). El modelo base es un Mixture-of-Experts de arquitectura qwen4_moe con 36.342.803.091 parametros totales (etiquetado comercialmente como 35B-A3B), 40 capas y 256 expertos enrutados con top-8 routing.

La particularidad de este checkpoint es la incorporacion del denominado delta Swift, un reajuste de "economia de tokens" extraido de ukisai/Swift-Qwen4-35B-A3B y aplicado sobre los pesos BF16 del modelo Unbound antes de la cuantizacion. Ademas, la imatrix se recolecto sobre los pesos ya fusionados (post-delta), de modo que las estadisticas de activacion reflejan exactamente el checkpoint que se cuantiza. Es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon (MLX), puesto que ofrece un modelo multimodal de gran tamano con una huella en disco de 46 GB y una carga en memoria de aproximadamente 22,95 GB.

El modelo soporta entrada image-text-to-text (incluye torre de vision en bf16) y esta pensado para despliegue local rapido en hardware Apple mediante la libreria mlx-serve. La licencia es Apache 2.0 y el checkpoint se distribuye en safetensors junto con un sidecar de tabla n-gram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture-of-Experts con atencion hibrida: gated-delta linear-attention en 30 capas y atencion completa con indexador QSA en 10 capas) |
| Parametros totales | 36.342.803.091 |
| Parametros activos | top-8 de 256 expertos enrutados (A3B segun nomenclatura del modelo base; no disponible el desglose exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (4,5 bpw en expertos enrutados, 4,91 bpw ponderado); grupo de 64; 8 bits en no-expertos, embeddings, lm-head y MTP-expert; vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (23 shards de tronco) + model-vision.safetensors + ngram_table.bin (sidecar) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas con hidden size 2048, 256 expertos enrutados y enrutamiento top-8. Combina dos mecanismos de atencion: 30 capas emplean una ruta de atencion lineal gated-delta, mientras que las 10 restantes usan atencion completa con un indexador QSA (sparse-attention). Incorpora ademas hyper-connections y ngram-embedding, segun las etiquetas del repositorio. Incluye una cabeza MTP (multi-token prediction) de 70 tensores que se conserva intacta en el empaquetado, lo que habilita decodificacion especulativa.

El linaje parte de Qwen/Qwen4-35B-A3B en BF16 (1.466 tensores), sobre el que nokeepai aplico una ablacion direccional de rango 3 mas 11 adaptadores para producir Qwen4-35B-A3B-Unbound (BF16 fusionado, 113,65 GB, 33 shards). Sobre ese checkpoint se suma el delta Swift: 130 tensores no nulos extraidos por resta por tensor entre ukisai/Swift-Qwen4-35B-A3B y el modelo stock, aplicados en F32 con un unico redondeo a BF16. La cuantizacion iQ-MLX emplea una imatrix calibrada con 402.618 tokens sobre los propios pesos fusionados (composicion: agente 100.344, codigo 101.281, prosa 100.804, matematicas 100.189), con 725 entradas y 40 capas, de las cuales 34 reportan 256/256 expertos alcanzados y seis reportan 255/256. La recoleccion de la imatrix duro 27 minutos. La cuantizacion affine ponderada busca el par (scale, bias) por minimos cuadrados ponderados usando la activacion media cuadratica por canal de entrada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas (el corpus de calibracion incluye un slice especifico de matematicas).
- Generacion de codigo y trafico de tool-calls (slice de codigo en la calibracion).
- Vision: pipeline image-text-to-text con torre de vision incluida en bf16 (333 tensores).
- Capacidades de agente: la composicion del corpus de calibracion incluye un bloque de agente, orientado a trafico agentico.
- Decodificacion especulativa mediante la cabeza MTP de 70 tensores conservada intacta.
- Ngram-embedding como sidecar (ngram_table.bin) para aceleracion o recuperacion.
- Modo "uncensored" segun las etiquetas del autor (modelo base Unbound).
- Ajuste de economia de tokens mediante el delta Swift (respuestas mas concisas).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada, aunque el corpus de calibracion incluye trafico de agente y codigo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el checkpoint esta empaquetado para mlx-serve (requiere version >= 26.11.4) y cargalo en aproximadamente 22,95 GB de memoria, lo que permite ejecutar un MoE de 36B en equipos Mac con memoria unificada suficiente.
- Asistente de codigo en local: el slice de codigo del corpus de calibracion (101.281 tokens) hace que los canales activados por codigo esten bien representados en la cuantizacion, adecuado para autocompletado y generacion en entornos sin GPU dedicada.
- Flujos agenticos de varios pasos: la calibracion incluye un bloque de agente (100.344 tokens) y el modelo conserva la cabeza MTP para decodificacion especulativa, lo que reduce la latencia en cadenas de razonamiento largas.
- Procesamiento de documentos con imagenes: al ser image-text-to-text con torre de vision en bf16, puede emplearse para extraccion de informacion de capturas, diagramas o documentos escaneados en pipelines locales.
- Generacion concisa para produccion: el delta Swift aplica un reajuste de economia de tokens que reduce la verbosidad, util en interfaces de chat o resumenes donde el coste por token importa.
- Razonamiento matematico asistido: el corpus incluye 100.189 tokens de matematicas, por lo que el modelo mantiene calidad en tareas de calculo simbólico y resolucion de problemas.
- Investigacion sobre cuantizacion: el repositorio documenta con detalle la receta (imatrix, alloc, bits por tipo de tensor), lo que lo convierte en un caso de estudio reproducible para quien investigue tecnicas iQ-MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que las mediciones se realizan en modo greedy (temperature 0) mediante la herramienta llmprobe, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Memoria para carga: aproximadamente 22,95 GB en memoria (el sidecar ngram_table.bin de 23,04 GB se mapea en memoria en lugar de residir en RAM).
- Huella en disco: 45,99 GB (22,06 GB de tronco en 23 shards, 0,89 GB de vision, 23,04 GB de sidecar).
- Hardware objetivo: Apple Silicon con MLX; requiere mlx-serve >= 26.11.4.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles, ya que el formato es especifico de MLX y no de CUDA.
- Opciones de despliegue: mlx-serve (comando `mlx-serve --model theideaisthere/Qwen4-35B-A3B-Unbound-Swift-MLX-Serve-4.9bpw --serve`). vLLM, llama.cpp, Ollama y TGI no son compatibles con este empaquetado MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Swift-MLX-Serve-4.9bpw (este) | 36,34B totales, MoE top-8/256 | no disponible | 4 bits iQ-MLX, 4,91 bpw | apache-2.0 | MLX (Apple Silicon) |
| theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw | 36,34B totales, MoE top-8/256 | no disponible | 4 bits iQ-MLX, 4,9 bpw | apache-2.0 | MLX (Apple Silicon) |
| nokeepai/Qwen4-35B-A3B-Unbound (base BF16) | 36,34B totales, MoE top-8/256 | no disponible | BF16 | apache-2.0 | safetensors (BF16) |
| ukisai/Swift-Qwen4-35B-A3B (origen del delta) | 36,34B totales, MoE top-8/256 | no disponible | BF16 | no disponible | safetensors (BF16) |

La diferencia principal frente al pack Fast es el origen del delta (Swift en lugar de Lucebox) y que la imatrix se recolecta sobre los pesos fusionados post-delta. Frente al base Unbound en BF16, este checkpoint reduce la huella de 113,65 GB a 45,99 GB en disco.

## Limitaciones y advertencias

- Modelo "uncensored": el checkpoint base Unbound aplica una ablacion direccional que elimina restricciones de seguridad, lo que incrementa el riesgo de contenido inapropiado o danino en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 4 bits puede agravar la perdida de fidelidad en tareas de conocimiento factual.
- La cuantizacion a 4 bits introduce degradacion respecto al BF16 original, especialmente en canales con baja activacion donde el error se absorbe deliberadamente.
- Dependencia de ecosistema: solo funciona con mlx-serve >= 26.11.4 en Apple Silicon; no es portable a CUDA ni a otros runtimes.
- El sidecar ngram_table.bin (23,04 GB) es imprescindible para el funcionamiento previsto y debe estar presente en el sistema de archivos.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue homogeneo.
- Longitud de contexto no documentada; no se puede asumir una ventana concreta sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Unbound y el delta Swift pueden tener condiciones adicionales no documentadas en esta ficha.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Swift-MLX-Serve-4.9bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pack Fast del mismo autor: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw
- Delta Swift: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Swift-Delta
- Origen del delta Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
