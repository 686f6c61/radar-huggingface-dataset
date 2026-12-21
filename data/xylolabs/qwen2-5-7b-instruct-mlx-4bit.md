# Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, empaquetada en el formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer decoder-only de 7.000 millones de parametros, ajustado para instrucciones y conversacion, y esta cuantizado por Xylolabs mediante una combinacion mixta de 4, 6 y 8 bits con calibracion Hessian OBS (Optimal Brain Surgeon) y afinidad de grupo g=64, manteniendo normas, escalas y sesgos en BF16.

El resultado ocupa 4,39 GB en disco (el repositorio completo pesa 4,4 GB) frente a los 8,09 GB de la variante de 8 bits del mismo autor, lo que permite ejecutar el modelo en equipos Apple con 16 GB de memoria unificada y una ventana de contexto de 32K tokens. Es relevante para desarrolladores que quieran desplegar un modelo de 7B de calidad conversacional en local sobre macOS sin depender de GPUs NVIDIA ni de servicios en la nube.

La ficha se centra en la variante cuantizada; los datos de arquitectura y entrenamiento del modelo base Qwen2.5-7B-Instruct se indican cuando estan disponibles y se marcan como "no disponible" cuando la informacion proporcionada no los cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion MLX mixta 4/6/8 bits con calibracion Hessian OBS y afinidad de grupo g=64; normas, escalas y sesgos en BF16 |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct); recuento exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit) con calibracion OBS; existe una variante 8-bit del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parametros. La cuantizacion aplicada por Xylolabs no es uniforme: emplea una mezcla de precisiones de 4, 6 y 8 bits con calibracion Hessian OBS (Optimal Brain Surgeon), que selecciona que pesos se cuantizan a mayor precision en funcion de su impacto en la perdida, con afinidad de grupo g=64 y normas, escalas y sesgos mantenidos en BF16. El resultado es un checkpoint de 4,39 GB que segun la model card alcanza una divergencia KL media de 0,036836 y una coincidencia top-1 del 91,01% frente a la referencia BF16 en WikiText-2, y 0,023599 de KL con 92,93% de top-1 en prosa reservada.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo documenta el proceso de cuantizacion y evaluacion de la variante MLX, no el entrenamiento original de Qwen2.5-7B-Instruct.

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato instruct del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas heredados del modelo base (no se detallan capacidades especificas en la informacion proporcionada).
- Ejecucion local en Apple Silicon mediante la libreria mlx y mlx-lm.
- Ventana de contexto de 32K tokens segun la tabla de hardware de la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para esta variante.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Air o Mac mini con 16 GB de memoria unificada y mantener conversaciones de hasta 32K tokens de contexto, lo que permite usarlo como asistente personal sin conexion a servicios externos.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: al ocupar 4,39 GB y cargarse con la libreria mlx, es adecuado para iterar sobre prompts y flujos conversacionales en un portatil antes de pasar a un despliegue en servidor.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse integramente en local, permite procesar documentos o conversaciones sensibles sin enviar datos a la nube, con la licencia Apache-2.0 que facilita el uso comercial.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas de KL y top-1 frente a BF16, por lo que el checkpoint sirve como referencia para medir el impacto de la cuantizacion 4-bit frente a la variante 8-bit del mismo autor en tareas de generacion.
- Integracion en pipelines de generacion de texto por lotes en Mac Studio: con 64 GB o mas de memoria unificada y 32K de contexto, puede procesar lotes de prompts largos en un equipo de escritorio Apple.
- Educacion e investigacion sobre cuantizacion: el uso de calibracion Hessian OBS con precisiones mixtas y grupo g=64 lo convierte en un caso practico para estudiar tecnicas de compresion de modelos y su efecto en la fidelidad de la salida.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (divergencia KL media y coincidencia top-1) en WikiText-2 y en prosa reservada, comparando la variante 4-bit con la 8-bit del mismo autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, g=64, BF16) | 4,39 GB | 0,036836 | 91,01% | 0,023599 | 92,93% |
| Xylolabs MLX 8-bit | 8,09 GB | 0,0013906 | 97,76% | 0,0011029 | 98,23% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 4,39 GB; la model card indica que cabe en equipos Apple con 16 GB de memoria unificada y contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra), segun la tabla de hardware de la model card.
- Cabe en GPU consumer: si, en equipos Apple con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: mlx y mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

Tabla de hardware de la model card:

| Hardware | Memoria unificada | Modelo | Contexto |
|---|---:|---|---:|
| MacBook Air / Mac mini | 16 GB | Qwen2.5-7B-Instruct-MLX-4bit | 32K |
| MacBook Pro / Mac mini | 24 GB | Qwen2.5-7B-Instruct-MLX-4bit | 32K |
| MacBook Pro | 36 GB | Qwen2.5-7B-Instruct-MLX-4bit | 32K |
| MacBook Pro / Mac mini | 48 GB | Qwen2.5-7B-Instruct-MLX-4bit | 32K |
| MacBook Pro / Mac Studio | 64 GB | Qwen2.5-7B-Instruct-MLX-4bit | 32K |
| Mac Studio | 128 GB | Qwen2.5-7B-Instruct-MLX-4bit | 32K |
| Mac Studio Ultra | 256 GB | Qwen2.5-7B-Instruct-MLX-4bit | 32K |

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7B | 32K | MLX safetensors 4-bit mixto | Apache-2.0 | KL 0,036836 y top-1 91,01% en WikiText-2 frente a BF16; 4,39 GB |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7B | 32K | MLX safetensors 8-bit | Apache-2.0 | KL 0,0013906 y top-1 97,76% en WikiText-2; 8,09 GB |
| Qwen/Qwen2.5-7B-Instruct (base BF16) | 7B | No disponible en la informacion proporcionada | safetensors BF16 | Apache-2.0 | Referencia de fidelidad para las cuantizaciones anteriores |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida de fidelidad medible: 0,036836 de KL y 91,01% de top-1 en WikiText-2 frente a BF16, sensiblemente peor que la variante 8-bit (0,0013906 de KL y 97,76% de top-1).
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; debe asumirse el comportamiento del modelo base Qwen2.5-7B-Instruct.
- Limitaciones de contexto o idioma: la model card indica 32K de contexto en la tabla de hardware; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con atribucion y aviso de licencia.
- Caveat de produccion: el formato MLX solo es compatible con el ecosistema mlx/mlx-lm en Apple Silicon; no es desplegable directamente en vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- El repositorio tiene un numero bajo de descargas (187) y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- El recuento de parametros del modelo base no esta verificado en la informacion proporcionada; el tamano de 7B se toma de la identificacion del modelo base Qwen2.5-7B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
