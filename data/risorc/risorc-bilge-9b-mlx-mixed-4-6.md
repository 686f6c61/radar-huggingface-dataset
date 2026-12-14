# risorc/risorc-Bilge-9B-MLX-mixed-4-6

## Resumen

risorc-Bilge-9B-MLX-mixed-4-6 es una cuantizacion no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica y matematicas aplicadas del consejo cientifico y tecnologico de Turquia). La cuantizacion la firma el usuario independiente risorc y esta pensada especificamente para Apple Silicon mediante la libreria mlx-lm. El resultado es un modelo de generacion de texto en formato MLX con cuantizacion mixta de 4 y 6 bits (receta `mixed_4_6` de mlx-lm), lo que reduce el peso del repositorio a 5,5 GB y permite ejecutarlo en Macs con 16 GB de memoria unificada.

El modelo es un modelo base puro: no dispone de plantilla de chat ni ha sido ajustado por instrucciones, por lo que su funcion es la continuacion de texto. Los idiomas declarados son turco (tr) e ingles (en). Su interes practico reside en que ofrece una via de ejecucion local en hardware de consumo Apple de un modelo de 9B parametros con licencia de comunidad turca, algo poco habitual en el ecosistema MLX, donde predominan las cuantizaciones de modelos occidentales.

La licencia es la TÜBİTAK Bilge Community License (`bilge-community-1.0`), descrita por el autor como Apache-2.0 con terminos adicionales de uso aceptable. La cuantizacion no ha implicado entrenamiento ni fine-tuning: solo conversion de formato y cuantizacion de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repo); detalles no disponibles |
| Parametros totales | 9B (nominal, segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixed 4/6-bit (receta `mixed_4_6` de mlx-lm) |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (Apache-2.0 con terminos adicionales de uso aceptable) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 5,5 GB |
| Memoria minima | 16 GB en Mac |
| Herramienta de conversion | mlx-lm 0.32.2 (`mlx_lm convert -q`) |
| Modelo base | BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-base mas alla de su pertenencia a la familia Qwen3, indicada en los tags del repositorio. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni la composicion del dataset de entrenamiento. Tampoco se documenta si hubo fases de RLHF o DPO; el modelo se distribuye como base, sin ajuste por instrucciones.

Lo que si esta documentado es el proceso de cuantizacion: se aplico la receta `mixed_4_6` de mlx-lm, que asigna 4 bits a la mayoria de las capas y 6 bits a las mas sensibles, buscando un equilibrio entre tamano y calidad. El autor declara explicitamente que no se realizo entrenamiento ni fine-tuning, solo conversion de formato y cuantizacion. Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como end-of-text (id 1).

## Capacidades

- Generacion y continuacion de texto libre en turco e ingles.
- Razonamiento basico y respuesta a preguntas mediante prompting few-shot (el modelo no tiene plantilla de chat).
- Resolucion de problemas matematicos y tareas de sentido comun, segun los benchmarks reportados por el autor (ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR).
- Ejecucion local en Apple Silicon mediante mlx-lm, con integracion en Python.
- No dispone de soporte nativo de tool calling ni function calling documentado.
- No dispone de modo de razonamiento explicito ni capacidades multimodales (vision o audio) documentadas.
- No se documentan capacidades de agente ni de razonamiento multi-paso.

## Casos de uso

- Prototipado local en Mac: desarrolladores que quieran experimentar con un modelo de 9B en turco sin GPU dedicada pueden cargarlo con mlx-lm en un Mac de 16 GB y generar texto en segundos, gracias a los 19,1 tok/s medidos en un Mac mini M4.
- Generacion de texto en turco para contenidos: el modelo puede continuar articulos, descripciones o parrafos a partir de un prompt inicial, aprovechando su entrenamiento en turco.
- Tareas de few-shot classification: al ser un modelo base, se le pueden proporcionar varios ejemplos en el prompt para tareas de clasificacion o extraccion de informacion en turco e ingles.
- Evaluacion de cuantizaciones: investigadores que comparen variantes de cuantizacion MLX pueden usar este repo junto con los otros formatos del mismo autor (3, 4, 5, 6 y 8 bits) y el dataset de benchmarks publicado.
- Investigacion linguistica sobre modelos turcos: util para estudiar el comportamiento de un modelo de 9B entrenado principalmente en turco en tareas de continuacion y perplejidad.
- Entornos con recursos limitados: despliegue en Macs de gama media para generar texto sin conexion, con un consumo de memoria de 5,6 GB en pico.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se midieron sobre un subconjunto de 150 items por tarea en un Mac mini M4 de 16 GB. El autor advierte que no deben compararse con cifras de conjuntos completos de otros formatos, solo entre variantes MLX.

| Metrica | MLX-mixed-4-6 | MLX-4bit | MLX-5bit | MLX-6bit | MLX-8bit |
|---|---:|---:|---:|---:|---:|
| Tamano (GB) | 5,52 | 5,09 | 6,22 | 7,35 | 9,61 |
| Generacion (tok/s) | 19,1 | 20,7 | 17,3 | 14,9 | 11,3 |
| Memoria pico (GB) | 5,6 | 5,1 | 6,3 | 7,4 | 9,6 |
| ARC-TR | 65,33 | 68,00 | 66,00 | 67,33 | 65,33 |
| HellaSwag-TR | 70,00 | 67,33 | 70,00 | 68,00 | 70,67 |
| PIQA-TR | 78,00 | 76,67 | 78,00 | 80,67 | 79,33 |
| GSM8K-TR | 52,67 | 56,00 | 53,33 | 55,33 | 57,33 |
| Perplejidad (tr) | 18,85 | 23,81 | 19,27 | 18,57 | 18,35 |

La variante mixed-4-6 ofrece una perplejidad de 18,85, mejor que la de 4 bits (23,81) y cercana a la de 6 bits (18,57), con un tamano intermedio de 5,52 GB. El rendimiento en GSM8K-TR es el mas bajo de la tabla (52,67), lo que sugiere cierta perdida en tareas aritmeticas frente a las variantes de mayor precision.

## Requisitos de hardware

- Memoria minima: 16 GB de memoria unificada en Mac (declarado por el autor).
- Memoria pico en inferencia: 5,6 GB (medido en Mac mini M4).
- GPU compatibles: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No es compatible con CUDA ni ROCm de forma nativa.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con 16 GB o mas.
- Despliegue: mlx-lm (libreria oficial), con CLI `mlx_lm.generate` y API Python `mlx_lm.load` / `mlx_lm.generate`.
- Throughput medido: 19,1 tok/s de generacion en Mac mini M4 de 16 GB.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-mixed-4-6 | 9B (nominal) | no disponible | tr, en | bilge-community-1.0 | MLX |
| Bilge-9B-base (original) | 9B (nominal) | no disponible | tr, en | bilge-community-1.0 | safetensors (transformers) |
| Otras variantes risorc Bilge-9B MLX | 9B (nominal) | no disponible | tr, en | bilge-community-1.0 | MLX (3, 4, 5, 6, 8 bits) |

No se dispone de informacion sobre modelos comparables de otros autores con los que contrastar rendimiento, contexto o licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional; hay que darle texto para continuar y usar few-shot para preguntas y respuestas.
- Cuantizacion no oficial: no esta creada, probada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM; los pesos fueron modificados (conversion y cuantizacion).
- Perdida de calidad por cuantizacion: la perplejidad en turco sube de 18,35 (8 bits) a 18,85 (mixed-4-6) y el GSM8K-TR baja de 57,33 a 52,67.
- Sensibilidad a la penalizacion por repeticion: el autor advierte que con `repetition_penalty 1.1` la puntuacion de GSM8K-TR cae por debajo de 1; para numeros y codigo hay que desactivarla.
- Benchmarks medidos sobre subconjuntos de 150 items: no son comparables con cifras de conjuntos completos.
- Idiomas limitados a turco e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Restricciones de licencia: la bilge-community-1.0 incluye terminos de uso aceptable que pueden limitar usos comerciales o militares; conviene revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un despliegue en produccion.
- Solo compatible con Apple Silicon; no se puede ejecutar en GPUs NVIDIA o AMD sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Variante MLX-5bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX-6bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Dataset de benchmarks de cuantizacion: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Perfil del autor: https://huggingface.co/risorc
- Sitio del autor: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
