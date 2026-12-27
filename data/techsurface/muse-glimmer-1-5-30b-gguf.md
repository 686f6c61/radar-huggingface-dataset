# TechSurface/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5-30B es un modelo de visión e lenguaje de pesos abiertos desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer denso causal de aproximadamente 29,6B de parámetros que combina un codificador de percepción visual de ~1,8B (ViT-G/14) con un modelo de lenguaje de 52 capas, y amplía la ventana de contexto hasta 1.048.576 tokens.

La ficha corresponde a la conversión a GGUF realizada por TechSurface a partir del modelo base `meta-models/Muse-Glimmer-1.5-30B`, con cuantizaciones dinámicas de Unsloth (familia UD-Q4_K_XL y NVFP4) orientadas a inferencia local. El modelo está pensado para programación agéntica, uso de herramientas y razonamiento de varios pasos sobre entradas de texto, imagen y vídeo.

Su relevancia actual radica en que mantiene el tamaño de Muse Glimmer 1.0 pero añade entrada de vídeo y contexto de más de un millón de tokens, con un modo de razonamiento controlable (`low`, `medium`, `high`, `xhigh`) y un rendimiento declarado de 200-300 tokens/s en una RTX 5090 con la cuantización UD-Q4_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de visión); 27.854.794.240 según los metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinámicos de Unsloth: 2, 3, 4, 6 y 8 bits, incluidos UD-Q4_K_XL y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio con librería `transformers`; tamaño total del repo: 327,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue un patrón de atención híbrido `[Local, Local, Local, Global]` repetido, con ventana deslizante de 2048 tokens, atención con compuertas (*gated attention*), 32 cabezas de consulta frente a 2 de clave/valor (GQA con ratio 16:1) y dimensión de cabeza de 128. La dimensión oculta es 6656, hay 52 capas, el FFN es de tipo SwiGLU con dimensión intermedia de 19.968 y la codificación posicional es RoPE con θ = 500.000, aplicada únicamente en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales) y admite hasta 4.096 tokens visuales por imagen. El codificador de percepción (referenciado en el paper arXiv:2504.13181) es un ViT-G/14 de ~1,8B de parámetros, 50 capas, anchura 1536 y tamaño de parche de 14.

Los datos de entrenamiento combinan fuentes multimodales públicas y de terceros, junto con información de productos y servicios de Meta, curada y enriquecida por Meta y sus proveedores. El corte de conocimiento declarado es el 28 de febrero de 2026. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. Meta indica que el modelo incorpora entrenamiento con cuantización (QAT) en INT4 y NVFP4 para las cuantizaciones optimizadas.

## Capacidades

- Generación de texto y razonamiento controlable: el modo de razonamiento se ajusta entre `low`, `medium`, `high` y `xhigh`; el valor por defecto declarado es `xhigh`. La model card menciona etiquetas think para el bloque de razonamiento.
- Programación agéntica: trabajo sobre codebases, escritura de parches y ejecución de pruebas; Meta reporta 34,9 en Terminal-Bench 4.1 frente a 0,5 en la versión 1.0.
- Uso de herramientas (*tool calling*): planificación de tareas, llamadas secuenciales a herramientas y empleo de sus resultados para decidir pasos siguientes, con trazas de razonamiento más cortas y menos pasos según Meta.
- Razonamiento de varios pasos con contexto muy largo: hasta 1.048.576 tokens, útil para mantener ficheros fuente, registros de pruebas y resultados de herramientas en la misma conversación.
- Entrada multimodal: texto, imagen y vídeo; salida únicamente de texto. Admite hasta 4.096 tokens visuales por imagen.
- Capacidades multilingües: no especificadas en la información disponible.

## Casos de uso

- Programación agéntica en repositorios grandes: con 1.048.576 tokens de contexto puede cargar ficheros fuente, registros de pruebas y resultados de herramientas en la misma conversación y proponer un parche que ejecute los tests correspondientes.
- Automatización de atención al cliente: conversaciones multi-turno con contexto largo y entrada de imagen o vídeo, útil para que el cliente envíe capturas o grabaciones de pantalla del problema y el modelo mantenga el historial completo.
- Depuración asistida por vídeo: a partir de una grabación de pantalla de un fallo y del código fuente, el modelo puede redactar un test que reproduzca el problema.
- Despliegue local en estación de trabajo: las cuantizaciones de 2-4 bits caben en 12-17 GB de RAM más VRAM, lo que permite ejecutar el modelo en GPUs de consumo y Mac con memoria unificada sin depender de la nube.
- Pipeline de CI/CD con llamadas a herramientas: el soporte de *tool calling* permite integrarlo en flujos donde el modelo invoque comandos, lea la salida y decida los siguientes pasos de forma autónoma.
- Análisis de documentación técnica extensa: la ventana de contexto de más de un millón de tokens permite introducir manuales o especificaciones completas y hacer preguntas sobre ellos.
- Razonamiento multimodal en peritaje o soporte técnico: combinando imagen y texto, el modelo puede describir defectos, comparar capturas y generar informes de texto.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5-30B | Muse Glimmer 1.0-30B |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/RAM estimada por cuantización GGUF dinámica de Unsloth (para conversaciones cortas): 2 bits 12-14 GB, 3 bits 14-15 GB, 4 bits 17 GB, 6 bits 20-22 GB, 8 bits 34 GB. Las estimaciones se basan en Muse Glimmer 1.0 y deben sumarse en el caso de usar RAM y VRAM por separado, o usarse memoria unificada en Mac.
- Cabe en GPUs de consumo: con cuantizaciones de 2 a 4 bits el modelo entra en tarjetas de 16-24 GB; Unsloth indica 200-300 tokens/s con UD-Q4_K_XL en una RTX 5090.
- GPUs recomendadas: no se especifican modelos de datacenter en la información disponible; para 8 bits se necesitan ~34 GB de memoria, lo que apunta a A6000/RTX 6000 Ada o superiores.
- Debe reservarse memoria extra para la caché KV y el proyector visual cuando se usen imágenes o vídeo.
- Opciones de despliegue: llama.cpp, Unsloth Desktop, y la librería `transformers` indicada en los metadatos del Hub.
- Latencia y throughput: 200-300 tokens/s en RTX 5090 con UD-Q4_K_XL según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B | ~29,6B densos | 1.048.576 | Apache 2.0 | Pesos abiertos (Meta) y GGUF (TechSurface, Unsloth) | Terminal-Bench 4.1: 34,9 |
| Muse Glimmer 1.0-30B | ~29,6B densos | No disponible | Apache 2.0 | Pesos abiertos | Terminal-Bench 4.1: 0,5 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado en la información disponible; en tareas agénticas con llamadas a herramientas deben validarse las acciones antes de ejecutarlas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada; los datos de entrenamiento incluyen información de productos y servicios de Meta, lo que puede introducir sesgos hacia ese ecosistema.
- Idiomas soportados no especificados: no hay garantía documentada de rendimiento multilingüe.
- La salida es solo de texto: el modelo no genera imágenes ni vídeo.
- El desbordamiento de memoria obliga a *offload* a disco, lo que degrada la velocidad de generación; hay que reservar espacio para la caché KV y el proyector visual.
- Las estimaciones de memoria se basan en la versión 1.0 y en conversaciones cortas; con contextos largos de 1M de tokens el consumo real será mayor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones específicas del modelo base de Meta y de las cuantizaciones derivadas.
- Los archivos GGUF son conversiones de terceros: la calidad de cada cuantización depende del procedimiento empleado y debe verificarse antes de usarla en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TechSurface/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de Unsloth para Muse Glimmer: https://unsloth.ai/docs/models/muse-glimmer
- GGUFs dinámicos de Unsloth v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Discord de Unsloth: https://discord.gg/unsloth
