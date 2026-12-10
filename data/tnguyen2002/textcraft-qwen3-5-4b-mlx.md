# tnguyen2002/textcraft-qwen3.5-4b-mlx

## Resumen

textcraft-qwen3.5-4b-mlx es la conversión a formato MLX (bf16, sin cuantización) del modelo textcraft-qwen3.5-4b, un ajuste fino de Qwen3.5 de 4B parámetros orientado a la generación de programas Python en el DSL de construcción de textcraft. El modelo transforma una descripción textual de una edificación (por ejemplo, "una pequeña torre de vigilancia de piedra con tejado de madera") en un programa ejecutable que, al correrlo, produce una construcción de Minecraft. Lo desarrolla el usuario tnguyen2002 y se distribuye con licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy específico de generación de código estructurado (DSL restringido) sobre un modelo base de 4B parámetros; por otro, la variante MLX está pensada para ejecutarse en Apple Silicon, lo que la hace accesible en portátiles Mac sin GPU dedicada. El repositorio ocupa 8,4 GB y acumula 83 descargas en el momento de la consulta.

El modelo solo declara soporte de inglés y está alineado mediante DPO sobre el modelo base textcraft-qwen3.5-4b. No se dispone de datos públicos de benchmarks ni de la composición exacta del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5), ajustada para generación de código en DSL |
| Parametros totales | 4.205.749.760 (4,2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en esta variante MLX; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base textcraft-qwen3.5-4b, que a su vez deriva de la familia Qwen3.5 con 4,2B parámetros en una arquitectura transformer decoder-only. La model card indica que el ajuste incluye una fase de DPO (Direct Preference Optimization), lo que sugiere un entrenamiento en dos etapas: primero un ajuste supervisado sobre pares descripción–programa en el DSL de textcraft y después una optimización de preferencias para alinear las salidas con programas válidos y construcciones correctas.

La innovación técnica principal no está en la arquitectura sino en el dominio: el modelo genera código en un DSL cerrado de 10 funciones (la versión original del repositorio textcraft, commit ac23ff3). Es importante señalar que la rama `main` del repositorio ha migrado a una API de dos funciones distinta, por lo que los programas generados por este modelo solo son ejecutables con el código del commit ac23ff3. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de código en el DSL de construcción de textcraft a partir de descripciones en lenguaje natural.
- Traducción de restricciones de tamaño (por ejemplo, "máximo 16 bloques de arista") en programas que respetan un volumen delimitado.
- Generación de estructuras Minecraft con materiales, formas y tejados especificados en la petición.
- Modo conversacional con plantilla de chat (apply_chat_template) y soporte de modo thinking desactivable mediante `enable_thinking=False`.
- Muestreo configurable (temperatura, min_p) para controlar la diversidad de los programas generados.
- Ejecución integrada con el servidor de construcciones del repositorio textcraft (`python -m mc.server --backend mlx`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Generación automática de construcciones en Minecraft para servidores y mods: el modelo recibe la descripción del jugador y devuelve un programa del DSL que el servidor ejecuta para colocar los bloques, eliminando la necesidad de construir a mano.
- Herramienta de autoría para creadores de contenido: un streamer describe una estructura y obtiene el programa generado, que puede revisar y ajustar antes de ejecutarlo en su mundo.
- Prototipado rápido de mapas y escenarios: los diseñadores de niveles generan variantes de edificios (torres, casas, puentes) con restricciones de tamaño para encajarlas en un mapa existente.
- Docencia de programación y DSL: el modelo sirve como ejemplo práctico de generación de código restringido y de cómo un LLM puede producir programas válidos en un lenguaje de dominio específico.
- Integración en pipelines de generación procedural: el DSL generado se puede versionar, testear y encadenar con otras herramientas del repositorio textcraft para producir lotes de construcciones.
- Despliegue local en Mac: al estar en formato MLX bf16, se puede ejecutar en Apple Silicon para demos interactivas o investigación sin depender de servicios en la nube.
- Evaluación de ajuste fino con DPO: útil como caso de estudio de alineación de un modelo de 4B hacia un formato de salida muy estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser bf16 sin cuantizar y 4,2B parámetros, los pesos ocupan aproximadamente 8,4 GB; se necesita memoria unificada o VRAM suficiente para pesos más caché KV (estimación orientativa de 10–12 GB en total, dependiente de la longitud de contexto).
- GPU recomendadas: no aplica para MLX (pensado para Apple Silicon); en el ecosistema CUDA se requeriría una GPU con al menos 12–16 GB de VRAM para bf16, como RTX 4080/4090 o A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más de VRAM si se convierte a otro backend; en Mac, en equipos con 16 GB de memoria unificada o más.
- Opciones de despliegue: mlx-lm (librería nativa del repositorio), servidor `mc.server` del repositorio textcraft con backend MLX. Para otros entornos habría que convertir los pesos (por ejemplo a GGUF o safetensors estándar), lo que no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft-qwen3.5-4b-mlx | 4,2B | no disponible | DSL Minecraft | Apache 2.0 | Hugging Face (MLX) |
| textcraft-qwen3.5-4b (base del que deriva) | 4,2B | no disponible | DSL Minecraft | Apache 2.0 | Hugging Face |
| Qwen3.5 4B (modelo base de la familia) | ~4B | no disponible | propósito general | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo genera programas válidos para el DSL del commit ac23ff3 del repositorio textcraft; la rama `main` usa una API de dos funciones incompatible, por lo que los programas fallarán si se ejecutan con el código actualizado.
- Idioma limitado al inglés: las peticiones en castellano u otros idiomas no están soportadas oficialmente y probablemente degraden la calidad del programa generado.
- Riesgo de alucinación: puede producir llamadas a funciones inexistentes del DSL, argumentos fuera de rango o construcciones que excedan el límite de tamaño solicitado; es recomendable validar el programa antes de ejecutarlo.
- No se documentan sesgos específicos, pero al derivar de un modelo general de Qwen3.5 puede heredar sesgos del corpus original.
- La variante MLX está atada al ecosistema Apple Silicon; no es directamente usable en CUDA sin conversión.
- No hay información pública sobre el dataset de entrenamiento, lo que dificulta evaluar cobertura y robustez fuera del dominio de construcciones sencillas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del modelo base Qwen3.5 antes de un despliegue en producción.
- El modelo tiene muy poca tracción (83 descargas, 0 likes) y no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b-mlx
- Modelo base: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b
- Repositorio textcraft (commit compatible): https://github.com/tnguyen2002/textcraft/tree/ac23ff3
- Especificación del DSL: https://github.com/tnguyen2002/textcraft/blob/ac23ff3/dsl/spec.md
- Instrucciones del servidor de Minecraft: https://github.com/tnguyen2002/textcraft/blob/ac23ff3/mc/INSTALL.md
