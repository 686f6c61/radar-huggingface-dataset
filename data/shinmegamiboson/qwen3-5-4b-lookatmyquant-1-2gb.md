# shinmegamiboson/Qwen3.5-4B-LookAtMyQuant-1.2GB

## Resumen

Qwen3.5-4B-LookAtMyQuant-1.2GB es una cuantizacion post-entrenamiento del modelo Qwen3.5-4B, publicada por el usuario shinmegamiboson bajo la receta LookAtMyQuant 2. Comprime los pesos originales en BF16 (8,41 GB) hasta 1,23 GB, lo que equivale a aproximadamente 2,3 bits por peso, y los empaqueta para el runtime MLX de Apple Silicon. El modelo base Qwen3.5-4B lo desarrolla el equipo Qwen de Alibaba; esta version es un derivado de terceros centrado en reducir el coste de memoria al extremo.

La relevancia de esta ficha no esta en el modelo base, sino en la tecnica de compresion: demuestra que un transformer denso de 4B puede ejecutarse en 1,36 GB de memoria en un Apple M5 Max a 88-110 tokens por segundo, con una perdida moderada de calidad en matematicas (330 de 540 problemas resueltos frente a 359 del original). El autor reporta tambien una mejora de KL en texto retenido (0,45 nats) frente a una alternativa ternaria de tamano similar (0,59 nats).

Se trata, por tanto, de un artefacto experimental orientado a inferencia local en hardware Apple, no de un modelo generalista listo para produccion: omite la torre de vision, solo declara ingles y su calibracion esta sesgada hacia soluciones matematicas. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B), pesos empaquetados en formato trellis row-wise |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Trellis de 1 a 4 bits por grupo de fila, ~2,3 bits por peso de media; drafter opcional de 4 bits (DSpine, 464 MB) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | No disponible |
| Formato de pesos | `weights.bin` + `artifact.json` en formato `opgraph-packed-1`; runtime MLX (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4B parametros de la familia Qwen3.5. Sobre el se aplica una cuantizacion post-entrenamiento con codigos trellis por filas: entre 1 y 4 bits por cada uno de los 1.520 grupos de fila, asignados segun la informacion de Fisher por fila. La calibracion se hizo sobre soluciones matematicas del modelo original, ponderando 10 veces los tokens de digitos, con codebooks e-means y QEP a alfa = 0,5.

Tras la cuantizacion se ejecutaron 4.000 pasos de destilacion proximal, en los que cada capa se recuantiza una vez desde los pesos originales. El coste total de entrenamiento reportado es de 5,4 horas de GPU: 2,5 horas de H100, 0,2 horas de L40S y 2,7 horas de B200. El paquete incluye un drafter DSpine de 4 bits (464 MB) que permite decodificacion especulativa con salida greedy identica y una aceleracion de 1,5 a 2,0 veces.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico con respuesta exacta: resuelve 330 de 540 problemas en la evaluacion del autor.
- Generacion de codigo: no evaluada de forma separada segun la model card, aunque el modelo base la soporta.
- Tool calling y function calling: heredados del modelo base, no verificados en esta cuantizacion.
- Razonamiento multi-paso y uso como agente: no evaluado en esta build.
- Capacidades multilingues: limitadas al ingles declarado; el modelo base Qwen3.5-4B es multilingue, pero esta ficha solo declara `en`.
- Vision: no soportada; la torre de vision de 0,67 GB se omite deliberadamente.
- Decodificacion especulativa mediante el drafter DSpine de 4 bits.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo ocupa 1,36 GB en el M5 Max, por lo que cabe holgadamente en equipos de 16 GB y permite ejecutar otras tareas en paralelo.
- Asistente de matematicas paso a paso en local: la calibracion esta orientada a soluciones matematicas trabajadas, de modo que es adecuado para resolver y explicar problemas aritmeticos y algebraicos sin conexion.
- Prototipado rapido de aplicaciones de chat en Apple Silicon: el runtime `lamq` ofrece CLI (`generate`, `chat`) y API Python con streaming, lo que simplifica la integracion en demos.
- Evaluacion de tecnicas de cuantizacion extrema: sirve como referencia reproducible (KL, tasa de acierto en matematicas) para comparar recetas de compresion a ~2,3 bits por peso.
- Despliegue en entornos con restricciones de ancho de banda o almacenamiento: 1,23 GB frente a 8,41 GB facilita la distribucion del artefacto.
- Generacion de texto en ingles con latencia baja: 88-110 tok/s en solitario y 176 tok/s con drafter permiten respuestas interactivas en local.
- Banquito de pruebas para decodificacion especulativa: el par modelo+drafter permite medir el impacto de la decodificacion especulativa con salida greedy identica.

## Benchmarks y rendimiento

| Modelo | Texto (GB) | Matematicas (de 540) | KL, 13 fuentes | KL, WikiText-2 |
|---|---:|---:|---:|---:|
| Qwen3.5-4B original (BF16) | 8,41 | 359 | 0,00 | 0,00 |
| Esta build (trellis 2,3 bpp) | 1,23 | 330 | 0,45 | 0,42 |
| Bonsai 2 Ternary 4B (Prism ML) | 1,20 | 328 | 0,59 | 0,50 |

Rendimiento en Apple M5 Max: 88-110 tok/s en solitario con 1,36 GB de memoria; 176 tok/s con el drafter DSpine de 4 bits en 30 prompts retenidos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1,36 GB en inferencia (pesos empaquetados de 1,23 GB mas overhead del runtime).
- Hardware objetivo: Apple Silicon con runtime MLX; el autor reporta cifras en un M5 Max.
- GPU CUDA: no soportadas por el runtime `lamq` segun la informacion disponible; el empaquetado es especifico de MLX.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior; en consumer GPU NVIDIA no hay soporte declarado.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq` CLI y API Python `runtime_mlx`); no compatible con vLLM, llama.cpp, Ollama ni TGI en el formato actual.
- Latencia y throughput: 88-110 tok/s en solitario y 176 tok/s con drafter en M5 Max; no hay datos para otros equipos.
- Drafter opcional: 464 MB adicionales en formato de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Matematicas (de 540) | KL (13 fuentes) | Licencia | Runtime |
|---|---|---:|---:|---:|---|---|
| Esta build (Qwen3.5-4B trellis) | 4B | 1,23 GB | 330 | 0,45 | No disponible | MLX (`lamq`) |
| Bonsai 2 Ternary 4B (Prism ML) | 4B | 1,20 GB | 328 | 0,59 | No disponible | No disponible |
| Qwen3.5-4B original (BF16) | 4B | 8,41 GB | 359 | 0,00 | No disponible | Multiples |

La comparativa se limita a los datos publicados por el autor. No hay informacion sobre otros modelos cuantizados a ~2 bits del mismo tamano ni sobre el rendimiento en tareas de codigo o instrucciones.

## Limitaciones y advertencias

- Calibracion centrada en matematicas: la destilacion y la calibracion priorizan soluciones matematicas; codigo, tool use y seguimiento de instrucciones no se evaluaron por separado.
- Solo pesos de texto: se omite la torre de vision de 0,67 GB, por lo que no admite entradas de imagen.
- Idioma: solo se declara ingles; el comportamiento en castellano no esta verificado.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base Qwen3.5-4B antes de desplegar.
- Dependencia de runtime propietario: el formato `opgraph-packed-1` solo lo lee el runtime `lamq`; no es portable a vLLM, llama.cpp u Ollama.
- Plataforma: orientado a Apple Silicon (MLX); sin soporte CUDA declarado.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion agresiva a 2,3 bits por peso.
- Perdida de calidad medible: 29 problemas matematicos menos que el original (330 frente a 359) y KL de 0,45 nats frente a 0.
- Sesgos: no documentados en la model card; heredados del corpus de entrenamiento del modelo base.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; no se debe asumir la del modelo base sin verificacion.
- Madurez: 86 descargas y 0 likes en el momento de la consulta; artefacto experimental sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen3.5-4B-LookAtMyQuant-1.2GB
- Drafter DSpine 4-bit: https://huggingface.co/shinmegamiboson/Qwen3.5-4B-LookAtMyQuant-1.2GB-drafter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Receta LookAtMyQuant 2: https://lookatmyquant.com/2/
- Runtime LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
