# SunDehao/aperture-2-98m

## Resumen

Aperture-2-98M es un modelo de lenguaje de 97,4 millones de parametros de inferencia (98,2 millones incluyendo la cabeza MTP) desarrollado por SunDehao y publicado bajo licencia Apache 2.0. Se presenta como un modelo entrenado desde cero sobre 9.700 millones de tokens, combinando varias tecnicas poco habituales en modelos de este tamano: un transformer con bucles rectificados (Rectified Looped Transformer, RLT), una capa de mezcla de expertos latente (Elastic LatentMoE), activaciones ParGLU y el mecanismo DeepSeek Engram.

El modelo esta pensado como una arquitectura experimental de investigacion mas que como un asistente de produccion: su tokenizador personalizado de 24.576 entradas (single-digit + agentic) y su capacidad de ajustar dinamicamente el numero de bucles y expertos activos (`set_compute(k, loops)`) lo orientan a estudiar el equilibrio entre computo de inferencia y calidad. Con un rendimiento en benchmarks de conocimiento general modesto (ARC-Easy 44,91 %, HellaSwag 35,95 %), su interes radica en la arquitectura y en la reproducibilidad del entrenamiento en hardware asequible (TPU v5e-8 en Kaggle), no en competir con modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Looped Transformer (RLT) con Elastic LatentMoE, ParGLU y DeepSeek Engram |
| Parametros totales | 97.441.859 (97,4 M de inferencia; 98,2 M incluyendo MTP) |
| Parametros activos | no disponible (variable segun `k` y `loops` configurados en inferencia) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso de `dtype=torch.float16` en el ejemplo oficial) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo combina un transformer con bucles rectificados (RLT), en el que el mismo bloque se aplica repetidamente un numero configurable de veces (`loops`), con una mezcla de expertos latente elastica (Elastic LatentMoE) cuyo numero de expertos activos (`k`) tambien se selecciona en tiempo de inferencia mediante `model.set_compute(k, loops)`. Esto permite trazar una curva de calidad frente a coste computacional sin cambiar los pesos. Se anaden activaciones ParGLU, una variante de GLU, y el mecanismo Engram de DeepSeek, ademas de una cabeza MTP (multi-token prediction) que anade 0,8 M de parametros.

El entrenamiento se realizo desde cero sobre 9.700 millones de tokens en 74.000 pasos, a 171,5k tokens por segundo, sobre un TPU v5e-8 de Kaggle. Utiliza un tokenizador propio de 24.576 entradas (`SunDehao/aperture-24k-tokenizer`) disenado con digitos individuales y tokens orientados a agentes. No se documenta en la informacion disponible el uso de RLHF, DPO ni la composicion del dataset.

## Capacidades

- Generacion de texto autoregresiva en ingles (los benchmarks son en ingles; no se declaran idiomas soportados).
- Razonamiento basico y conocimiento general de nivel escolar (ARC, SciQ, PIQA, HellaSwag).
- Aritmetica de digitos simples, coherente con el tokenizador single-digit (ArithMark-3.0: 45,10 % acc_norm).
- Tokenizador con soporte para tokens de tipo agentico, aunque no se documenta tool calling ni function calling.
- Computo elastico en inferencia: ajuste de `k` (expertos) y `loops` (iteraciones del bloque) para intercambiar calidad por velocidad.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso de agentes.

## Casos de uso

- Investigacion en arquitecturas eficientes: permite estudiar el efecto de variar `k` y `loops` sobre la perplejidad y los benchmarks sin reentrenar, gracias al diseno elastico del LatentMoE y del RLT.
- Experimentos de destilacion y escalado: al ser un modelo de 97 M entrenado desde cero con receta publica (74.000 pasos, TPU v5e-8), sirve como linea base reproducible para comparar tecnicas de entrenamiento en presupuestos reducidos.
- Pruebas de tokenizadores personalizados: su tokenizador de 24.576 entradas con digitos individuales permite evaluar el impacto de decisiones de tokenizacion en tareas aritmeticas y agenticas.
- Prototipado de pipelines de generacion con `transformers`: el ejemplo oficial con `AutoModelForCausalLM` y `trust_remote_code=True` facilita integrarlo en notebooks y scripts de evaluacion con `lm-eval`.
- Evaluacion comparativa de cuantizacion y despliegue: al ser un modelo pequeno (97 M), se puede usar para medir latencia y memoria en GPU de consumo antes de escalar a modelos mayores.
- Docencia y formacion: su tamano permite ejecutarlo en una unica GPU de consumo y explicar en clase conceptos como MoE latente, transformers con bucles y prediccion multi-token.

## Benchmarks y rendimiento

Resultados zero-shot con `lm-eval` (metrica `acc_norm`), segun la model card:

| Benchmark | (k=2, L=4) | (k=4, L=4) | (k=6, L=4) | (k=6, L=5) | Mejor acc_norm (acc bruta) |
|---|---|---|---|---|---|
| ARC-Easy (2.376) | 44,28 % | 44,19 % | 43,77 % | 44,91 % | 44,91 % (51,14 %) |
| ARC-Challenge (1.172) | 25,17 % | 25,34 % | 25,26 % | 25,51 % | 25,51 % (22,53 %) |
| SciQ w/ Support (1.000) | 75,20 % | 75,50 % | 75,50 % | 70,90 % | 75,50 % (83,20 %) |
| PIQA (1.838) | 58,11 % | 58,00 % | 57,94 % | 58,81 % | 58,81 % (58,87 %) |
| HellaSwag (2.000) | 35,80 % | 35,95 % | 35,90 % | 35,40 % | 35,95 % (31,55 %) |
| ArithMark-3.0 (1.000) | 44,30 % | 43,90 % | 45,10 % | 42,30 % | 45,10 % (45,00 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,2 GB para los pesos (97,4 M de parametros), mas la memoria de activaciones y del contexto, que no se documenta.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el ejemplo oficial usa `.cuda()` con `dtype=torch.float16`.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico metodo documentado); no se documentan conversiones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento corrio a 171,5k tokens por segundo en TPU v5e-8, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de tamano similar en la informacion proporcionada. Como referencia estructural, los modelos de ~100 M de parametros habituales en el ecosistema (por ejemplo, variantes pequenas de GPT-2 o Pythia) no comparten la combinacion de RLT, LatentMoE y Engram, pero no hay datos de rendimiento comparables en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aperture-2-98M | 97,4 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de ~100 M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en conocimiento general: ARC-Challenge 25,51 % y HellaSwag 35,95 % estan cerca del azar, por lo que no es adecuado para tareas que requieran razonamiento complejo.
- Riesgo alto de alucinacion y de texto incoherente en generacion libre, coherente con un modelo de 97 M entrenado con 9,7 B de tokens.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.
- Idiomas soportados no declarados; los benchmarks son en ingles y el tokenizador es personalizado, por lo que el comportamiento multilingue es incierto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el codigo antes de usarlo en produccion.
- El repositorio ocupa 48,5 GB pese a los 97 M de parametros, lo que sugiere artefactos adicionales no documentados; hay que verificar que se descarga.
- Modelo con 0 descargas y 0 likes en el Hub: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre datos de entrenamiento impide evaluar riesgos de sesgo o de propiedad intelectual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SunDehao/aperture-2-98m
- Tokenizador: https://huggingface.co/SunDehao/aperture-24k-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
