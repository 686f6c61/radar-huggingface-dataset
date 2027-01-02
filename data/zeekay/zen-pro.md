# zeekay/zen-pro

## Resumen

Zen Pro es un checkpoint de utilidad general de 8B parametros de la familia Zen LM, co-desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation. Esta ficha corresponde al fork de investigacion personal de Zach Kelling (zeekay), derivado mediante fine-tuning del checkpoint canonico `zenlm/zen-pro`. El modelo esta pensado para generacion de texto en ingles y multilingue, con pipelines de `text-generation` sobre la libreria `transformers`.

Su rasgo distintivo es que un unico conjunto de pesos (~8.19B parametros, 16.4 GB en cuatro shards safetensors) sirve a siete presets de dominio —Pro, Finance, Legal, Medical, Multilingual, SQL y Translate— que se seleccionan mediante system prompt en lugar de duplicar pesos por cada especialidad. El checkpoint usa la arquitectura Qwen3 (segun el tag `qwen3` del Hub) y se distribuye bajo licencia Apache-2.0.

Es relevante ahora porque propone un patron de empaquetado eficiente: en vez de mantener siete repositorios de ~16 GB cada uno, se publica un unico repositorio canonico y se diferencian los dominios por prompting. Para desarrolladores que despliegan varios dominios en produccion, esto reduce el coste de almacenamiento y la carga operativa de mantener muchas variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (tag `qwen3`; detalles de atencion no disponibles) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (los pesos se publican en safetensors de precision completa; conversiones a GGUF/AWQ no documentadas) |
| Idiomas soportados | Ingles y multilingue (lista de idiomas concretos no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16,4 GB de repo) |

## Arquitectura y entrenamiento

La model card identifica el modelo con el tag `qwen3`, lo que apunta a una arquitectura transformer de la familia Qwen3 de ~8,19B parametros, con relacion de fine-tuning respecto al checkpoint base `zenlm/zen-pro`. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la estrategia de posicionamiento contextual (RoPE, ya sea renovado o rotativo extendido).

Respecto al entrenamiento, no se publican datos sobre volumen de tokens, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT adicional. Lo unico documentado es que este checkpoint es un fine-tuning del modelo canonico y que el comportamiento por dominio se controla mediante system prompts; el propio autor indica que los siete presets comparten exactamente los mismos pesos de `zenlm/zen-pro`. Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y en modo multilingue.
- Razonamiento general, redaccion y analisis (preset Pro).
- Analisis de documentos financieros, terminologia y filing metrics (preset Finance), sin asesoria de inversion personalizada.
- Extraccion de clausulas, resumen de documentos legales y organizacion de notas de cumplimiento (preset Legal), sin asesoria legal formal.
- Sintesis de literatura biomedica y terminologia clinica (preset Medical), sin diagnosticos ni recomendaciones terapeuticas.
- Comprension y redaccion entre idiomas con preservacion de matices (preset Multilingual).
- Razonamiento sobre esquemas relacionales y generacion de SQL estandar de solo lectura (preset SQL).
- Traduccion fiel e idiomatica con preservacion de tono y formato (preset Translate).
- Plantilla de chat integrada (`apply_chat_template`) con soporte de mensajes de sistema, usuario y asistente.
- Compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` en el Hub.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Atencion al cliente multilingue: usar el preset Multilingual con mensajes de sistema claros permite atender consultas en varios idiomas con el mismo checkpoint, reduciendo el numero de modelos desplegados y simplificando el enrutado.
- Asistente de analisis financiero interno: el preset Finance sirve para resumir filings, extraer metricas y comparar disclosures, siempre que se mantenga la restriccion de no ofrecer recomendaciones de inversion.
- Extraccion de clausulas legales: con el preset Legal se pueden resumir contratos y clasificar clausulas de riesgo; los resultados se revisan por un jurista porque el propio preset advierte de que no es asesoramiento legal.
- Sintesis de literatura medica para investigadores: el preset Medical resume articulos y textos clinicos, pero cualquier decision clinica debe pasar por validacion profesional.
- Generador de SQL en entornos de datos: el preset SQL redacta consultas estandar de solo lectura a partir del esquema dado, integrable en herramientas de BI o asistentes internos con revision humana antes de ejecutar en produccion.
- Traduccion automatica de contenido editorial: el preset Translate esta orientado a traducciones fieles con preservacion de tono y formato, adecuado para guias, documentacion o articulos con revision posterior.
- Asistente general de redaccion y analisis: el preset Pro cubre tareas de escritura tecnica y analisis de documentos cuando no se requiere especializacion de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16 (~16,4 GB) se necesita entorno de ~18-20 GB de VRAM; en cuantizacion 8 bits ~9-10 GB; en 4 bits ~5-6 GB. Son estimaciones tecnicas a partir del tamano del checkpoint, no cifras oficiales.
- GPU recomendadas: A100 40GB, H100, L40S, A10G 24GB; en consumer, RTX 4090 (24 GB) para bf16 o 8 bits, RTX 3090/4080 para 8 bits o inferiores.
- Cabe en consumer GPU: si, en RTX 4090 con pesos bf16, y en GPUs de 8-12 GB con cuantizacion 4 bits (requiere conversion no documentada por el autor).
- Opciones de despliegue: `transformers` (libreria declarada) y `text-generation-inference` (tag del Hub y compatibilidad con endpoints). Conversiones a GGUF/llama.cpp, Ollama o vLLM no estan documentadas en la model card.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-pro | ~8,19B | No disponible | 7 presets de dominio por system prompt | Apache-2.0 | Hugging Face (este repo) |
| zenlm/zen-pro | 8B (base del fine-tuning) | No disponible | Mismo checkpoint canonico | Apache-2.0 | Hugging Face (`zenlm/zen-pro`) |
| zenlm/zen7-35b-a3b | 35B MoE (3B activos segun nombre) | No disponible | Modelo insignia independiente | No disponible | Hugging Face (`zenlm/zen7-35b-a3b`) |
| zenlm/zen6 | No disponible | No disponible | Modelo insignia independiente | No disponible | Hugging Face (`zenlm/zen6`) |

Los dos modelos insignia citados corresponden a la misma familia pero de mayor escala; no se dispone de metricas comparativas publicadas para contrastar rendimiento.

## Limitaciones y advertencias

- Es un fork de investigacion personal sobre el checkpoint canonico; no tiene garantia de mantenimiento ni soporte oficial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un bajo nivel de validacion por la comunidad.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar fiabilidad.
- Los presets Finance, Legal y Medical incluyen avisos explicitos de que no ofrecen asesoria profesional; cualquier uso en esos dominios exige revision humana.
- El soporte multilingue se declara de forma generica, sin lista concreta de idiomas ni evaluacion, lo que limita la confianza en idiomas distintos del ingles.
- La longitud de contexto no esta documentada; no se deberia asumir una ventana concreta en produccion sin verificarla.
- No hay conversion oficial a GGUF ni referencias de despliegue con vLLM u Ollama, lo que complica el uso en entornos con cuantizacion.
- Apache-2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio para atribuciones y condiciones adicionales.
- El modelo esta etiquetado como derivado con relacion finetune de `zenlm/zen-pro`; confundir este fork con el modelo canonico puede crear expectativas erroneas de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-pro
- Modelo base canonico: https://huggingface.co/zenlm/zen-pro
- Sitio del proyecto Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog del proyecto (referido en la card): https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Blog de Zach Kelling: https://blog.zeekay.io
- Perfil del autor: https://zeekay.io
- Coleccion Zen Pro: https://huggingface.co/collections/zenlm/zen-pro-8b-language-model
- Modelo insignia Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo insignia Zen 6: https://huggingface.co/zenlm/zen6
