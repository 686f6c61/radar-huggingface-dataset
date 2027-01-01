# Xylolabs/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, publicada por el usuario Xylolabs. Se trata de un ajuste fino de tipo "abliterated" o "uncensored", una tecnica que modifica los pesos para reducir los mecanismos de rechazo aprendidos durante el alineamiento, de modo que el modelo responda a peticiones que un modelo alineado convencional rechazaria.

El modelo esta orientado a generacion de texto y conversacion, con soporte para coreano e ingles, y se distribuye en safetensors para ejecucion en Apple Silicon mediante la libreria MLX. El repositorio ocupa 3,4 GB y el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0.

Su relevancia practica es limitada pero concreta: cubre el nicho de inferencia local en Mac con un modelo pequeno, cuantizado y sin filtros de contenido, algo util para investigacion sobre alineamiento, red teaming y estudios de seguridad, aunque con caveats importantes de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base KRAFTON/Raon-1-nano; arquitectura no especificada en la informacion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base KRAFTON/Raon-1-nano en la informacion proporcionada. El modelo hereda la arquitectura de dicho base y ha sido sometido a un proceso de "abliteration" para eliminar o reducir los comportamientos de rechazo, seguido de una cuantizacion a 8 bits compatible con MLX.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO en el ajuste fino. El modelo esta etiquetado como finetune de KRAFTON/Raon-1-nano y como modelo "abliterated" y "uncensored".

## Capacidades

- Generacion de texto en coreano e ingles.
- Conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Comportamiento sin filtros de rechazo (abliterated/uncensored), lo que permite respuestas a peticiones que modelos alineados rechazarian.
- Ejecucion en Apple Silicon mediante la libreria MLX.
- No se han documentado capacidades de vision, audio, tool calling ni razonamiento agente en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varian las respuestas al eliminar los mecanismos de rechazo, comparando con el modelo base KRAFTON/Raon-1-nano en el mismo entorno de laboratorio.
- Red teaming y evaluacion de jailbreaks: sirve como referencia para probar la robustez de otros modelos y pipelines de moderacion frente a un generador sin filtros.
- Generacion de texto local en Mac: al estar en formato MLX y cuantizado a 8 bits, puede ejecutarse en Apple Silicon sin depender de la nube, util para prototipos y pruebas offline.
- Traduccion y generacion bilingue coreano-ingles: sus dos idiomas soportados cubren tareas basicas de traduccion y redaccion en ambos idiomas.
- Estudio academico de sesgos y toxicidad: al no aplicar rechazos, el modelo puede usarse para recolectar respuestas en estudios de contenido sensible dentro de un marco controlado.
- Prototipado de asistentes de conversacion: para casos internos donde se necesita un generador conversacional sin friccion de rechazos, con la advertencia de revisar las salidas antes de su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa. El repositorio ocupa 3,4 GB en disco, lo que da una cota orientativa del peso de los pesos en 8 bits, pero no se especifican parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el formato MLX esta disenado para Apple Silicon (chips M1/M2/M3/M4), por lo que el modelo cabe en memoria unificada de equipos Mac con RAM suficiente; no es un formato pensado para GPU NVIDIA.
- Opciones de despliegue: MLX (libreria nativa). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-8bit | No disponible | No disponible | Apache 2.0 | Gated (requiere aceptar condiciones) |
| KRAFTON/Raon-1-nano (base) | No disponible | No disponible | No disponible | Disponible en Hugging Face |
| Otros modelos uncensored/abliterated en MLX | No disponible | No disponible | Variable | Variable |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo es "uncensored": no aplica rechazos, por lo que puede generar contenido danino, ilegal o sensible. Su uso en produccion con usuarios finales requiere moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; al ser un modelo pequeno (nano) y cuantizado a 8 bits, es esperable una precision menor que modelos grandes.
- Idiomas limitados a coreano e ingles; el castellano no esta soportado oficialmente.
- Acceso restringido: hay que aceptar condiciones en Hugging Face para descargar los pesos y respetar dichas condiciones.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo (uncensored) puede entrar en conflicto con politicas de uso responsable o normativa aplicable.
- La cuantizacion a 8 bits puede degradar la calidad frente al modelo base en tareas de razonamiento y generacion larga.
- No se han documentado sesgos especificos; no obstante, un modelo sin alineamiento tiende a reproducir sesgos y contenido toxico de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
