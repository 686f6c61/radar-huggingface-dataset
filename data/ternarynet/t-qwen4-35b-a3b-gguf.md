# TernaryNet/T-Qwen4-35B-A3B-GGUF

## Resumen

T-Qwen4-35B-A3B-GGUF es una cuantizacion ternaria extrema del modelo Qwen4-35B-A3B del equipo Qwen, publicada por TernaryNet. Comprime los pesos del modelo original (unos 70 GB en BF16) hasta 9,21 GB, lo que equivale a 2,10 bits por peso, manteniendo el mismo tamano que la cuantizacion UD-IQ1_S de Unsloth pero con una precision media superior en seis benchmarks de razonamiento, codigo y conocimiento (77,1 frente a 71,1). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.973.696 parametros totales segun los safetensors del repositorio, aunque la nomenclatura comercial del modelo base indica 35B.

La relevancia de esta ficha reside en que demuestra que es posible ejecutar un modelo de gran tamano en hardware de consumo con perdida de precision contenida: el archivo ocupa 9,21 GB y requiere unos 10,5 GiB de VRAM con contexto de 16k. Los expertos enrutados se almacenan en formatos empaquetados exactos de pesos ternarios y de cinco niveles (tipos T3_2, P5_1, U27_1 y U81_1), que solo carga la bifurcacion de llama.cpp desarrollada por TernaryNet. No es compatible con llama.cpp oficial.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para inferencia local en llama.cpp. Incluye una cabeza de borrador (draft head) para decodificacion especulativa que eleva el rendimiento hasta 334 tokens/s en una H100. La fecha de creacion del repositorio es el 8 de diciembre de 2026 y, en el momento de redactar esta ficha, cuenta con 0 descargas y 1 like, por lo que se trata de un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.973.696 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere unos 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | hasta 262.144 tokens de salida en las pruebas; contexto de inferencia probado a 16k (10,5 GiB de VRAM) |
| Tipos de cuantizacion | ternaria (2,10 bits por peso); formatos empaquetados T3_2, P5_1, U27_1 y U81_1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere la bifurcacion de llama.cpp de TernaryNet) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero: parte de Qwen/Qwen4-35B-A3B y aplica una compresion agresiva a 2,10 bits por peso. La arquitectura subyacente es un transformer de mezcla de expertos, coherente con la nomenclatura A3B del modelo base. La innovacion tecnica principal esta en el formato: los expertos enrutados se guardan en pesos ternarios y de cinco niveles en formatos empaquetados exactos, lo que permite descomprimir sin perdida adicional dentro de cada nivel. Esto se complementa con kernels especificos para Qwen4 anadidos a la bifurcacion de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; esos datos pertenecen a la model card de Qwen4-35B-A3B, que no se ha proporcionado. La model card si detalla el proceso de evaluacion: las pruebas se ejecutaron con llama-server a temperatura 1.0, top-p 0.95, top-k 20 y min-p 0, usando la misma tabla de engramas para las tres variantes comparadas. Ademas, el archivo incluye una cabeza de borrador para decodificacion especulativa con una tasa de aceptacion de aproximadamente el 85 % de los tokens propuestos.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con resultados destacados en GPQA-Diamond (81,9) y AIME 2025 (78,3).
- Razonamiento matematico competitivo: AIME 2025 y AIME 2026 por encima de 77 puntos en ambas pruebas.
- Generacion de codigo: LiveCodeBench v6 con 66,3 y HumanEval+ con 86,6.
- Conocimiento general y profesional: MMLU-Pro con 81,5 y MMLU-Redux con 90,0.
- Seguimiento de instrucciones: IFEval con 77,4 e IFBench con 38,8.
- Decodificacion especulativa mediante cabeza de borrador integrada, que acelera la generacion.
- Soporte de conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo mantiene 78,3 en AIME 2025 con cuantizacion ternaria, por lo que puede usarse para resolver problemas de competicion o verificar demostraciones en un portatil con GPU de 12-16 GB, sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: con 66,3 en LiveCodeBench v6 y 86,6 en HumanEval+, es adecuado para autocompletar funciones, generar tests o revisar parches dentro de un flujo automatizado que corre en una unica GPU.
- Analisis de documentos largos: la ventana de hasta 262.144 tokens de salida permite resumir o extraer informacion de expedientes extensos, contratos o articulos cientificos, manteniendo el contexto en memoria con unos 10,5 GiB a 16k.
- Asistente de investigacion cientifica: los 81,9 en GPQA-Diamond lo hacen util para responder preguntas de nivel posgrado en fisica, quimica y biologia, con la ventaja de poder desplegarse en infraestructura propia para datos sensibles.
- Prototipado rapido en estaciones de trabajo: al caber en una RTX PRO 6000 o en una RTX 4090 con cuantizacion ternaria, permite iterar sobre prompts y evaluaciones sin coste por token.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la compresion ternaria frente a IQ1_S en tareas de razonamiento, ya que la model card publica diferencias emparejadas con errores estandar.
- Despliegue en Apple Silicon: la model card confirma que compila y funciona con Metal, lo que permite ejecutarlo en un Mac con memoria unificada suficiente para pruebas de desarrollo.

## Benchmarks y rendimiento

Resultados de la model card, con limite de salida de 262k tokens y diferencias emparejadas por pregunta (error estandar entre parentesis):

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 4 | 81,9 | 77,1 | +4,8 (1,8) | 88,1 | −6,2 (1,5) |
| AIME 2025 | 8 | 78,3 | 61,7 | +16,7 (3,9) | 94,2 | −15,8 (4,5) |
| AIME 2026 | 8 | 77,1 | 70,4 | +6,7 (3,3) | 89,6 | −12,5 (4,2) |
| LiveCodeBench v6 | 1 | 66,3 | 54,9 | +11,4 (4,2) | 76,6 | −10,3 (3,9) |
| IFEval | 1 | 77,4 | 78,7 | −1,3 (2,1) | 81,2 | −3,7 (2,0) |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 81,5 | 83,9 | −2,4 (1,0) | 87,3 | −5,8 (0,9) |
| Media de los 6 | | 77,1 | 71,1 | +6,0 (1,2) | 86,2 | −9,1 |

Con limite de salida de 32.768 tokens (respuestas mas largas cuentan como incorrectas):

| Benchmark | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|
| GPQA-Diamond | 74,4 | 67,4 | +6,9 (2,0) | 83,5 | −9,1 (1,9) |
| AIME 2025 | 78,3 | 51,7 | +26,7 (4,7) | 91,3 | −12,9 (3,5) |
| AIME 2026 | 77,1 | 58,8 | +18,3 (4,0) | 85,0 | −7,9 (2,8) |
| LiveCodeBench v6 | 47,4 | 44,6 | +2,9 (3,3) | 57,7 | −10,3 (3,6) |
| IFEval | 77,1 | 78,0 | −0,9 (2,1) | 80,8 | −3,7 (2,0) |
| MMLU-Pro | 80,6 | 82,0 | −1,4 (1,0) | 87,0 | −6,3 (0,9) |
| Media de los 6 | 72,5 | 63,8 | +8,7 (1,3) | 80,9 | −8,4 |

Benchmarks adicionales con limite de 32.768 tokens:

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S |
|---|---|---|---|---|
| HumanEval+ | 4 | 86,6 | 82,6 | +4,0 (1,6) |
| MBPP+ | 4 | 69,2 | 67,6 | +1,6 (1,2) |
| IFBench | 2 | 38,8 | 37,5 | +1,3 (1,8) |
| MMLU-Redux | 1 | 90,0 | 90,2 | −0,3 (0,4) |
| Media de los 4 | | 71,2 | 69,5 | +1,7 |

## Requisitos de hardware

- VRAM estimada: unos 10,5 GiB con contexto de 16k (UD-IQ1_S requiere 9,6 GiB en llama-bench).
- Tamano del archivo: 9,21 GB de pesos principales (2,10 bits por peso); el repositorio completo ocupa 31,9 GB.
- GPU recomendadas: NVIDIA H100 (282 tokens/s de decodificacion), RTX PRO 6000 (286 tokens/s) y L40S (185 tokens/s), segun la model card.
- Cabe en GPU de consumo: si, con al menos 12 GB de VRAM para contexto corto; conviene 16 GB o mas para contextos largos.
- Apple Silicon: compila y funciona con Metal, aunque la velocidad no se ha medido con estos archivos.
- Opciones de despliegue: exclusivamente la bifurcacion de llama.cpp de TernaryNet (rama `qwen4`, release `t-qwen4-v1-086ac61`, solo codigo fuente). llama.cpp oficial no puede cargar el archivo. No hay soporte indicado para vLLM, TGI u Ollama.
- Throughput medido (prompt de 512 tokens, 128 generados): 8.610 tokens/s de prompt en RTX PRO 6000, 6.700 en H100 y 5.876 en L40S. Con cabeza de borrador: 382, 334 y 238 tokens/s de decodificacion respectivamente.
- Aceleracion frente a UD-IQ1_S: 1,42x en prompt, 1,45x en decodificacion y 1,45x con cabeza de borrador, de media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Licencia | Formato |
|---|---|---|---|---|---|
| T-Qwen4-35B-A3B | 56,4B (MoE) | hasta 262k de salida | 77,1 | Apache 2.0 | GGUF ternario (fork propio) |
| Unsloth UD-IQ1_S (Qwen4-35B-A3B) | 56,4B (MoE) | hasta 262k de salida | 71,1 | Apache 2.0 | GGUF IQ1_S (llama.cpp oficial) |
| Qwen4-35B-A3B original (BF16) | 56,4B (MoE) | hasta 262k de salida | 86,2 | Apache 2.0 | safetensors |

La comparativa se limita a las tres variantes documentadas en la model card. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una bifurcacion no oficial de llama.cpp: el archivo no carga en llama.cpp estandar, lo que complica el mantenimiento, la integracion con herramientas existentes y la actualizacion a futuras versiones.
- Perdida de precision respecto al original: la media cae 9,1 puntos en los seis benchmarks principales, con una merma especialmente acusada en AIME 2025 (−15,8) y AIME 2026 (−12,5).
- Riesgo de respuestas truncadas: con un limite de salida de 32k, el rendimiento medio baja a 72,5, lo que indica que muchas respuestas correctas necesitan contextos de salida muy largos.
- Diferencias de redondeo en decodificacion especulativa: con 2 a 4 tokens por paso, los productos de la matriz de enrutamiento usan otro kernel y pueden producir salidas distintas en empates cercanos; se puede forzar el kernel de llama.cpp oficial con `GGML_CUDA_MMVF_F16_THIN_COLS=1`.
- Dependencia de la cabeza de borrador y de la tabla de engramas: parte del rendimiento y de la precision reportada se apoya en componentes que deben sustituirse por los del original en algunos flujos, lo que anade complejidad operativa.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue, por lo que no se recomienda su uso en produccion para idiomas distintos del ingles sin evaluacion previa.
- Soporte de tool calling y function calling no confirmado: no se puede asumir su uso en agentes que dependan de llamadas a funciones.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion; al ser una cuantizacion agresiva, cabe esperar una mayor propension a errores en tareas de conocimiento factual.
- Madurez del artefacto: 0 descargas y 1 like en el momento de la ficha, con publicacion reciente; no hay validacion independiente de los resultados.
- Licencia Apache 2.0: permite uso comercial, pero la bifurcacion de llama.cpp debe revisarse por separado para confirmar sus terminos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bifurcacion de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama `qwen4`)
- Release de la bifurcacion: https://github.com/TernaryNet/llama.cpp/releases/tag/t-qwen4-v1-086ac61
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
