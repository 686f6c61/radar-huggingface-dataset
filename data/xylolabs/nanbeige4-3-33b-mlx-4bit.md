# Xylolabs/Nanbeige4.3-33B-MLX-4bit

## Resumen
Nanbeige4.3-33B-MLX-4bit es una cuantizacion en 4 bits del modelo base Nanbeige/Nanbeige4.3-33B (revision `df919e1e`), publicada por Xylolabs y empaquetada en el formato MLX de Apple para ejecucion sobre Apple Silicon. No es un modelo entrenado desde cero, sino una adaptacion de pesos pensada para inferencia local en Mac con memoria unificada, usando esquemas mixtos de 4/6/8 bits con cuantizacion-aware de tipo OBS y grupos de cuantizacion de tamano 64.

El modelo base es un transformer de 33.000 millones de parametros orientado a generacion de texto y conversacion (`text-generation`, `conversational`). La version MLX reduce el peso del repositorio a 19,13 GB, lo que permite cargar un modelo de 33B en equipos de 36 GB de memoria unificada, algo imposible con los pesos en BF16. Se distribuye bajo licencia Apache 2.0.

Su relevancia practica reside en que ofrece una alternativa de inferencia local para modelos de 33B en el ecosistema Apple, con metricas de fidelidad frente a la referencia BF16 publicadas por el autor (divergencia KL media de 0,081926 y concordancia top-1 del 88,49% en WikiText-2). Existe ademas una variante de 8 bits del mismo autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Llama, tag `llama`; el modelo base define la arquitectura completa) |
| Parametros totales | 33B segun el nombre del modelo (recuento de parametros no verificado en la model card) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con esquema mixto 4/6/8 bits, afin g=64, normas/escalas/sesgos en BF16; existe variante de 8 bits |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento
El repositorio contiene una cuantizacion post-entrenamiento del modelo Nanbeige4.3-33B. La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: solo indica la etiqueta `llama`, que el modelo tiene 33B de parametros y que la relaciones de pesos es `quantized` respecto al checkpoint `Nanbeige/Nanbeige4.3-33B`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

La innovacion tecnica documentada esta en el proceso de cuantizacion de Xylolabs: se emplea un esquema mixto que asigna 4, 6 u 8 bits segun la sensibilidad de cada tensor, con cinetica de tipo OBS (Optimal Brain Surgeon), grupos de cuantizacion de 64 elementos y normas, escalas y sesgos mantenidos en BF16. El autor publica tambien una variante de 8 bits para usuarios con mas memoria.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: no se detalla en la model card; depende del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles en la model card.
- Ejecucion local via MLX en Apple Silicon con `mlx_lm`.

## Casos de uso
- Inferencia local en Mac: ejecutar un modelo de 33B en un MacBook Pro de 36 GB o superior usando `mlx_lm.generate`, sin depender de GPU externas ni de la nube.
- Prototipado offline en portatil: desarrollar y probar prompts con contexto de hasta 32K en entornos sin conexion o con requisitos de privacidad de datos.
- Asistentes conversacionales locales: desplegar un chatbot multi-turno en Mac Studio/Mac mini con cuantizacion de 4 bits cuando la latencia o la memoria de GPU no son criticas.
- Evaluacion de calidad de cuantizacion: usar las metricas KL y top-1 contra BF16 en WikiText-2 como referencia para decidir entre la variante de 4 y la de 8 bits.
- Generacion de texto por lotes en equipos Apple: procesar documentos o respuestas con contexto de 32K en un Mac de 64-128 GB.
- Investigacion de tecnicas de cuantizacion: el esquema mixto OBS 4/6/8 bits con g=64 y BF16 puede servir como referencia reproducible para estudios de compresion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Variante | Tamano | WikiText-2 KL media | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 19,13 GB | 0,081926 | 88,49% | 0,060831 | 90,56% |
| Xylolabs MLX 8-bit | 35,19 GB | 0,008497 | 96,64% | 0,005817 | 97,31% |

## Requisitos de hardware
- VRAM equivalente: 19,13 GB de pesos en 4 bits; segun el autor, cabe en 36 GB de memoria unificada con 32K de contexto.
- Equipos recomendados por el autor: MacBook Pro 36 GB, MacBook Pro / Mac mini 48 GB, MacBook Pro / Mac Studio 64 GB, Mac Studio 128 GB, Mac Studio Ultra 256 GB. Todos con contexto de 32K.
- No es compatible con GPU consumer x86 (RTX 4090, etc.) en su formato nativo MLX; requeriria reprocesado a otro formato.
- Opciones de despliegue: `mlx_lm.generate` en Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Calidad de cuantizacion |
|---|---|---|---|---|---|
| Xylolabs Nanbeige4.3-33B-MLX-4bit | 33B | 32K | MLX safetensors 4-bit (4/6/8 mixto) | Apache 2.0 | KL 0,081926 / top-1 88,49% (WikiText-2) |
| Xylolabs Nanbeige4.3-33B-MLX-8bit | 33B | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,008497 / top-1 96,64% (WikiText-2) |
| Nanbeige/Nanbeige4.3-33B (base, BF16) | 33B | no disponible | safetensors | no disponible en esta ficha | referencia |

No se dispone de otros modelos comparables de 33B en formato MLX en la informacion proporcionada.

## Limitaciones y advertencias
- Degradacion de calidad respecto a BF16: 88,49% de concordancia top-1 y KL de 0,082 en WikiText-2; para tareas sensibles considere la variante de 8 bits.
- El modelo base no tiene ficha tecnica completa en esta informacion: se desconocen idiomas, datos de entrenamiento, sesgos y alineacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Contexto limitado a 32K segun la tabla del autor; no se documenta el efecto de secuencias mas largas.
- Restriccion de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable directamente a CUDA.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de avisos; no se documentan restricciones adicionales.
- El recuento de parametros (33B) no esta verificado en la model card; no debe usarse para derivar requisitos de memoria distintos de los publicados.
- En produccion, verifique la compatibilidad de versiones de `mlx` y `mlx-lm` antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
