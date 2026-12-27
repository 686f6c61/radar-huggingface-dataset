# Xylolabs/Arete-27B-MLX-8bit

## Resumen
Arete-27B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo NousResearch/Arete-27B, realizada por Xylolabs para ejecucion en Apple Silicon mediante la libreria ml-explore/mlx-lm. El modelo resuelve el problema de desplegar un modelo de 27.000 millones de parametros en equipos Mac con memoria unificada de 48 a 256 GB, manteniendo una fidelidad casi identica a la referencia BF16: divergencia KL media de 0,001099 en WikiText-2 y 98,30 % de coincidencia top-1 frente al original, sobre un repositorio de 28,58 GB.

La cuantizacion emplea esquema affine de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16, lo que reduce errores de reconstruccion tipicos de cuantizaciones mas agresivas. Se publica bajo licencia Apache 2.0 y se acompania de una variante de 4 bits (OBS) de 15,49 GB. Su relevancia actual reside en ofrecer una opcion local, privada y sin GPU dedicada para modelos de razonamiento y generacion de texto de la familia Qwen3.5, con ventana de contexto practica de 32K segun la tabla de hardware del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (no disponible el detalle de capas y atencion) |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun tabla de hardware del autor; no confirmado en la model card para el base) |
| Tipos de cuantizacion | 8 bits affine, grupo de 64, normas, escalas y sesgos en BF16; existe variante herman_s 4 bits (OBS) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors (repositorio de 28,58 GB) |

## Arquitectura y entrenamiento
Este repositorio no contiene un entrenamiento propio: es una cuantizacion post-entrenamiento del modelo NousResearch/Arete-27B (commit `108f0afb`), etiquetado en Hugging Face como Qwen3.5. La model card no detalla el numero de capas, la atencion utilizada, el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base; toda esa informacion debe consultarse en la ficha de NousResearch/Arete-27B, que no se ha incluido en la busqueda.

La innovacion tecnica destacable es el procedimiento de cuantizacion de Xylolabs: pesos en 8 bits con cuantizacion affine de grupo 64, manteniendo normas, escalas y sesgos en BF16 para reducir la degradacion. El autor reporta metricas de fidelidad frente a la referencia BF16, aunque no describe el algoritmo exacto ni el conjunto de calibracion en esta model card.

## Capacidades
- Generacion de texto y conversacion multi-turno en tareas generales (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de problemas heredados del modelo base Qwen3.5, sin detalles publicados sobre modo thinking ni etiquetas think en esta ficha.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, no verificada con benchmarks en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni vision en esta model card; debe consultarse la ficha del modelo base.
- No se documenta capacidad de agentes ni razonamiento multi-paso especifica; es una capacidad atribuible al base, no confirmada aqui.
- Idiomas: no disponible en la model card.
- Ejecucion nativa en Apple Silicon con ml-explore/mlx-lm, incluido un prompt de arranque pensado para agentes de programacion.

## Casos de uso
- Asistente conversacional local en Mac: mediante `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro con 48 GB o mas, con ventana practica de 32K, permitiendo conversaciones multi-turno sin enviar datos a servicios en la nube.
- Generacion de codigo en el portatil del desarrollador: integrando el modelo en un flujo tipo agente de programacion con el prompt de arranque de la model card y el servidor local compatible con API de MLX.
- Resumen y analisis de documentos largos: la ventana de 32K permite procesar contratos, informes tecnicos o articulos completos en una sola pasada, con latencia limitada por el ancho de banda de memoria unificada.
- Prototipado de aplicaciones de IA sin GPU: investigadores que validan prompts y estrategias antes de pasar a un despliegue en servidor pueden usar este repositorio como referencia de calidad cercana a BF16.
- Redaccion asistida y generacion de contenido en oficina: un Mac mini de 48 GB puede atender peticiones de redaccion tecnica y documentacion con coste marginal bajo y privacidad total.
- Evaluacion comparativa de cuantizaciones: el par 8-bit y 4-bit de Xylolabs facilita reproducir estudios de degradacion (KL y coincidencia top-1) para decidir que cuantizacion desplegar segun la memoria disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001099 | 98,30 % | 0,001382 | 98,72 % |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,019636 | 93,39 % | 0,034444 | 93,48 % |

## Requisitos de hardware
- Memoria unificada de 48 GB (MacBook Pro o Mac mini): cabe con contexto de 32K, segun la tabla del autor.
- Equipos de 64 GB (MacBook Pro o Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra): soportados con 32K de contexto.
- No esta disenado para GPUs NVIDIA: el formato MLX no se ejecuta con llama.cpp, vLLM ni TGI; el despliegue es exclusivamente mediante ml-explore/mlx-lm (CLI `mlx_lm.generate` o servidor `mlx_lm.server`) en Apple Silicon.
- Alternativa de menor huella: la variante 4-bit de 15,49 GB reduce el requisito de memoria unificada, con peor fidelidad (top-1 de 93,39 % frente a 98,30 %).
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo en la model card ni en la informacion de la busqueda.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Contexto | Fidelidad | Licencia |
|---|---|---:|---:|---:|---|---|
| Xylolabs/Arete-27B-MLX-8bit | 27B | 8 bits MLX | 28,58 GB | 32K | KL 0,0011 / top-1 98,30 % | Apache 2.0 |
| Xylolabs/Arete-27B-MLX-4bit | 27B | 4 bits OBS MLX | 15,49 GB | no disponible | KL 0,0196 / top-1 93,39 % | Apache 2.0 |
| NousResearch/Arete-27B | 27B | BF16 | no disponible | no disponible | referencia | Apache 2.0 |

No se dispone de datos de benchmarks estandar para comparar frente a otros modelos de 27B como Gemma o Qwen de tamano similar; los unicos rivales documentados en la informacion disponible son las otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias
- Dependencia exclusiva del ecosistema Apple Silicon y MLX: no es desplegable en GPUs NVIDIA ni mediante runtimes estandar como llama.cpp, vLLM o Ollama.
- La cuantizacion introduce divergencia frente a BF16 (KL de 0,001099 en WikiText-2); su impacto en tareas de razonamiento o codigo no se ha medido en la model card.
- Riesgo de alucinacion heredado del modelo base, no cuantificado en la informacion disponible; debe considerarse en uso en produccion.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento en castellano ni en idiomas distintos del ingles.
- Capacidades de tool calling, vision, audio y modo thinking no se detallan en esta ficha; verificar en la model card de NousResearch/Arete-27B antes de asumirlas.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse contra los terminos del modelo base.
- El aviso de Hugging Face advierte de que el recuento de parametros no esta verificado; el tamano efectivo de pesos se ha tomado del repositorio (28,58 GB), no de un conteo independiente.
- La ventana de 32K proviene de la tabla de hardware del autor, no de una especificacion confirmada del base.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante 4 bits: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/arete-27b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md dentro del repositorio: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit/blob/main/BENCHMARKS.md
