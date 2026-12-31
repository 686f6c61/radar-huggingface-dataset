# Skelletunes/draw-seven-qwen3-4b-v2

## Resumen

`Skelletunes/draw-seven-qwen3-4b-v2` es un modelo de lenguaje derivado de Qwen/Qwen3-4B mediante fine-tuning, especializado en Magic: The Gathering, concretamente en Commander y en el simulador de "goldfish" draw-seven. Lo publica el usuario Skelletunes en Hugging Face con fecha de creación del 31 de diciembre de 2026 y licencia Apache 2.0. El problema que resuelve es el análisis asistido de mazos: lectura de cartas, diagnóstico de carencias, propuesta de sustituciones, conteo de roles por bracket, decisión de mantener o hacer mulligan y explicación de cómo gana un mazo.

El modelo cuenta con 4.022.468.096 parámetros según los metadatos del Hub (coincide con el tamaño del modelo base Qwen3-4B). El repositorio ocupa 8,1 GB en formato safetensors. El fine-tuning está orientado a un dominio muy concreto (MTG Commander) y no sustituye al modelo base para tareas generales; su relevancia radica en servir como componente de razonamiento para herramientas de simulación de mazos y análisis de listas.

El proyecto incluye benchmarks en la carpeta `bench/` del repositorio y está vinculado al proyecto open source `draw-seven` de AidanPlayfair, un simulador de juego en solitario (goldfish) para MTG. La información disponible no detalla los datos de contexto, cuantizaciones ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen3-4B (fine-tuning) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3-4B, un transformer de 4.022 millones de parámetros. No se especifican en la información disponible detalles de la arquitectura interna (cabezas, capas, RoPE, GQA) ni si se aplicó alguna modificación estructural; se presume la del modelo base. El autor etiqueta el modelo como `base_model:finetune:Qwen/Qwen3-4B`.

El fine-tuning se ha realizado sobre datos derivados de Magic: The Gathering: ediciones posteriores de mazos reales, mazos reales enmascarados, medias de brackets de EDHREC y veredictos del simulador draw-seven. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset, el proceso de alineación (RLHF/DPO) ni hiperparámetros. La model card cita benchmarks propios en la carpeta `bench/` del repositorio, pero no se han incluido resultados numéricos en la información disponible.

## Capacidades

- Lectura y análisis de cartas de Magic: The Gathering (atributos, texto, interacciones).
- Análisis de mazos Commander: identificación de carencias y huecos en la estrategia.
- Propuesta de sustituciones concretas dentro de un listado y su ajuste a un listado objetivo.
- Recomendación de qué carta retirar ("cut") y conteo de roles por bracket.
- Decisión de mantener mano o hacer mulligan.
- Explicación de cómo gana un mazo.
- Razonamiento y generación de texto en inglés y castellano (no disponible a nivel de detalle; se asume el multilingüismo de Qwen3, pero no se garantiza).
- Uso como componente de un simulador de juego goldfish (`draw-seven`) mediante prompts estructurados.
- Las capacidades generales típicas de Qwen3-4B (generación, código, matemáticas, tool calling) no están verificadas tras el fine-tuning y deben considerarse degradadas o adaptadas al dominio.

## Casos de uso

- Análisis de mazos Commander recién construidos: el modelo recibe el listado y devuelve carencias (curva, ramp, interacción, robado) y sugiere sustituciones concretas usando la lista de cartas consideradas.
- Asistente de búsqueda de reemplazos en listas de EDHREC: a partir de la media por bracket, identifica qué roles están infrarrepresentados y propone cartas que los cubran.
- Integración en el simulador goldfish `draw-seven`: como generador de recomendaciones y explicaciones tras cada partida simulada, explicando cómo gana el mazo y qué cortar.
- Consultas sobre reglas y lectura de cartas: responder preguntas concretas sobre el efecto y las interacciones de cartas del listado.
- Decisión de mulligan asistida: dada una mano inicial y el mazo, devuelve "keep/mulligan" con justificación sobre la curva y la estrategia.
- Evaluación comparativa de versiones de mazo: dado el listado original y el modificado, explicar qué cambios alteran el recuento de roles por bracket y por qué.
- Tutor de Commander para jugadores intermedios: consejos específicos sobre el listado del usuario, no genéricos, al estar condicionados por el mazo real.
- Generación de informes de mesa para brackets de poder: resumen de roles y consistencia de la lista para justificar el bracket declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia la carpeta `bench/` del repositorio, pero no incluye cifras (MMLU, HumanEval, GSM8K ni métricas específicas de Magic) en la información entregada.

## Requisitos de hardware

- VRAM estimada (inferencia en FP16/BF16): aproximadamente 8 GB de pesos más overhead de KV cache y activaciones; del orden de 10-12 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: del orden de 4-5 GB. En 4 bits: del orden de 2,5-3 GB. Las cuantizaciones concretas publicadas no están disponibles.
- GPU recomendadas para FP16: NVIDIA A100, H100, L40S, A10G; también cabe en RTX 4090 y RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y similares en FP16; en tarjetas de 8-12 GB mediante cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, llama.cpp (requiere GGUF, no publicado por el autor en la información disponible), Ollama/TGI si se convierte el modelo; el author sólo publica safetensors, por lo que los flujos habituales son transformers, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skelletunes/draw-seven-qwen3-4b-v2 | 4,02 B | no disponible | MTG Commander / draw-seven | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B | 4,02 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-4B para dominios verticales | ~4 B | no disponible | Verticales | Apache 2.0 (variable) | Hugging Face |

La información disponible no permite comparar benchmarks contra alternativas; el modelo base Qwen3-4B está documentado en Hugging Face y es la referencia natural para comparar el efecto del fine-tuning.

## Limitaciones y advertencias

- Sesgos y errores derivados del dominio: el modelo está entrenado sobre listados y medias de EDHREC; puede reforzar sesgos de construcción de mazos de ese corpus.
- Riesgo de alucinación de cartas, interacciones y reglas de MTG; conviene validar cualquier sugerencia contra una base de datos de cartas.
- No está claro si conserva las capacidades generales de Qwen3-4B (código, matemáticas, tool calling) tras el fine-tuning; no las asuma sin evaluar.
- La información sobre idiomas y contexto no está disponible; el uso en castellano debe validarse empíricamente.
- Licencia Apache 2.0 en el repositorio, pero la model card menciona Fan Content Policy de Wizards of the Coast y aclara que no está aprobado ni respaldado por Wizards. La interacción entre ambas licencias debe revisarse antes de uso comercial.
- El proyecto se apoya en `draw-seven` y en datos de EDHREC; el uso de esos datos puede tener condiciones adicionales no detalladas.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta; la madurez y el mantenimiento del proyecto no están garantizados.
- El pipeline no está declarado en el Hub, por lo que no hay un flujo de inferencia por defecto publicado.
- No se han publicado benchmarks numéricos accesibles; el rendimiento debe evaluarse con los `bench/` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skelletunes/draw-seven-qwen3-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Proyecto draw-seven: https://github.com/AidanPlayfair/draw-seven
- Política de contenido de fans de Wizards of the Coast: https://company.wizards.com/en/legal/fan-content-policy
