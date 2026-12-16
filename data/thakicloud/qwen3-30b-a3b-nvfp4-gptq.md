# ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ

## Resumen

ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ es una version cuantizada en NVFP4 (4 bits en pesos y activaciones) del modelo Qwen3-30B-A3B de Qwen, producida por ThakiCloud mediante llm-compressor con un oneshot GPTQ sobre 1.024 muestras de calibracion. El checkpoint ocupa 18,11 GB en disco frente a los 56,89 GB del original en bf16, una reduccion de 3,14x, y esta pensado para servir en GPUs Blackwell (SM100) con vLLM, donde existe ruta nativa de kernels FP4.

La relevancia de esta ficha no esta tanto en el modelo base, un MoE de Qwen3 ya conocido, como en la publicacion emparejada de dos recetas (GPTQ y RTN) con el mismo ancho de bits y el mismo tamano de fichero, lo que permite medir que aporta realmente la receta cara. El autor documenta resultados de MMLU y GSM8K medidos en H200 y en B200, advierte de que en Hopper no hay aceleracion real (vLLM cae a emulacion Marlin, aproximadamente 0,85x de bf16) y corrige explicitamente una etiqueta anterior de su propia model card sobre el hardware de evaluacion.

La licencia es Apache 2.0, heredada del modelo base, y el formato de pesos es safetensors con compressed-tensors, compatible con endpoints y con el pipeline text-generation de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado y no debe inferirse de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa --max-model-len 8192) |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones), GPTQ oneshot con llm-compressor; existen variantes hermanas RTN |
| Idiomas soportados | Ingles y coreano (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; tamano del repo 18,1 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen3-30B-A3B, un transformer de mezcla de expertos (qwen3_moe). La cuantizacion se realizo con llm-compressor aplicando un oneshot GPTQ sobre 1.024 muestras de calibracion, con pesos y activaciones en NVFP4. El proceso de cuantizacion GPTQ requirio 23.730 segundos frente a los 5.271 segundos de la variante RTN, es decir, unas 5,1 horas adicionales de computo.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de arquitectura propias del checkpoint cuantizado. La innovacion tecnica destacable de esta publicacion es metodologica: el autor verifica explicitamente la ruta de kernels en lugar de asumirla, comprobando en el log de vLLM la linea de backend FLASHINFER_TRTLLM para el MoE NVFP4 en B200 y la ausencia del aviso de falta de soporte nativo de FP4. Tambien publica quantize_meta.json en el repositorio para que los tiempos de cuantizacion puedan comprobarse de forma independiente.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation).
- Razonamiento y matematicas: evaluado con GSM8K en modo chain-of-thought, 8-shot y generativo.
- Conocimiento general: evaluado con MMLU en loglikelihood sobre el conjunto completo (n=14.042).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara ingles y coreano; no se han evaluado comportamientos multilingues.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia acelerada en hardware Blackwell mediante kernels nativos NVFP4 en vLLM.

## Casos de uso

- Despliegue de inferencia en GPUs Blackwell (B200): el checkpoint esta construido para SM100 y vLLM lo ejecuta con el backend FLASHINFER_TRTLLM, sin avisos de emulacion. Es el escenario para el que la publicacion tiene sentido, ya que ahi se obtiene la ruta nativa FP4.
- Servicio de chat conversacional con requisitos de memoria ajustados: el checkpoint reduce la huella de 56,89 GB a 18,11 GB, lo que permite alojar el modelo en GPUs con menos memoria que las necesarias para bf16, siempre que el hardware sea Blackwell.
- Evaluacion comparativa de recetas de cuantizacion: al publicarse junto a la variante RTN del mismo tamano, sirve para decidir si la diferencia de aproximadamente 1 punto de MMLU en H200 (o 0,24 puntos frente a RTN en B200) justifica el coste de cuantizacion adicional.
- Investigacion sobre eficiencia energetica en decodificacion: el autor mide 46,8 tok/J para RTN NVFP4 frente a 27,4 tok/J para bf16 en B200 con carga dominada por decodificacion, lo que hace del modelo un punto de partida para estudios de consumo en serving.
- Integracion en pipelines de transformers: al usar safetensors y compressed-tensors con library_name transformers, puede cargarse en flujos existentes de Hugging Face sin cambios de formato.
- Despliegue mediante vLLM OpenAI-compatible: el ejemplo de la model card (vllm serve con --max-model-len 8192) permite exponer el modelo como endpoint compatible con la API de OpenAI.
- Advertencia de uso: no es adecuado para despliegues en Hopper (H200/H100), donde vLLM cae a emulacion Marlin con un rendimiento de aproximadamente 0,85x de bf16; en SM90 el formato recomendado es FP8.

## Benchmarks y rendimiento

Resultados medidos por el autor. La model card incluye una correccion fechada el 2026-12-14: las primeras cifras se obtuvieron en una H200 y no en una B200 como indicaba una version anterior de la tarjeta. En Hopper no hay tensor cores FP4, por lo que vLLM ejecuto el checkpoint por una ruta de dequantizacion.

H200 (Hopper), vLLM 0.27.1, lm-eval 0.4.12, conjuntos completos, 1 ejecucion por build:

| Build | Receta | Tamano | MMLU | GSM8K (strict) |
|---|---|---|---|---|
| Qwen/Qwen3-30B-A3B (bf16) | — | 56,89 GB | 0,7779 | 0,8741 |
| Este modelo | llm-compressor, GPTQ | 18,11 GB | 0,7743 (−0,36 pp) | 0,8878 |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN | llm-compressor, RTN | 18,11 GB | 0,7676 (−1,03 pp) | 0,8999 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | RTN | 16,88 GB | 0,7675 (−1,04 pp) | 0,8939 |

B200 (SM100, backend FLASHINFER_TRTLLM), vLLM 0.27.1, lm-eval 0.4.12, conjuntos completos, 2 ejecuciones por build (MMLU identico entre ejecuciones; error estandar del harness ±0,0034):

| Build | MMLU | GSM8K-CoT (strict) |
|---|---|---|
| bf16 | 0,7779 | 0,8757 |
| GPTQ (este modelo) | 0,7643 | 0,8946 / 0,8961 |
| RTN | 0,7619 | 0,8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | 0,7611 | 0,8954 |

Lectura que hace el autor: en H200, MMLU es estadisticamente indistinguible de bf16 (−0,36 pp, z = −0,8), mientras que RTN pierde cerca de un punto (−1,03 pp, z = −2,2). En B200, GPTQ queda 1,36 pp por debajo de bf16 y 0,24 pp por encima de RTN. El autor advierte que no reclama mejora en matematicas por la cuantizacion: GSM8K es superior a bf16 en todos los builds de 4 bits, pero z oscila entre 1,1 y 2,1 sobre 1.319 muestras generativas, lo que no es separable del ruido de muestreo; la afirmacion defendible es ausencia de degradacion medible en GSM8K. Tambien indica que su build RTN reproduce RedHatAI dentro de 0,01 pp de MMLU en H200.

Eficiencia energetica en B200, carga dominada por decodificacion, solo potencia de GPU: bf16 27,4 tok/J; RTN NVFP4 46,8 tok/J. El autor retira cualquier afirmacion de throughput de esa ejecucion porque la GPU no estaba saturada (utilizacion del 54 al 85 por ciento, prompts de 29 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita; el checkpoint ocupa 18,11 GB en disco, frente a 56,89 GB del bf16, lo que da una referencia de la reduccion de memoria.
- GPU recomendadas: B200 (SM100) para la ruta nativa NVFP4 con backend FLASHINFER_TRTLLM en vLLM 0.27.1. H200/H100 (SM90) ejecutan el checkpoint mediante emulacion Marlin con aproximadamente 0,85x de bf16, es decir, mas lento; el autor no lo recomienda en Hopper y senala FP8 como formato ganador en SM90.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (comando de ejemplo: vllm serve ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ --max-model-len 8192) y transformers con compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor retira explicitamente cualquier cifra de throughput de su ejecucion de energia por falta de saturacion.

## Comparativa con modelos similares

| Modelo | Receta | Tamano | MMLU (H200) | MMLU (B200) | GSM8K strict (H200) | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-30B-A3B (bf16) | — | 56,89 GB | 0,7779 | 0,7779 | 0,8741 | Apache 2.0 |
| Este modelo (NVFP4-GPTQ) | GPTQ | 18,11 GB | 0,7743 | 0,7643 | 0,8878 | Apache 2.0 |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN | RTN | 18,11 GB | 0,7676 | 0,7619 | 0,8999 | Apache 2.0 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | RTN | 16,88 GB | 0,7675 | 0,7611 | 0,8939 | no disponible en la informacion proporcionada |

Los cuatro builds comparten modelo base y, por tanto, arquitectura y contexto; la comparativa se centra en receta de cuantizacion, tamano y calidad medida. El checkpoint de RedHatAI es 1,23 GB mas pequeno que los de ThakiCloud, diferencia que el autor no explica en la informacion disponible.

## Limitaciones y advertencias

- Solo es una ventaja en Blackwell: en Hopper (H200/H100) vLLM usa emulacion Marlin a aproximadamente 0,85x de bf16, mas lenta que el modelo sin cuantizar.
- La evaluacion cubre unicamente MMLU y GSM8K; el autor declara explicitamente que no ha evaluado codigo, comportamiento multilingue ni contexto largo, y que no reclama nada sobre ellos.
- Las cifras de MMLU en B200 muestran una caida de 1,36 pp respecto a bf16, mayor que la observada en H200; conviene no extrapolar los resultados de Hopper a Blackwell.
- El autor corrigio una version anterior de la tarjeta que atribuia las mediciones a una B200 cuando se habian hecho en una H200; las afirmaciones de "estadisticamente indistinguible" y de coincidencia a 0,01 pp con RedHatAI aplican solo a las ejecuciones en H200.
- No se reclama mejora en matematicas: las diferencias en GSM8K no son separables del ruido de muestreo.
- La medicion de eficiencia energetica se hizo con la GPU sin saturar, por lo que no debe usarse para inferir throughput.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas: la model card declara ingles y coreano; no hay evaluacion de calidad por idioma.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base; conviene verificar las condiciones del modelo base Qwen/Qwen3-30B-A3B.
- En produccion, comprobar en el log de vLLM la linea de backend FLASHINFER_TRTLLM; si aparece MARLIN o un aviso de falta de soporte nativo de FP4, se esta midiendo emulacion y no FP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Variante hermana RTN: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN
- Checkpoint NVFP4 de RedHatAI: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-NVFP4
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
