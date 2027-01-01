# Xylolabs/Qwen3-4B-Uncensored-GGUF

## Resumen

Xylolabs/Qwen3-4B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3-4B, publicada por el usuario Xylolabs. Se trata de un derivado "uncensored" (también etiquetado como *abliterated*) orientado a generación de texto conversacional mediante llama.cpp y otros motores compatibles con GGUF. El modelo conserva el tamaño del original: 4.022.468.096 parámetros, lo que lo sitúa en la gama de 4B.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una alternativa de despliegue local de bajo coste (4B parámetros cuantizados) basada en la familia Qwen3; por otro, introduce una modificación de alineación (eliminación de rechazos) que tiene implicaciones legales y de seguridad que conviene evaluar antes de usarlo en producción. El repositorio acumula 22.857 descargas y 2 likes en el momento de la consulta, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

No se dispone de información detallada sobre la composición del dataset de cuantización, los idiomas soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B); detalles de la modificación *abliterated* no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la configuración de Qwen3-4B; no confirmado en esta ficha) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 19,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B, un transformer de 4B parámetros. Sobre esa base, Xylolabs ha aplicado una modificación de tipo *abliterated* (eliminación de la dirección de rechazo en los pesos) para reducir los comportamientos de negativa del modelo, y posteriormente ha cuantizado los pesos a GGUF usando calibración con imatrix. No se dispone de datos sobre el proceso de cuantización (número de niveles, método exacto, dataset de calibración) ni sobre si hubo entrenamiento adicional más allá de la modificación de pesos.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo base. Los enlaces a los papers arXiv:2309.00071 y arXiv:2505.09388 aparecen en los tags, pero no se dispone de su contenido en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline: text-generation, tag: conversational).
- Razonamiento y generación de código: capacidades heredadas de Qwen3-4B, aunque no verificadas ni documentadas en esta ficha.
- Soporte de cuantización GGUF para ejecución en llama.cpp y motores compatibles.
- Etiquetas think heredadas del modelo base Qwen3 (Qwen3 emplea etiquetas think para modo de razonamiento); no confirmado si se conservan tras la modificación *abliterated*.
- Compatibilidad con endpoints (tag: endpoints_compatible).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ser un GGUF de 4B parámetros, puede ejecutarse con llama.cpp o Ollama en equipos con GPU de consumo, lo que facilita prototipado sin infraestructura en la nube.
- Generación de texto creativo sin restricciones de rechazo: el carácter *uncensored* lo hace adecuado para experimentación en narrativa o guiones donde el modelo base aplicaría filtros, siempre que el uso cumpla la legislación aplicable.
- Investigación sobre alineación y seguridad: útil para estudiar el efecto de la técnica *abliterated* comparando respuestas frente al Qwen3-4B original.
- Asistentes conversacionales de dominio cerrado: para chatbots internos o herramientas de soporte en entornos controlados donde se requiere baja latencia y coste reducido.
- Integración en pipelines de CI/CD para tareas de generación de texto o resúmenes: el formato GGUF y la compatibilidad con endpoints permiten servirlo con motores ligeros.
- Educación y demostraciones: permite mostrar inferencia de LLM en hardware modesto con un modelo de 4B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para un modelo de 4B parámetros en GGUF, las cuantizaciones de 4-5 bits suelen requerir del orden de 2,5-3,5 GB de VRAM, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí (modelo de 4B en GGUF), pero no confirmado explícitamente.
- Opciones de despliegue: llama.cpp (tag: llama-cpp), motores compatibles con GGUF y endpoints (tag: endpoints_compatible). No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-GGUF | 4.022.468.096 | No disponible | Apache 2.0 | GGUF cuantizado, *abliterated*, acceso gated |
| Qwen/Qwen3-4B (base) | 4B (aproximado) | No disponible en esta ficha | Apache 2.0 (según tag) | Modelo original alineado; sin modificación *uncensored* |
| Otras variantes GGUF de Qwen3-4B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La modificación *uncensored* / *abliterated* reduce los mecanismos de rechazo del modelo, lo que aumenta el riesgo de generar contenido dañino, ilegal o inapropiado. No se recomienda su uso en aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: presente en modelos de 4B parámetros; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no confirmada en esta ficha; conviene verificar la configuración del modelo base antes de usarlo en tareas de contexto largo.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia Apache 2.0: permite uso comercial, pero el uso debe cumplir la legislación aplicable en materia de contenido generado.
- No se dispone de información sobre el proceso de cuantización ni sobre posibles degradaciones de calidad respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper arXiv:2309.00071: https://arxiv.org/abs/2309.00071
- Paper arXiv:2505.09388: https://arxiv.org/abs/2505.09388
