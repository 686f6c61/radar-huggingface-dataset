# olaverse/YellowMIST-Decoder-15M-SEA

## Resumen

YellowMIST-Decoder-15M-SEA es un modelo de lenguaje base de tipo causal (left-to-right) desarrollado por Olaverse, diseñado especificamente para tareas de generacion en dispositivo (on-device) en lenguas del sudeste asiatico y el tibetano. Con solo 15,1 millones de parametros, forma parte de la familia YellowMIST Decoder, donde cada variante cubre un grupo de escrituras o regiones; esta version concreta abarca 10 idiomas: thai, lao, khmer, birmano y tibetano (incluyendo variantes como shan, mon, palaung y karen).

El modelo emplea la arquitectura Dew en su preset `dew-1-hybrid`, una combinacion hibrida de capas Gated DeltaNet (un mecanismo de memoria de tamano fijo basado en la regla delta, derivado de Mamba2) y capas de atencion tradicional, con un bloque feed-forward SwiGLU denso en cada capa. Esta pensado como punto de partida para fine-tuning, no como modelo de chat o instrucciones: predice el siguiente token a partir del texto previo y requiere un token de etiqueta de idioma al inicio de cada secuencia.

Su relevancia radica en su tamano extremadamente reducido (61 MB en fp32), que lo hace viable para despliegue en dispositivos con recursos limitados, y en su enfoque en lenguas de bajos recursos para las que existen pocos modelos disponibles. La licencia Apache-2.0 facilita su adopcion comercial y su integracion en pipelines de investigacion sobre lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew preset `dew-1-hybrid`: 6 capas hibridas `GGAGGA` (4 capas Gated DeltaNet + 2 capas de atencion), feed-forward SwiGLU denso por capa |
| Parametros totales | 15.147.112 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | blk (palaung), bod (tibetano), dzo (dzongkha), khm (khmer), ksw (karen), lao (lao), mnw (mon), mya (birmano), shn (shan), tha (thai) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura Dew en su preset `dew-1-hybrid` combina 6 capas organizadas como `GGAGGA`: cuatro capas Gated DeltaNet y dos capas de atencion, cada una seguida de un bloque feed-forward SwiGLU denso. Las capas Gated DeltaNet implementan una memoria de tamano fijo que lee el texto de izquierda a derecha, inspiradas en el trabajo de Yang, Kautz y Hatamizadeh sobre Gated Delta Networks (mejora de Mamba2 con regla delta). El tamano oculto es de 320 dimensiones y el contexto de entrenamiento es de 512 tokens. El entrenamiento utiliza los kernels de flash-linear-attention sobre GPU. El tokenizador es un BPE de 16.384 tokens entrenado sobre el texto del grupo linguistico, con un token de etiqueta por idioma con el formato `<|lang:xxx_Xxxx|>`, que debe colocarse como primer token de cada secuencia.

El modelo se entrena con objetivo de siguiente token sobre 4.000 millones de tokens de texto web y de chat del corpus YellowMIST, con filtrado de licencias. El entrenamiento consta de 60.482 pasos con lotes de 128 secuencias de 512 tokens. Las lenguas pequenas se repiten como maximo 4 veces en el dataset para evitar sobreajuste. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, coherente con su naturaleza de modelo base. Tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal mas alla del propio mecanismo Gated DeltaNet.

## Capacidades

- Generacion de texto autoregresiva: predice el siguiente token a partir del texto previo, con soporte para completado y continuacion de texto.
- Modelo base para fine-tuning: disenado explicitamente para adaptarse a tareas como traduccion, completado, sugerencia de siguiente palabra y reescritura de textos cortos.
- Multilingue: cubre 10 lenguas del sudeste asiatico y el tibetano, con un token de etiqueta de idioma que condiciona la generacion.
- Sugerencia de siguiente palabra: la model card reporta una tarea de "keystrokes saved" medida al final del entrenamiento, con ahorros de hasta el 8,5 % en lao.
- Capacidad de completado en contexto corto: ventana de 512 tokens, adecuada para frases y parrafos breves.
- No soporta tool calling ni function calling de forma nativa (es un modelo base, no instruido).
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Teclados predictivos en dispositivos moviles: el modelo puede sugerir la siguiente palabra tras cada pausa, con un ahorro de pulsaciones medido de hasta el 8,5 % en lao y 4,2 % en shan, lo que lo hace adecuado para teclados en lenguas del sudeste asiatico donde los recursos son escasos.
- Traduccion entre lenguas del grupo: tras fine-tuning con ejemplos de par origen-destino separados por un delimitador y calculando la perdida solo en la salida, puede adaptarse a traduccion de frases cortas entre thai, lao, khmer, birmano y tibetano.
- Completado de texto en aplicaciones de mensajeria: con 512 tokens de contexto y 61 MB en fp32, puede integrarse en apps de chat para autocompletar respuestas breves en el propio dispositivo, sin conexion.
- Reescritura y correccion de textos cortos: fine-tuning sobre pares de entrada-salida permite adaptarlo a tareas de parafraseo o normalizacion ortografica en lenguas con sistemas de escritura complejos (tibetano, birmano, khmer).
- Investigacion sobre lenguas de bajos recursos: sirve como base para experimentos de adaptacion linguistica, dado su tamano reducido y su licencia permisiva, permitiendo entrenar variantes especificas por idioma con recursos limitados.
- Prototipado rapido de modelos de lenguaje: al caber en cualquier GPU consumer e incluso en CPU, permite iterar sobre arquitecturas hibridas (Gated DeltaNet + atencion) y sobre tecnicas de fine-tuning sin grandes infraestructuras.
- Generacion de subtitulos o resumenes muy breves: para aplicaciones donde se requiere texto de una o dos frases en lenguas del grupo, con latencia minima en dispositivo.

## Benchmarks y rendimiento

La model card reporta bits per character (BPC) sobre documentos retenidos de hosts web no vistos durante el entrenamiento, una metrica independiente del tokenizador que permite comparar modelos con tokenizadores distintos. La mediana es de 1,405 BPC sobre 7 lenguas.

| Idioma | Bits per char | Keystrokes saved % | Tokens de entrenamiento |
|---|---|---|---|
| tha_Thai | 1,518 | 0,4 | 617M |
| mya_Mymr | 1,632 | 1,7 | 832M |
| khm_Khmr | 1,808 | 0,6 | 880M |
| lao_Laoo | 1,128 | 8,5 | 603M |
| bod_Tibt | 1,296 | 0,8 | 878M |
| dzo_Tibt | 1,148 | 0,3 | 83M |
| shn_Mymr | 1,405 | 4,2 | 53M |
| mnw_Mymr | no disponible | no disponible | 12M |
| ksw_Mymr | no disponible | no disponible | 4M |
| blk_Mymr | no disponible | no disponible | 1M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparacion de BPC debe hacerse dentro de un mismo idioma, no entre idiomas, ya que los sistemas de escritura difieren en la cantidad de informacion que porta cada caracter.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 61 MB en fp32 (15,1M parametros), lo que permite ejecucion en CPU y en practicamente cualquier GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso GPUs integradas; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en dispositivos moviles de gama media; el modelo esta disenado explicitamente para on-device.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo o via `pip install dew-lm`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, se espera latencia de milisegundos en CPU y GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos base muy pequenos y multilingues), sin datos de rendimiento:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| YellowMIST-Decoder-15M-SEA | 15,1M | 512 | 10 (SEA + tibetano) | Apache-2.0 | safetensors |
| Modelos base tipo GPT-2 small | ~124M | 1.024 | principalmente ingles | MIT | safetensors, GGUF |
| Modelos tipo TinyLlama | ~1,1B | 2.048 | multilingue | Apache-2.0 | safetensors, GGUF |
| Modelos tipo Qwen2.5-0.5B | ~0,5B | 32.768 | multilingue amplio | Apache-2.0 | safetensors, GGUF |

La comparativa de rendimiento con estas alternativas no esta disponible en la informacion proporcionada; ademas, las alternativas citadas no estan especializadas en las lenguas del sudeste asiatico cubiertas por este modelo.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene conversaciones sin fine-tuning previo.
- Con 15M parametros compartidos entre 10 idiomas, el conocimiento de las lenguas con mas texto online es muy superior al de las lenguas pequenas (mnw, ksw, blk tienen entre 1M y 12M de tokens de entrenamiento); se recomienda fine-tuning por idioma para las lenguas minoritarias.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; al ser un modelo base, la calidad de la generacion depende en gran medida del fine-tuning.
- No se documentan sesgos especificos, pero el corpus web puede introducir sesgos de dominio y de representacion de las lenguas.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias sobre la calidad o adecuacion para produccion sin evaluacion previa.
- No se publican pesos cuantizados ni integraciones con frameworks de inferencia optimizados, lo que limita el despliegue en algunos entornos.
- El tokenizador requiere el token de etiqueta de idioma al inicio de cada secuencia; omitirlo puede degradar la calidad de la generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-SEA
- Repositorio de la arquitectura Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Paquete pip dew-lm: no disponible como enlace directo en la informacion proporcionada
