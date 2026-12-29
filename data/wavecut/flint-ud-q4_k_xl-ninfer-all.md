# WaveCut/Flint-UD-Q4_K_XL-NInfer-all

## Resumen
Este repositorio no contiene un modelo original, sino un artefacto cuantizado y convertido a formato NInfer de Flint, un modelo de mezcla de expertos orientado a agentes de codigo. Flint ha sido desarrollado por Recursive (RecursiveSI) y en este caso el artefacto ha sido generado por WaveCut mediante conversión desde el GGUF UD-Q4_K_XL publicado por Unsloth.

Flint es un modelo MoE de 39.8B parámetros totales (aprox., según la model card del artefacto fuente) con unos 2.5B parámetros activos por token, orientado específicamente a agentes de codigo, razonamiento y llamada a herramientas. Su relevancia radica en que ofrece una alternativa de inferencia eficiente (solo activa una fracción de parámetros por token) y en que este artefacto NInfer permite ejecutarlo en una única pieza de 23.4 GiB con soporte para decodificación especulativa, reutilización de prefijos y salida estructurada.

El artefacto solo funciona con la línea NInfer-all (fork mantenido por el autor) desde commits recientes; las versiones estándar de NInfer no reconocen la familia Flint ni los formatos `gguf_*`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con 49 bloques (35 de ventana deslizante de 513 posiciones con RoPE, 14 de atención completa sin codificación posicional); 2 bloques densos (0 y 1) con MLP SwiGLU de 6144; 47 bloques MoE con 256 expertos enrutados (6 por token) y 1 experto compartido (1024) |
| Parametros totales | 39.8B (aprox., según la model card) |
| Parametros activos | ~2.5B por token |
| Longitud de contexto | no disponible (se menciona ventana deslizante de 513 posiciones en 35 de los 49 bloques) |
| Tipos de cuantizacion | Mezcla por bloques: Q8_0, Q5_K, IQ4_XS, Q4_K, Q6_K, IQ3_S; valores FP32 para router, normas, QK norms y attention sinks |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (un archivo único de 23.4 GiB / 25,109,604,096 bytes, SHA-256 `601165e7…`); derivado del GGUF `flint-UD-Q4_K_XL.gguf` de Unsloth |

## Arquitectura y entrenamiento
El artefacto preserva la arquitectura MoE de Flint: 49 bloques, de los cuales 35 usan atención de ventana deslizante (513 posiciones, RoPE) y 14 usan atención completa sin codificación posicional. Los bloques 0 y 1 son densos con MLP SwiGLU de dimensión 6144; los 47 restantes son bloques MoE con 256 expertos enrutados y selección de 6 por token mediante puntuaciones sigmoid renormalizadas, además de un experto compartido de dimensión 1024. El vocabulario tiene 150,144 tokens y la cabeza de salida no está atada.

La conversión no recuantiza: cada matriz conserva los bloques ggml del GGUF byte a byte y el motor NInfer multiplica en el sitio. El archivo incluye 589 objetos: 293 FP32, 159 Q8_0, 85 Q5_K, 43 IQ4_XS, 3 Q4_K, 1 Q6_K y 1 IQ3_S. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el modelo base se referencia como `RecursiveSI/flint` en revisión `2a247be0`.

## Capacidades
- Generación de texto orientada a agentes de codigo y razonamiento.
- Soporte de tool calling compatible con el esquema de GLM-4.7, devuelto como tool calls con formato OpenAI.
- Salida estructurada y decisiones tipadas.
- Razonamiento en canal propio (con etiquetas think gestionadas por el motor).
- Decodificación especulativa mediante búsqueda por contexto.
- Reutilización de prefijos de prompt y hasta 64 peticiones concurrentes.
- Enlace de expertos enrutados alojados en GPU, memoria host fijada o leídos del propio archivo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Agentes de codigo multi-paso: el modelo está diseñado explícitamente para tareas de agente con tool calling en formato GLM-4.7, lo que permite encadenar lecturas de archivos, ejecuciones y ediciones en pipelines de desarrollo.
- Asistentes de programación en IDE: los ~2.5B parámetros activos por token facilitan latencias bajas en autocompletado y generación contextual sin desplegar el modelo completo para cada petición.
- Atención a desarrolladores/Bot técnico: la reutilización de prefijos de prompt reduce el coste computacional en conversaciones multi-turno sobre la misma base de conocimiento.
- Herramientas CLI de decisión estructurada: la salida tipada y el soporte de salida estructurada permiten usar el modelo para emitir decisiones parseables (JSON, comandos, acciones) en scripts.
- Servidores de inferencia con concurrencia: hasta 64 peticiones concurrentes con decodificación especulativa permiten servir a varios usuarios simultáneos desde un único despliegue NInfer-all.
- Entornos con VRAM limitada: la mezcla de cuantizaciones Q4_K/IQ4_XS/Q5_K del GGUF original mantiene el artefacto en 23.4 GiB, permitiendo ejecutarlo en configuraciones con menos VRAM que un checkpoint en BF16 (que rondaría los ~80 GB en FP16).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el archivo ocupa 23.4 GiB (25,109,604,096 bytes); el motor puede residir parcialmente en memoria host fijada o leer expertos directamente desde disco, por lo que no es obligatorio cargar todo en VRAM.
- GPU recomendadas: no hay datos explícitos; por el tamaño del archivo encaja naturalmente en GPUs con 24 GB o más (RTX 4090, A6000) si se aprovecha el offload de expertos, y con holgura en A100/H100 de 40-80 GB.
- Cabe en consumer GPU: sí, en GPUs de 24 GB como la RTX 4090, siempre que el motor aplique offloading de expertos enrutados a memoria host o al archivo.
- Opciones de despliegue: NInfer-all (rama `master` de `iamwavecut/ninfer-all`), usando la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). Las builds estándar de NInfer no son compatibles.
- Latencia y throughput: no disponibles; la model card solo menciona el soporte de 1 a 64 peticiones concurrentes con decodificación especulativa y reutilización de prefijos.
- Requisito de versión mínima: build desde el commit `e1f2d961` en adelante (versiones anteriores decodificaban algunos prompts a basura); la familia Flint requiere commit `25fda583` o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint (este artefacto) | 39.8B (MoE) | ~2.5B | no disponible | Apache-2.0 | NInfer-all (formato `.ninfer`) |
| RecursiveSI/flint (original) | 39.8B (MoE) | ~2.5B | no disponible | Apache-2.0 (según este artefacto) | Hugging Face, formatos originales del repo |
| unsloth/flint-GGUF (UD-Q4_K_XL) | 39.8B (MoE) | ~2.5B | no disponible | Apache-2.0 | GGUF, multiplataforma con llama.cpp o compatibles |

No se dispone de benchmarks comparativos en la información proporcionada para enfrentar Flint frente a alternativas de otro autor.

## Limitaciones y advertencias
- Requiere NInfer-all: no funciona con NInfer estándar ni, presumiblemente, con llama.cpp, vLLM, Ollama o TGI, ya que emplea formatos `gguf_*` y la familia Flint propios del fork.
- Dependencia de versión: builds anteriores a `e1f2d961` pueden decodificar algunos prompts con salida basura.
- Vocabulario grande (150,144 tokens) con cabeza no atada y mezcla de cuantizaciones: la calidad puede degradarse en comparación con el modelo original en BF16 para tareas de precisión (matemáticas finas, extracción de entidades raras).
- Riesgo de alucinación típico de modelos generativos: no se han publicado evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe aceptable fuera del inglés.
- Restricciones comerciales: la licencia Apache-2.0 permite uso comercial del artefacto, pero deben respetarse las condiciones del modelo base `RecursiveSI/flint` y del GGUF origen de Unsloth (verificar sus respectivas licencias).
- Contexto efectivo limitado por diseño: 35 de los 49 bloques emplean ventana deslizante de 513 posiciones; la longitud de contexto total efectiva no está documentada.
- Proyecto mantenido por un único autor con financiación limitada (la model card solicita patrocinadores): riesgo de mantenimiento de NInfer-all.

## Enlaces
- Repositorio Hugging Face del artefacto: https://huggingface.co/WaveCut/Flint-UD-Q4_K_XL-NInfer-all
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- GGUF origen (Unsloth): https://huggingface.co/unsloth/flint-GGUF
- NInfer-all (fork del motor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor para patrocinio: https://selit.ski/#contact
