# TernaryNet/T-Qwen4-35B-A3B-GGUF

## Resumen

T-Qwen4-35B-A3B-GGUF es una cuantizacion ternaria del modelo Qwen4-35B-A3B, desarrollada por TernaryNet y publicada en Hugging Face bajo licencia Apache 2.0. El modelo comprime los pesos del Qwen4 original (aproximadamente 70 GB en BF16) hasta unos 9,21 GB, lo que equivale a 2,10 bits por peso, manteniendo una calidad notablemente superior a otras cuantizaciones de tamano similar como Unsloth UD-IQ1_S.

La propuesta principal es ofrecer una version extremadamente compacta del modelo base para su uso con llama.cpp, empleando un fork propio de TernaryNet que incluye kernels optimizados para formatos ternarios y de cinco niveles empaquetados. Segun la model card, esta cuantizacion supera a UD-IQ1_S en 6,0 puntos de media en seis benchmarks de razonamiento, codigo y conocimiento, y genera entre 1,3 y 1,6 veces mas rapido en las GPUs medidas.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 56.376.973.696 parametros totales segun los datos de safetensors, del cual solo una fraccion (3B) esta activa por token. La cuantizacion ternaria permite desplegar este modelo en GPUs de consumo con memoria limitada, manteniendo capacidades de razonamiento, codigo y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 56.376.973.696 |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (el modelo base soporta hasta 262k tokens de salida segun benchmarks) |
| Tipos de cuantizacion | Ternaria y cinco niveles empaquetados (2,10 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), con 56.376.973.696 parametros totales y aproximadamente 3B parametros activos por token. La cuantizacion T-Qwen4 no reentrena el modelo, sino que comprime los pesos del original: los expertos enrutados se almacenan como pesos ternarios y de cinco niveles en formatos empaquetados exactos, ejecutados por el fork de llama.cpp de TernaryNet (rama `qwen4`, release `t-qwen4-v1-086ac61`).

El proceso de cuantizacion logra reducir el modelo de unos 70 GB en BF16 a 9,21 GB, con una perdida media de 9,1 puntos respecto al original en los seis benchmarks principales (86,2 a 77,1). La model card indica que la divergencia KL respecto al original es de +0,04 % en prompts de chat, instruccion y razonamiento, y -0,18 % en texto wiki, ambas dentro del ruido. El fork incluye kernels especificos que aceleran la inferencia, y soporta decodificacion especulativa mediante un draft head con una tasa de aceptacion de aproximadamente el 85 %.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con soporte para cadenas de pensamiento largas (hasta 262k tokens de salida).
- Razonamiento matematico: resultados destacados en AIME 2025 (78,3) y AIME 2026 (77,1).
- Razonamiento cientifico: GPQA-Diamond con 81,9 puntos.
- Generacion de codigo: LiveCodeBench v6 con 66,3 y HumanEval+ con 86,6.
- Conocimiento general: MMLU-Pro con 81,5 y MMLU-Redux con 90,0.
- Seguimiento de instrucciones: IFEval con 77,4 e IFBench con 38,8.
- Soporte de decodificacion especulativa mediante draft head (hasta 334 tokens/s en H100).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 78,3 en AIME 2025 y 77,1 en AIME 2026, lo que lo hace adecuado para resolver problemas matematicos complejos en entornos educativos o de investigacion, con la ventaja de caber en una sola GPU de consumo.
- Generacion de codigo en produccion: con 66,3 en LiveCodeBench v6 y 86,6 en HumanEval+, puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de tests, ejecutandose en GPUs como RTX PRO 6000 o H100 con velocidades de 282-286 tokens/s.
- Analisis cientifico y QA experto: los 81,9 puntos en GPQA-Diamond permiten usar el modelo para responder preguntas de nivel doctoral en fisica, quimica y biologia, con un coste de memoria de aproximadamente 10,5 GiB con contexto de 16k.
- Despliegue en hardware de consumo: con 9,21 GB de pesos, cabe en GPUs de consumo con 12-16 GB de VRAM, lo que permite ejecutar un modelo de 56B parametros totales en estaciones de trabajo modestas.
- Inferencia de baja latencia en servidores: en H100 alcanza 282 tokens/s en decodificacion (334 con draft head), adecuado para aplicaciones interactivas que requieren respuestas rapidas en conversaciones multi-turno.
- Procesamiento de contextos largos: aunque la longitud de contexto no se especifica, los benchmarks se ejecutaron con hasta 262k tokens de salida, lo que sugiere capacidad para tareas de generacion extensa como resumenes de documentos largos o generacion de informes.
- Experimentacion e investigacion: al ser una cuantizacion ternaria con licencia Apache 2.0, es util para estudiar el impacto de la cuantizacion agresiva en modelos MoE y para reproducir los resultados publicados.

## Benchmarks y rendimiento

Resultados de la model card (limite de salida de 262k tokens, diferencias pareadas por pregunta):

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 4 | 81,9 | 77,1 | +4,8 (1,8) | 88,1 | -6,2 (1,5) |
| AIME 2025 | 8 | 78,3 | 61,7 | +16,7 (3,9) | 94,2 | -15,8 (4,5) |
| AIME 2026 | 8 | 77,1 | 70,4 | +6,7 (3,3) | 89,6 | -12,5 (4,2) |
| LiveCodeBench v6 | 1 | 66,3 | 54,9 | +11,4 (4,2) | 76,6 | -10,3 (3,9) |
| IFEval | 1 | 77,4 | 78,7 | -1,3 (2,1) | 81,2 | -3,7 (2,0) |
| MMLU-Pro (subconjunto 1.203) | 1 | 81,5 | 83,9 | -2,4 (1,0) | 87,3 | -5,8 (0,9) |
| **Media de 6** | | **77,1** | 71,1 | **+6,0 (1,2)** | 86,2 | -9,1 |

Con limite de salida de 32k tokens:

| Benchmark | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|
| GPQA-Diamond | 74,4 | 67,4 | +6,9 (2,0) | 83,5 | -9,1 (1,9) |
| AIME 2025 | 78,3 | 51,7 | +26,7 (4,7) | 91,3 | -12,9 (3,5) |
| AIME 2026 | 77,1 | 58,8 | +18,3 (4,0) | 85,0 | -7,9 (2,8) |
| LiveCodeBench v6 | 47,4 | 44,6 | +2,9 (3,3) | 57,7 | -10,3 (3,6) |
| IFEval | 77,1 | 78,0 | -0,9 (2,1) | 80,8 | -3,7 (2,0) |
| MMLU-Pro (subconjunto 1.203) | 80,6 | 82,0 | -1,4 (1,0) | 87,0 | -6,3 (0,9) |
| **Media de 6** | **72,5** | 63,8 | **+8,7 (1,3)** | 80,9 | -8,4 |

Benchmarks adicionales (limite de salida 32.768 tokens):

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S |
|---|---|---|---|---|
| HumanEval+ | 4 | 86,6 | 82,6 | +4,0 (1,6) |
| MBPP+ | 4 | 69,2 | 67,6 | +1,6 (1,2) |
| IFBench | 2 | 38,8 | 37,5 | +1,3 (1,8) |
| MMLU-Redux | 1 | 90,0 | 90,2 | -0,3 (0,4) |
| **Media de 4** | | **71,2** | 69,5 | **+1,7** |

Velocidad (tokens por segundo, llama-bench con prompt de 512 tokens y 128 generados):

| Dispositivo | Prompt T-Qwen4 / UD-IQ1_S | Decode T-Qwen4 / UD-IQ1_S | Con draft head T-Qwen4 / UD-IQ1_S |
|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.610 / 5.939 | 286 / 201 | 382 / 256 |
| NVIDIA H100 | 6.700 / 4.525 | 282 / 178 | 334 / 216 |
| NVIDIA L40S | 5.876 / 4.409 | 185 / 138 | 238 / 181 |
| NVIDIA A100 (40 GB) | 3.493 / 2.680 | 165 / 119 | 168 / 126 |
| **Media de mejora** | **1,39x** | **1,44x** | **1,42x** |

En Apple Silicon (MacBook Pro M2 Pro, 16 GB, Metal): 277 tokens/s en prompt, 25,6 tokens/s en decodificacion y 27,7 tokens/s con draft head (88 % de tokens aceptados).

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,5 GiB con contexto de 16k (frente a 9,6 GiB de UD-IQ1_S en llama-bench).
- Pesos del modelo: 9,21 GB en disco (2,10 bits por peso).
- GPUs recomendadas: NVIDIA RTX PRO 6000, H100, L40S, A100 (40 GB) para maximo rendimiento; funciona en GPUs de consumo con 12-16 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Apple Silicon: funciona en MacBook Pro M2 Pro con 16 GB unificados a 25,6 tokens/s en decodificacion.
- Opciones de despliegue: llama.cpp (requiere el fork de TernaryNet, rama `qwen4`, release `t-qwen4-v1-086ac61`); llama-server para uso como servidor.
- Latencia y throughput: 282 tokens/s en H100 (334 con draft head), 286 tokens/s en RTX PRO 6000 (382 con draft head), 165 tokens/s en A100 (168 con draft head).
- Nota: a 2-4 tokens por paso (varios slots paralelos o draft head), las matrices del router usan un kernel distinto y redondean de forma diferente; se puede usar `GGML_CUDA_MMVF_F16_THIN_COLS=1` para emplear el kernel de llama.cpp upstream.

## Comparativa con modelos similares

| Modelo | Parametros | Bits por peso | Tamano | Media 6 benchmarks | Licencia | Formato |
|---|---|---|---|---|---|---|
| T-Qwen4-35B-A3B | 56,4B (3B activos) | 2,10 | 9,21 GB | 77,1 | Apache 2.0 | GGUF |
| Unsloth UD-IQ1_S | 56,4B (3B activos) | no disponible | 9,25 GB | 71,1 | Apache 2.0 (heredada) | GGUF |
| Qwen4-35B-A3B original | 56,4B (3B activos) | 16 (BF16) | ~70 GB | 86,2 | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- Perdida de calidad respecto al original: 9,1 puntos de media en los seis benchmarks principales y hasta 15,8 puntos en AIME 2025. No es adecuado para tareas que requieran la maxima precision del modelo base.
- Peor rendimiento en MMLU-Pro (-2,4) e IFEval (-1,3) respecto a UD-IQ1_S, aunque la diferencia en IFEval esta dentro del ruido.
- Requiere un fork especifico de llama.cpp (TernaryNet/llama.cpp, rama `qwen4`); no funciona con llama.cpp oficial ni con otras herramientas de inferencia sin adaptacion.
- Posibles diferencias en las salidas a 2-4 tokens por paso por el redondeo de los kernels del router; se puede mitigar con la variable de entorno indicada.
- Riesgo de alucinacion inherente al modelo base, potencialmente incrementado por la cuantizacion agresiva.
- Idiomas soportados no especificados en la informacion disponible; se desconoce el rendimiento en castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las restricciones del modelo base Qwen4-35B-A3B.
- La model card menciona que el draft head de UD-IQ1_S fue reemplazado el 7 de diciembre de 2026; las comparaciones de precision no se ven afectadas, pero las de velocidad con draft head usaron el head anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fork de llama.cpp de TernaryNet: no disponible como enlace directo en la informacion proporcionada (rama `qwen4`, release `t-qwen4-v1-086ac61`)
