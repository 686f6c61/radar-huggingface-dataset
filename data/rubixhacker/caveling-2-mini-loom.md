# rubixhacker/caveling-2-mini-loom

## Resumen

Caveling 2 Mini — Loom package es un paquete de despliegue publicado por el usuario rubixhacker en Hugging Face, no un modelo entrenado desde cero. Contiene los programas de inferencia (formato Loom, versión hrx-loom 0.3.0) necesarios para servir el modelo caveman-so/caveling-2-mini a partir del fichero de pesos `Caveling-2-Mini-NVFP4-attnQ8.gguf`, que se descarga desde el origen fijado en `model.json`. El repositorio en sí no almacena pesos (tamaño 0.0 GB), sino el código y las configuraciones para ejecutar el modelo en hardware AMD concreto.

El modelo subyacente, caveling-2-mini, es un finetune de Inkling-2-Mini con geometría idéntica y la misma plantilla de chat. Según la model card, Inkling-2-Mini emplea una arquitectura MoE con bucles (looped-MoE), y el paquete Loom adapta los programas modulares del paquete MIT `loom-fun-staging/unsloth-Inkling-2-Mini-loom-r9700`. La única diferencia de tipos de tensor respecto al fichero Unsloth UD-Q4_K_XL son las proyecciones de attention sink y dynamic-conv, que aquí están en F32 (valores exactos en BF16) frente a BF16 en el original.

La relevancia de este paquete es operativa: permite servir el modelo con contexto de 131072 tokens en dos presets de hardware AMD (Strix Halo / Radeon 8060S y Radeon AI PRO R9700) y ha sido verificado contra llama.cpp b1384 con las compuertas golden, compare y agent superadas (brecha máxima de 0,305 nat, 0 fallos de 24). Es un artefacto de despliegue especializado, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (herencia de Inkling-2-Mini; geometría idéntica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (contexto servido) |
| Tipos de cuantizacion | NVFP4 con atención Q8 (`Caveling-2-Mini-NVFP4-attnQ8.gguf`); proyecciones attention sink y dynamic-conv en F32 |
| Idiomas soportados | no disponible |
| Licencia | Pesos Apache-2.0 (según model card); licencia del paquete Loom no disponible |
| Formato de pesos | GGUF (NVFP4 + attn Q8) servido mediante programas Loom 0.3.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con bucles (looped-MoE), según la descripción del paquete Loom del que se adaptan los programas. Caveling 2 Mini es un finetune de Inkling-2-Mini que conserva la geometría y la plantilla de chat del original; la model card no detalla el dataset de finetune, el número de tokens de entrenamiento ni si hubo RLHF o DPO. El paquete no incluye proyector de visión ni decodificación especulativa.

La innovación técnica relevante está en el plano de la ejecución: los programas Loom leen 32 tensores (attention sink y dynamic-conv) mediante vistas F32 y reutilizan los kernels GEMV/GEMM F32 existentes (`hooks_dense.loom`, `gemv.loom` con flag de tipo de kernel agrupado). Esto permite servir el fichero NVFP4 sin conversión previa de esos tensores, manteniendo la exactitud BF16 de sus valores. El muestreo por defecto usa temperatura 1.0 y el parámetro `reasoning_effort` admite los niveles none, minimal, low, medium, high, xhigh y max por petición.

## Capacidades

- Generación de texto en modalidad solo texto: el paquete no incluye proyector de visión.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (siete niveles, de none a max).
- Conversación multi-turno con la plantilla de chat heredada de Inkling-2-Mini.
- Contexto largo de hasta 131072 tokens para documentos extensos o historiales largos.
- Soporte de agentes: la verificación incluye una compuerta "agent" superada contra llama.cpp b1384.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Decodificación especulativa: no incluida en este paquete.

## Casos de uso

- Despliegue en hardware AMD Strix Halo: el preset `chat` está calibrado para Radeon 8060S, lo que permite ejecutar el modelo en equipos con GPU integrada de esa plataforma sin depender de CUDA.
- Servicio en Radeon AI PRO R9700: el preset `chat-r9700` está adaptado a esa tarjeta profesional, adecuado para estaciones de trabajo con aceleración AMD y contexto completo de 131072 tokens.
- Procesamiento de documentos largos: con 131072 tokens de contexto se pueden analizar contratos, informes o bases de código completas en una sola pasada, siempre que el hardware soporte la ventana completa.
- Razonamiento por niveles de esfuerzo: en pipelines por lotes se puede fijar `reasoning_effort` en "low" o "minimal" para tareas simples y en "high" o "max" para problemas complejos, ajustando coste computacional por petición.
- Flujos agénticos verificados: la compuerta "agent" superada frente a llama.cpp b1384 respalda su uso en bucles de razonamiento multi-paso con herramientas, aunque el soporte explícito de function calling no está documentado.
- Evaluación comparativa de kernels: al ser un paquete de referencia con compuertas golden y compare, sirve para validar implementaciones Loom o cambios en kernels GEMV/GEMM F32 frente a llama.cpp.
- Integración en entornos de investigación sobre cuantización NVFP4: permite estudiar el comportamiento de pesos NVFP4 con atención Q8 en producción sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificación de correctitud frente a llama.cpp b1384: compuertas golden, compare y agent superadas, con brecha máxima de comparación de 0,305 nat y 0 fallos de 24.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño total del modelo, no declarado; el fichero es NVFP4 con atención Q8).
- GPU recomendadas según la model card: Radeon 8060S (Strix Halo) con el preset `chat` y Radeon AI PRO R9700 con el preset `chat-r9700`.
- GPU consumer: no disponible; los presets documentados son plataformas AMD concretas, no se mencionan RTX 4090 ni otras consumer.
- Opciones de despliegue: programas Loom (hrx-loom 0.3.0) con los presets incluidos; verificado contra llama.cpp b1384. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp como servidor directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Caveling 2 Mini (este paquete) | no disponible | 131072 | Pesos Apache-2.0; paquete no disponible | Hugging Face, 0 descargas |
| Inkling-2-Mini (Unsloth UD-Q4_K_XL) | no disponible | no disponible | no disponible | Paquete Loom MIT en loom-fun-staging |
| caveling-2-mini (origen) | no disponible | no disponible | Apache-2.0 (pesos) | Origen fijado en `model.json` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: requiere descargar el GGUF desde el origen fijado en `model.json`, lo que introduce dependencia de un origen externo.
- Solo texto: sin proyector de visión, no admite entradas de imagen.
- Sin decodificación especulativa en este paquete, lo que limita la aceleración de generación.
- El paquete está calibrado para dos plataformas AMD concretas; su funcionamiento en otras GPU no está verificado.
- La licencia del paquete Loom no está declarada; solo se indica que los programas derivan de un paquete MIT y que los pesos son Apache-2.0. Verificar términos antes de uso comercial.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad fuera del idioma de entrenamiento, que no se especifica.
- Cero descargas y cero likes: sin validación comunitaria de su funcionamiento en producción.
- La fecha de creación del repositorio (2026-12-06) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rubixhacker/caveling-2-mini-loom
- Modelo de origen: caveman-so/caveling-2-mini (referenciado en la model card, sin URL directa)
- Paquete base: loom-fun-staging/unsloth-Inkling-2-Mini-loom-r9700 (referenciado en la model card, sin URL directa)
- llama.cpp b1384: referencia de verificación citada en la model card, sin URL directa
