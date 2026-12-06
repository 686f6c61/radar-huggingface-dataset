# WithinUsAI/AGA.FWI

## Resumen

AGA.FWI es un modelo de lenguaje conversacional desarrollado por WithinUsAI, publicado en Hugging Face bajo acceso restringido. Se trata de un modelo entrenado desde cero ("from-scratch") con una arquitectura basada en "fast weights" y orientado a generación de cadenas de razonamiento (chain-of-thought). Con 20,4 millones de parámetros totales y un tamaño de repositorio de 0,1 GB, se sitúa en la categoría de modelos extremadamente pequeños, muy por debajo de los modelos conversacionales habituales.

El modelo está etiquetado como conversacional y entrenado específicamente para inglés (`en`), con pesos en formato safetensors. Su propuesta técnica se apoya en el mecanismo de fast weights, una variante de atención que introduce una memoria asociativa de corto plazo modulada dinámicamente, lo que en teoría permite adaptar el comportamiento del modelo en función del contexto sin necesidad de reentrenar.

La relevancia de este modelo es fundamentalmente experimental: por su tamaño (20M de parámetros) y su licencia propietaria ("all rights reserved"), no está pensado para uso en producción, sino como artefacto de investigación sobre arquitecturas alternativas y razonamiento en modelos pequeños. La información pública disponible es muy limitada, por lo que muchos datos técnicos deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con fast weights (según tags del repositorio) |
| Parametros totales | 20.399.537 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | within-us-ai-all-rights-reserved (acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información pública indica que AGA.FWI emplea una arquitectura de "fast weights", un mecanismo que complementa la atención estándar con una memoria asociativa de corto plazo cuyos pesos se generan dinámicamente a partir del contexto. Esta aproximación, popularizada en trabajos de investigación sobre memoria en transformers, permite al modelo adaptar su función de atención en cada paso sin modificar los pesos base. El modelo se presenta como entrenado desde cero ("from-scratch"), no como un fine-tuning de un modelo preexistente, aunque la model card lo referencia como su propio modelo base.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. La etiqueta "chain-of-thought" sugiere que el entrenamiento incluyó datos de razonamiento paso a paso, pero no se detalla la metodología. Tampoco hay datos públicos sobre la longitud de contexto efectiva ni sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Generación de cadenas de razonamiento (chain-of-thought) según la etiqueta del repositorio.
- Entrenamiento desde cero, lo que implica que su vocabulario y tokenizador son propios y no heredados de otro modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la etiqueta chain-of-thought sugiere cierta capacidad, pero no hay evidencia publicada).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre arquitecturas de memoria: AGA.FWI puede utilizarse como banco de pruebas para estudiar el comportamiento de los fast weights en tareas de modelado de lenguaje, comparando su dinámica interna con transformers estándar de tamaño similar.
- Experimentos educativos sobre entrenamiento desde cero: su reducido tamaño (20M de parámetros) permite reproducir o analizar el pipeline completo de entrenamiento en hardware modesto, algo inviable con modelos de miles de millones de parámetros.
- Estudio de razonamiento en modelos pequeños: la etiqueta chain-of-thought permite investigar hasta qué punto un modelo de 20M de parámetros puede generar trazas de razonamiento coherentes y dónde falla.
- Evaluación de licencias y acceso restringido: útil como caso de estudio sobre modelos gated y licencias propietarias en el ecosistema open source.
- Prototipado de diálogos controlados: en entornos de laboratorio con vocabulario y dominio acotados, puede servir para probar pipelines de inferencia conversacional antes de escalar a modelos mayores.
- Análisis de tokenizadores propios: al ser entrenado desde cero, permite estudiar el impacto de un vocabulario específico en tareas de generación y comprensión en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (20,4M de parámetros × 4 bytes ≈ 82 MB de pesos), y menos de 50 MB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama o Transformers de Hugging Face, siempre que se conviertan los pesos a GGUF; vLLM y TGI no están confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponible; por el tamaño, la latencia sería muy baja en cualquier hardware, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AGA.FWI (WithinUsAI) | 20,4M | no disponible | Propietaria (all rights reserved) | Gated en Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | MIT | Abierta |
| TinyLlama 1.1B (TinyLlama) | 1,1B | 2.048 tokens | Apache 2.0 | Abierta |
| SmolLM-135M (Hugging Face) | 135M | 2.048 tokens | Apache 2.0 | Abierta |

AGA.FWI es entre 6 y 50 veces más pequeño que las alternativas abiertas comparables, pero su licencia propietaria y su acceso restringido limitan su uso frente a modelos como GPT-2 small o SmolLM, que ofrecen licencias permisivas y pesos abiertos. No hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se ha publicado información sobre sesgos del dataset de entrenamiento.
- Riesgo de alucinación: alto, esperable en un modelo de 20M de parámetros entrenado desde cero con datos no documentados.
- Limitaciones de contexto o idioma: solo inglés según la etiqueta; longitud de contexto desconocida, probablemente corta dado el tamaño del modelo.
- Restricciones de licencia: licencia "within-us-ai-all-rights-reserved", que prohíbe el uso comercial sin autorización expresa; además, el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: no recomendado para uso en producción por su tamaño, falta de benchmarks, licencia propietaria y ausencia de documentación técnica detallada.
- La model card no documenta el dataset, el proceso de entrenamiento ni las evaluaciones, lo que impide auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/AGA.FWI
