# yeye172/Shaw-15M-v2

## Resumen

Shaw-15M-v2 es un modelo de lenguaje base de tipo decoder-only con 14,34 millones de parametros (13,29 millones en el backbone), desarrollado por el usuario yeye172 y publicado bajo arquitectura propia denominada "shaw_v2" con "canon-layers" y codigo personalizado (`trust_remote_code`). Incorpora un tokenizador BPE-4096 a nivel de bytes con pesos atados a la salida, lo que concentra el 92,7 % de los parametros en el tronco del transformer.

El modelo se entrena desde cero en BF16 sobre 4.000 millones de tokens en una unica epoca, en una sola GPU NVIDIA RTX 4060 de 8 GB durante 8 horas y 48 minutos, combinando fourfuentes de datos: fineweb-edu (40 %), dclm-baseline-1.0 (30 %), smollm-corpus/cosmopedia-v2 (18 %) y finemath-4plus (12 %). La ventana de contexto es de 1.024 tokens y solo cubre ingles.

Su relevancia reside en ser un banco de pruebas reproducible y de muy bajo coste computacional: muestra que un modelo de ~15M de parametros entrenado en hardware de consumo puede superar a referencias como Pythia-14M en varias tareas de evaluacion, y sirve para estudiar arquitecturas personalizadas, cuantizacion extrema y el efecto de mezclas de datos en modelos diminutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizada ("shaw_v2", con canon-layers, `custom_code`) |
| Parametros totales | 14.342.176 (13,29 M en el backbone; 92,7 % de los pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (model card solo documenta BF16); el formato de pesos permite conversion a GGUF/llama.cpp no verificada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, con `custom_code` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de tipo denso con 13,29 M de parametros en el backbone, tokenizador BPE-4096 byte-level con pesos atados (tied embeddings) y una definicion de arquitectura personalizada disponible en `model.py` del repositorio de Hugging Face, que incluye componentes "canon-layers". No es un modelo MoE ni hibrido SSM.

El entrenamiento se realizo desde cero en precision BF16, una sola pasada (1 epoca) sobre 3,99 mil millones de tokens (4.0B), en una NVIDIA RTX 4060 de 8 GB durante 8 h 48 min. Composición mixta: 40 % (1,60B) de `HuggingFaceFW/fineweb-edu` (sample-10BT), 30 % (1,20B) de `mlfoundations/dclm-baseline-1.0`, 18 % (0,72B) de `HuggingFaceTB/smollm-corpus` (cosmopedia-v2) y 12 % (0,48B) de `HuggingFaceTB/finemath` (finemath-4plus). No se indica en la informacion disponible que se haya aplicado RLHF, DPO ni ningun otro ajuste por preferencias.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante muestra o decodificacion emperica (`temperature=0.75`, `top_k=40`, `repetition_penalty=1.15` en el ejemplo de la model card).
- Prediccion de siguiente token en modo base; no es un modelo de instrucciones.
- Razonamiento y conocimiento basico en ingles, con rendimiento medido en HellaSwag, ARC-Easy, ARC-Challenge, PIQA, BLiMP y LAMBADA.
- Aritmetica elemental evaluada en ArithMark-3.0 (31,80 % de precision normalizada por tokens).
- Capacidades linguisticas gramaticales basicas medidas en BLiMP 67K (76,50 %).
- No se documenta soporte de tool calling, function calling, agentes, multimodalidad ni modo de razonamiento ("thinking").
- Modelo monotono en capacidad de contexto: 1.024 tokens; no admite extension de contexto documentada.

## Casos de uso

- Investigacion de arquitecturas minimas: reconstruccion y estudio de las "canon-layers" en `model.py` para comparar variantes con Pythia-14M o TinyStories-GPT en contextos academicos con restricciones de GPU.
- Dosificacion de mezclas de datos a baja escala: evaluar el impacto de ratios fineweb-edu / dclm-baseline / cosmopedia / finemath sobre perplejidad y benchmarks en un ciclo de entrenamiento de menos de 9 horas en una RTX 4060.
- Prototipado de pipelines de texto en ingles: generacion rapida de continuaciones para pruebas unitarias de tokenizadores BPE-4096 y pipelines de inferencia en `transformers` con `trust_remote_code`.
- Base para ajuste fino supervisado (SFT) en tareas muy restringidas (clasificacion corta, extraccion de entidades, completado de plantillas) cuando el presupuesto compute es inferior a 1 GPU-hora.
- Validacion de cuantizacion y despliegue ligero en CPU: el tamano (0,1 GB) permite probar rutas de conversion a GGUF/ONNX y medir latencias en entornos sin CUDA (recomendacion: verificar compatibilidad, dado que la arquitectura es custom).
- Educacion y didactica de LLM: demostrar a estudiantes el ciclo completo de tokenizacion, pretraining, evaluacion zero-shot (HellaSwag/PIQA/BLiMP) y perplejidad en WikiText-103 partiendo de un entrenamiento de un solo dia de GPU.
- Generacion de articulos cortos o documentacion tecnica en ingles de dominio acotado (descripciones de API, glosarios), aceptando la necesidad de revision editorial por la tasa de alucinacion inherente a un modelo de 15M.

## Benchmarks y rendimiento

Evaluacion zero-shot segun la model card (`acc_norm` para HellaSwag, ARC-Easy, ARC-Challenge y PIQA; normalizacion por tokens en ArithMark-3.0):

| Benchmark | Pythia-14M | Shaw-15M v1 | Shaw-15M-v2 |
|---|---:|---:|---:|
| HellaSwag (acc_norm) | 26,20 % | 28,13 % | 27,52 % |
| ARC-Easy (acc_norm) | 32,28 % | 35,10 % | 33,88 % |
| ARC-Challenge (acc_norm) | 20,99 % | 20,99 % | 22,95 % |
| PIQA (acc_norm) | 55,88 % | 57,29 % | 57,89 % |
| ArithMark-3.0 (tok_norm) | 33,40 % | 31,30 % | 31,80 % |
| Open SLM Int Index (3-comp) | 5,18 | 7,61 | 7,90 |
| WikiText-103 Test BPB (↓) | 1,5731 | 1,3806 | 1,3534 |
| LAMBADA (OpenAI) PPL ↓ / Acc ↑ | 1523,6 / 6,91 % | 245,4 / 18,07 % | 117,0 / 21,62 % |
| BLiMP 67K ↑ | 64,95 % | 75,16 % | 76,50 % |

Lectura tecnica: v2 mejora de forma clara a v1 en perplejidad en WikiText-103 (-0,027 BPB), LAMBADA (PPL de 245,4 a 117,0) y BLiMP (+1,34 puntos), mientras retrocede ligeramente en HellaSwag y ARC-Easy y empata en PIQA y ArithMark.

## Requisitos de hardware

- VRAM minima estimada: ~30 MB en BF16 para los pesos (14,34 M parametros); en practica cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: el propio autor entreno con una NVIDIA RTX 4060 (8 GB). Para inferencia son suficientes GPU integradas o la CPU; se documenta el ejemplo de Python con `cuda` si esta disponible, con fallback a `cpu`.
- Cabe en GPU consumer: si, en cualquier tarjeta (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) y en Mac con Apple Silicon mediante PyTorch MPS o via conversion a GGUF.
- Opciones de despliegue documentadas: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` (la card muestra el snippet con `tok`, `model.generate` y decodificacion). vLLM, llama.cpp, Ollama y TGI no estan documentados oficialmente y requeririan adaptar la arquitectura custom (no disponible como afirmacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Shaw-15M-v2 | 14,34 M | 1.024 | 4,0 B tokens (fineweb-edu, dclm, cosmopedia, finemath) | MIT | HF: `yeye172/Shaw-15M-v2` |
| Pythia-14M | 14 M | 2.048 | 300 B tokens (The Pile) | Apache 2.0 | HF: EleutherAI |
| Shaw-15M v1 | 14,34 M | 1.024 | 1,34 B tokens (fineweb-edu) | MIT | HF: `yeye172/Shaw-15M` |

Pythia-14M tiene 10x-100x mas tokens de entrenamiento (300B frente a 4B), pero en la tabla comparativa de la model card Shaw-15M-v2 obtiene mayor `acc_norm` en PIQA (57,89 % vs 55,88 %) y mayor indice compuesto Open SLM Int (7,90 vs 5,18). En HellaSwag y ARC-Easy Pythia-14M es superior. No se han publicado comparativas directas con SmolLM-135M ni con TinyStories-GPT en la informacion disponible.

## Limitaciones y advertencias

- Modelo base entrenado solo con prediccion de siguiente token: no es instruccional, no sigue formatos de chat y no dispone de RLHF/DPO.
- Riesgo alto de alucinacion y de contenidos factualmente incorrectos: 15M de parametros y 4B tokens de entrenamiento no permiten cobertura fiable de conocimiento.
- Ventana de contexto muy corta (1.024 tokens) y solo ingles: no es apto para tareas multilingues ni documentos largos.
- Arquitectura personalizada (`shaw_v2`, `canon-layers`): requiere `trust_remote_code=True` y ejecutar `model.py` del repositorio, lo que supone riesgo de seguridad en entornos productivos; no es compatible con vLLM, TGI u otros motores que no soporten codigo arbitrario de transformers.
- Licencia MIT: permite uso comercial sin restricciones de copyleft, pero no hay garantia de idoneidad; los datos de entrenamiento provienen de datasets publicos con sus propios terminos (fineweb-edu, dclm, cosmopedia, finemath), que el usuario debe revisar si redistribuye derivados.
- Sin evaluaciones de seguridad (toxicidad, sesgos de genero, discriminacion) publicadas; los sesgos de datos anglosajones de web se trasladan al modelo.
- Repositorio recien publicado (0 descargas, 0 me gusta en la informacion del Hub): no hay validacion de terceros ni reproducibilidad independiente documentada.
- Rendimiento de evaluacion irregular: retroceso en HellaSwag y ARC-Easy respecto a v1, y valores absolutos bajos (HellaSwag ~27,5 %, ARC-Challenge ~22,9 %) muy alejados de modelos actuales de varios miles de millones de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeye172/Shaw-15M-v2
- Repositorio GitHub: https://github.com/yeye917/Shaw
- Version anterior (v1): https://huggingface.co/yeye172/Shaw-15M
- Datasets citados: `HuggingFaceFW/fineweb-edu`, `mlfoundations/dclm-baseline-1.0`, `HuggingFaceTB/smollm-corpus`, `HuggingFaceTB/finemath` (en el Hub de Hugging Face)
- Referencia comparativa Pythia-14M (en la model card): EleutherAI/Pythia-14M (no disponible URL explicita en la informacion proporcionada)
- Referencia comparativa Open SLM Int Index: no disponible URL en la informacion proporcionada
- Referencia ArithMark-3.0: no disponible URL en la informacion proporcionada
