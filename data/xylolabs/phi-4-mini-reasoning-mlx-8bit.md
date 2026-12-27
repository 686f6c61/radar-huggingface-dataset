# Xylolabs/Phi-4-mini-reasoning-MLX-8bit

## Resumen

Phi-4-mini-reasoning-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-mini-reasoning, preparada por Xylolabs para su ejecucion con mlx-lm sobre Apple silicon. El modelo base es un transformer de la familia Phi-4 orientado a tareas de razonamiento, con una ventana de contexto de 32K tokens, y esta version conserva esa configuracion mientras reduce el peso de los pesos a 8 bits para encajar en memoria unificada de Mac.

La pieza resulta relevante para desarrolladores que trabajan en local con Apple silicon: permite ejecutar un modelo de razonamiento con 32K de contexto sin salir del ecosistema MLX, con una deriva medida frente al modelo en BF16 muy contenida (KL de 0,0519 en WikiText-2 y 0,0524 en texto reservado), frente a la degradacion notable de la variante de 4 bits (KL de 0,9416 y 0,6028 respectivamente).

El repositorio ocupa 4,1 GB y la model card indica que los pesos consumen 4,08 GB de memoria. No se declaran idiomas soportados en los metadatos y la licencia indicada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Phi-4 (tag phi3 en el repo), cuantizado en 8 bits con MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx, libreria mlx-lm) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento en 8 bits del modelo base microsoft/Phi-4-mini-reasoning, realizada con el ecosistema MLX de Apple para su uso con mlx-lm. La arquitectura subyacente es un transformer de la familia Phi-4, etiquetado en el repositorio con el tag phi3, con una ventana de contexto de 32K tokens. No se dispone de datos sobre el numero de parametros totales ni sobre la composicion del dataset de entrenamiento original en la informacion proporcionada.

La innovacion destacable de esta publicacion es la cuantizacion en si: el autor reporta metricas de fidelidad frente al modelo en BF16 sobre WikiText-2 y sobre texto reservado, con KL de 0,0519 y 0,0524 y acuerdo Top-1 del 90,5 % y 89,2 % respectivamente. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa en esta variante.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento: el modelo base esta especificamente entrenado para tareas de razonamiento; la model card no detalla el modo de pensamiento ni menciona etiquetas think.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: la model card incluye una seccion "Quickstart with agents" pensada para que un agente de codigo ejecute el modelo en mlx-lm, pero no se declara soporte nativo de function calling.
- Capacidades de vision o audio: no disponibles; el pipeline es exclusivamente de texto.
- Ejecucion local en Apple silicon mediante mlx-lm.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el modelo se carga con `mlx_lm.generate` y consume 4,08 GB de memoria, lo que permite ejecutar un modelo de razonamiento de 32K de contexto en equipos con memoria unificada de 16 GB o superior.
- Asistentes conversacionales offline: la ventana de 32K tokens permite mantener conversaciones multi-turno con historial extenso sin salir del dispositivo, util en entornos con requisitos de privacidad.
- Razonamiento paso a paso en cuadernos y prototipos: el modelo base esta orientado a tareas de razonamiento, por lo que encaja en experimentos de resolucion de problemas matematicos o logicos ejecutados localmente.
- Automatizacion de agentes de codigo: la model card documenta un flujo en el que un agente de codigo lanza el modelo en mlx-lm siguiendo instrucciones, adecuado para tareas de generacion de texto dentro de un pipeline de desarrollo.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y Top-1 publicadas permiten usar este build como referencia de calidad frente a la variante de 4 bits en estudios de compresion.
- Despliegue en portatiles para tareas de generacion de texto de baja latencia: al residir en memoria unificada y no requerir GPU dedicada, sirve para demos y herramientas internas en equipos Mac.
- Analisis de documentos largos: con 32K tokens de contexto puede procesar articulos, informes o transcripciones extensas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Build | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,55 | 0,9416 | 66,4 % | 0,6028 | 67,5 % |
| Xylolabs MLX 8-bit | 4,08 | 0,0519 | 90,5 % | 0,0524 | 89,2 % |

Un KL mas bajo indica mayor cercania al modelo en BF16; Top-1 mide el acuerdo en el token mas probable.

## Requisitos de hardware

- Memoria: 4,08 GB para los pesos en 8 bits, segun la model card; a ello hay que sumar el coste de la cache KV para contextos de hasta 32K tokens.
- Plataforma: exclusivamente Apple silicon (MLX); no es un formato GGUF ni se distribuye para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX no esta pensado para hardware NVIDIA.
- Cabe en equipos consumer Mac con memoria unificada de 16 GB o superior; el modelo base se etiqueta como "mini".
- Despliegue: mlx-lm (libreria declarada en el repo). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Rendimiento reportado | Licencia |
|---|---|---:|---:|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | 8-bit MLX | 4,08 GB | 32K | KL WikiText-2 0,0519; Top-1 90,5 % | MIT |
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | 4-bit MLX | 2,55 GB | 32K | KL WikiText-2 0,9416; Top-1 66,4 % | MIT |
| microsoft/Phi-4-mini-reasoning (BF16) | sin cuantizar | no disponible | 32K | referencia frente a la cual se mide el KL | MIT (segun el repo derivado) |

Otras alternativas de la misma categoria (modelos de razonamiento pequenos para ejecucion local) no se han detallado en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce una deriva medible frente al modelo en BF16 (KL de 0,0519 en WikiText-2), aunque mucho menor que la de la variante de 4 bits.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al ser un modelo orientado a razonamiento, conviene validar sus cadenas de razonamiento en produccion.
- Idiomas soportados no declarados: no hay garantia documentada de cobertura multilingue.
- La licencia MIT indicada aplica a este repositorio derivado; conviene verificar las condiciones del modelo base microsoft/Phi-4-mini-reasoning antes de uso comercial.
- Formato exclusivo para MLX: no es directamente desplegable en infraestructura CUDA ni en servidores Linux sin Apple silicon.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se declara soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- El uso de 32K tokens de contexto incrementa el consumo de memoria por la cache KV y no se han publicado cifras de latencia para ese regimen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-8bit/
- mlx-lm (GitHub): https://github.com/ml-explore/mlx-lm
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit/blob/main/BENCHMARKS.md
