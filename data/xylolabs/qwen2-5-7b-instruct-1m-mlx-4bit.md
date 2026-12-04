# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen. El modelo base es un transformer denso de 7.615.616.512 parametros (~7,6 mm) con una ventana de contexto extendida a 1 millon de tokens, disenado para generacion de texto, conversacion y tareas de instruccion con contexto muy largo. Esta version concreta reduce el peso a 4,39 GB mediante cuantizacion afina mixta (4/6/8 bits) con calibracion OBS basada en Hessian, lo que permite ejecutarlo en equipos Mac con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que combina tres factores poco habituales: contexto de 1M tokens, licencia Apache 2.0 y un formato optimizado para hardware de consumo Apple. Frente a alternativas de cuantizacion generica (GPTQ, AWQ, GGUF), el autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma objetiva antes de desplegar.

El modelo esta pensado para desarrolladores que trabajan en portatiles o estaciones Mac y necesitan inferencia local con contexto largo sin depender de GPU dedicadas. No obstante, el contexto practico recomendado por el autor es de 32K tokens, muy por debajo de los 1M teoricos del modelo base, por limitaciones de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decodificador autoregresivo |
| Parametros totales | 7.615.616.512 (~7,6 mm) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens en el modelo base; 32K recomendado en esta cuantizacion segun el autor |
| Tipos de cuantizacion | MLX 4-bit con mezcla 4/6/8 bits, affine group size 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 es multilingue, pero no se detalla aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ~4,39 GB en disco (repo de 4,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de tipo decoder-only con atencion causal estandar, entrenado por Alibaba Qwen. La variante "1M" extiende la ventana de contexto hasta 1.000.000 de tokens mediante tecnicas de escalado de contexto y ajuste fino supervisado, e incorpora un post-entrenamiento orientado a instrucciones y conversacion (SFT y optimizacion por preferencias, segun la practica habitual de la familia Qwen2.5). No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO.

La innovacion tecnica de esta publicacion concreta no esta en el modelo base sino en el proceso de cuantizacion. Xylolabs aplica cuantizacion afina con calibracion OBS (Optimal Brain Surgeon) basada en la matriz de Hessian, asignando precision mixta de 4, 6 y 8 bits por capa o grupo, manteniendo normas, escalas y sesgos en BF16. El resultado se evalua frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out), lo que documenta la degradacion real introducida por la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato de chat instructivo.
- Razonamiento y respuesta a instrucciones complejas, incluyendo tareas de varios pasos.
- Generacion de codigo y explicacion de codigo, heredado del modelo base Qwen2.5.
- Matematicas y resolucion de problemas cuantitativos.
- Procesamiento de contexto muy largo (hasta 1M tokens en el modelo base; 32K recomendado en esta cuantizacion).
- Soporte multilingue (el modelo base Qwen2.5 cubre decenas de idiomas; no se detalla la lista exacta en la informacion disponible).
- Compatibilidad con tool calling / function calling segun las capacidades del modelo base (no verificado en esta cuantizacion concreta).
- Capacidad de agentes y razonamiento multi-paso segun el modelo base (no verificado en esta cuantizacion).
- No se documentan capacidades de vision ni audio en esta publicacion.

## Casos de uso

- Analisis de documentos largos en local: el modelo puede procesar contratos, informes o expedientes de decenas de miles de tokens en un Mac, resumiendo y extrayendo claves sin enviar datos a la nube, gracias a la ventana extendida del modelo base y al formato MLX.
- Asistente de codigo en portatil Apple: integrado en editores o terminales mediante `mlx_lm`, permite autocompletar, explicar y refactorizar codigo en un MacBook con 16 GB de memoria unificada.
- Prototipado rapido de chatbots: al ocupar 4,39 GB, se puede cargar y descargar rapidamente en Mac mini o MacBook Air para iterar sobre prompts y flujos conversacionales sin coste de GPU.
- Procesamiento por lotes de textos en estaciones Mac Studio: con 64-256 GB de memoria unificada se pueden ejecutar varias instancias o lotes grandes para clasificacion, resumen o extraccion de entidades.
- Educacion e investigacion: permite a estudiantes e investigadores experimentar con un modelo de 7B y contexto largo en hardware asequible, comparando la version 4-bit con la 8-bit del mismo autor para estudiar el impacto de la cuantizacion.
- Generacion de contenido tecnico multilingue: redaccion de documentacion, respuestas de soporte o traduccion asistida en un entorno local, aprovechando las capacidades multilingues del modelo base.
- Evaluacion de calidad de cuantizacion: las metricas KL y top-1 publicadas permiten usar esta version como referencia para validar pipelines de cuantizacion propios en MLX.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 8,09 GB | 0,001335 | 97,58% | 0,001089 | 98,08% |
| MLX 4-bit OBS (mezcla 4/6/8 bits, affine g=64, BF16) | 4,39 GB | 0,028371 | 91,71% | 0,021682 | 93,14% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 4,39 GB de pesos en disco; en ejecucion se necesita espacio adicional para KV cache y overhead de MLX. El autor indica que cabe en equipos con 16 GB de memoria unificada.
- Equipos recomendados por el autor: MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada, todos con contexto practico de 32K tokens.
- GPU dedicadas: no aplica; el formato MLX esta disenado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No se documenta soporte para CUDA.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere hardware Apple Silicon. En un Mac con 16 GB funciona con contexto de 32K.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX), con el comando `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit --prompt "Hello"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | ~7,6 mm | 1M (32K practico en 4-bit) | MLX 4-bit mixto OBS | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | ~7,6 mm | 1M (32K practico) | MLX 8-bit affine | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-7B-Instruct-1M (BF16) | ~7,6 mm | 1M | BF16 | Apache 2.0 | Hugging Face, transformers |
| Qwen2.5-7B-Instruct (sin 1M) | ~7,6 mm | 128K | BF16 y multiples | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es con la version 8-bit del mismo autor: la 4-bit ocupa aproximadamente la mitad (4,39 GB frente a 8,09 GB) a costa de un acuerdo top-1 de 91,71% frente a 97,58% en WikiText-2. Frente al modelo BF16 original, la 4-bit pierde algo mas de calidad pero permite ejecucion en equipos de 16 GB, mientras que BF16 requiere aproximadamente 15 GB solo para pesos.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: acuerdo top-1 del 91,71% en WikiText-2 y 93,14% en held-out, con divergencia KL de 0,028 y 0,022 respectivamente. Para tareas sensibles a la precision (codigo, matematicas, extraccion exacta) puede ser preferible la version 8-bit.
- El contexto practico recomendado es de 32K tokens, no 1M, por limitaciones de memoria unificada en Apple Silicon. Usar el contexto completo de 1M requeriria memoria muy superior a la disponible en la mayoria de equipos.
- Riesgo de alucinacion inherente a los modelos de 7B: puede inventar hechos, citas o APIs. No se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos conocidos: no se detallan en la informacion proporcionada; el modelo base Qwen2.5 puede reflejar sesgos de sus datos de entrenamiento.
- Idiomas soportados: no disponible en la informacion proporcionada. Verificar el comportamiento multilingue antes de usarlo en produccion con idiomas distintos del ingles o el chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-7B-Instruct-1M y las condiciones de la libreria MLX.
- Solo compatible con Apple Silicon: no se puede desplegar en GPU NVIDIA o AMD sin reconvertir los pesos a otro formato.
- El repositorio tiene muy pocas descargas (3) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las metricas publicadas.
- No se documentan capacidades de tool calling, agentes ni vision verificadas para esta cuantizacion concreta; las capacidades heredadas del modelo base deben validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: no se incluye enlace en la informacion proporcionada
