# richardyoung/Qwen3.8-27B-SOM-heretic-GGUF

## Resumen

Qwen3.8-27B-SOM-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen3.8-27B-SOM-heretic, un derivado de la familia Qwen3 con 26.895.998.464 parámetros (aproximadamente 27B) que ha sido sometido a un proceso de "abliteration" (eliminación de rechazos o *uncensoring*) y etiquetado como *heretic*. El autor, richardyoung, publica esta versión orientada a inferencia local con llama.cpp y Ollama, incluyendo cuantizaciones generadas con imatrix.

El modelo está pensado para investigación sobre alineación, robustez y comportamiento de modelos sin las capas habituales de rechazo, así como para despliegues locales en los que se requiere un modelo conversacional de gran tamano con licencia permisiva (Apache 2.0). Al tratarse de un derivado "abliterated", su comportamiento difiere del Qwen3 original en cuanto a filtros de seguridad.

La relevancia actual radica en que combina un tamano manejable para hardware de gama alta de consumo (27B en cuantizaciones de 4-5 bits) con el ecosistema GGUF, lo que permite ejecutarlo en llama.cpp, Ollama y servidores compatibles con la API de endpoints. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3; detalles exactos no disponibles) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas de bits no detalladas; repo de 79,5 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es richardyoung/Qwen3.8-27B-SOM-heretic, un derivado de la familia Qwen3 de aproximadamente 27B parametros con arquitectura transformer decoder-only. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF o DPO en el modelo original. El sufijo "SOM" y el calificativo "heretic" indican que se ha aplicado una modificacion orientada a reducir o eliminar los comportamientos de rechazo (abliteration), un proceso que tipicamente ajusta o proyecta fuera direcciones especificas de los pesos para suprimir la negativa a responder.

La version publicada aqui es una cuantizacion GGUF generada con imatrix, lo que implica que las matrices de cuantizacion se han calibrado con un corpus representativo para preservar mejor la calidad en bits bajos. No se dispone de informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento) mas alla de lo heredado del modelo base Qwen3.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones heredadas del modelo Qwen3 base.
- Generacion de codigo y matematicas (capacidad esperable del base, sin datos de benchmark disponibles).
- Comportamiento sin filtros de rechazo ("uncensored"/"abliterated"), orientado a investigacion.
- Compatibilidad con llama.cpp, Ollama y servidores con API compatible con endpoints.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision/audio): no disponibles.
- Multilingue: limitado a ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo al que se le han suprimido los rechazos, comparandolo con el Qwen3 original para analizar que direcciones de representacion codifican la negativa a responder.
- Red teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado bloquearia y analizar riesgos en pipelines de moderacion.
- Inferencia local en estaciones de trabajo: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en equipos con GPU de gama alta de consumo, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: gracias a su ventana de contexto (no especificada) y naturaleza conversacional, sirve para iterar rapidamente en local antes de pasar a produccion.
- Experimentos de cuantizacion: las variantes con imatrix permiten comparar la degradacion de calidad entre niveles de bits sobre un mismo modelo base.
- Entornos de investigacion con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso y modificacion en proyectos academicos e industriales, siempre que se respeten las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 27B en GGUF, orientativamente ~16-18 GB en Q4, ~20-22 GB en Q5 y ~28-32 GB en Q8 (estimaciones generales; el repo ocupa 79,5 GB en total por incluir varias cuantizaciones).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4 o Q5; en GPUs de 16 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de endpoints; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-SOM-heretic-GGUF (este) | ~27B | no disponible | Apache 2.0 | GGUF | Abliterated, solo ingles, acceso gated |
| Qwen3 base (27B) | ~27B | no disponible | Apache 2.0 | safetensors/GGUF | Alineado, multilingue |
| Otros derivados abliterated de Qwen | ~7B-32B | variable | variable | GGUF | Comunidad, sin benchmarks publicados |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": se han reducido o eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, sesgado o inapropiado; no es apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion, comun en modelos de este tamano y agravado por la falta de benchmarks verificables.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- No hay informacion sobre la longitud de contexto efectiva ni sobre el impacto de la cuantizacion en tareas de razonamiento largo.
- La licencia Apache 2.0 del repositorio no exime de responsabilidad sobre el uso del contenido generado; conviene revisar las condiciones del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/richardyoung/Qwen3.8-27B-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-SOM-heretic
- Perfil del autor: https://huggingface.co/richardyoung
