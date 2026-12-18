# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 es un artefacto de cuantizacion ternaria extrema (1,75 bits por peso) del modelo PrismML Ternary Bonsai 2.5 27B, empaquetado en el formato propietario `.ninfer` v3 para el motor de inferencia NInfer-all, un fork de NInfer mantenido por WaveCut (iamwavecut). El modelo subyacente es un transformer multimodal de tipo imagen-texto a texto de 27.000 millones de parametros, derivado de la arquitectura Qwen3.8-27B, con una torre de vision heredada de Qwen3.8-27B y una ventana de contexto de 262.144 tokens.

El problema que resuelve es la inferencia de un modelo de 27B en GPUs de consumo con memoria limitada: al comprimir los pesos a bloques ternarios de 1,75 bits (128 valores ternarios en 28 bytes, cinco digitos en base 3 por byte mas una escala binary16), el artefacto completo ocupa 6,17 GiB, lo que permite ejecutarlo en tarjetas como RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000. La transformacion Hadamard rotada y el uso de cabezas MTP (multi-token prediction) y de propuesta son las innovaciones tecnicas clave.

Es relevante ahora porque demuestra que la cuantizacion ternaria post-entrenamiento (PTQ) con rotaciones Hadamard puede llevar modelos multimodales de 27B a un rango de memoria de 6-7 GiB sin cambiar la arquitectura, aunque a costa de depender de un motor de inferencia especifico y de un fork no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), derivado de Qwen3.8-27B; 64 capas de proyecciones de texto |
| Parametros totales | 27B (aproximadamente, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bits por peso) para proyecciones de texto, cabeza de salida y tabla de tokens; BF16/FP32 para controles GDN, normas, convolucion, A_log y dt_bias; Q4_0 para la cabeza MTP; Q4/Q5/Q6/Q8 para la torre de vision |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (6.625.487.872 bytes, 6,17 GiB); modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer de 64 capas con proyecciones de texto cuantizadas a ternario mediante bloques PTQ1_0 (128 valores ternarios en 28 bytes, cinco digitos en base 3 por byte y una escala binary16). Las proyecciones estan rotadas con transformaciones Hadamard, de modo que cada proyeccion lleva el vector de signos de su anchura de entrada y el motor restaura cada fila de token recolectada con los signos de la anchura oculta. Los controles GDN (A/B), normas, convolucion, `A_log` y `dt_bias` se almacenan en BF16 y FP32, restaurados segun las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` a partir de `-exp(A_log)`).

El artefacto incluye una cabeza MTP (multi-token prediction) de una capa con matrices en bloques Q4_0, copiada byte a byte del bloque 64 del GGUF `-mtp` de PrismML, que la ajusto finamente a partir de la cabeza de Bonsai 2. Tambien incluye una cabeza de propuesta formada por las filas de la cabeza de salida para los 131.072 tokens mas frecuentes del ranking de NInfer, con la rotacion de la cabeza, que la MTP utiliza para redactar borradores salvo que se pase `--full-draft-head`. La torre de vision es el `mmproj` de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. La plantilla de chat es `qwen3_8.jinja`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Bonsai 2.5 no tiene adaptador DFlash2.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 27B con ventana de 262.144 tokens.
- Capacidad multimodal imagen-texto a texto mediante la torre de vision Qwen3.8-27B.
- Decodificacion especulativa mediante cabeza MTP y cabeza de propuesta para acelerar la generacion.
- Soporte de plantilla de chat Qwen3.8 (`qwen3_8.jinja`), con las etiquetas think propias de la familia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 27B en GPU de consumo: gracias a sus 6,17 GiB en PTQ1_0, el modelo cabe en RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000, lo que permite ejecutar un modelo de 27B en un equipo de escritorio sin recurrir a A100 o H100.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de codigo extensas en una sola peticion, con la ventaja de que el artefacto ocupa poco espacio en VRAM.
- Descripcion y analisis de imagenes: la torre de vision Qwen3.8-27B permite tareas de imagen-texto a texto, como generar descripciones, extraer texto de capturas o responder preguntas sobre imagenes.
- Generacion de codigo asistida: el modelo base Qwen3.8-27B es adecuado para completar y explicar codigo; la cuantizacion ternaria reduce el coste de memoria para integrarlo en entornos de desarrollo locales.
- Despliegue en un servidor con Docker: el autor publica la imagen `ghcr.io/iamwavecut/ninfer-all`, lo que facilita levantar el motor en un contenedor con acceso a GPU NVIDIA.
- Aceleracion de la generacion con MTP: en escenarios de un solo flujo de peticiones, la cabeza MTP y la cabeza de propuesta reducen la latencia sin necesidad de un modelo borrador externo.
- Evaluacion de tecnicas de cuantizacion ternaria: investigadores interesados en PTQ extrema y rotaciones Hadamard pueden usar este artefacto como referencia reproducible con el comando de conversion documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones cualitativas entre PTQ1_0 y PQ2_0 (PTQ1_0 decodifica una peticion mas rapido sin borrador en todas las tarjetas medidas y deja espacio para las ventanas mas largas; PQ2_0 es mas rapido con MTP, con varias peticiones a la vez y en prompts), pero no incluye numeros de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 6,17 GiB; con la torre de vision y los buffers de contexto, el consumo real sera mayor, pero no se ha publicado una cifra concreta.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, segun las etiquetas del autor; el autor indica que las mediciones se hicieron en esas tarjetas.
- Cabe en GPU de consumo: si, en las tarjetas mencionadas (3090, 4090, 5090, Pro 6000).
- Opciones de despliegue: NInfer-all (fork de iamwavecut/ninfer), disponible en GitHub releases y como imagen Docker `ghcr.io/iamwavecut/ninfer-all`; el NInfer original rechaza el archivo porque el formato `gguf_ptq1_0` y el uso auxiliar `hadamard_signs` solo existen en ese fork.
- Latencia y throughput estimados: no disponibles; la model card solo menciona que PTQ1_0 es mas rapido que PQ2_0 en decodificacion de una peticion sin borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 | 27B | 262.144 | Ternario PTQ1_0 (1,75 bits) | Apache 2.0 | Solo NInfer-all |
| Ternary Bonsai 2.5 27B PQ2_0 NInfer-all | 27B | 262.144 | PQ2_0 | Apache 2.0 | NInfer-all |
| PrismML Ternary Bonsai 2.5 27B GGUF | 27B | no disponible | GGUF ternario | no disponible | llama.cpp y otros motores GGUF |

La comparativa mas directa es con la variante PQ2_0 del mismo modelo, que segun el autor es mas rapida con MTP, con varias peticiones simultaneas y en prompts, mientras que PTQ1_0 es mas rapida en decodificacion de una sola peticion sin borrador y deja mas margen para ventanas largas. El GGUF original de PrismML es la fuente de la que se deriva este artefacto y es la opcion mas portable, aunque no se dispone de sus especificaciones completas en la informacion proporcionada. No hay datos de benchmarks que permitan comparar el rendimiento con modelos de 27B no cuantizados.

## Limitaciones y advertencias

- Dependencia de un fork no oficial: el artefacto solo funciona en NInfer-all; las compilaciones estandar de NInfer lo rechazan. Esto implica un riesgo de mantenimiento si el fork deja de actualizarse.
- Formato propietario: el archivo `.ninfer` v3 no es portable a llama.cpp, vLLM, Ollama ni TGI.
- Cuantizacion ternaria agresiva: 1,75 bits por peso puede degradar la calidad respecto al modelo original; no se han publicado benchmarks que cuantifiquen esa perdida.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue del artefacto.
- Tool calling y capacidades de agente no documentadas: no se puede asumir su soporte en produccion sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la torre de vision heredan las condiciones de Qwen3.8-27B, que conviene revisar.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en contextos muy largos.
- La model card incluye avisos del autor sobre financiacion y soporte del fork, lo que sugiere que el proyecto puede no tener garantias de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Variante PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
