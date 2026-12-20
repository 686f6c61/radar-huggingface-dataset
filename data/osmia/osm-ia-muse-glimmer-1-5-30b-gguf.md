# OSMIA/OSM-IA-Muse-Glimmer-1.5-30B-GGUF

## Resumen

OSM-IA-Muse-Glimmer-1.5-30B-GGUF es una redistribución en formato GGUF de Muse Glimmer 1.5-30B, un modelo multimodal de Meta Superintelligence Labs publicado en diciembre de 2026 y redistribuido por el usuario OSMIA a partir de la conversión de Unsloth. Se trata de un transformer causal denso de aproximadamente 29,6B parámetros con un codificador visual ViT-G/14 de unos 1,8B parámetros, entrenado para entrada de texto, imagen y vídeo con salida de texto.

El modelo está orientado a programación agéntica y ejecución local de agentes de IA: incorpora tool calling, razonamiento controlable en cuatro niveles (`low`, `medium`, `high`, `xhigh`) y una ventana de contexto de 1.048.576 tokens. Su relevancia radica en que mantiene el tamaño de Muse Glimmer 1.0 mientras añade entrada de vídeo y contexto de más de un millón de tokens, con cuantizaciones que permiten ejecutarlo en hardware de consumo (12-14 GB en 2-bit).

La ficha describe la versión GGUF distribuida por OSMIA, que es un re-upload de la conversión de Unsloth; no se dispone de información específica sobre el proceso de cuantización realizado por OSMIA más allá de que el repositorio ocupa 327,5 GB y contiene múltiples variantes GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo codificador visual); 27.854.794.240 según metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF: 2-bit, 3-bit, 4-bit, 6-bit, 8-bit (Unsloth Dynamic v3.1, incluye UD-Q4_K_XL y NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 327,5 GB con múltiples variantes) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5-30B es un transformer causal denso de 52 capas con dimensión oculta de 6656 y FFN de tipo SwiGLU con dimensión intermedia de 19.968. El patrón de atención es `[Local, Local, Local, Global]` repetido, con ventana deslizante de 2048 tokens, atención con compuerta (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimensión de cabeza 128. La codificación posicional es RoPE con θ = 500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales).

El componente visual es un codificador ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch size 14, con un máximo de 4.096 tokens visuales por imagen. Los datos de entrenamiento proceden de fuentes públicas y de terceros multimodales, junto con información de productos y servicios de Meta; el corte de conocimiento es el 28 de febrero de 2026. No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La model card menciona que Meta publicó modelos QAT en INT4 y NVFP4, y que las conversiones `UD-Q4_K_XL` y `NVFP4` de Unsloth son casi sin pérdida respecto a esos modelos cuantizados.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento controlable en cuatro niveles (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Programación agéntica: trabaja sobre un codebase, escribe correcciones y ejecuta tests (Terminal-Bench 4.1: 34,9 en 1.5 frente a 0,5 en 1.0, según Meta).
- Tool calling / function calling: planifica tareas, invoca herramientas en secuencia y usa los resultados para decidir el siguiente paso.
- Razonamiento multi-paso con trazas de razonamiento más cortas y menos pasos en tareas complejas según Meta.
- Entrada multimodal: texto, imagen y vídeo; salida únicamente de texto.
- Contexto largo de 1.048.576 tokens para mantener múltiples ficheros fuente, logs de test y resultados de herramientas en una misma conversación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Programación agéntica sobre repositorios: el modelo puede recorrer un codebase, localizar el origen de un fallo, escribir un parche y ejecutar la suite de tests gracias a su contexto de 1M tokens y al soporte de tool calling, integrándose en pipelines de CI/CD.
- Depuración con capturas o grabaciones de pantalla: al aceptar vídeo e imagen como entrada, se le puede pasar una grabación de un bug junto con el código y pedirle un test que reproduzca el problema.
- Asistentes de desarrollo en IDE: con niveles de razonamiento ajustables (`low` a `xhigh`), permite equilibrar latencia y profundidad según la tarea (autocompletado rápido frente a refactorización compleja).
- Análisis de logs y resultados de test: la ventana de 1M tokens permite cargar logs extensos y trazas de herramientas para diagnosticar fallos sin truncar el contexto.
- Automatización de agentes locales: su tamaño (12-14 GB en 2-bit) permite desplegar agentes de múltiples pasos en estaciones de trabajo con GPU de consumo, manteniendo los datos en local.
- Procesamiento de documentación técnica con imágenes y diagramas: el codificador ViT-G/14 con hasta 4.096 tokens visuales por imagen permite extraer información de diagramas de arquitectura, capturas de interfaz o documentación escaneada.
- Evaluación de vídeo para QA: la entrada de vídeo habilita la revisión automatizada de grabaciones de sesión o demos para detectar regresiones visuales.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5-30B | Muse Glimmer 1.0-30B |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks adicionales.

## Requisitos de hardware

- VRAM/RAM estimada (Unsloth Dynamic GGUF, chats cortos, según estimaciones basadas en Muse Glimmer 1.0): 2-bit 12-14 GB; 3-bit 14-15 GB; 4-bit 17 GB; 6-bit 20-22 GB; 8-bit 34 GB.
- En Mac se puede usar memoria unificada; en el resto de equipos, sumar RAM y VRAM disponibles.
- GPU recomendadas: la model card cita una RTX 5090 con UD-Q4_K_XL alcanzando 200-300 tokens/s mediante Unsloth Desktop. No se detallan requisitos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo en cuantizaciones de 2 a 6 bits (12-22 GB); la variante de 8 bits requiere 34 GB.
- Opciones de despliegue: llama.cpp y Unsloth (incluido Unsloth Desktop); el repositorio declara compatibilidad con `transformers` y `endpoints_compatible`.
- Latencia y throughput: 200-300 tokens/s en RTX 5090 con UD-Q4_K_XL según la model card; no hay más datos.
- Advertencia: hay que dejar margen adicional para la caché KV y el proyector visual al usar imagen o vídeo; si los pesos exceden la memoria disponible, el offloading a disco ralentiza la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B (esta ficha, GGUF de OSMIA) | ~29,6B denso | 1.048.576 | Texto, imagen, vídeo | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.0-30B | ~30B denso | no disponible | Texto e imagen | Apache 2.0 | Pesos originales de Meta y GGUF de Unsloth |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada en la información disponible es frente a Muse Glimmer 1.0: mismo tamaño, pero 1.5 añade vídeo, contexto de 1M+ tokens y mejora Terminal-Bench 4.1 de 0,5 a 34,9. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento incluye datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio no documentados.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo generativo de 30B, conviene validar sus salidas en tareas críticas.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar los términos del modelo base de Meta.
- Esta ficha corresponde a un re-upload de terceros (OSMIA) de la conversión de Unsloth; no hay información sobre verificación de integridad ni sobre el proceso de cuantización propio de OSMIA.
- El repositorio ocupa 327,5 GB por contener múltiples cuantizaciones; hay que seleccionar el fichero adecuado antes de descargar.
- En contexto largo (1M tokens) la caché KV consume memoria adicional considerable, no incluida en las estimaciones de 12-34 GB.
- La entrada de vídeo y el proyector visual requieren margen extra de memoria.
- El nivel de razonamiento por defecto es `xhigh`, lo que incrementa latencia y consumo de tokens; para tareas simples conviene bajarlo.
- El corte de conocimiento es el 28 de febrero de 2026; no conoce eventos posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversión original de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Guía de Muse Glimmer 1.5 de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- Documentación de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Configuración del modelo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Discord de OSM IA: https://discord.gg/hKrYsatX9X
