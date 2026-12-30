# Xylolabs/Muse-Glimmer-30B-MLX-8bit

## Resumen

Muse-Glimmer-30B-MLX-8bit es la cuantizacion en 8 bits para Apple Silicon MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por Xylolabs. Su objetivo es ofrecer una version del modelo original que pueda ejecutarse localmente en equipos Mac con memoria unificada (48 GB o superior), manteniendo una fidelidad muy alta frente a la referencia en BF16.

El modelo esta formateado para la libreria mlx-lm y trabaja en tareas de generacion de texto y conversacion. Segun los datos del autor, con la cuantizacion 8-bit afin (grupo de 64, normas/escalas/sesgos en BF16) se consigue una divergencia KL media de 0.00115 sobre WikiText-2 y un 98.63 % de acuerdo top-1 con el modelo BF16, unos valores muy proximos al modelo sin cuantizar. El repositorio ocupa 29.6 GB.

Es relevante porque permite desplegar un modelo de 30B en hardware de consumo de Apple sin renunciar apenas a precision, y porque el autor publica tambien una variante 4-bit (16.07 GB) para equipos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto basado en transformer; dato no publicado en la informacion disponible) |
| Parametros totales | 30B (segun la denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (contexto indicado en la tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 (g=64), normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, mlx-lm) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. El modelo base es meta-models/Muse-Glimmer-30B (revision 1297fd7d). La variante publicada por Xylolabs aplica cuantizacion MLX a 8 bits con bloque de grupo 64 (8-bit affine g=64), manteniendo las normas, escalas y sesgos en BF16. No se dispone de datos sobre tipo de atencion, atencion lineal, decodificacion especulativa, numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO; todo ello se marca como no disponible.

Los datos de fidelidad publicados muestran que la cuantizacion 8-bit mantiene una divergencia KL de 0.00115 en WikiText-2 y 0.00116 en prosa reservada, con un acuerdo top-1 del 98.63 % y 98.68 % respectivamente respecto a BF16. Existe tambien una variante 4-bit OBS (16.07 GB) con KL de 0.01938 en WikiText-2 y top-1 del 94.56 %, lo que permite comparar la perdida de precision a distintos niveles de compresion.

## Capacidades

- Generacion de texto y conversacion en el formato del pipeline text-generation.
- Ejecucion local en Apple Silicon mediante la libreria mlx-lm.
- Integracion con agentes de programacion a traves de prompts que indican ejecutar el modelo en mlx-lm (segun la model card).
- Cuantizacion de 8 bits reducida que conserva alta fidelidad frente a BF16 (KL 0.00115 y top-1 98.63 % en WikiText-2).
- Despliegue con contexto de 32K segun la tabla de hardware del autor.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento adicional; no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K de contexto en equipos con 48 GB de memoria unificada, sin enviar datos a la nube.
- Analisis de documentos extensos: con la ventana de 32K se pueden resumir, clasificar o extraer informacion de informes y transcripciones largas en local.
- Prototipado de aplicaciones de IA en Apple Silicon: los desarrolladores pueden integrar mlx-lm en programas nativos de Mac para validar productos sin dependencia de servidores.
- Automatizacion de tareas de texto: generacion de borradores, reescritura y clasificacion de contenido en flujos internos donde la privacidad es critica.
- Evaluacion de cuantizaciones: la ficha y la variante 4-bit permiten comparar KL y top-1 frente a BF16 para decidir el nivel de compresion adecuado en produccion.
- Uso por agentes de programacion: el autor ofrece un prompt para que un agente ejecute el modelo a traves de mlx-lm, lo que facilita tareas de asistencia de codigo en el entorno local.
- Investigacion sobre eficiencia: dados los datos de fidelidad publicados, el modelo sirve como referencia para estudiar el impacto de la cuantizacion 8-bit con grupo 64.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden a fidelidad de cuantizacion frente a BF16. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 29.60 GB | 16.07 GB |
| WikiText-2 KL | 0.00115 | 0.01938 |
| WikiText-2 top-1 | 98.63 % | 94.56 % |
| Held-out KL | 0.00116 | 0.01977 |
| Held-out top-1 | 98.68 % | 94.45 % |

## Requisitos de hardware

- Memoria unificada: la model card indica 48 GB (MacBook Pro/Mac mini), 64 GB (MacBook Pro/Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), en todos los casos con contexto de 32K.
- El repositorio mide 29.6 GB, por lo que la 8-bit necesita al menos 48 GB de memoria unificada segun el autor.
- Despliegue: libreria mlx y mlx-lm; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano | Fidelidad frente a BF16 |
|---|---:|---:|---|---|---:|---|
| Xylolabs Muse-Glimmer-30B-MLX-8bit | 30B (sin verificar) | 32K | MLX 8-bit | Apache 2.0 | 29.60 GB | KL 0.00115 (WikiText-2), top-1 98.63 % |
| Xylolabs Muse-Glimmer-30B-MLX-4bit | 30B (sin verificar) | no disponible | MLX 4-bit OBS | Apache 2.0 | 16.07 GB | KL 0.01938 (WikiText-2), top-1 94.56 % |
| meta-models/Muse-Glimmer-30B (BF16) | 30B (sin verificar) | no disponible | safetensors (BF16) | Apache 2.0 | no disponible | referencia |

Solo se dispone de modelos de la misma familia; no hay datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo.
- La cuantizacion 8-bit mantiene alta fidelidad (KL 0.00115), pero existe una perdida no nula frente a BF16.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion.
- En la model card se usa la palabra "Slowstart" para la seccion de inicio rapido; es una nota menor del autor, no un termino tecnico del modelo.
- No se especifica comportamiento con tool calling, agentes multi-paso, vision ni modo de razonamiento; deben considerarse no disponibles hasta verificacion.
- Limitacion adicional: el despliegue esta orientado a Apple Silicon (MLX); no se documentan opciones para GPU NVIDIA u otros backends.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
