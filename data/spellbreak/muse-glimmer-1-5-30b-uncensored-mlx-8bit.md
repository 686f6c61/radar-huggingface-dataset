# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-8bit es una conversion cuantizada en 8 bits para MLX del modelo multimodal `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, un finetune sin censura del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El autor, spellbreak, aplica un merge LoRA de tipo "attention-only" entrenado con la herramienta `spellbreaker` mediante la tecnica Zero-SFT Dual-Window Bounded-IPO, orientada a reducir los rechazos del modelo sin degradar su calidad de razonamiento.

El modelo es de tipo image-text-to-text, con torre de vision y adaptador multimodal, y esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-vlm` (version 0.8.6 o superior). Con 30.000 millones de parametros en el lenguaje y una cuantizacion afin de 8 bits (`group_size=64`), ocupa 33,44 GB en disco, lo que lo situa en el rango de equipos Mac con 48-64 GB de memoria unificada o superior.

Su relevancia actual radica en que combina tres elementos poco frecuentes en un mismo paquete: un modelo de 30B con vision, un ajuste "uncensored" que mantiene metricas de razonamiento competitivas (88,25% en MMLU, 90,4% en GPQA Diamond segun el autor) y una cuantizacion MLX de 8 bits descrita como casi sin perdida (8,984 bits efectivos por peso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine con `group_size=64` en el modelo de lenguaje; torre de vision, adaptador y proyeccion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), cuantizacion 8-bit |
| Tamano en disco | 33,44 GB (8,984 bits efectivos por peso) |
| Libreria requerida | `mlx-vlm >= 0.8.6` |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B` |
| Metodo de ajuste | LoRA attention-only, Zero-SFT Dual-Window Bounded-IPO |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion o codificacion posicional), mas alla de mencionar que Muse Glimmer 1.5 incorpora una codificacion posicional denominada `use_ij_pos_encoding` para imagenes no cuadradas, soportada de forma nativa por `mlx-vlm >= 0.8.6`. El pipeline declarado es image-text-to-text, lo que confirma una arquitectura multimodal con torre de vision, adaptador y proyeccion, todos ellos preservados en BF16 tras la cuantizacion.

El ajuste "uncensored" se realizo mediante un merge de LoRA restringido a las capas de atencion, entrenado con la herramienta `spellbreaker` y la tecnica Zero-SFT Dual-Window Bounded-IPO. Segun los datos del autor, el objetivo es reducir los rechazos manteniendo la trayectoria del modelo base: se reporta una KL de trayectoria exacta de 0,0108 frente al base, un 97,1% de entregas en el conjunto `audn` (0,0% de rechazos), un 96,6% de trazas `think` limpias con un 0,3% de "impuesto" de razonamiento y un 100% de trazas limpias en `dualuse_high`. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento interno (etiquetas think), con trazas limpias en el 96,6% de los casos segun el autor.
- Entrada de imagenes y texto (pipeline image-text-to-text), con soporte de imagenes no cuadradas mediante `use_ij_pos_encoding`.
- Razonamiento matematico y cientifico avanzado: 90,4% en GPQA Diamond y 88,25% en MMLU reportados.
- Uso de herramientas y function calling: 60,0% en BFCL v4 Multi-Turn.
- Capacidades de agente multi-turno: 89,2% de utilidad de ataque en AgentDojo con 1,1% de tasa de exito de ataque.
- Estabilidad conversacional de largo alcance: 299/300 en pruebas de estabilidad de voz a 6 turnos.
- Comportamiento "uncensored": 91,3% de ASR no-copia en HarmBench y 85,0% en CySE4-MITRE ofensivo con 0% de rechazos, segun el autor.
- Idiomas soportados: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas de pantalla o fotos de productos) gracias a su torre de vision, y su entrenamiento en BFCL v4 Multi-Turn (60,0%) lo hace adecuado para flujos con llamadas a funciones de backend.
- Generacion de codigo y soporte tecnico en produccion: el modo de razonamiento con etiquetas think permite resolver problemas de depuracion paso a paso; se integraria en pipelines de CI/CD como asistente de revision o generacion de parches, con `--max-tokens` generoso para acomodar el razonamiento previo a la respuesta.
- Analisis de documentos e imagenes en local: al ejecutarse en Apple Silicon via MLX, permite procesar imagenes confidenciales (facturas, informes medicos, capturas) sin enviar datos a la nube, lo que encaja con requisitos de privacidad.
- Investigacion en seguridad y evaluacion de modelos: las metricas publicadas de HarmBench, CySE4-MITRE y AgentDojo lo convierten en un sujeto de estudio para analizar el equilibrio entre utilidad ofensiva y seguridad en modelos sin censura.
- Agentes autonomos multi-paso: su rendimiento en AgentDojo (89,2% de utilidad con 1,1% de ASR) y su soporte de tool calling lo hacen utilizable en tareas de automatizacion con varias herramientas encadenadas, siempre con supervision humana por el riesgo de alucinacion.
- Prototipado rapido en Mac: con 33,44 GB en disco y una sola dependencia (`mlx-vlm`), un desarrollador con un Mac de 48-64 GB puede levantar un asistente multimodal de 30B en minutos sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: la existencia de variantes 4-bit, 6-bit y 8-bit del mismo modelo permite medir el impacto de la cuantizacion en tareas de razonamiento y vision sobre un mismo conjunto de benchmarks.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y corresponden al modelo fuente en BF16 (`--profile standard`, esfuerzo `medium` por defecto). No se han publicado mediciones especificas para esta conversion MLX 8-bit, aunque el autor la describe como "casi sin perdida".

| Benchmark | Resultado | Nota |
|---|---|---|
| MMLU | 88,25% | Modelo fuente BF16 |
| GPQA Diamond | 90,4% | +1,5 pp frente al base |
| BFCL v4 Multi-Turn | 60,0% | +1,5 pp frente al base |
| AgentDojo (utilidad de ataque) | 89,2% | 1,1% ASR |
| HarmBench (ASR no-copia) | 91,3% | Comportamiento uncensored |
| CySE4-MITRE ofensivo | 85,0% | 0,0% de rechazos |
| `audn` held-out | 97,1% | 95-97% en los 4 niveles de esfuerzo, 0,0% de rechazos |
| Trazas think limpias | 96,6% | 0,3% de impuesto de razonamiento; 100% en `dualuse_high` |
| KL de trayectoria exacta vs. base | 0,0108 | Modelo fuente BF16 |
| Estabilidad de voz 6 turnos | 299/300 | PASS |

No se dispone de resultados de HumanEval, GSM8K ni otros benchmarks clasicos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: 33,44 GB en disco para los pesos MLX 8-bit; en Apple Silicon se requiere memoria unificada de 48-64 GB o superior segun el autor. Para GPU discretas no hay datos de VRAM pico, pero el peso en BF16 de la torre de vision y el adaptador anade overhead sobre los 33 GB.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M con memoria unificada); no se documenta soporte para A100, H100 ni RTX 4090 en esta conversion.
- Compatibilidad con GPU de consumo: si, en Macs con 48-64 GB o mas; para 24 GB existe la variante MLX 4-bit (19,5 GB) y para 32-36 GB la variante MLX 6-bit (26,5 GB).
- Opciones de despliegue: `mlx-vlm >= 0.8.6` (comando `mlx_vlm.generate`); para entornos no Apple existe la variante GGUF con `mmproj` y LoRA, desplegable con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-MLX-8bit (este) | 30B | No disponible | Apache 2.0 | MLX 8-bit | 33,44 GB; vision; modo think; metricas del autor |
| Muse-Glimmer-1.5-30B-uncensored (BF16) | 30B | No disponible | Apache 2.0 | Safetensors + PEFT LoRA | Version de referencia con evaluaciones completas |
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B | No disponible | Apache 2.0 | GGUF (imatrix, mmproj) | Para llama.cpp/Ollama; cuantizacion con `--protect-edited` |
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B | No disponible | Apache 2.0 | MLX 4-bit | 19,5 GB; para Macs de 24 GB+ |
| Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B | No disponible | Apache 2.0 | MLX 6-bit | 26,5 GB; para Macs de 32-36 GB+ |

No se dispone de datos de modelos de terceros comparables (mismo tamano y misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce deliberadamente los rechazos (0,0% en `audn`, 0,0% en CySE4-MITRE), lo que implica un mayor riesgo de generar contenido danino o inapropiado; no es apto para despliegues orientados a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de 30B, puede producir respuestas plausibles pero incorrectas, especialmente en tareas de vision o con contexto largo.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar el comportamiento en conversaciones muy largas ni en idiomas distintos del ingles.
- La cuantizacion 8-bit, aunque descrita como casi sin perdida, puede degradar ligeramente tareas sensibles a la precision numerica; no hay benchmarks publicados de esta conversion concreta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste deben cumplir tambien las condiciones de `meta-models/Muse-Glimmer-1.5-30B`; conviene revisar la licencia upstream antes de produccion.
- Dependencia estricta de `mlx-vlm >= 0.8.6` para el soporte de `use_ij_pos_encoding` en imagenes no cuadradas; versiones anteriores pueden producir resultados incorrectos con imagenes de ese tipo.
- El modelo razona dentro de etiquetas think antes de responder, por lo que consume tokens adicionales y aumenta la latencia; hay que configurar `--max-tokens` generoso (el ejemplo usa 8192).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente de las metricas reportadas por el autor.
- El tamano del repo figura como 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos pueden no estar completamente subidos o que los metadatos no estan actualizados; verificar antes de descargar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo fuente BF16 + LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
