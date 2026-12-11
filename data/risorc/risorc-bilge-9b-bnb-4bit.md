# risorc/risorc-Bilge-9B-bnb-4bit

## Resumen

risorc-Bilge-9B-bnb-4bit es una cuantizacion no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica y matematicas aplicadas del consejo cientifico y tecnologico de Turquia). El modelo original es un transformer decoder-only de 9.031.693.312 parametros, orientado a generacion de texto en turco e ingles, y esta pensado como modelo base sin plantilla de chat: no conversa, sino que continua el texto que recibe.

Esta version concreta, publicada por el usuario risorc, aplica cuantizacion bitsandbytes NF4 de 4 bits con doble cuantizacion y computo en bf16, manteniendo la cabeza de salida sin cuantizar. El objetivo es reducir los aproximadamente 18 GB del modelo original en bf16 a un tamano manejable en GPUs de consumo, a costa de una perdida de calidad que el autor aun no ha medido (las celdas de benchmark para esta variante figuran como pendientes).

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas alternativas de inferencia accesible para un modelo soberano turco de 9B; por otro, advierte de que se trata de una cuantizacion de comunidad, sin validacion oficial de TÜBİTAK, y sujeta a la licencia Bilge Community 1.0, que anade terminos de uso aceptable sobre Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bitsandbytes NF4 4-bit con doble cuantizacion, computo bf16; cabeza de salida sin cuantizar |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (cuantizados con bitsandbytes) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo original; unicamente etiqueta el modelo con `qwen3`, lo que sugiere una arquitectura de la familia Qwen3 adaptada o reentrenada por TÜBİTAK BİLGEM. Se trata de un modelo denso de 9B parametros, sin mezcla de expertos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF o DPO; la model card original no se incluye en la informacion proporcionada.

En cuanto a esta version, el proceso aplicado es puramente de conversion de formato y cuantizacion: no hubo entrenamiento ni fine-tuning. La cuantizacion es NF4 de 4 bits con doble cuantizacion mediante bitsandbytes, con el computo en bf16 y la cabeza de salida (`lm_head`) mantenida en precision completa. El tokenizador original se conserva: BOS es `<|im_start|>` (id 0) y EOS es `<|im_end|>` (id 1). El resultado ocupa 6,4 GB en disco.

## Capacidades

- Generacion de texto por continuacion: al ser un modelo base, no responde a instrucciones ni mantiene conversaciones; requiere few-shot en el prompt para tareas de pregunta-respuesta.
- Razonamiento y conocimiento general en turco, evaluado con ARC-TR, HellaSwag-TR y PIQA-TR.
- Razonamiento matematico basico en turco, evaluado con GSM8K-TR en configuracion de 8 ejemplos (8-shot).
- Generacion en ingles, con perplejidad medida sobre wikitext-2.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Generacion de texto en turco para medios y editorial: el modelo puede continuar articulos, resumenes o parrafos descriptivos a partir de un contexto inicial, aprovechando su entrenamiento centrado en turco y su perplejidad de 18,27 en Wikipedia turca.
- Prototipado de tareas de clasificacion por log-verosimilitud: dado que el modelo puntua bien opciones multiples (ARC-TR 73,38), puede usarse como evaluador de respuestas o reranker de candidatos en pipelines de NLP turco.
- Investigacion academica sobre modelos soberanos: sirve como referencia cuantizada para estudiar el comportamiento de Bilge-9B en entornos con VRAM limitada, comparando sus resultados con la version bf16 sobre el mismo harness.
- Generacion de datos sinteticos en turco: con decodificacion muestreada (temperatura 0,6, top_p 0,9) puede producir corpus de continuacion para aumentar datasets de entrenamiento de modelos mas pequenos.
- Educacion y demos locales: al caber en GPUs de consumo, permite desplegar un modelo turco de 9B en portatiles con GPU NVIDIA para demostraciones y talleres sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: el autor publica un harness reproducible sobre los conjuntos oficiales de BILGEM-AI, lo que permite usar esta variante como punto de comparacion frente a bnb-8bit y bnb-dyn-4bit en estudios de degradacion por cuantizacion.
- Fine-tuning ligero sobre la base cuantizada: aunque no es el uso previsto, puede servir como punto de partida para experimentos de QLoRA en turco, siempre que la licencia lo permita.

## Benchmarks y rendimiento

La model card solo aporta resultados medidos para la variante BF16 original; las filas de esta cuantizacion 4-bit, 8-bit y dyn-4bit figuran como pendientes. Los datos disponibles son:

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| bnb-4bit (esta repo) | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| bnb-8bit | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| bnb-dyn-4bit | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

El harness emplea los conjuntos oficiales completos de BILGEM-AI: ARC-Challenge-TR test (1.172 preguntas), HellaSwag-TR (1.554 items), PIQA-TR validacion (1.838 items) y GSM8K-TR test (1.319 problemas, 8-shot, greedy, sin penalizacion de repeticion). La perplejidad se mide sobre 64 ventanas de 512 tokens de Wikipedia turca y wikitext-2 test en ingles. El ruido entre ejecuciones es de aproximadamente ±0,3 puntos. El autor advierte de que estos numeros no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no estan publicados; solo PIQA-TR se reproduce con cercania.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,4 GB en disco; el autor recomienda prever ese tamano mas 1-2 GB adicionales para activaciones y cache, es decir, en torno a 8-9 GB de VRAM en inferencia.
- GPU recomendadas: cualquier NVIDIA con al menos 8-10 GB de VRAM. Una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070 son suficientes; A100 y H100 no son necesarias para esta cuantizacion.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas NVIDIA modernas con 8 GB o mas, siempre que se use bitsandbytes.
- Requisito de software: bitsandbytes y transformers>=5; no funciona en CPU ni en GPUs AMD/Apple con este formato, ya que bitsandbytes requiere NVIDIA.
- Opciones de despliegue: transformers con `device_map="auto"` es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser pesos bitsandbytes, llama.cpp y Ollama no son compatibles directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| risorc-Bilge-9B-bnb-4bit | 9,03B | No disponible | bilge-community-1.0 | Hugging Face (comunidad) | Cuantizacion 4-bit no oficial, sin benchmarks publicados |
| BILGEM-AI/Bilge-9B-base (bf16) | 9,03B | No disponible | bilge-community-1.0 | Hugging Face (oficial) | Modelo original; 18,06 GB; media 65,93 en harness del autor |
| Qwen3-8B | 8B (aprox.) | No disponible en esta ficha | Apache-2.0 (tipicamente) | Hugging Face | Familia en la que se basa el tag del modelo; comparacion no verificada |
| Otras cuantizaciones risorc (bnb-8bit, bnb-dyn-4bit) | 9,03B | No disponible | bilge-community-1.0 | Hugging Face | Mismo harness, resultados pendientes |

No se dispone de datos verificados de rendimiento de los modelos comparables dentro de la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Cuantizacion no oficial: no ha sido creada, probada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM; el autor lo declara explicitamente.
- Calidad no medida: los benchmarks de esta variante 4-bit figuran como pendientes, por lo que se desconoce la degradacion real frente a bf16.
- Modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional; para tareas de pregunta-respuesta hay que usar few-shot.
- Riesgo de alucinacion: inherente a un modelo base de 9B; no se documentan mitigaciones.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el corpus de entrenamiento no esta descrito.
- Cobertura idiomatica limitada a turco e ingles; el rendimiento en castellano no esta evaluado y probablemente sea bajo.
- Penalizacion de repeticion peligrosa en tareas numericas: el autor reporta que con `repetition_penalty=1.1` la puntuacion GSM8K-TR cae de 57,5 a menos de 1; para numeros y codigo debe omitirse.
- Requiere GPU NVIDIA: bitsandbytes no funciona en CPU ni en hardware no NVIDIA, lo que limita el despliegue en entornos Apple o AMD.
- Licencia con terminos adicionales: bilge-community-1.0 es Apache-2.0 mas condiciones de uso aceptable; es obligatorio revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- Marca registrada: "Tübitak Bilge" es marca de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Fecha de creacion inusual (2026-12-11) y cero descargas: la trazabilidad y el mantenimiento del repo no estan garantizados.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/risorc/risorc-Bilge-9B-bnb-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Datos y scripts de benchmark: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Conjuntos de evaluacion: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
