# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit es una cuantizacion de 4 bits para Apple Silicon (formato MLX) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, desarrollado originalmente por NVIDIA y cuantizado por Xylolabs. El modelo base pertenece a la familia Nemotron 3 de NVIDIA, una arquitectura hibrida denominada `nemotron_h` con un total de 31.577.935.872 parametros (aproximadamente 31,6 mil millones) y un regimen de activacion de tipo Mixture of Experts (la nomenclatura A3B sugiere unos 3 mil millones de parametros activos por token, aunque la model card no lo confirma explicitamente).

El objetivo de esta publicacion es hacer viable la inferencia del modelo en hardware de Apple con memoria unificada, comprimiendo los pesos de BF16 a un esquema mixto de 4, 6 y 8 bits con calibracion Hessian OBS. El resultado ocupa 18,87 GB en disco (frente a los 33,56 GB de la variante de 8 bits del mismo autor), lo que permite ejecutarlo en equipos con 36 GB de memoria unificada manteniendo una ventana de contexto de 32K.

Es relevante porque demuestra un flujo de cuantizacion de calidad medida: el autor publica divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite evaluar la perdida de fidelidad de forma objetiva en lugar de confiar solo en el tamano del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, segun tag de Hugging Face; detalles no disponibles) |
| Parametros totales | 31.577.935.872 (31,6 B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 B, sin confirmacion en la model card) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | MLX 4-bit OBS mixta: pesos en 4/6/8 bits, affine con group size 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base NVIDIA; terminos concretos no disponibles) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 18,9 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (revision `bf77c317`) |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base. El tag `nemotron_h` indica que se trata de una arquitectura hibrida de la familia Nemotron 3 de NVIDIA, con 31,6 mil millones de parametros totales y un esquema de activacion tipo MoE segun la convencion de nombres A3B. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, tipo de atencion ni composicion del dataset de entrenamiento en la informacion proporcionada.

El trabajo tecnico de esta publicacion es la cuantizacion. Xylolabs aplica un esquema de cuantizacion post-entrenamiento con calibracion Hessian OBS (Optimal Brain Surgeon), asignando precision mixta: la mayoria de pesos a 4 bits, con capas seleccionadas promovidas a 6 y 8 bits para preservar calidad. Las normas, escalas y sesgos se mantienen en BF16. El autor publica una evaluacion de fidelidad frente al modelo BF16 de referencia, lo que constituye la innovacion principal de esta ficha: una cuantizacion acompanada de metricas de divergencia medibles.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron 3, no documentadas en esta model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta cumplimentado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local en Apple Silicon mediante MLX, con ventana de contexto de 32K.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: el modelo se ejecuta con `mlx_lm.generate` en equipos de 36 GB o mas, permitiendo un asistente de codigo y conversacion sin conexion a servicios en la nube y con contexto de 32K para pegar varios ficheros.
- Procesamiento de documentos largos en portatil: con 32K de contexto y 18,87 GB de pesos, cabe procesar informes, contratos o articulos completos en un MacBook Pro de 48 GB, resumiendo o extrayendo informacion sin salir del equipo.
- Prototipado de agentes conversacionales: la ventana de 32K y el pipeline conversacional permiten mantener historiales largos en pruebas de concepto de chatbots antes de migrar a despliegue en servidor.
- Evaluacion de calidad de cuantizaciones: las metricas KL y top-1 publicadas permiten usar esta variante como referencia para comparar otros esquemas de cuantizacion sobre el mismo modelo base.
- Investigacion con requisitos de privacidad: al ejecutarse integramente en hardware local con MLX, es adecuado para experimentos con datos sensibles que no pueden enviarse a APIs externas.
- Generacion de texto por lotes en estaciones de trabajo Mac Studio: con 64-256 GB de memoria unificada se puede mantener el modelo cargado de forma persistente y procesar colas de generacion sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 33,56 GB | 0,016924 | 95,45% | 0,008020 | 96,11% |
| MLX 4-bit OBS (mixta 4/6/8, g=64, BF16) | 18,87 GB | 0,029054 | 93,01% | 0,030982 | 92,62% |

La variante de 4 bits reduce el tamano un 43,8% respecto a la de 8 bits, con un acuerdo top-1 de 93,01% en WikiText-2 y 92,62% en prosa reservada.

## Requisitos de hardware

- Memoria unificada minima: 36 GB (MacBook Pro) para cargar los 18,87 GB de pesos con contexto de 32K.
- Equipos validados por el autor: MacBook Pro y Mac mini con 48 GB, MacBook Pro y Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX esta disenado para Apple Silicon y no se ejecuta de forma nativa en CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 36 GB o superior; no en GPUs NVIDIA de consumo por incompatibilidad de formato.
- Despliegue: `mlx_lm` (comando `mlx_lm.generate`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas para este formato segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit | 31,6 B | 32K | MLX 4-bit mixto | other | Hugging Face |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | 31,6 B | 32K | MLX 8-bit | other | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,6 B | no disponible | safetensors BF16 | other | Hugging Face |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada. Frente a la variante de 8 bits del mismo autor, la de 4 bits ocupa un 43,8% menos de disco y pierde aproximadamente 2,4 puntos de acuerdo top-1 en WikiText-2.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros runtimes sin reconversion.
- La cuantizacion de 4 bits introduce degradacion medible: KL de 0,029 frente a 0,017 de la variante de 8 bits, y top-1 de 93,01% frente a 95,45% en WikiText-2. En tareas sensibles a la precision (codigo, matematicas) el impacto puede ser mayor que en texto general.
- La licencia es "other" y hereda los terminos del modelo base NVIDIA; no se detallan en la model card las restricciones de uso comercial, por lo que deben consultarse en el repositorio original antes de un despliegue en produccion.
- No se documentan idiomas soportados; el rendimiento en castellano no esta verificado.
- No hay informacion sobre sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La ventana de contexto de 32K es la declarada por el autor para esta cuantizacion; no se confirma si coincide con el maximo del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio del autor con assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
