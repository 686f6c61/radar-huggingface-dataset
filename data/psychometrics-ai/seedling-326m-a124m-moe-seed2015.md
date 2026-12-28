# psychometrics-ai/seedling-326m-a124m-moe-seed2015

## Resumen
Seedling 326M-A124M MoE (semilla 2015) es un modelo de lenguaje causal de tipo mezcla de expertos desarrollado por psychometrics-ai como parte de la suite Seedling, un experimento controlado para investigacion psicometrica de arquitecturas de modelos de lenguaje. El modelo tiene 326,6 millones de parametros totales con 124,8 millones activos por token, y fue entrenado sobre exactamente 20.000 millones de tokens de FineWeb y FineWeb-Edu en partes iguales, en el mismo orden y con el mismo tokenizador que el resto de la suite. Existen cuatro variantes identicas salvo por la semilla de inicializacion (1974, 2012, 2015 y 2026), lo que permite estudiar la variabilidad de comportamiento debida unicamente a la aleatoriedad del arranque. La relevancia actual reside en su proposito metodologico: cada checkpoint intermedio (87 en total, desde la inicializacion hasta 20B tokens) esta disponible como rama del repositorio, lo que facilita el analisis de la evolucion del comportamiento durante el entrenamiento. Tiene una ventana de contexto de 1.024 tokens, licencia MIT y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (Mixtral MoE), con GQA, RoPE, RMSNorm y SwiGLU |
| Parametros totales | 326.560.512 (326,6 M) |
| Parametros activos | 124,8 M |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica via transformers/llama.cpp) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento
El modelo es un decoder estilo Llama de 12 capas, dimension de embedding de 768, 12 cabezas de atencion y 4 cabezas de clave/valor (atención con consultas agrupadas, GQA). Emplea RoPE para posiciones, RMSNorm y activaciones SwiGLU. La mezcla de expertos enruta cada token a 2 de 8 expertos por capa, lo que resulta en unos 124,8 M de parametros activos de los 326,6 M totales. La ventana de contexto es de 1.024 tokens.

El entrenamiento consumio 20.000 millones de tokens mezclando FineWeb y FineWeb-Edu al 50 % cada uno, ambos con licencia ODC-By 1.0. El tokenizador compartido por toda la suite es un BPE a nivel de byte entrenado sobre OpenWebText. Se realizaron 76.293 pasos de 262.144 tokens con AdamW (weight decay 0,1; betas 0,9 y 0,95), subiendo linealmente el learning rate a 0,0006 en 200 pasos y siguiendo despues una curva coseno hasta 0,00006. El coste estimado fue de 121,08 USD con una NVIDIA H100 80GB en 27,58 horas. Se conservaron 87 checkpoints por rama, desde la inicializacion hasta los 20.000 millones de tokens, para analizar la evolucion del comportamiento.

## Capacidades
- Generacion de texto en ingles (modelo de lenguaje causal de 326,6 M de parametros).
- Siguiente token y completado de secuencias cortas (hasta 1.024 tokens de contexto).
- Razonamiento basico de secuencia (97,0 % en "Next in a sequence") y gramatica inglesa (81,6 % en BLiMP).
- Aritmetica y matematicas elementales limitadas (18,3 % en matematicas escritas, 43,3 % en opcion multiple con 3 ejemplos).
- Capacidades de sentido comun limitadas (66,8 % PIQA, 45,6 % HellaSwag, 53,2 % ARC-Easy).
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking segun la informacion disponible.
- Solo ingles; sin capacidades multilingues.

## Casos de uso
- Investigacion psicometrica de modelos: el proposito principal es comparar las cuatro semillas para cuantificar la variabilidad de comportamiento con datos y ajustes identicos.
- Analisis de la dinamica de entrenamiento: las 87 ramas permiten estudiar como evoluciona el rendimiento (perplejidad, benchmarks) token a token.
- Experimentos de ablacion controlados: servir como referencia base de arquitectura MoE de 326 M en estudios comparativos con modelos densos o hibridos.
- Pruebas de metodologia de evaluacion: usar sus resultados en tareas como BLiMP (81,6 %) o LAMBADA (35,4 %) para validar protocolos de evaluacion zero-shot y few-shot.
- Prototipado docente: modelo pequeno y replicable para practicar evaluacion de modelos en la interseccion de LM y psicometria.
- Pruebas de mecanismos de enrutamiento MoE: analizar el comportamiento de los 2-de-8 expertos por capa y su sensibilidad a la semilla de inicializacion.

## Benchmarks y rendimiento
La informacion proporcionada indica que el checkpoint final (`20B`) obtuvo **0,909 bits per byte** en WikiText-2 zero-shot (62 articulos, menor es mejor), con perplejidad de validacion 20,060 y perdida de validacion 2,999.

| Tarea | Shots | Items | Exactitud |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0 % |
| Matematicas con nota, escritas | 3 | 60 | 18,3 % |
| Matematicas con nota, opcion multiple | 3 | 60 | 43,3 % |
| Siguiente en una secuencia | 3 | 33 | 97,0 % |
| Siguiente primo | 3 | 21 | 28,6 % |
| Gramatica (BLiMP) | 0 | 3.350 | 81,6 % |
| Ultima palabra (LAMBADA) | 0 | 500 | 35,4 % |
| Final de historia (HellaSwag) | 0 | 500 | 45,6 % |
| Sentido fisico (PIQA) | 0 | 500 | 66,8 % |
| Ciencia (ARC-Easy) | 0 | 500 | 53,2 % |

Los resultados se comparan con dos tamanos de GPT-2, SmolLM2 y Pythia en un grafico incluido en la model card (no se dispone de los valores numericos de esa comparativa en el texto).

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: ~1,3 GB (326,6 M x 4 bytes); en fp16/bf16: ~0,65 GB; en int8: ~0,33 GB; en int4: ~0,17 GB.
- Con los 124,8 M de parametros activos, el requisito de calculo por token es el de un modelo denso de ~125 M.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU; incluso en tarjetas integradas con cuantizacion.
- Opciones de despliegue: transformers (con soporte de revision para elegir rama), text-generation-inference (tag confirmado), endpoints compatibles; llama.cpp y Ollama pueden usar conversion generica aunque no se documenta soporte especifico.
- Tiempos de inferencia: el entrenamiento se ejecuto en una NVIDIA H100 80GB HBM3 durante 27,58 horas; no se publican mediciones de latencia ni throughput de inferencia.
- El repositorio completo ocupa 113,6 GB porque incluye las 87 ramas (checkpoints); para inferencia basta con una rama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-2 / nota | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2015 | 326,6 M totales / 124,8 M activos | 1.024 | 0,909 bpb | MIT | Hugging Face |
| GPT-2 (dos tamanos) | no disponible en el texto | no disponible | comparado en grafico | no disponible | no disponible |
| SmolLM2 (dos tamanos) | no disponible en el texto | no disponible | comparado en grafico | no disponible | no disponible |
| Pythia (dos tamanos) | no disponible en el texto | no disponible | comparado en grafico | no disponible | no disponible |

Los tres modelos de referencia se citan solo como comparativa grafica en la model card; sus datos concretos no estan en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de 326,6 M de parametros: rendimiento muy limitado en tareas complejas (0 % en la tabla del 9, 18,3 % en matematicas escritas, 35,4 % en LAMBADA).
- Ventana de contexto muy corta (1.024 tokens): inadecuado para conversaciones multi-turno largas o documentos extensos.
- Solo ingles; no soporta otros idiomas.
- Entrenado en FineWeb/FineWeb-Edu, datos web: sujeto a sesgos de internet y al riesgo habitual de alucinacion, aunque a esta escala el riesgo se manifiesta mas como generacion incoherente que como alucinacion factual.
- Proposito de investigacion psicometrica: no esta destinado a uso en produccion ni a aplicaciones de usuario final sin evaluacion previa.
- Sin capacidades de tool calling, agentes, vision ni audio.
- Licencia MIT permite uso comercial, pero la adecuacion tecnica para produccion es muy baja dado el tamano y contexto.
- Al cargar checkpoints intermedios via `revision`, asegurarse de que el tokenizador y la configuracion coinciden con la arquitectura esperada.

## Enlaces
- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015
- Checkpoint de continuacion de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015-training
- Variante seed1974: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe
- Variante seed2012: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012
- Variante seed2026: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de referencia (arXiv:2406.17557): https://arxiv.org/abs/2406.17557
- OpenWebText Corpus: http://Skylion007.github.io/OpenWebTextCorpus
