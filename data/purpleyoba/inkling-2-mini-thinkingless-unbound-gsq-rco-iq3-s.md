# PurpleYoba/inkling-2-mini-thinkingless-unbound-gsq-rco-iq3-s

## Resumen

Inkling-2-Mini-Thinkingless-Unbound-GSQ-RCO-IQ3_S es una mezcla experimental de cuantización GGUF de 3,5 bits por peso (bpw) derivada de Inkling-2-Mini, un modelo de la familia Inkling 2 de Thinking Machines. La publica el usuario PurpleYoba el 27 de diciembre de 2026 y combina 120 matrices de atención en BF16 procedentes de Unbound v2.1 con una actualización F32 de "Thinkingless" de Ash Eriga aplicada a las salidas de atención 0, 11, 12, 16 y 17, junto con la asignación de tipos GSQ-RCO IQ3_S de ISTA-DASLab.

El objetivo declarado es doble: eliminar los mecanismos de rechazo del modelo ("uncensoring") sin alterar los expertos, y reducir el peso a 11,4 GB para su ejecución en llama.cpp reciente con soporte para inkling2_loop y Q2_0. Se trata de una variante privada y experimental: el propio autor indica que no tiene tasa de rechazo, calidad, tasa de bucle ni ventaja de velocidad medidas, y que los benchmarks de los modelos originales no son aplicables.

Su relevancia es acotada al ámbito de la investigación sobre fine-tuning, cuantización extrema y alineación, no como modelo listo para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Inkling-2-Mini; la model card menciona comportamiento de bucle inkling2_loop y matrices de atencion con actualizaciones de salida en capas 0, 11, 12, 16 y 17) |
| Parametros totales | 26.070.385.152 (~26,1 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: matrices de atencion en BF16 (120 matrices) y resto de tensores con asignacion GSQ-RCO IQ3_S (~3,5 bpw); requiere soporte Q2_0 en llama.cpp |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico, llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni sus datos de entrenamiento. Lo que se documenta es el proceso de composición de esta cuantización:

- **Matrices de atención**: 120 matrices en BF16 tomadas de Unbound v2.1 (nokeepai/Inkling-2-Mini-Unbound), que según el autor aporta el "uncensoring" sin tocar los expertos.
- **Actualización Thinkingless**: se aplicó una vez una actualización F32 de Ash-Eriga/Inkling-2-Mini-Thinkingless sobre las salidas de atención de las capas 0, 11, 12, 16 y 17, con un multiplicador de factor 8 verificado contra el modelo fusionado publicado y el checkpoint original de thinkingmachines/Inkling-2-Mini.
- **Cuantización**: cada matriz de atención se cuantizó desde el origen usando el tipo correspondiente de la asignación GSQ-RCO IQ3_S de ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF. Los otros 584 tensores, incluidos todos los stacks de expertos, son idénticos byte a byte a los de ISTA, reutilizando su búsqueda y calibración.
- **Tokenizer y plantilla de chat**: sin cambios respecto al modelo base.

El autor incluye un archivo build.json con hashes, proyecciones de edición y comprobaciones de humo en CPU. No hay información sobre RLHF, DPO, número de tokens de entrenamiento ni composición del dataset, ni sobre innovaciones técnicas del modelo base más allá de la referencia a inkling2_loop.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Modo "thinkingless": el modelo no razona en voz alta, pero según el autor sigue generando tokens de razonamiento internamente; se recomienda empezar con un esfuerzo de razonamiento alto para uso normal.
- Razonamiento multi-paso y soporte de bucle (`inkling2_loop` en llama.cpp), aunque sin métricas de tasa de bucle.
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no documentado; el autor recomienda mantener la ejecución automática de herramientas desactivada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- **Investigación sobre edición de pesos y "uncensoring"**: comparar la tasa de rechazo y la coherencia de este blend frente a Inkling-2-Mini original y Unbound v2.1, usando build.json para reproducir las proyecciones de edición.
- **Evaluación de cuantización IQ3_S a 3,5 bpw**: estudiar el impacto de cuantizar matrices de atención desde BF16 frente a mantenerlas parcialmente sin cuantizar, reutilizando la calibración de ISTA-DASLab.
- **Reproducción local en llamas.cpp**: ejecutar el GGUF en un entorno con llama.cpp reciente (soporte inkling2_loop y Q2_0) para pruebas de humo en CPU o GPU consumer.
- **Análisis de alineación y seguridad**: usar el modelo como caso de estudio de cómo las actualizaciones direccionales en capas concretas (0, 11, 12, 16, 17) afectan al comportamiento de rechazo.
- **Estudio de comportamiento de bucle**: medir la tasa de bucles degenerados con inkling2_loop y decidir si conviene fijar límites de repetición o longitud máxima.
- **Prototipado experimental de agentes**: si se quiere probar tool calling con el modelo, hacerlo con ejecución automática desactivada y supervisión manual, dado que los outputs pueden ser inseguros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los resultados de benchmarks de los modelos originales no son aplicables a esta mezcla.

## Requisitos de hardware

- VRAM estimada: el repo pesa 11,4 GB; en GPU se necesitan al menos ~12 GB de VRAM adicionales para el contexto, más los 11,4 GB de pesos, aproximadamente 16-24 GB según la longitud de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño de pesos, encaja en RTX 4090 (24 GB), RTX 3090 (24 GB), L40S (48 GB) y A100/H100 (40-80 GB) con margen para contexto largo.
- GPU consumer: sí cabe en GPUs consumer de 16 GB o más (RTX 4080/4090, 4060 Ti 16 GB) con contextos moderados; en 12 GB sería muy ajustado.
- Despliegue: llama.cpp reciente con soporte inkling2_loop y Q2_0; el autor indica usar el GGUF individual. Opciones como vLLM, Ollama o TGI no están documentadas para esta variante.
- Latencia y throughput: no disponibles; el autor indica que este blend no tiene ventaja de velocidad medida.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| PurpleYoba/inkling-2-mini-thinkingless-unbound-gsq-rco-iq3-s | ~26,1 B | GGUF IQ3_S mixto (~3,5 bpw) | no disponible | Apache 2.0 | Blend privado experimental |
| Ash-Eriga/Inkling-2-Mini-Thinkingless | no disponible | no disponible | no disponible | no disponible | Modelo base sin "thinking" |
| nokeepai/Inkling-2-Mini-Unbound (v2.1) | no disponible | no disponible | no disponible | no disponible | Variante con "uncensoring" en atención |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | no disponible | GGUF GSQ-RCO IQ3_S | no disponible | no disponible | Fuente de la asignación de cuantización |
| thinkingmachines/Inkling-2-Mini | no disponible | BF16/FP32 | no disponible | no disponible | Checkpoint original |

## Limitaciones y advertencias

- **Sin métricas**: el autor no ha medido tasa de rechazo, calidad, tasa de bucle ni velocidad. Las proyecciones de edición cercanas a 1 solo miden el componente de la actualización, no acotan el ruido ortogonal.
- **Seguridad**: los outputs pueden ser inseguros; el autor recomienda desactivar la ejecución automática de herramientas. No es apto para producción sin un análisis de seguridad independiente.
- **Riesgo de bucle**: el modelo usa inkling2_loop y el autor no documenta la tasa de bucles; conviene fijar límites de repetición y de tokens generados.
- **Thinkingless no es "sin razonar"**: sigue generando tokens de razonamiento internos, con el consumo de cómputo que ello implica.
- **Compatibilidad estricta**: requiere llama.cpp reciente con inkling2_loop y Q2_0; no se documentan otros runtimes.
- **Cuantización extrema**: 3,5 bpw sobre un modelo de 26,1 B es agresivo; la asignación GSQ-RCO se reutiliza de ISTA-DASLab y no se ha validado específicamente sobre las matrices de atención modificadas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero las licencias de los modelos upstream no se han verificados en esta ficha y deberían comprobarse antes de reutilizar el modelo.
- **Advertencia de procedencia**: el modelo base (thinkingmachines/Inkling-2-Mini) no aparece citado en la ficha del Hub como base_model directa; solo se menciona en el texto de la model card, y la correspondencia exacta de hashes y factor 8 hay que verificarla en build.json.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/inkling-2-mini-thinkingless-unbound-gsq-rco-iq3-s
- Unbound v2.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v2.1
- Thinkingless: https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless
- Checkpoint original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GSQ-RCO IQ3_S (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Archivo build.json: no disponible como enlace directo en la información proporcionada (referenciado en la model card del repo).
