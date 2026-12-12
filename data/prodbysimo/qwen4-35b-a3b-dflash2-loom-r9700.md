# prodbysimo/Qwen4-35B-A3B-DFlash2-loom-r9700

## Resumen

Qwen4-35B-A3B-DFlash2-loom-r9700 es un paquete de despliegue, no un modelo de pesos, publicado por el usuario prodbysimo en Hugging Face. Se trata de una compilación de programas Loom y kernels para ejecutar el modelo base Qwen/Qwen4-35B-A3B —un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos— sobre una única GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, gfx1201). El paquete incorpora decodificación especulativa DFlash2 con un draft de 5 capas y una caché KV cuantizada a Q8 que permite alcanzar 195.584 tokens de contexto.

El problema que resuelve es concreto: no existía un paquete Loom para la combinación Qwen4-35B-A3B más DFlash2 sobre R9700, de modo que el autor parcheó el generador loom-skills y construyó uno. El paquete incluye únicamente los programas y kernels; los pesos GGUF se descargan por separado desde repositorios de terceros (loom-fun y foobarbif). El autor declara haber verificado el funcionamiento en su propia tarjeta mediante pruebas de chat, recuperación a 4k y 190k tokens, y un barrido de throughput de 32.000 pasos.

La relevancia actual radica en que demuestra una ruta funcional de inferencia de un MoE de 35B con contexto largo sobre hardware AMD de consumo profesional, usando cuantización Q4_K_M para los pesos, caché Q8 para atención e índices QSA, y decodificación especulativa para acelerar la generación. Es un artefacto de nicho, orientado a experimentación en hardware RDNA4, sin garantías de soporte más allá de la tarjeta del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas (30 GDN y 10 de atención con indexador disperso QSA), 256 expertos con 8 activos, 4 flujos de hiperconexión |
| Parametros totales | 35.000 millones (aproximado, según nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, según nombre del modelo base) |
| Longitud de contexto | 195.584 tokens (191k) |
| Tipos de cuantizacion | Pesos Q4_K_M; caché KV, índices QSA y KV del draft en Q8; draft DFlash2 en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT (el paquete Loom); pesos base Apache-2.0 según loom-fun; DFlash2 sin licencia declarada |
| Formato de pesos | GGUF (Q4_K_M para el modelo base, Q8_0 para el draft); paquete Loom en JSON más kernels compilados |
| Memoria por token de caché | 16.320 bytes (2,97 GiB a 195.584 tokens) |
| Hardware objetivo | AMD Radeon AI PRO R9700 (RDNA4, gfx1201), 32 GB |
| Runtime | hrx-loom 0.3.0 |
| Draft especulativo | DFlash2, 5 capas, lee capas objetivo 20/24/28/32/36, atención causal, 3 tokens por paso |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, de las cuales 30 son capas GDN y 10 son capas de atención con un indexador disperso QSA. Emplea 256 expertos con 8 activos por token y mantiene 4 flujos residuales de hiperconexión en lugar de uno solo, lo que afecta al modo en que el draft especulativo lee los estados ocultos (promedia los cuatro flujos). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

El componente DFlash2 es un modelo draft de 5 capas entrenado para decodificación especulativa, que lee los estados ocultos de las capas 20, 24, 28, 32 y 36 del modelo objetivo, usa atención causal y propone 3 tokens por paso. El paquete Loom aplica además una cuantización Q8 manual sobre tres cachés: los planos K/V objetivo (20 planos de 512 códigos int8 más 16 escalas FP16, 544 bytes por posición), el índice QSA (10 capas de indexador empaquetadas de dos en dos, 128 códigos int8 más 4 escalas FP16 por vector) y el KV del draft (10 planos de 256 códigos int8 más 8 escalas FP16, 272 bytes por posición). La tabla PLE de n-gramas se transmite desde disco porque no cabe en los 32 GB de VRAM.

El autor documenta cinco parches sobre el generador loom-skills: lectura correcta de estados ocultos con hiperconexiones, atención causal en el draft, embeddings propios del draft, ampliación del búfer de streaming PLE y corrección de un fallo en QSA. La compilación inicial genera aproximadamente 3.700 kernels y tarda varios minutos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Modo de razonamiento con etiquetas think, según se deduce de la advertencia del autor sobre el tokenizer que las marca como especiales.
- Soporte de tool calling y function calling, también mencionado en la advertencia sobre el tokenizer y las etiquetas tool_call.
- Contexto largo de hasta 195.584 tokens, verificado por el autor con pruebas de recuperación a 4k y 190k.
- Decodificación especulativa con DFlash2 para acelerar la generación (3 tokens propuestos por paso).
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión: el autor indica que eliminó el bloque de visión de la configuración, por lo que el paquete no la soporta.
- Servidor compatible con la API de OpenAI en /v1/chat/completions.

## Casos de uso

- Procesamiento de documentos largos: con 195.584 tokens de contexto, el modelo puede ingerir informes, contratos o bases de código completas en una sola pasada y responder preguntas sobre ellos, algo verificado por el autor con pruebas de recuperación a 190k tokens.
- Asistente conversacional con memoria extensa: la ventana de 191k tokens permite mantener conversaciones multi-turno muy largas sin truncar el historial, útil en atención al cliente técnico o tutoría.
- Generación de código con tool calling: el soporte de function calling y las etiquetas tool_call permiten integrar el modelo en flujos que invocan herramientas externas, compiladores o APIs.
- Razonamiento multi-paso en local: el modo de razonamiento con etiquetas think sirve para tareas de planificación o resolución de problemas donde se quiere inspeccionar la cadena de razonamiento.
- Experimentación con decodificación especulativa: el paquete es un banco de pruebas para medir el impacto de DFlash2 y de la caché Q8 en throughput y latencia sobre RDNA4.
- Investigación en inferencia sobre AMD: permite estudiar el rendimiento de un MoE de 35B en una GPU R9700 con 32 GB, incluyendo el streaming de la tabla PLE desde disco.
- Despliegue de un endpoint compatible con OpenAI en una estación de trabajo con GPU AMD, para prototipos internos que requieran contexto largo y no puedan usar servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona haber ejecutado un barrido de throughput de 32.000 pasos y pruebas de recuperación a 4k y 190k, pero no proporciona cifras concretas de latencia, tokens por segundo ni resultados en MMLU, HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- VRAM: la GPU objetivo es una AMD Radeon AI PRO R9700 con 32 GB. El autor lanza el servidor con --memory_bytes=33000000000 (33 GB), aunque la compilación sugiere 47e9; la diferencia se debe a que la tabla PLE se transmite desde disco en lugar de residir en VRAM.
- Pesos: el GGUF Q4_K_M ocupa 36.007.915.136 bytes (aproximadamente 33,5 GiB), más 1.288.913.120 bytes del archivo MTP (no usado pero requerido por model.json) y 431.124.512 bytes del draft DFlash2 Q8_0.
- Caché: 16.320 bytes por token, es decir, 2,97 GiB a 195.584 tokens (frente a 5,60 GiB de la caché F16 original, un ahorro de 2,62 GiB).
- GPU compatibles: solo radeon-r9700 según el autor; otras tarjetas no funcionan con este paquete.
- Cabe en GPU de consumo: sí, en una R9700 de 32 GB, pero no se documenta compatibilidad con otras GPU de consumo.
- Despliegue: hrx-loom 0.3.0 con el comando loom-serve; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-loom-r9700 | 35B totales, 3B activos | 195.584 | MIT (paquete); pesos Apache-2.0 | Radeon AI PRO R9700 | Paquete Loom en HF; pesos en repos de terceros |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | No especificado | Modelo base en HF |
| loom-fun/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | Apache-2.0 | No especificado | GGUF Q4_K_M en HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Draft de 5 capas | no aplica | no disponible (sin licencia) | No especificado | Checkpoint del draft en HF |

La comparativa se limita a los artefactos citados por el autor; no se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El paquete solo está construido y verificado para la Radeon AI PRO R9700 (gfx1201); otras GPU no funcionan según el autor.
- No contiene pesos: requiere descargar los GGUF de repositorios de terceros, y el archivo MTP debe estar presente aunque no se use.
- El repositorio DFlash2 de origen no tiene licencia declarada, lo que genera incertidumbre legal para uso comercial del draft.
- El paquete es una compilación hobby sin afiliación con Qwen, AMD, Loom Fun ni RadixArk, y sin garantías de soporte.
- La cuantización Q8 de las cachés es un parche manual sobre IR generado, no una salida del generador actual; puede no reproducirse con otras versiones.
- El tokenizer-compat del repositorio Qwen marca las etiquetas think y tool_call como especiales y las elimina de la salida, lo que rompe el razonamiento y las llamadas a herramientas; debe usarse el tokenizer.json incluido en este repositorio.
- El bloque de visión se elimina en la configuración, por lo que el paquete no procesa imágenes.
- La tabla PLE se transmite desde disco, lo que puede añadir latencia dependiente del almacenamiento.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.

## Enlaces

- Repositorio del paquete: https://huggingface.co/prodbysimo/Qwen4-35B-A3B-DFlash2-loom-r9700
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos GGUF del modelo base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Draft DFlash2: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- Checkpoint original del draft: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Generador loom-skills: https://github.com/loom-fun/loom-skills
