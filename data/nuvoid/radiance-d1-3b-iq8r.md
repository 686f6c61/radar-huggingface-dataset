# nuvoid/radiance-d1-3b-iq8r

## Resumen

Radiance D1-3B IQ8R es un contenedor en formato `.rad` (RAD2) del modelo de decisión D1-3B de Liquid AI, convertido internamente por el usuario nuvoid mediante la herramienta `rad-convert` (imagen `stilldeadcode/radiance`). No es un modelo nuevo entrenado desde cero, sino una cuantización y empaquetado del checkpoint original `LiquidAI/d1-3B` (commit `05b80faf`) para ser servido por el motor Radiance a través del endpoint `POST /v1/systemone`, orientado a peticiones de decisión y no a generación de texto libre.

El artefacto principal es `d1-3b-iq8r.rad`, de 3,82 GiB (4.096.675.840 bytes), con arquitectura `lfm2` y cuantización IQ8R generada mediante una receta de 9 reglas. El repositorio completo ocupa 4,1 GB y se distribuye bajo la licencia LFM Open License v1.0, heredada del modelo original de Liquid AI.

Su relevancia es acotada pero específica: permite desplegar un modelo de decisión de aproximadamente 3B parámetros en el motor Radiance con un formato propietario y verificado por hash SHA-256, lo que facilita la reproducibilidad en pipelines de decisión automatizados. La información pública disponible es escasa (0 descargas, 0 likes, sin pipeline declarado ni idiomas especificados), por lo que muchos datos técnicos deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` (familia LFM2 de Liquid AI) |
| Parametros totales | 3B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ8R (cuantización de 8 bits con receta de 9 reglas) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.rad` (contenedor RAD2 propietario del motor Radiance) |

## Arquitectura y entrenamiento

El modelo subyacente es D1-3B de Liquid AI, con arquitectura `lfm2`, una familia de modelos de Liquid AI diseñada para eficiencia en inferencia. No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La conversión se realizó el 29 de noviembre de 2026 con `rad-convert` (imagen `stilldeadcode/radiance`) a partir del checkpoint `LiquidAI/d1-3B` en el commit `05b80faf`, aplicando la receta `d1-3b-iq8r` de 9 reglas y el parámetro `--set decision.type=d1`. El artefacto resultante tiene un SHA-256 documentado (`a9102e0541f6097cac7316a1bd876c83f2f309fceef0558540daf2efe4fd9c0f`), también disponible en el fichero `d1-3b-iq8r.rad.sha256`. No se documentan innovaciones técnicas adicionales más allá del propio proceso de cuantización IQ8R y el empaquetado RAD2.

## Capacidades

- Modelo de decisión: el motor Radiance lo expone en `POST /v1/systemone` para peticiones de decisión, no para generación de texto.
- Acepta `instructions` como cadena de texto; no admite instrucciones en formato de objeto (partes nombradas).
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas soportados.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Integración con el motor Radiance como único mecanismo de despliegue documentado.

## Casos de uso

- Enrutamiento de decisiones en pipelines automatizados: el modelo se invoca en `POST /v1/systemone` para resolver decisiones binarias o categóricas dentro de un flujo de trabajo, aprovechando que el formato `.rad` está pensado para baja latencia en el motor Radiance.
- Validación de solicitudes en sistemas de agentes: puede actuar como árbitro o clasificador de decisiones intermedias cuando las instrucciones se pasan como cadenas de texto simples.
- Control de calidad en procesos de Hindsight: la model card advierte que algunas rutas de decisión de Hindsight envían instrucciones como objetos, por lo que en esas rutas debe usarse otro modelo de decisión o adaptar las llamadas a cadenas.
- Reproducibilidad de despliegues: el hash SHA-256 publicado permite verificar la integridad del artefacto en entornos de producción antes de cargarlo en Radiance.
- Evaluación comparativa de cuantizaciones: al ser una conversión IQ8R de un modelo de 3B, sirve como referencia para medir el impacto de la cuantización en tareas de decisión frente al checkpoint original en safetensors.
- Despliegue en entornos con recursos limitados: el tamaño de 3,82 GiB del artefacto permite alojarlo en máquinas con 8-16 GB de VRAM o RAM, siempre que se use el motor Radiance compatible con RAD2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del artefacto (3,82 GiB en IQ8R) se puede estimar un mínimo de 4-6 GB de VRAM o RAM para cargar los pesos, más el overhead del motor Radiance.
- GPU recomendadas: no disponible; el motor Radiance no documenta GPUs específicas en la información proporcionada.
- Compatibilidad con GPU de consumo: probable en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), aunque no está confirmado por el autor.
- Opciones de despliegue: exclusivamente el motor Radiance (imagen `stilldeadcode/radiance`), que sirve el contenedor RAD2 en `POST /v1/systemone`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Radiance D1-3B IQ8R (este) | 3B | no disponible | `.rad` (RAD2) | LFM Open License v1.0 | Conversión IQ8R para motor Radiance, solo decisión |
| LiquidAI/d1-3B | 3B | no disponible | safetensors (original) | LFM Open License v1.0 | Checkpoint original de Liquid AI, base de esta conversión |
| Otros modelos de decisión de ~3B | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables documentadas en la información proporcionada |

## Limitaciones y advertencias

- Solo acepta `instructions` como cadena de texto; las llamadas que envíen instrucciones como objeto (partes nombradas) fallarán o requerirán otro modelo de decisión.
- El formato `.rad` (RAD2) es propietario del motor Radiance; no es portable a otros runtimes de inferencia sin reconversión.
- No es un modelo de generación de texto: no debe usarse para tareas de chat, redacción, código o matemáticas.
- La información pública es muy limitada (0 descargas, 0 likes, sin pipeline declarado, sin idiomas especificados), lo que dificulta evaluar su comportamiento en producción.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al tratarse de un modelo de decisión, los errores se manifiestan como decisiones incorrectas, potencialmente difíciles de detectar sin validación externa.
- La licencia LFM Open License v1.0 puede imponer restricciones para uso comercial; debe revisarse el texto completo en el enlace de licencia antes de desplegar en producción.
- Al ser una conversión de terceros (nuvoid) y no un artefacto oficial de Liquid AI, no hay garantía de soporte ni de paridad de comportamiento con el checkpoint original.
- La cuantización IQ8R introduce pérdida de precisión respecto al modelo original; no se han publicado evaluaciones del impacto de esta cuantización en tareas de decisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-d1-3b-iq8r
- Modelo original: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Página de Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
