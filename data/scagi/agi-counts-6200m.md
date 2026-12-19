# ScAGI/agi-counts-6200m

## Resumen

AGI Counts 6.2B es un artefacto publicado por ScAGI en Hugging Face bajo el pipeline de `text-generation`, pero no es un modelo de lenguaje neuronal convencional. Segun su model card, se trata de una tabla de conteo nativa verificada con 6.200 millones de entradas retenidas, acompanada de un modelo de enrutamiento entrenado de 4.096 tokens. El autor indica explicitamente que estas entradas no son pesos neuronales densos, lo que lo aleja de la categoria de transformers o MoE al uso.

El artefacto incluye documentacion de procedencia: recibos del dataset (un prefijo original de 3.200 millones de entradas mas una ampliacion deduplicada de fuentes publicas), un manifiesto con partes ordenadas y hashes SHA-256 por parte y agregados, y un archivo de investigacion reproducible alojado en GitHub con runtime indexado, instrucciones de descarga, protocolo de generalizacion y experimentos de referencia. El repositorio ocupa 77,9 GB.

Su relevancia es metodologica mas que de rendimiento: propone una arquitectura basada en tablas de conteo verificables criptograficamente en lugar de pesos entrenados opacos. El propio autor advierte que es un checkpoint verificado, no un resultado de evaluacion ni una afirmacion de mejora en capacidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de conteo nativa con modelo de enrutamiento entrenado de 4.096 tokens (no son pesos neuronales densos) |
| Parametros totales | 6.200 millones de entradas de tabla de conteo (el nombre del modelo indica 6.2B); no disponible el numero de parametros del enrutador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el enrutador opera sobre 4.096 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Artefactos divididos en partes con hashes SHA-256 por parte y agregados; concatenar en orden de indice y verificar el hash agregado antes de usar. Formato concreto (safetensors, GGUF, etc.) no disponible |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card no es un transformer ni un MoE: es una tabla de conteo nativa con 6.200 millones de entradas retenidas, mas un modelo de enrutamiento de 4.096 tokens entrenado sobre esa tabla. El autor subraya que las entradas de la tabla no son pesos neuronales densos, por lo que las comparaciones habituales de parametros, capas y atencion no aplican directamente.

El entrenamiento se documenta mediante recibos de dataset: un prefijo original de 3.200 millones de entradas y una ampliacion posterior a partir de fuentes publicas deduplicadas, con 6.200 millones de tokens de entrada. El archivo incluye el codigo fuente de entrenamiento, no el corpus bruto. La procedencia se garantiza con un manifiesto de partes ordenadas y SHA-256 por parte y agregado, y con un paquete de investigacion reproducible en GitHub (commit `5c67d11a5cf1da1dc970e6801fa150bcafe12936`) que contiene runtime indexado, protocolo de generalizacion, contabilidad de almacenamiento y experimentos de referencia completados. El checkpoint queda fijado a la revision `66578b21cb433b4a2d3a7ea1b2689fb82b5c2ad9`.

## Capacidades

- Generacion de texto declarada en el pipeline (`text-generation`), aunque el autor no aporta evidencia de calidad conversacional.
- Enrutamiento sobre un modelo entrenado de 4.096 tokens.
- Tabla de conteo verificable mediante hashes SHA-256, con verificacion integra de los artefactos antes de su uso.
- Reproducibilidad: runtime indexado, protocolo de generalizacion y experimentos de referencia publicados en el repositorio de investigacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre arquitecturas alternativas a los transformers: el modelo permite reproducir experimentos de generalizacion con el protocolo publicado y comparar el enfoque de tabla de conteo con modelos neuronales densos de tamano similar.
- Auditoria de procedencia de datos: el manifiesto con SHA-256 por parte y agregado permite verificar integridad y trazabilidad de un artefacto de 77,9 GB en entornos de investigacion con requisitos de reproducibilidad.
- Estudio de deduplicacion de corpus: los recibos de dataset documentan el prefijo de 3.200 millones de entradas y la ampliacion deduplicada de fuentes publicas, util para analizar el efecto de la deduplicacion en tablas de conteo.
- Enrutamiento de tokens en pipelines de recuperacion: el enrutador de 4.096 tokens puede estudiarse como componente de indexado o seleccion de contexto en sistemas de recuperacion de informacion.
- Docencia y formacion: el paquete de investigacion reproducible (runtime, contabilidad de almacenamiento, experimentos de referencia) sirve como material didactico sobre verificacion criptografica de checkpoints.
- Validacion de infraestructura de almacenamiento y distribucion: el formato por partes con hashes agregados es un caso practico para disenar pipelines de descarga y verificacion de artefactos grandes en repositorios tipo Hugging Face.
- Experimentos de referencia frente a pilotos: la model card distingue el piloto de referencia del Counts de produccion, lo que permite disenar comparativas controladas entre ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que se trata de un checkpoint verificado y no de un resultado de evaluacion ni de una afirmacion de mejora en capacidad conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 77,9 GB, por lo que el almacenamiento en disco necesario es de al menos esa cifra mas espacio para la concatenacion y verificacion de partes.
- GPU recomendadas: no disponible. El artefacto no es un modelo neuronal denso, por lo que las estimaciones habituales de VRAM por parametro no son directamente aplicables.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: no disponible. La model card menciona un runtime indexado en el repositorio de investigacion, pero no detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El autor no publica comparativas con otros modelos, y la naturaleza del artefacto (tabla de conteo con enrutador, no pesos neuronales densos) impide una comparacion directa con modelos de 6-7B convencionales en parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El autor advierte que es un checkpoint verificado y no un resultado de evaluacion ni una afirmacion de mejora en capacidad conversacional.
- Las entradas de la tabla de conteo no son pesos neuronales densos; no debe asumirse un comportamiento equivalente al de un LLM de 6-7B.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Los idiomas soportados no estan documentados.
- El archivo contiene codigo fuente de entrenamiento, no el corpus bruto, lo que limita la reproduccion completa del entrenamiento.
- El checkpoint esta fijado a una revision concreta (`66578b21cb433b4a2d3a7ea1b2689fb82b5c2ad9`); las actualizaciones posteriores no duplican el checkpoint.
- Es obligatorio concatenar las partes en orden de indice y verificar el hash agregado antes de usar el artefacto; omitir este paso invalida la garantia de integridad.
- El piloto de referencia es distinto del Counts de produccion y no debe confundirse con el.
- Riesgo de alucinacion y sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/agi-counts-6200m
- Repositorio de investigacion (release research-2026-12-11): https://github.com/Marxist-Leninist/agi-counts/tree/5c67d11a5cf1da1dc970e6801fa150bcafe12936/releases/research-2026-12-11
- Identidades de checkpoint e instrucciones: https://github.com/Marxist-Leninist/agi-counts/tree/5c67d11a5cf1da1dc970e6801fa150bcafe12936/releases/research-2026-12-11/CHECKPOINTS.md
- Archivo fuente revisado: `research/research-2026-12-11.tar.gz` (SHA-256 `6426223eedcd5d7bd104cbadd7be773f89c372bec91b82a276e028f955d241c2`)
- Procedencia de fuente y checkpoint: `research/research-2026-12-11.json`
