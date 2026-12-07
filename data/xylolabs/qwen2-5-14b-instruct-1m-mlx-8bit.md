# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base es un transformer denso de 14.770.033.664 parametros (aproximadamente 14,77 mil millones) con una ventana de contexto extendida a 1 millon de tokens, orientado a generacion de texto conversacional e instrucciones. Esta version cuantizada reduce el peso en disco a 15,69 GB mediante cuantizacion afina de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 14B con contexto de 1M en hardware de consumo de Apple, algo inviable con los pesos BF16 originales. La model card reporta una divergencia KL media de 0,001633 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 97,74%, lo que indica una degradacion muy baja respecto al modelo original. Se publica bajo licencia Apache 2.0, lo que facilita su uso comercial.

El modelo resuelve el problema de desplegar inferencia de contexto largo en estaciones de trabajo Mac sin GPU dedicada, usando el framework MLX de Apple. Es relevante para desarrolladores que trabajan en entornos macOS y necesitan un modelo instructivo de tamano medio con contexto muy extendido, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decodificador causal |
| Parametros totales | 14.770.033.664 (aproximadamente 14,77B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (modelo base); en la practica limitado por memoria unificada (hasta 32K segun tabla de hardware del autor, 8K con 24 GB) |
| Tipos de cuantizacion | 8 bits afina con grupo de 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de tipo decodificador causal de la familia Qwen2, con aproximadamente 14,77 mil millones de parametros. La variante -1M extiende la ventana de contexto hasta 1 millon de tokens respecto a las versiones estandar de Qwen2.5, y se distribuye como modelo instructivo afinado. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas por el autor original.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion de 8 bits en formato MLX sobre los pesos del modelo base (commit 620fad32). La cuantizacion usa esquema afina con grupo de 64 y mantiene normas, escalas y sesgos en BF16 para preservar precision. El autor reporta calibracion OBS basada en Hessiana para su variante de 4 bits, aunque la version de 8 bits aqui descrita no detalla un metodo de calibracion especifico mas alla de la cuantizacion afina. La evaluacion de fidelidad se realiza mediante divergencia KL y concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional e instrucciones multi-turno.
- Razonamiento y respuesta a preguntas con contexto muy largo (hasta 1M tokens en el modelo base).
- Generacion de codigo y matematicas, heredadas del modelo base Qwen2.5-14B-Instruct.
- Soporte de tool calling / function calling segun las capacidades del modelo base Qwen2.5-Instruct.
- Capacidades multilingues heredadas del modelo base (no detalladas en la informacion proporcionada).
- Modo instructivo con formato de chat de Qwen.
- No se documentan capacidades de vision ni audio en esta publicacion.

## Casos de uso

- Analisis de documentos extensos en local: procesar contratos, informes o libros completos de hasta cientos de miles de tokens en un Mac con 32 GB o mas de memoria unificada, aprovechando la ventana de 1M del modelo base.
- Asistente de codigo en estacion de trabajo macOS: generar y revisar codigo sin enviar datos a la nube, usando MLX para inferencia local en MacBook Pro o Mac Studio.
- Resumen y extraccion de informacion de repositorios de texto: ingerir grandes corpus de documentacion tecnica y responder preguntas sobre ellos en una sola pasada de contexto.
- Prototipado de agentes conversacionales: construir pipelines de agentes con tool calling sobre el formato de chat de Qwen, ejecutandolos localmente para pruebas antes de desplegar en servidor.
- Atencion al cliente automatizada en entornos con requisitos de privacidad: desplegar el modelo en hardware Apple on-premise para conversaciones multi-turno sin salida de datos.
- Investigacion y evaluacion de cuantizacion: usar la variante 8 bits como referencia casi-BF16 (KL 0,0016, top-1 97,74%) para comparar contra la variante 4 bits OBS del mismo autor en estudios de degradacion.
- Generacion de contenido asistida en macOS: redaccion y edicion de textos largos manteniendo coherencia sobre contextos extensos, con la ventaja de ejecucion local.

## Benchmarks y rendimiento

La model card reporta unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 15,69 GB | 8,54 GB |
| WikiText-2 KL | 0,001633 | 0,056638 |
| WikiText-2 top-1 | 97,74% | 90,77% |
| Held-out KL | 0,000921 | 0,019256 |
| Held-out top-1 | 98,21% | 93,36% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- Memoria unificada minima: 24 GB para contexto de 8K; 36 GB o mas para contexto de 32K segun la tabla del autor.
- Hardware objetivo: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra).
- No esta pensado para GPU NVIDIA; el formato MLX no es compatible con CUDA.
- Despliegue mediante la libreria MLX (`mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit --prompt "Hello"`).
- Tamano en disco del repositorio: 15,7 GB.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa de menor huella: la variante 4 bits del mismo autor (8,54 GB) para equipos con menos memoria unificada, a costa de mayor degradacion (top-1 90,77% en WikiText-2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14,77B | 1M (base) | MLX safetensors, 8 bits | Apache 2.0 | Fidelidad top-1 97,74% vs BF16 |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14,77B | 1M (base) | MLX safetensors, 4 bits OBS | Apache 2.0 | 8,54 GB, top-1 90,77% |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | safetensors BF16 | Apache 2.0 | Referencia de precision, mayor huella de memoria |

No se dispone en la informacion proporcionada de resultados de benchmarks de tareas que permitan comparar el rendimiento cualitativo frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La ventana de 1M tokens del modelo base no es alcanzable en la practica con este formato: la tabla del autor limita el contexto util a 8K con 24 GB y 32K con 36 GB o mas de memoria unificada.
- La cuantizacion introduce degradacion respecto a BF16 (KL 0,001633 en WikiText-2), pequena pero no nula; para tareas de alta sensibilidad conviene validar contra el modelo original.
- No se documentan sesgos especificos de esta cuantizacion; hereda los del modelo base Qwen2.5-14B-Instruct-1M, no detallados en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan evaluaciones de factualidad en la model card.
- Idiomas soportados no especificados en la informacion disponible; conviene verificar el comportamiento multilingue antes de produccion.
- Dependencia exclusiva del ecosistema MLX y hardware Apple Silicon; no desplegable en GPU NVIDIA sin reconversion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen para confirmar compatibilidad.
- El modelo fue publicado en diciembre de 2026 segun metadatos; verificar la vigencia de la version del modelo base referenciada (commit 620fad32).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa al repo del modelo): ./BENCHMARKS.md
