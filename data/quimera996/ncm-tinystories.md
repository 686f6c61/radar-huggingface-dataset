# Quimera996/ncm-tinystories

## Resumen

`ncm-tinystories` es un checkpoint de generador de texto entrenado desde cero con Next-Concept Modeling (NCM), un paradigma de generacion autoregresiva "coarse-to-fine" descrito en el paper arXiv 2610.14162 (Kumbong et al., 2026). Lo publica el usuario independiente Quimera996 y no tiene relacion con los autores del paper. El modelo se entrena sobre el dataset TinyStories (cuentos infantiles cortos en ingles) y viene acompanado de un compresor que transforma 128 tokens de texto en 12 niveles de codigos discretos, de modo que el generador opera sobre conceptos jerarquicos en lugar de tokens individuales.

La relevancia de este checkpoint es doble: por un lado, es una reproduccion independiente y completa del pipeline NCM (compresor + generador + BPE) en un unico repo de 0,6 GB, entrenado en una sola RTX 4070; por otro, sirve como referencia reproducible de la metodologia, ya que comparte el layout de ficheros exacto de los checkpoints oficiales de HazyResearch y se carga sin modificaciones con su `generate.py` y `evaluate.py`.

El generador se detuvo en 15.000 actualizaciones (de un plan de 50.000) y alcanza un perplexity generativo de 18,40 +- 0,32 con pesos EMA, frente a 15,80 +- 0,32 del release oficial de 15k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Modeling (NCM): compresor jerarquico + generador autoregresivo sobre conceptos, con level attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el compresor procesa ventanas de 128 tokens en 12 niveles de codigos) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (dataset TinyStories) |
| Licencia | Apache 2.0 (codigo upstream NCM: MIT; datos TinyStories: CDLA-Sharing-1.0) |
| Formato de pesos | PyTorch (`.pt`): `generator.pt`, `tokenizer.pt`, `bpe_*.pickle`, `config.yaml`, `generation.yaml` |

## Arquitectura y entrenamiento

NCM sustituye la generacion token a token por una generacion de conceptos en varios niveles: un compresor convierte 128 tokens de texto en 12 niveles de codigos discretos, y el generador produce esos codigos de forma paralela y coarse-to-fine, con atencion entre niveles ("level attention"). El resultado es una decodificacion mas rapida y paralela que la autoregresiva clasica, segun el paper de referencia. El tokenizador BPE asociado tiene un vocabulario de 8.192 tokens.

El entrenamiento se hizo integramente en una RTX 4070 con el repositorio `ncm-trainer`. El compresor siguio la receta del paper: 30.000 actualizaciones con ventanas de 4.096, unas 19 horas. El generador uso el schedule de la Tabla 6 del paper (coseno de 3e-4 a 3e-5 sobre 50.000 pasos, 500 de warm-up, batch de 2.048), EMA de pesos con factor 0,999 y level attention; se detuvo en el paso 15.000, con ~19,5 s por actualizacion y ~80 horas de computo. En el paso 14.293 se detecto un gradiente no finito antes de aplicar el paso y se reanudo desde el paso 14.288 con semilla 43 en lugar de 42. La curva de perplexity generativa medida es 22,24 en 5.000 pasos, 19,67 en 10.000 y 18,40 en 15.000; el autor indica que falta anadir un cool-down de learning rate.

## Capacidades

- Generacion de texto en ingles: cuentos infantiles cortos y simples, el dominio de TinyStories.
- Generacion paralela coarse-to-fine mediante conceptos jerarquicos (12 niveles de codigos sobre ventanas de 128 tokens).
- Decodificacion con pesos EMA (`generator.pt`) y posibilidad de usar pesos crudos, con peor perplexity (19,38 frente a 18,40).
- Compatibilidad directa con las herramientas oficiales de NCM: `generate.py` (sampling configurado en `generation.yaml`) y `evaluate.py`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio, modo thinking ni capacidades multilingues.

## Casos de uso

- Reproduccion y estudio de NCM: el checkpoint permite ejecutar el pipeline completo (compresor + generador + BPE) con el codigo oficial de HazyResearch para validar resultados del paper en un entorno de un solo GPU consumer.
- Experimentos academicos de generacion paralela: util como linea base para comparar decodificacion coarse-to-fine frente a autoregresiva clasica en un dominio controlado y de bajo coste.
- Generacion de cuentos infantiles sinteticos: el modelo produce historias cortas y simples en ingles, utiles para aumentar datasets de texto sencillo para ninos o para entrenar modelos pequenos de lenguaje.
- Pruebas de evaluacion de fluidez: con `evaluate.py` y GPT-2 large como modelo de referencia se puede medir perplexity generativa de forma estandarizada (5 semillas x 256 muestras).
- Docencia y divulgacion: por su tamano reducido (repo de 0,6 GB) y su entrenamiento en una RTX 4070, sirve para explicar arquitecturas de compresion y generacion jerarquica en cursos o talleres.
- Prototipado de pipelines de tokenizacion BPE: el fichero `bpe_*.pickle` (8.192 tokens) permite reutilizar el tokenizador en tareas de preprocesado de texto en ingles sencillo.
- Validacion de infraestructura de entrenamiento: el repo `ncm-trainer` y este checkpoint permiten comprobar reproducibilidad de schedules, EMA y gestion de inestabilidades numericas (el caso NaN del paso 14.293).

## Benchmarks y rendimiento

Evaluacion con `evaluate.py` upstream, GPT-2 large como modelo de evaluacion, 5 semillas x 256 muestras. Gen. PPL (menor es mejor):

| Modelo | Actualizaciones del generador | Gen. PPL |
|---|---|---|
| Este checkpoint (EMA) | 15.000 | 18,40 +- 0,32 |
| Este checkpoint, pesos crudos | 15.000 | 19,38 +- 0,43 |
| Release oficial 15k | 15.000 | 15,80 +- 0,32 |
| Release oficial de octubre | no disponible | 16,74 +- 0,49 |
| Release oficial HEAD (EMA) | 30.000 | 15,10 +- 0,38 |

Curva propia del autor: 22,24 a 5.000 pasos, 19,67 a 10.000, 18,40 a 15.000. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,6 GB, por lo que la inferencia cabe con holgura en GPUs consumer de 8 GB o menos.
- GPU de entrenamiento: una RTX 4070 (compresor ~19 h, generador ~80 h hasta 15.000 pasos).
- GPU recomendadas para inferencia: cualquier GPU NVIDIA consumer reciente (RTX 3060/4070 en adelante) o incluso CPU, dado el tamano reducido.
- Despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es el codigo oficial de HazyResearch (`generate.py` con `generation.yaml`) o `ncm-trainer`.
- Latencia y throughput: no disponibles; el paper de NCM propone generacion paralela coarse-to-fine, pero no se aportan mediciones concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Actualizaciones | Gen. PPL | Licencia |
|---|---|---|---|---|
| ncm-tinystories (este) | NCM, EMA, 15k | 15.000 | 18,40 +- 0,32 | Apache 2.0 |
| NCM oficial 15k | NCM | 15.000 | 15,80 +- 0,32 | MIT (codigo upstream) |
| NCM oficial octubre | NCM | no disponible | 16,74 +- 0,49 | MIT (codigo upstream) |
| NCM oficial HEAD (EMA) | NCM | 30.000 | 15,10 +- 0,38 | MIT (codigo upstream) |

No se dispone de comparativas con modelos de lenguaje clasicos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo TinyStories, es decir, cuentos infantiles cortos y simples en ingles; no es apto para texto general ni para otros idiomas.
- La metrica Gen. PPL mide fluidez, no veracidad ni seguridad; el autor lo advierte explicitamente.
- Entrenamiento incompleto: el generador se detuvo en 15.000 de 50.000 pasos y sin cool-down de learning rate, por lo que su perplexity es peor que la de los checkpoints oficiales (18,40 frente a 15,80).
- Inestabilidad numerica observada: gradiente no finito en el paso 14.293 que obligo a reanudar desde 14.288 con otra semilla.
- Proyecto independiente no afiliado a los autores del paper; sin garantias de mantenimiento (0 descargas, 2 likes en el momento de la consulta).
- Licencias encadenadas: pesos Apache 2.0, codigo upstream MIT y datos TinyStories CDLA-Sharing-1.0; conviene revisar la compatibilidad en uso comercial.
- No hay soporte documentado de cuantizacion ni de motores de despliegue estandar (vLLM, llama.cpp, Ollama, TGI).
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quimera996/ncm-tinystories
- Paper NCM (arXiv 2610.14162): https://arxiv.org/abs/2610.14162
- Repositorio oficial NCM (HazyResearch): https://github.com/HazyResearch/ncm
- Repositorio de entrenamiento (ncm-trainer): https://github.com/Quimera996/ncm-trainer
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
