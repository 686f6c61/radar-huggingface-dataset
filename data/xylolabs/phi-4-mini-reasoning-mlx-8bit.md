# Xylolabs/Phi-4-mini-reasoning-MLX-8bit

## Resumen

Phi-4-mini-reasoning-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un modelo de razonamiento de la familia Phi-4-mini de Microsoft, disenado para tareas de razonamiento de varios pasos, matematicas y generacion de texto con modo de pensamiento (etiquetas think).

La cuantizacion emplea cuantizacion afina de 8 bits con grupo de 64 (g=64), manteniendo normas, escalas y sesgos en BF16, y ocupa 4,08 GB en disco. La model card reporta una divergencia KL media de 0,051924 y una coincidencia top-1 del 90,54 % frente a la referencia BF16 en WikiText-2, lo que la situa como una opcion de alta fidelidad para Macs con memoria unificada de 16 GB o superior.

Es relevante porque permite ejecutar un modelo de razonamiento de la familia Phi-4-mini en portatiles y equipos de sobremesa Apple Silicon sin depender de GPUs discretas ni de servicios en la nube, con una perdida de precision medida y documentada respecto al modelo original. El repositorio tiene 293 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia phi3, segun tags; detalles del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afina con grupo 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 4,1 GB (pesos cuantizados: 4,08 GB) |
| Libreria | mlx (mlx-lm) |
| Modelo base | microsoft/Phi-4-mini-reasoning (revision 0e3b1e2d) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Phi-4-mini-reasoning de Microsoft, etiquetado con la arquitectura phi3. No se dispone en la informacion proporcionada de detalles sobre el numero de parametros del modelo base, la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion: cuantizacion afina de 8 bits con grupo de 64, manteniendo en BF16 las normas, escalas y sesgos. La model card reporta las siguientes metricas de fidelidad frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afina g=64, BF16 normas/escalas/sesgos) | 4,08 GB | 0,051924 | 90,54 % | 0,052383 | 89,23 % |

Se publica junto con una variante de 4 bits (Xylolabs/Phi-4-mini-reasoning-MLX-4bit), aunque en la informacion proporcionada solo se detallan las metricas de la variante de 8 bits.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de varios pasos con modo de pensamiento (etiquetas think), caracteristico del modelo base Phi-4-mini-reasoning.
- Resolucion de problemas matematicos y tareas de razonamiento logico, segun la orientacion del modelo base.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio no esta informado).
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en portatil: ejecutar el modelo con mlx_lm.generate en un MacBook Air de 16 GB para resolver problemas paso a paso con modo de pensamiento, aprovechando el contexto de 32K para incluir enunciados largos y contexto de ejercicios previos.
- Prototipado de agentes de razonamiento en local: usar el modelo como motor de cadena de pensamiento para tareas de planificacion y descomposicion de problemas durante el desarrollo en Apple Silicon, sin coste de API ni envio de datos a terceros.
- Generacion de texto conversacional en aplicaciones de escritorio para macOS: integrar el modelo via mlx-lm en una app nativa para asistencia de escritura y preguntas-respuestas, aprovechando la licencia MIT para distribucion comercial.
- Evaluacion comparativa de cuantizaciones: usar la variante de 8 bits como referencia de alta fidelidad (KL 0,051924, top-1 90,54 % en WikiText-2) frente a la de 4 bits para decidir el equilibrio precision/memoria en un despliegue.
- Procesamiento de documentos largos en local: con 32K de contexto, resumir o razonar sobre informes tecnicos y contratos en un flujo offline para entornos con requisitos de privacidad (despachos, investigacion).
- Educacion y tutoria offline: desplegar el modelo en aulas o equipos sin conexion para asistencia en ejercicios de matematicas y logica, con coste de infraestructura nulo una vez instalado.
- Pipelines de investigacion reproducibles: fijar la cuantizacion 8-bit con metricas de fidelidad documentadas para experimentos que requieran ejecucion local determinista en hardware Apple.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL y coincidencia top-1 en WikiText-2 y prosa held-out), recogidas en la tabla de la seccion de arquitectura. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 4,08 GB; la model card indica que cabe en Macs con 16 GB de memoria unificada o superior con contexto de 32K.
- Hardware compatible: exclusivamente Apple Silicon (MLX); no es ejecutable con CUDA en GPUs NVIDIA directamente.
- Equipos recomendados segun la model card: MacBook Air / Mac mini (16 GB), MacBook Pro / Mac mini (24 GB), MacBook Pro (36 GB), MacBook Pro / Mac mini (48 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB), todos con contexto de 32K.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), con guia en el Model Zoo de Xylolabs. No aplica vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | no disponible (cuantizado 8-bit, 4,08 GB) | 32K | MLX safetensors | MIT | Hugging Face (293 descargas) |
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | no disponible (cuantizado 4-bit) | no disponible | MLX safetensors | no disponible | Hugging Face |
| microsoft/Phi-4-mini-reasoning | no disponible en la informacion proporcionada | no disponible | safetensors (BF16) | no disponible | Hugging Face |

Frente a la variante de 4 bits del mismo autor, la de 8 bits sacrifica tamano (4,08 GB) a cambio de mayor fidelidad; frente al modelo base BF16, ofrece un peso mucho menor para ejecucion local en Apple Silicon a costa de una divergencia KL media de 0,052 y una coincidencia top-1 del 89-90 %.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon mediante MLX; no es directamente utilizable en entornos CUDA o con herramientas como vLLM o llama.cpp.
- La cuantizacion introduce perdida de precision: coincidencia top-1 del 90,54 % en WikiText-2 y 89,23 % en held-out respecto a BF16; no es equivalente al modelo original en tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se han publicado evaluaciones de veracidad en la informacion disponible.
- Idiomas soportados no informados en el repositorio; no asumir cobertura multilingue sin validacion.
- No se han publicado benchmarks de tareas (matematicas, codigo, razonamiento) del modelo base ni de la cuantizacion en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- Licencia MIT declarada en el repositorio; verificar los terminos del modelo base de Microsoft antes de uso comercial en produccion.
- El autor del modelo es Xylolabs, tercero respecto a Microsoft; la responsabilidad de la cuantizacion y sus metricas recae en el publicador del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 4 bits: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Guia en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
