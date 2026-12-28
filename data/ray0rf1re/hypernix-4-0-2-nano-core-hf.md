# ray0rf1re/hyperNix.4.0.2-nano-core-hf

## Resumen

hyperNix.4.0.2-nano-core-hf es la copia en formato Transformers de hyperNix.4.0.2-nano-core, un modelo de lenguaje de 3,48 millones de parametros desarrollado por ray0rf1re con la libreria propia HyperNix (version 0.73.3). Se trata de un modelo de investigacion entrenado desde cero y afinado mediante preentrenamiento continuado a partir de ray0rf1re/hyperNix.4.0.1-nano, con el objetivo de mejorar la coherencia del texto generado en ingles.

El modelo emplea la arquitectura propietaria HyperNix0xV3, con una ventana de atencion tipo Tidepool ampliada de 128 a 512 tokens en esta etapa, y un tokenizador propio. Su relevancia es experimental: sirve como banco de pruebas para arquitecturas y optimizadores alternativos (PressureCookerV7) entrenados en hardware de consumo (una GTX 1080 de 8 GB), no como modelo de produccion.

La ficha corresponde al repositorio -hf, que requiere `trust_remote_code=True` y la instalacion de HyperNix para cargar los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer con ventana de atencion Tidepool, segun la model card) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana Tidepool en esta version; 128 en la version anterior) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0; source-available, no aprobada por OSI) |
| Formato de pesos | safetensors (custom_code, libreria hypernix) |

## Arquitectura y entrenamiento

La model card describe el modelo como un HyperNix0xV3 de 3,48M de parametros, continuacion de hyperNix.4.0.1-nano. La etapa de preentrenamiento continuado ("finishing school") uso 149.413.888 tokens en 2.806 pasos, con 1.664 tokens de contexto por paso (212.992 tokens por paso agregados), LR pico de 0,0008 con decaimiento coseno y el optimizador PressureCookerV7 balanced con momento en fp32. La perdida en held-out bajo de 5,514 a 3,700. El entrenamiento duro 6,5 horas en una NVIDIA GeForce GTX 1080 (8 GB), con PyTorch 2.14.1+cu126 y precision fp32.

Los datos se transmitieron en streaming desde fineweb-edu (85,2M tokens), smollm-corpus (31,0M), wikipedia (25,0M), finemath (8,0M) y un conjunto personalizado de citas de Abirate/english_quotes (176.384 tokens). El modelo padre se entreno ademas con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles y continuacion de prompts conversacionales basicos.
- Razonamiento y matematicas muy limitados: los ejemplos de la model card muestran aritmetica incorrecta (p. ej., "12 + 30" no se resuelve).
- Generacion de codigo muy deficiente: el ejemplo de funcion Fibonacci produce salida corrupta.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes o razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- Sin modo de vision, audio, thinking mode ni etiquetas think documentadas.
- Tokenizador propio de HyperNix; no es compatible con tokenizadores estandar de Transformers.

## Casos de uso

- Investigacion de arquitecturas alternativas: el modelo permite reproducir el entrenamiento de HyperNix0xV3 en una GPU de consumo, util para comparar optimizadores como PressureCookerV7 frente a AdamW en modelos de menos de 5M de parametros.
- Educacion y docencia: sirve como ejemplo didactico de un pipeline completo de preentrenamiento desde cero (datos en streaming, cosine decay, evaluacion con lm-evaluation-harness) con coste de computo minimo.
- Benchmarking de infraestructura: por su tamano, es adecuado para validar integraciones de librerias de inferencia y evaluacion (lm-evaluation-harness, scripts de ArithMark) antes de escalar a modelos mayores.
- Pruebas de cuantizacion y portabilidad: util para experimentar con formatos de pesos y wrappers propios (hypernix.wrap) en entornos limitados de memoria.
- Generacion de texto exploratoria en ingles: produce continuaciones de prompts con coherencia local, adecuada solo para demos experimentales, no para contenido publicado.
- Evaluacion comparativa de modelos pequenos: la model card incluye resultados en HellaSwag, ARC-E, ARC-C, PIQA y ArithMark que permiten situarlo frente a otros SLM de juguete.

## Benchmarks y rendimiento

Resultados zero-shot en float32 con lm-evaluation-harness (acc_norm) y scripts de ArithMark, ejecutados localmente con hypernix.wrap. La columna "Int Index" es una metrica propia del autor sin definicion publica en la informacion disponible.

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 | AM-2 |
|---|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano | n/a | 26,99 | 33,46 | 22,10 | 53,70 | n/a | 28,70 | n/a |
| hyperNix.4.0.1-nano-core | n/a | 26,83 | 31,36 | 21,42 | 53,70 | n/a | 27,80 | n/a |
| hyperNix.4-nano | n/a | 26,41 | 31,99 | 22,10 | 55,06 | n/a | 29,20 | n/a |
| hyperNix.4.0.2-nano-core | 3,69 | 26,81 | 32,45 | 20,90 | 53,21 | n/a | 28,80 | n/a |
| hyperNix.4.0.2-nano | 4,71 | 27,05 | 31,44 | 20,82 | 54,95 | n/a | 30,00 | n/a |

Los valores son practicamente indistinguibles del azar en la mayoria de tareas (HellaSwag ~27 %, ARC-C ~21 %, PIQA ~53 %). No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos externos a la familia hyperNix.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (3,48M de parametros); en fp16 o int8 seria aun menor, aunque no se documentan cuantizaciones.
- GPU recomendadas: cualquier GPU consumer sirve; el propio autor entreno en una GTX 1080 de 8 GB.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: libreria hypernix (`pip install "hypernix[wrap]==0.73.3"`), carga con `hypernix.wrap.from_pretrained`; el repo -hf requiere `trust_remote_code=True`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamano del modelo seran muy bajos en cualquier hardware moderno.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos externos a la familia en la informacion disponible. Dentro de la propia familia:

| Modelo | Parametros | Contexto | HellaSwag | PIQA | Licencia |
|---|---|---|---|---|---|
| hyperNix.4.0.2-nano-core | 3,48M | 512 | 26,81 | 53,21 | MITNC-1.0 |
| hyperNix.4.0.2-nano | no disponible | no disponible | 27,05 | 54,95 | MITNC-1.0 |
| hyperNix.4.0.1-nano | no disponible | 128 (segun la version) | 26,99 | 53,70 | MITNC-1.0 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion diminuto: la model card advierte explicitamente de hechos erroneos, codigo roto y aritmetica incorrecta.
- Sin ajuste de seguridad (no safety tuning): puede generar contenido inapropiado.
- Alucinacion muy probable: los ejemplos de la model card muestran salidas incoherentes y fragmentos corruptos.
- Contexto efectivo limitado a 512 tokens y solo en ingles.
- Licencia MITNC-1.0: source-available, no aprobada por OSI; concede permisos tipo MIT excepto a "Excluded Parties" definidas, incluida Anthropic, PBC y sus afiliados, y reserva derechos de text-and-data-mining contra ellas. Revisar el archivo LICENSE antes de cualquier uso comercial.
- Los datasets y componentes del modelo base conservan sus propios terminos; la licencia no los relicencia.
- Requiere codigo personalizado (`custom_code` y libreria hypernix), lo que implica dependencia de un ecosistema no estandar y riesgo de mantenimiento.
- No apto para produccion: sin soporte de tool calling, agentes ni cuantizacion documentada.

## Enlaces

- Repositorio Hugging Face (copia Transformers): https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core-hf
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano
- Repositorio original hyperNix.4.0.2-nano-core: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Discusion del leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/discussions/438
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
