# Tdamre/LoopForge-100M

## Resumen

LoopForge-100M es un estudio comparativo de arquitecturas de lenguaje de pequeno tamano publicado por el autor Tdamre en Hugging Face. El repositorio aloja checkpoints en formato safetensors (bf16) de dos modelos entrenados desde cero en una unica RTX 4090 con un presupuesto de computo equivalente: un transformer denso de 101,06M de parametros (`dense-100m`, 15 capas) y un transformer con recurrencia en profundidad de 19,89M de parametros unicos repetidos 5 veces (`chrono-20m-x5`, 3 capas x 5 iteraciones, 39,8 MB).

El objetivo del trabajo es evaluar si un modelo con recurrencia en profundidad (looped transformer) puede rivalizar con un denso 5,08 veces mayor manteniendo una huella de pesos mucho menor, y si la extrapolacion del numero de iteraciones en tiempo de inferencia (test-time compute) mejora el razonamiento zero-shot mas alla de la profundidad entrenada. El entrenamiento utiliza Triton FP8 con acumulacion en FP32 y el optimizador Muon con `bmm` agrupado por forma, y los datos provienen de FineWeb-Edu, SmolLM-Corpus y FineMath.

Es relevante ahora porque explora dos lineas activas de investigacion en modelos pequenos: arquitecturas recurrentes en profundidad con parametros compartidos y tecnicas de test-time compute, con codigo, trayectorias de entrenamiento y evaluaciones abiertas bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recurrencia en profundidad (looped transformer); variante densa de 15 capas y variante `chrono` de 3 capas repetidas K veces (K=5 en entrenamiento) |
| Parametros totales | `dense-100m`: 101,06M; `chrono-20m-x5`: 19,89M unicos (73,01M efectivos con K=5); `chrono-20m-x5-v2`: 19,92M unicos (73,11M efectivos) |
| Parametros activos | No es MoE; en `chrono` los 19,89M unicos se reutilizan en cada iteracion del bucle |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints publicados en bf16; el entrenamiento usa Triton FP8 con acumulacion FP32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16); `dense-100m` ocupa 202,1 MB y `chrono-20m-x5` 39,8 MB |

## Arquitectura y entrenamiento

La variante `dense-100m` es un transformer denso de 15 capas y 101,06M de parametros. La variante `chrono-20m-x5` comparte un nucleo recurrente de 3 capas y 19,89M de parametros unicos que se aplica 5 veces (15 capas efectivas, 73,01M de parametros efectivos). La version `chrono-20m-x5-v2` anade inyeccion ortogonal de entrada (`OrthoInj`, arXiv:2610.06833), residuales de atencion a nivel de bucle, atencion con compuerta en cabeza al estilo Qwen, residual de valor y profundidad elastica en etapa 2 (`K` entre 4 y 7), con solo 0,03M de parametros adicionales.

El entrenamiento se realizo desde cero en una RTX 4090 con Triton FP8 autotuneado y acumulacion FP32, junto con el optimizador Muon con `bmm` agrupado por forma (7,2 veces mas rapido que el optimizador de referencia). Los datos proceden de FineWeb-Edu, SmolLM-Corpus y FineMath. En 2,20 horas por modelo, `dense-100m` proceso 1,089B de tokens y `chrono-20m-x5` proceso 1,292B de tokens sin repeticion. No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modelos de 100M y 20M de parametros unicos.
- Razonamiento zero-shot evaluado en tareas de sentido comun y conocimiento escolar (HellaSwag, ARC-Easy, ARC-Challenge, OpenBookQA, PIQA, WinoGrande, LAMBADA).
- Extrapolacion de profundidad en tiempo de inferencia: `chrono-20m-x5` permite ejecutar con K mayor que el entrenado (K=6, K=7) y la variante v2 mantiene la perplejidad estable hasta K=12 (36 capas efectivas).
- Profundidad elastica en la variante v2 (K entre 4 y 7) para ajustar coste y calidad.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion academica sobre arquitecturas recurrentes en profundidad: el repositorio incluye trayectorias de entrenamiento, evaluaciones de 9 benchmarks y el informe completo, lo que permite reproducir la comparativa denso frente a looped en una unica GPU consumer.
- Experimentos de test-time compute en modelos pequenos: `chrono-20m-x5` puede ejecutarse con K=6 o K=7 para medir la mejora de precision frente al coste adicional de inferencia.
- Prototipado de modelos de lenguaje en hardware limitado: el checkpoint de 39,8 MB cabe en cualquier GPU consumer y permite iterar rapidamente en tareas de generacion de texto en ingles.
- Estudio de tecnicas de entrenamiento eficiente: el codigo incluye kernels Triton FP8 y el optimizador Muon con `bmm` agrupado, utiles para investigar rendimiento de entrenamiento en RTX 4090.
- Evaluacion de estabilidad de punto fijo en modelos recurrentes: la variante v2 permite medir la contraccion de Banach hasta K=12 y comparar con la version base.
- Docencia y formacion: el modelo y el informe sirven como ejemplo practico de comparativa iso-computo entre arquitecturas con presupuesto de 2,20 horas de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (entrenamiento de 2,20 horas por modelo en 1x RTX 4090 con Triton FP8):

| Metrica | `dense-100m` | `chrono-20m-x5` | `chrono-20m-x5-v2` |
|---|---:|---:|---:|
| Parametros unicos / efectivos | 101,06M / 101,06M | 19,89M / 73,01M | 19,92M / 73,11M |
| Tamano BF16 | 202,1 MB | 39,8 MB | 39,8 MB |
| Tokens vistos | 1,089B | 1,292B | 0,525B |
| Throughput (VRAM) | 137,6k tok/s (8,9 GB) | 162,9k tok/s (6,9 GB) | 138,5k tok/s (6,0 GB) |
| FineWeb Val PPL | 32,96 | 39,44 | 43,17 (K=12: 42,18) |
| WikiText-103 PPL | 59,64 | 75,32 | 84,11 |
| HellaSwag-500 (norm / raw) | 37,8% / 32,4% | 36,4% / 33,2% | 31,6% / 32,6% |
| ARC-Easy-500 (norm / raw) | 34,4% / 45,8% | 31,6% / 42,0% | 31,2% / 31,8% (K=7) |
| ARC-Challenge (299) | 24,41% | 25,08% | 23,41% |
| OpenBookQA (500) | 30,4% | 26,6% | 28,2% (K=7) |
| PIQA (500) | 60,8% / 62,4% | 58,2% / 59,4% | 58,2% / 56,0% |
| WinoGrande (500) | 52,8% | 50,4% | 49,6% (K=7) |
| LAMBADA (500) | 20,4% | 18,2% | 17,0% |

Segun el autor, `chrono-20m-x5` retiene el 94,7% de la precision media en 7 tareas de `dense-100m` con el 19,7% de la huella de pesos, y supera al denso en ARC-Challenge y HellaSwag-500 raw. En extrapolacion de bucle, ARC-Easy-200 raw pasa de 35,0% (K=5) a 36,0% (K=6) y 39,0% (K=7); HellaSwag-200 norm pasa de 39,0% a 39,5% y 40,5%. En `chrono-20m-x5-v2`, la perplejidad controlada con 16,4M de tokens baja de 206,11 a 179,67 (-26,4) y se mantiene estable hasta K=12 (42,14 a 42,18).

Rendimiento del kernel Triton FP8: 409,7 TFLOPS en forward de FFN y 363,4 TFLOPS en backward de `dW`, entre 2,07 y 2,15 veces cuBLAS BF16 y un 60,7% por encima de cuBLASLt FP8 en `dW`. Entrenamiento extremo a extremo: 142,5k tok/s en `dense-100m` (1,87x, -11,4 GB de VRAM) y 165,4k tok/s en `chrono-20m-x5` (1,65x, -11,1 GB de VRAM).

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra concreta; los pesos en bf16 ocupan 202,1 MB (`dense-100m`) y 39,8 MB (`chrono-20m-x5`), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una unica RTX 4090; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: si, ambos checkpoints son muy pequenos.
- Opciones de despliegue: el quickstart usa el paquete `loopforge` del repositorio GitHub (`load_checkpoint`, `generate_text`) con PyTorch y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en entrenamiento se reportan 137,6k tok/s (`dense-100m`) y 162,9k tok/s (`chrono-20m-x5`) con 8,9 GB y 6,9 GB de VRAM respectivamente; no se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopForge `dense-100m` | 101,06M | no disponible | FineWeb PPL 32,96; ARC-C 24,41% | Apache 2.0 | Hugging Face |
| LoopForge `chrono-20m-x5` | 19,89M unicos (73,01M efectivos) | no disponible | FineWeb PPL 39,44; ARC-C 25,08% | Apache 2.0 | Hugging Face |
| LoopForge `chrono-20m-x5-v2` | 19,92M unicos (73,11M efectivos) | no disponible | FineWeb PPL 43,17; ARC-C 23,41% | Apache 2.0 | Hugging Face |
| LoopForge-1B (companero del autor) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se han proporcionado datos de otros modelos externos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay datos de capacidades multilingues.
- La longitud de contexto no esta documentada.
- Los modelos son de 100M y 20M de parametros unicos: su calidad en tareas de conocimiento y razonamiento es propia de modelos muy pequenos (ARC-Challenge en torno al 24-25%, LAMBADA en torno al 17-20%).
- Riesgo de alucinacion alto en generacion abierta por el tamano reducido y el entrenamiento limitado a 2,20 horas.
- La variante v2 se entreno con menos tokens (0,525B frente a 1,292B) y presenta peor perplejidad en FineWeb y WikiText que `chrono-20m-x5`, aunque gana en estabilidad de bucle y en OpenBookQA.
- La inferencia requiere el paquete `loopforge` del repositorio GitHub; no hay integracion documentada con runtimes estandar como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tdamre/LoopForge-100M
- Repositorio GitHub y codigo: https://github.com/adybag14-cyber/loopforge-1b
- Informe de investigacion: `RESEARCH_100M_VS_20Mx5.md` en el repositorio de Hugging Face
- Release companero de 1B: https://huggingface.co/Tdamre/LoopForge-1B
- Paper citado (OrthoInj): arXiv:2610.06833
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
