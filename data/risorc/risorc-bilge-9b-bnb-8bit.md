# risorc/risorc-Bilge-9B-bnb-8bit

## Resumen

risorc-Bilge-9B-bnb-8bit es una cuantizacion no oficial en 8 bits (LLM.int8 de bitsandbytes) del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo original es un transformer decoder-only de tipo Qwen3 con 9.033.241.600 parametros, orientado a generacion de texto en turco e ingles. Esta version ha sido convertida y cuantizada por el usuario risorc sin ningun tipo de entrenamiento o fine-tuning adicional, y no cuenta con el respaldo, pruebas ni soporte de TÜBİTAK ni de TÜBİTAK BİLGEM.

Se trata de un modelo base, no de un modelo de chat: no incorpora plantilla de conversacion y su funcion es continuar el texto que recibe. Esto lo hace adecuado para tareas de few-shot, evaluacion de perplejidad, generacion libre y como punto de partida para fine-tuning, pero no para uso directo en asistentes conversacionales sin un ajuste previo. La relevancia de esta ficha radica en que permite ejecutar un modelo turco de 9B en GPUs con menos VRAM que la version BF16 (18,06 GB), manteniendo una calidad muy cercana a la original segun los benchmarks publicados por el autor de la cuantizacion.

La cuantizacion 8-bit reduce el peso en disco y en VRAM aproximadamente a la mitad respecto a BF16, con una degradacion medida muy contenida en las tareas evaluadas (ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR). El repositorio ocupa 10,2 GB y requiere una GPU NVIDIA por depender de bitsandbytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags) |
| Parametros totales | 9.033.241.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (bitsandbytes LLM.int8); la cabeza de salida no se cuantiza |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (cuantizacion bitsandbytes, libreria transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es Bilge-9B-base de TÜBİTAK BİLGEM, un transformer decoder-only etiquetado como qwen3 en Hugging Face, con 9.033 millones de parametros. No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Al ser un modelo base, no ha pasado por un proceso de alineacion conversacional.

Esta version concreta no ha sido entrenada ni ajustada: el autor indica explicitamente que solo se han convertido y cuantizado los pesos originales. La cuantizacion aplicada es LLM.int8 de bitsandbytes, que mantiene las activaciones y pesos en 8 bits con excepciones para valores atipicos, y deja la cabeza de salida sin cuantizar. Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como end-of-text (id 1). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat).
- Razonamiento y respuesta a preguntas en formato few-shot, introduciendo ejemplos en el prompt.
- Razonamiento matematico basico y resolucion de problemas tipo GSM8K en turco.
- Comprension lectora y sentido comun evaluados en turco (ARC-TR, HellaSwag-TR, PIQA-TR).
- Capacidades multilingues limitadas a turco e ingles.
- No soporta tool calling ni function calling de forma nativa (no documentado).
- No soporta agentes ni razonamiento multi-paso estructurado (no documentado).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de texto en turco: el modelo puede continuar articulos, resumenes o parrafos a partir de un prefijo, aprovechando su entrenamiento en turco y su perplejidad de 18,33 en Wikipedia turca.
- Evaluacion de calidad de cuantizaciones: sirve como referencia para comparar la degradacion de variantes 4-bit y 8-bit frente a BF16 sobre el mismo harness, con diferencias medidas de en torno a 1,45 puntos en promedio para 4-bit.
- Punto de partida para fine-tuning: al ser un modelo base cuantizado en 8 bits, puede adaptarse con tecnicas como LoRA para tareas especificas en turco, aunque conviene partir de los pesos BF16 originales para un ajuste completo.
- Respuesta a preguntas con few-shot: escribiendo varios ejemplos de pregunta-respuesta en el prompt, el modelo puede resolver tareas de comprension lectora y clasificacion en turco.
- Investigacion en PLN turca: util para reproducir benchmarks como ARC-TR o HellaSwag-TR con un modelo de 9B en hardware modesto.
- Generacion de texto en ingles: con perplejidad de 16,36 en wikitext-2, puede emplearse para continuacion de texto y experimentos comparativos entre idiomas.
- Despliegue en entornos con VRAM limitada: al ocupar aproximadamente la mitad que BF16, permite ejecutar el modelo en GPUs de 12-16 GB para pruebas y prototipado.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion sobre el harness completo de BILGEM-AI (conjuntos oficiales en turco). La media (Avg) es la media de las cuatro tareas.

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Avg | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| bnb-4bit | 6,42 | 71,67 | 59,85 | 73,01 | 53,37 | 64,48 (-1,45) | 18,71 | 16,67 |
| bnb-8bit (este repo) | pendiente | 72,44 | 60,36 | 72,74 | pendiente | pendiente | 18,33 | 16,36 |
| bnb-dyn-4bit | 7,31 | 72,61 | 60,04 | 73,29 | 55,34 | 65,32 (-0,61) | 18,52 | 16,56 |

Notas: el ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos. Los valores no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no estan publicados; solo PIQA-TR se reproduce con cercania. Los resultados deben usarse para comparar cuantizaciones entre si, no con otros leaderboards.

## Requisitos de hardware

- VRAM estimada: el autor indica que hay que prever el tamano en disco (10,2 GB) mas 1-2 GB adicionales, es decir, en torno a 11-13 GB para inferencia.
- GPU recomendadas: cualquier GPU NVIDIA compatible con bitsandbytes; A100, H100, L40S o RTX 4090 ofrecen margen holgado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 4060 Ti 16 GB); en 12 GB puede ser ajustado.
- Opciones de despliegue: transformers con bitsandbytes (unica via documentada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es bitsandbytes y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| risorc-Bilge-9B-bnb-8bit | 9,03B | no disponible | bilge-community-1.0 | safetensors (bnb 8-bit) | Cuantizacion no oficial, solo turco/ingles |
| Bilge-9B-base (BF16) | 9,03B | no disponible | bilge-community-1.0 | safetensors | Original, 18,06 GB, mejor calidad de referencia |
| risorc-Bilge-9B-bnb-4bit | 9,03B | no disponible | bilge-community-1.0 | safetensors (bnb 4-bit) | 6,42 GB, Avg 64,48 (-1,45) |
| risorc-Bilge-9B-bnb-dyn-4bit | 9,03B | no disponible | bilge-community-1.0 | safetensors (bnb 4-bit dinamico) | 7,31 GB, Avg 65,32 (-0,61) |

No se dispone de informacion sobre modelos de otros desarrolladores comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no mantiene conversaciones; requiere few-shot o continuacion de texto.
- Cuantizacion no oficial: no esta probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Riesgo de alucinacion inherente a los modelos de lenguaje; al no estar alineado, puede generar contenido factualmente incorrecto con fluidez.
- Sesgos desconocidos: no se documenta informacion sobre sesgos del modelo original ni de la cuantizacion.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: la licencia bilge-community-1.0 (Apache-2.0 con terminos adicionales) incluye clausulas de uso aceptable que se aplican a estos archivos; revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- Uso de marca: "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM y solo puede emplearse para identificar el origen del modelo.
- Requiere GPU NVIDIA por la dependencia de bitsandbytes; no funciona en CPU de forma practica.
- Los benchmarks de esta variante estan incompletos (GSM8K-TR y promedio pendientes) y no son comparables con los de la model card original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-bnb-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Datos y scripts de benchmarks: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
