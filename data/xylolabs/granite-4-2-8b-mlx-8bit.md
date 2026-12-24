# Xylolabs/granite-4.2-8b-MLX-8bit

## Resumen

`Xylolabs/granite-4.2-8b-MLX-8bit` es una cuantizacion de 8 bits en formato MLX del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer de 8.000 millones de parametros orientado a generacion de texto, conversacion y tareas de razonamiento y codigo, bajo licencia Apache 2.0.

La relevancia de esta variante es practica: permite ejecutar el modelo en Macs con memoria unificada de 16 GB en adelante mediante `ml-explore/mlx-lm`, con una perdida de fidelidad muy baja respecto a la referencia en BF16. Segun la model card, la cuantizacion 8-bit (afin, grupo 64, normas/escalas/sesgos en BF16) alcanza una divergencia KL media de 0,009481 y un 97,12 % de acuerdo top-1 en WikiText-2 frente al modelo BF16.

El repositorio ocupa 9,3 GB y se distribuye en safetensors con la libreria `mlx`. Existe tambien una variante de 4 bits del mismo autor (`Xylolabs/granite-4.2-8b-MLX-4bit`) de 6,55 GB, pensada para equipos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-8b`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.000 millones (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 32K tokens en equipos con 24 GB o mas de memoria unificada; 8K en equipos de 16 GB |
| Tipos de cuantizacion | 8-bit afin, grupo 64, normas/escalas/sesgos en BF16 (variante 4-bit OBS disponible por separado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El modelo base es `ibm-granite/granite-4.2-8b`, un transformer denso de 8.000 millones de parametros de la familia Granite de IBM, orientado a generacion de texto y conversacion. La model card de esta variante no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion: pesos en 8 bits con esquema afin de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar precision. Frente a la referencia BF16, la model card reporta una divergencia KL media de 0,009481 y un 97,12 % de acuerdo top-1 en WikiText-2, y 0,004258 y 97,50 % respectivamente en prosa reservada (held-out). La variante 4-bit OBS del mismo autor obtiene 0,081666 y 90,02 % en WikiText-2, lo que cuantifica la perdida adicional de calidad al bajar a 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas de lenguaje natural, segun la orientacion del modelo base Granite.
- Generacion y asistencia en codigo: capacidad esperable del modelo base, aunque no se detalla en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es solo de texto.

## Casos de uso

- Asistente local en Mac: ejecucion de un modelo de 8B en un MacBook Air o Mac mini de 16 GB con `mlx_lm.generate`, util para prototipos y uso personal sin conexion a la nube.
- Generacion de texto y resumenes en documentos de hasta 32K tokens en equipos de 24 GB o mas, aprovechando la ventana de contexto extendida.
- Chat multi-turno integrado en aplicaciones de escritorio para macOS, usando la libreria `mlx-lm` como backend de inferencia nativo en Apple Silicon.
- Evaluacion comparativa de cuantizaciones: el par 8-bit/4-bit del mismo autor permite medir el compromiso entre 9,34 GB y 6,55 GB de huella en disco y la calidad resultante (KL y top-1) sobre tareas propias.
- Procesamiento por lotes de texto en local para pipelines de analisis o clasificacion, donde la licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.
- Desarrollo y depuracion de aplicaciones de IA en entornos sin GPU NVIDIA, usando Apple Silicon como plataforma de inferencia con un modelo de calidad cercana a BF16.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,34 GB | 0,009481 | 97,12 % | 0,004258 | 97,50 % |
| Xylolabs MLX 4-bit (OBS) | 6,55 GB | 0,081666 | 90,02 % | 0,044837 | 91,72 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada por el autor (tabla de la model card):
  - 16 GB (MacBook Air / Mac mini): cabe la variante 8-bit con contexto de 8K.
  - 24 GB, 36 GB, 48 GB, 64 GB, 128 GB y 256 GB (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra): cabe la variante 8-bit con contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada; no se mencionan GPU NVIDIA en la informacion proporcionada.
- Cabe en GPU consumer: si, en equipos Apple Silicon desde 16 GB de memoria unificada.
- Opciones de despliegue: `ml-explore/mlx-lm` (comando `mlx_lm.generate --model Xylolabs/granite-4.2-8b-MLX-8bit --prompt "Hello"`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-8bit | 8B (base) | 8K-32K segun memoria | MLX 8-bit, 9,34 GB | Apache 2.0 | Fidelidad 97,12 % top-1 en WikiText-2 |
| Xylolabs/granite-4.2-8b-MLX-4bit (OBS) | 8B (base) | No disponible | MLX 4-bit, 6,55 GB | Apache 2.0 | Fidelidad 90,02 % top-1 en WikiText-2; menos memoria |
| ibm-granite/granite-4.2-8b (BF16) | 8B | No disponible en la informacion proporcionada | BF16 | Apache 2.0 | Referencia de calidad; mayor huella de memoria |

No se dispone de datos de modelos comparables de otros autores (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion de 8 bits, existe una perdida pequena pero medible de fidelidad frente al BF16 (KL 0,009481 y 97,12 % top-1 en WikiText-2); en tareas sensibles a precision conviene validar frente al modelo base.
- La cuantizacion esta disenada para MLX en Apple Silicon; no es directamente utilizable en ecosistemas CUDA ni con herramientas como vLLM o llama.cpp sin conversion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los del modelo base Granite.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplican las advertencias habituales de modelos de lenguaje de 8B.
- Idiomas soportados: no informados, por lo que no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el; el tamano real del repositorio es de 9,3 GB.
- Uso en produccion: el modelo tiene un numero bajo de descargas (274) y ningun "like", lo que sugiere poca validacion comunitaria de esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-8bit/
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
