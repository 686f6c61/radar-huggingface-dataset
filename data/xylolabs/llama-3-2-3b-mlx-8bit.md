# Xylolabs/Llama-3.2-3B-MLX-8bit

## Resumen

Llama-3.2-3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base meta-llama/Llama-3.2-3B, publicada por Xylolabs. Se distribuye como un repositorio de 3,4 GB en safetensors, orientado a inferencia en Apple Silicon mediante la libreria mlx-lm. El modelo conserva la tarea de generacion de texto del original y su ventana de contexto declarada de 32K tokens.

La relevancia de esta ficha radica en que la cuantizacion de 8 bits con cuantizacion afín de grupo 64 y normas, escalas y sesgos en BF16 mantiene una divergencia KL media de 0,001035 y una coincidencia top-1 del 97,68 % frente a la referencia BF16 en WikiText-2. Es decir, se acerca mucho al modelo sin cuantizar con un coste de memoria sensiblemente menor, lo que permite ejecutarlo en equipos Apple con 16 GB de memoria unificada.

Xylolabs publica ademas una variante de 4 bits (OBS) de 1,85 GB, con peor fidelidad (KL 0,0359, top-1 90,18 %), pensada para equipos con menos memoria. La ficha describe la variante de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado a 8 bits en MLX |
| Parametros totales | 3,2 mil millones (modelo base Llama-3.2-3B); no se verifica el recuento del repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Tamano del repo | 3,4 GB |
| Modelo base | meta-llama/Llama-3.2-3B (revision 13afe512) |

## Arquitectura y entrenamiento

El modelo es una conversion a MLX y cuantizacion a 8 bits del Llama-3.2-3B original de Meta. La arquitectura subyacente es un transformer decoder-only con atencion causal y RoPE, propio de la familia Llama 3.2; el proceso de cuantizacion aplica cuantizacion afín de 8 bits con tamano de grupo 64 y mantiene normas, escalas y sesgos en BF16 para reducir la perdida de precision. No se ha realizado entrenamiento adicional ni ajuste fino: se trata de una conversion de pesos.

La model card no detalla el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base de Meta y no se reproducen aqui. La innovacion tecnica destacable es la propia cuantizacion: la variante de 8 bits mantiene una divergencia KL de 0,001035 y un 97,68 % de coincidencia top-1 frente a BF16 en WikiText-2, y 0,001092 / 97,64 % en prosa reservada, lo que la hace practicamente indistinguible del modelo sin cuantizar en tareas de generacion.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (no se detalla la lista en la informacion disponible).
- Razonamiento y respuesta a instrucciones heredados de Llama-3.2-3B.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling / function calling segun el modelo base (no confirmado en la model card).
- Capacidades de agente y razonamiento multi-paso limitadas por el tamano de 3B.
- Ventana de contexto de 32K tokens para conversaciones largas y documentos extensos.
- Ejecucion local en Apple Silicon mediante mlx-lm, sin dependencia de GPU NVIDIA.
- No incluye vision, audio ni modo thinking.

## Casos de uso

- Asistente local en Mac: ejecutar un chatbot privado en un MacBook Air de 16 GB con mlx_lm.generate, aprovechando que el modelo cabe en memoria unificada y no requiere conexion a la nube.
- Generacion de codigo en el editor: integrar el modelo en un plugin local para autocompletado y explicacion de fragmentos, con latencia baja al residir en la misma maquina.
- Resumen de documentos largos: usar la ventana de 32K tokens para resumir informes, articulos o transcripciones sin trocear en exceso.
- Prototipado de aplicaciones de texto: servir el modelo con mlx-lm en un endpoint local para pruebas de prompts y evaluacion de flujos antes de pasar a modelos mayores.
- Clasificacion y extraccion de informacion: procesar lotes de textos para etiquetado, extraccion de entidades o generacion de respuestas estructuradas en pipelines offline.
- Educacion y experimentacion: estudiar el efecto de la cuantizacion comparando esta variante de 8 bits con la de 4 bits y con BF16 usando las metricas KL y top-1 publicadas.
- Generacion de contenido en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, adecuado para borradores internos o documentacion confidencial.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,41 GB | 0,001035 | 97,68 % | 0,001092 | 97,64 % |
| Xylolabs MLX 4-bit (OBS) | 1,85 GB | 0,035929 | 90,18 % | 0,036630 | 88,92 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 3,4 GB; con 8 bits y contexto de 32K se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en MacBook Air, MacBook Pro, Mac mini, Mac Studio). No esta pensado para GPU NVIDIA; requeriria conversion a otro formato.
- Cabe en consumer: si, en Mac con 16 GB o mas; la model card lista equipos desde 16 GB hasta 256 GB, todos con contexto de 32K.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Llama-3.2-3B-MLX-8bit`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3B | 32K | MLX safetensors | Llama 3.2 | KL 0,001035, top-1 97,68 % |
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3B | 32K | MLX safetensors | Llama 3.2 | 1,85 GB, KL 0,0359, top-1 90,18 % |
| meta-llama/Llama-3.2-3B | 3B | 128K (segun modelo base) | safetensors BF16 | Llama 3.2 | Referencia sin cuantizar, mayor memoria |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Llama-3.2-3B; no se documentan analisis especificos en la model card.
- Alucinacion: riesgo propio de un modelo de 3B; la cuantizacion de 8 bits introduce una divergencia minima (KL 0,001) pero no elimina el riesgo.
- Contexto: la model card declara 32K tokens para esta variante, inferior al contexto del modelo base original.
- Idiomas: la lista de idiomas soportados no esta disponible en la informacion proporcionada.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial esta sujeto a los terminos de dicha licencia y a la politica de uso aceptable.
- Formato: al ser MLX, solo es directamente ejecutable en Apple Silicon; usarlo en otros entornos requiere conversion.
- Produccion: no se publican datos de latencia ni throughput, por lo que el dimensionamiento en produccion debe medirse localmente.
- El recuento de parametros del repo no esta verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/llama-3.2-3b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
