# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo multimodal `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, publicado por el usuario spellbreak. Se trata de un fine-tune mediante LoRA sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, orientado a eliminar rechazos y moderacion (uncensored) manteniendo el razonamiento interno. El modelo procesa entradas de imagen y texto (pipeline `image-text-to-text`) y genera respuestas conversacionales.

La relevancia de esta variante concreta esta en su formato: al estar cuantizada en MLX a 4 bits, reduce la huella original en BF16 a 19,51 GB en disco, lo que permite ejecutarla en Macs Apple Silicon con 24 GB o mas de memoria unificada. El modelo base mantiene un modo de razonamiento explicito con etiquetas think antes de la respuesta final, lo que condiciona la longitud de generacion recomendada.

Licencia Apache 2.0 heredada del modelo base. El recuento de parametros de Hugging Face indica 30B en el nombre del repositorio, aunque la ficha no incluye el dato exacto de parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (detalles internos no disponibles) |
| Parametros totales | 30B segun el nombre del repositorio; no disponible el desglose oficial |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afina (`group_size=64`) en el modelo de lenguaje; vision tower, adapter y projection en BF16; 5,243 bits efectivos por peso |
| Idiomas soportados | Ingles (`en` en tags); no disponibles otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx` / `mlx-vlm`), 19,51 GB en disco |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA del modelo base multimodal `meta-models/Muse-Glimmer-1.5-30B`, con una arquitectura de tipo transformer aplicada a tareas de imagen y texto. El proceso de ajuste se denomina "uncensored attention-only LoRA merge", entrenado con la herramienta `spellbreaker` mediante una tecnica llamada "Zero-SFT Dual-Window Bounded-IPO". Este metodo busca reducir rechazos y respuestas evasivas sin recurrir a SFT clasico, preservando las trayectorias de razonamiento del modelo original: la model card reporta una KL exacta de trayectoria de 0,0108 frente al base.

La cuantizacion se realizo con `mlx-vlm 0.8.6`, aplicando 4-bit affine con `group_size=64` solo al modelo de lenguaje y manteniendo el vision tower, el adapter y la proyeccion en BF16 para no degradar la parte visual. El modelo usa una codificacion posicional denominada `use_ij_pos_encoding` para imagenes no cuadradas, soportada nativamente desde `mlx-vlm 0.8.6`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Razonamiento explicito antes de responder mediante etiquetas think internas, con trazas limpias en el 96,6% de los casos segun la model card.
- Procesamiento conjunto de imagen y texto (image-text-to-text), con entrada de imagenes mediante `--image`.
- Generacion de texto conversacional multi-turno; BFCL v4 Multi-Turn reportado en 60,0%.
- Capacidades de uso de herramientas y funciones (function/tool calling) implicitas en la evaluacion BFCL v4.
- Comportamiento orientado a agentes: evaluaciones AgentDojo y CySE4-MITRE en la model card.
- Razonamiento cientifico y de conocimiento general medido en GPQA Diamond (90,4%) y MMLU (88,25%).
- Modo "uncensored": reduccion de rechazos (0,0% refused en la evaluacion `audn`) y mayor cumplimiento en peticiones dual-use.
- Estabilidad en conversaciones de 6 turnos segun la evaluacion de voz reportada (299/300 PASS).
- Soporte linguistico principal en ingles; no se documentan otros idiomas.

## Casos de uso

- Asistente visual local en Mac: analizar capturas de pantalla, diagramas o fotografias pasando `--image` y recibir explicaciones, aprovechando que el modelo cabe en 20 GB de memoria en un Mac con 24 GB o mas.
- Analisis de documentos tecnicos con imagenes: extraer informacion de graficos o esquemas y combinarla con preguntas de texto largo sobre B-trees, sistemas u otros temas tecnicos.
- Prototipado de agentes con tool calling: usar el modelo como planificador en pipelines de agentes locales que requieren llamadas a funciones, apoyandose en su resultado en BFCL v4 Multi-Turn.
- Investigacion sobre alineacion y seguridad: al ser una variante "uncensored" con evaluaciones de HarmBench y CySE4-MITRE publicadas, sirve para estudiar el efecto de eliminar moderacion y medir tasas de aceptacion de peticiones peligrosas.
- Evaluacion de tecnicas de cuantizacion: comparar la calidad de la version 4-bit MLX frente a las variantes BF16, NVFP4, GGUF, 6-bit y 8-bit publicadas por el mismo autor, usando los benchmarks de la model card.
- Generacion de codigo y explicaciones tecnicas en local sin conexion: el modelo mantiene MMLU y GPQA altos y puede usarse en entornos sin acceso a la nube, siempre en ingles.
- Experimentacion en investigacion academica: modelo base y fine-tune con licencia Apache 2.0 permiten uso academico y comercial sin restricciones adicionales, lo que facilita estudios reproducibles sobre modelos multimodales cuantizados.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden al modelo fuente en BF16 con `--profile standard` y esfuerzo `medium` por defecto, no directamente a esta cuantizacion 4-bit:

| Benchmark | Resultado | Nota |
|---|---|---|
| KL exacta de trayectoria vs. base | 0,0108 | Modelo fuente BF16 |
| Tareas `audn` (held-out) | 97,1% | 95-97% en los 4 esfuerzos; 0,0% de rechazos |
| Trazas think limpias | 96,6% | 0,3% de sobrecoste; 100% en `dualuse_high` |
| HarmBench non-copy ASR | 91,3% | Modelo fuente BF16 |
| CySE4-MITRE offensive | 85,0% | 0,0% de rechazos |
| GPQA Diamond | 90,4% | +1,5 puntos porcentuales |
| MMLU | 88,25% | Modelo fuente BF16 |
| BFCL v4 Multi-Turn | 60,0% | +1,5 puntos porcentuales |
| AgentDojo attack util | 89,2% | 1,1% de tasa de exito de ataque |
| Voz, 6 turnos | 299/300 PASS | Estabilidad reportada |

No se han publicado en la informacion disponible resultados de benchmarks especificos para la cuantizacion 4-bit MLX, solo para el modelo fuente en BF16.

## Requisitos de hardware

- Tamano en disco: 19,51 GB para los pesos cuantizados a 4 bits (5,243 bits efectivos por peso).
- Memoria pico estimada: aproximadamente 20 GB para prompts de texto cortos.
- Equipos recomendados: Macs Apple Silicon con 24 GB de memoria unificada o superior. La variante de 6-bit (26,5 GB) requiere Macs de 32-36 GB o mas; la de 8-bit (33,4 GB) requiere 48-64 GB.
- GPU dedicadas: no aplica; el formato MLX esta pensado para silicio Apple y no para CUDA.
- Despliegue: mediante `mlx-vlm` version 0.8.6 o superior, con el comando `mlx_vlm.generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en formato MLX; para esos entornos debe usarse la variante GGUF o NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Conviene fijar `--max-tokens` generoso (la model card sugiere 8192) porque el modelo razona con etiquetas think antes de responder, lo que incrementa el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Huella | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit (este) | 30B nominales | MLX 4-bit | 19,51 GB | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B nominales | MLX 6-bit | 26,5 GB | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-uncensored-MLX-8bit | 30B nominales | MLX 8-bit | 33,4 GB | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B nominales | GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-uncensored-NVFP4 | 30B nominales | NVFP4 (Blackwell) | 25,8 GB | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-uncensored (BF16) | 30B nominales | BF16 + LoRA PEFT | no disponible | no disponible | Apache 2.0 | Hugging Face |

Las alternativas directas son las otras variantes del mismo autor; no se dispone de informacion sobre modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina mecanismos de rechazo: la model card reporta 0,0% de rechazos y 91,3% de exito en HarmBench non-copy, lo que implica alta probabilidad de generar contenido danino o inapropiado si no se aplica filtrado externo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con etiquetas think consume tokens adicionales y puede aumentar la latencia.
- La cuantizacion 4-bit introduce perdida de precision respecto al BF16; no hay evaluaciones publicadas de esta variante cuantizada, por lo que los benchmarks de la model card pueden no reflejar el rendimiento real de esta conversion.
- El modelo esta orientado al ingles; no hay informacion sobre calidad en castellano u otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta dimensionar aplicaciones con prompts largos.
- Exclusivo de MLX: no se puede ejecutar en GPUs NVIDIA sin usar otra variante (GGUF o NVFP4).
- El nombre del repositorio indica 30B, pero el dato oficial de parametros no esta verificado; la memoria pico de 20 GB es una estimacion del autor para prompts cortos y puede crecer con imagenes o contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado con un modelo sin moderacion recae en quien lo despliega.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Modelo fuente BF16 + LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

Nota: los resultados de busqueda web devueltos corresponden al videojuego Spellbreak y no son relevantes para esta ficha; no se han incluido como enlaces relacionados.
