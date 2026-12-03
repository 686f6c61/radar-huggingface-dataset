# Xylolabs/Phi-4-reasoning-plus-MLX-8bit

## Resumen

Phi-4-reasoning-plus-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo microsoft/Phi-4-reasoning-plus, un modelo de lenguaje de 14.660 millones de parametros especializado en razonamiento. La cuantizacion la publica Xylolabs, un tercero independiente, no Microsoft, y su objetivo es permitir ejecutar el modelo en Macs con memoria unificada de 24 GB o superior manteniendo una fidelidad muy alta respecto a la referencia en BF16.

El modelo base es un transformer denso de la familia Phi-4, con arquitectura de tipo phi3 (asi lo etiqueta el repositorio), disenado para tareas de razonamiento de varios pasos, matematicas y codigo, con un modo de razonamiento extenso que el modelo activa mediante etiquetas think. La cuantizacion 8-bit usa cuantizacion afin de grupo 64 con normas, escalas y sesgos en BF16, lo que segun el autor produce una divergencia KL media de 0,000669 frente a la referencia y un 98,35% de acuerdo top-1 en WikiText-2.

Es relevante para desarrolladores que trabajan en portatiles o estaciones Mac y necesitan un modelo de razonamiento de 14B con contexto de hasta 32K sin depender de GPUs dedicadas ni de servicios en la nube. La licencia MIT del repositorio facilita su integracion comercial, aunque conviene verificar la licencia del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia phi3 (etiqueta del repo) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32K en configuraciones de 36 GB o mas; 8K en 24 GB |
| Tipos de cuantizacion | 8-bit afin g=64 con normas/escalas/sesgos en BF16 (existe tambien una variante 4-bit OBS mixta del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT (repositorio); licencia del modelo base no verificada en la informacion disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 14.660 millones de parametros de la familia Phi-4, etiquetado como phi3 en el repositorio. Esta especializado en razonamiento: el modelo genera cadenas de razonamiento extensas antes de responder, delimitadas con etiquetas think, y la variante "plus" del modelo original de Microsoft esta optimizada para un razonamiento mas largo y con mayor uso de computo en inferencia. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO.

La cuantizacion realizada por Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta que esta configuracion preserva el comportamiento del modelo original con una divergencia KL media muy baja (0,000669 en WikiText-2 y 0,000452 en prosa reservada) y un acuerdo top-1 del 98,35% y 98,73% respectivamente. La variante 4-bit del mismo autor usa una mezcla de 4, 6 y 8 bits con calibracion OBS (Hessian), con peor fidelidad (KL de 0,019656 en WikiText-2).

## Capacidades

- Generacion de texto y razonamiento de varios pasos con cadenas de pensamiento extensas (etiquetas think).
- Razonamiento matematico y resolucion de problemas.
- Generacion y comprension de codigo.
- Conversacion multi-turno con contexto de hasta 32K tokens en hardware adecuado.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: plausible por su naturaleza de razonamiento, pero no documentado en el repositorio.
- Vision y audio: no disponibles en esta variante.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas paso a paso generando cadenas de razonamiento largas, adecuado para entornos educativos o de investigacion que requieren privacidad y no pueden enviar datos a la nube.
- Asistente de codigo en portatil Mac: con 24 GB de memoria unificada se puede ejecutar en 8K de contexto para autocompletado, explicacion de funciones y refactorizacion local sin GPU dedicada.
- Analisis de documentos largos: con 32K de contexto en Macs de 36 GB o mas, el modelo puede resumir y razonar sobre informes, articulos o expedientes completos en una sola pasada.
- Prototipado de agentes de razonamiento: la fidelidad del 8-bit (98% de acuerdo top-1) permite desarrollar y evaluar pipelines de razonamiento multi-paso en local antes de desplegar en servidores.
- Investigacion sobre cuantizacion: el repositorio ofrece metricas de KL y top-1 frente a BF16, util para estudiar el impacto de la cuantizacion 8-bit en modelos de razonamiento.
- Despliegue en entornos con requisitos de soberania del dato: al ejecutarse completamente en hardware local Apple Silicon, evita la exposicion de datos a terceros, relevante en sanidad, legal o sector publico.
- Educacion y tutoria automatizada: conversaciones multi-turno con explicaciones razonadas, ejecutables en un Mac mini de 24 GB.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo. Solo incluye metricas de fidelidad de la cuantizacion frente a la referencia en BF16:

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 15,58 GB | 8,57 GB |
| KL WikiText-2 | 0,000669 | 0,019656 |
| Top-1 WikiText-2 | 98,35% | 93,26% |
| KL prosa reservada | 0,000452 | 0,011268 |
| Top-1 prosa reservada | 98,73% | 95,00% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 15,58 GB de pesos; se recomienda al menos 24 GB de memoria unificada para contexto de 8K.
- MacBook Pro o Mac mini con 24 GB: contexto de 8K.
- MacBook Pro, Mac mini o Mac Studio con 36 GB o mas: contexto de 32K.
- Mac Studio con 128 GB o Mac Studio Ultra con 256 GB: contexto de 32K con margen amplio.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; los pesos estan en formato MLX y estan pensados para Apple Silicon. Para CUDA habria que usar los pesos originales de Microsoft en otro formato.
- Opciones de despliegue: `mlx_lm.generate` (comando documentado por el autor); el ecosistema MLX soporta tambien `mlx_lm.server` para servir el modelo como API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---:|---:|---|---|---|
| Phi-4-reasoning-plus-MLX-8bit (este) | 14,66B | 32K | 8-bit MLX | MIT (repo) | Apple Silicon |
| microsoft/Phi-4-reasoning-plus (base) | 14,66B | 32K (segun modelo base) | BF16 | no verificada | GPU / CPU |
| Xylolabs/Phi-4-reasoning-plus-MLX-4bit | 14,66B | 32K | 4-bit mixta OBS | MIT (repo) | Apple Silicon |

La comparacion con modelos de otros fabricantes (Qwen, Llama, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: Xylolabs no es el autor del modelo base; la calidad final depende tanto de la cuantizacion como del modelo original.
- La licencia MIT figura en el repositorio de la cuantizacion, pero debe verificarse la licencia del modelo base microsoft/Phi-4-reasoning-plus antes de uso comercial.
- El modelo esta especializado en razonamiento y puede generar cadenas de pensamiento largas, lo que incrementa la latencia y el consumo de tokens en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas factuales y con contexto largo.
- Idiomas soportados no documentados: no se garantiza un rendimiento uniforme en castellano.
- Solo ejecutable en Apple Silicon con MLX; no es portable directamente a CUDA sin reconvertir los pesos.
- El contexto maximo depende de la memoria disponible: en Macs de 24 GB se limita a 8K.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Las metricas de fidelidad publicadas son del propio autor y no han sido verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
