# YashSax/blockdreamer-ministral-8b

## Resumen

blockdreamer-ministral-8b (titulado también como imaginari-ministral-8b en la model card) es un ajuste fino de Ministral 3 8B Instruct desarrollado por YashSax para la competición WhiteCircle Halo. Su propósito es generar megaconstrucciones de Minecraft de hasta 128x128x128 bloques a partir de un prompt en lenguaje natural, emitiendo código Python que invoca una API mínima de tres funciones (`safeSetBlock`, `safeFill`, `summon`) en lugar de tokens de bloque nativos.

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` (8.918.026.240 parámetros, arquitectura Mistral 3) y se post-entrena en dos fases: SFT completo sobre unos 24.000 programas generados por un modelo profesor (Opus 5.5), seguido de rejection sampling guiado por un juez multimodal que evalúa renders isométricos. El resultado es un modelo especializado de generación de código para un dominio muy concreto, con licencia Apache-2.0 heredada del modelo base.

Su relevancia es acotada: no es un modelo de propósito general, sino una demostración de pipeline de post-entrenamiento (SFT + juez multimodal + rejection sampling) aplicado a un problema de modelado 3D procedural. El repositorio tiene 31 descargas y 0 likes en el momento de la consulta, lo que indica un uso experimental y no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, según el tag `mistral3`; detalles internos de capas y atención no disponibles) |
| Parametros totales | 8.918.026.240 (8,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como spec publicada; la longitud máxima de secuencia usada en entrenamiento fue de 6.400 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en BF16; no se publican variantes GGUF cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (licencia del modelo base) |
| Formato de pesos | safetensors (tamaño del repo: 17,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Mistral 3 8B Instruct y se somete a un ajuste fino completo (sin LoRA) con el framework Halo (whitehalo 1.3.0) sobre una B200 en Modal. La fase 1 es SFT sobre aproximadamente 8.000 programas generados por Opus 5.5, aumentados reescribiendo tres prompts válidos por programa hasta alcanzar 24.000 muestras; el conjunto mezcla estructuras, escenas y redstone. Hiperparámetros: 1 época (1.548 pasos), learning rate pico 1e-5 con 10 pasos de warmup y decaimiento coseno hasta 0, batch efectivo de 16 secuencias por paso (4 por dispositivo × 4 de acumulación), longitud máxima de 6.400 tokens, sin packing y pérdida calculada solo sobre tokens del asistente. El split de validación es del 3 %, evaluado cada 50 pasos.

La pérdida de entrenamiento bajó de 0,85 a 0,22 y la precisión por token de 77 % a 93 %; en validación la pérdida final fue 0,40 con 87 % de precisión por token. Se entrenó sobre unos 64 M de tokens, 56 M de ellos en respuestas. La tasa de programas que se ejecutan sin errores pasó del 29 % al 80 %.

La fase 1.5 construye un juez agéntico multimodal que observa cinco vistas isométricas del render y devuelve cuatro puntuaciones promediadas: ajuste a la petición, estructura, detalle e interior (si aplica). Se usó un renderizador propio para evitar construir cada rollout en Minecraft; el juez se validó con más de 200 builds etiquetadas a mano y se consideró direccionalmente correcto, no exacto. La fase 2 aplica rejection sampling: 320 peticiones (mitad nuevas, mitad del dataset de SFT) con 4 completions cada una a temperatura 1,0, seleccionando la mejor según el juez para reentrenar. Esto mejoró la puntuación media de evaluación un 4,4 % y la tasa de éxito un 5 %.

## Capacidades

- Generación de código Python para construir estructuras de Minecraft mediante una API de tres funciones: `safeSetBlock(x, y, z, block)`, `safeFill(x1, y1, z1, x2, y2, z2, block)` y `summon(x, y, z, entity, *options)`.
- Generación de megaconstrucciones de hasta 128x128x128 bloques a partir de un único prompt en lenguaje natural.
- Cobertura de estructuras, escenas, redstone y entidades (mobs, armor stands).
- Modelado procedural 3D expresado como código, aprovechando los priors de programación y modelado del modelo base.
- Conversación multi-turno y generación de texto heredadas del base Instruct.
- Razonamiento y matemáticas: no evaluados ni documentados para este ajuste.
- Tool calling / function calling: no documentado como capacidad del modelo; la API de bloques es un contrato de código, no tool calling nativo del runtime.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponibles; el juez multimodal es un componente externo del pipeline de entrenamiento, no parte del modelo.

## Casos de uso

- Generación de builds de Minecraft a partir de una descripción: el modelo emite un programa Python que, ejecutado contra la API de tres funciones, produce la estructura; es el caso de uso central y el único validado por el autor.
- Prototipado rápido de escenarios y mapas para servidores o mods: permite obtener variantes de una misma idea cambiando el prompt, con hasta 128x128x128 bloques por build.
- Generación de estructuras de redstone: el dataset de SFT incluye redstone, por lo que el modelo puede emitir programas que colocan componentes y cableado, aunque no hay evaluación específica publicada.
- Poblar escenas con entidades: la función `summon` permite colocar mobs y armor stands, útil para decorar builds con NPCs o criaturas.
- Investigación en post-entrenamiento con jueces multimodales: el pipeline (SFT con profesor, juez de 5 vistas, rejection sampling) es reproducible y está documentado en el repositorio `YashSax/halo`, carpeta `imaginari/`.
- Evaluación de técnicas de RL y rejection sampling en dominios con recompensa visual: el caso sirve como referencia metodológica para tareas donde la recompensa requiere renderizado y juicio multimodal.
- Generación de datos sintéticos de código para dominios 3D: los 24.000 programas del dataset de SFT pueden reutilizarse como corpus para otros ajustes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son métricas internas de entrenamiento y evaluación del pipeline:

| Metrica | Valor |
|---|---|
| Pérdida de entrenamiento (inicio → fin) | 0,85 → 0,22 |
| Precisión por token en entrenamiento | 77 % → 93 % |
| Pérdida en validación (final) | 0,40 |
| Precisión por token en validación | 87 % |
| Tokens de entrenamiento | ~64 M (56 M en respuestas) |
| Tasa de builds sin errores de ejecución (SFT) | 29 % → 80 % |
| Mejora media de puntuación del juez (rejection sampling) | +4,4 % |
| Mejora de tasa de éxito (rejection sampling) | +5 % |

No hay comparación con MMLU, HumanEval, GSM8K ni con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 18 GB solo para pesos (8,9 B parámetros × 2 bytes), más KV cache y overhead; en la práctica se recomienda GPU de 24 GB o superior.
- Cuantización a 8 bits: aproximadamente 9 GB de pesos; a 4 bits, aproximadamente 4,5 GB, aunque no se publican variantes GGUF oficiales y habría que generarlas.
- GPU recomendadas: B200 (usada en entrenamiento), A100 40/80 GB, H100, L40S; en consumo, RTX 4090 (24 GB) en BF16 con margen ajustado, o GPUs de 16 GB con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en GPUs de 16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF; el formato publicado es safetensors BF16.
- Latencia y throughput: no disponibles. El entrenamiento usó longitud máxima de 6.400 tokens, lo que da una cota superior para el contexto efectivo en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blockdreamer-ministral-8b | 8,9 B | no disponible (entrenado a 6.400) | Generación de código para builds de Minecraft | Apache-2.0 | Hugging Face, 31 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9 B | no disponible en esta ficha | Modelo general Instruct | Apache-2.0 | Hugging Face (modelo base) |
| Modelos de generación de código para Minecraft nativos (tokens de bloque) | no disponible | no disponible | Generación nativa de bloques | no disponible | no disponible |

La comparativa directa con alternativas de la misma tarea no está disponible en la información proporcionada: no se identifican otros modelos publicados que generen builds de Minecraft mediante código Python sobre una API de bloques. Frente a su modelo base, la diferencia es de especialización: el base es un Instruct generalista y este ajuste está entrenado exclusivamente para el dominio de construcción en Minecraft, con una tasa de ejecución sin errores del 80 % en su evaluación interna.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está ajustado para generar código de construcción en Minecraft; su rendimiento en tareas generales de código o conversación no está evaluado y probablemente se degrada respecto al base.
- Idioma: solo inglés declarado; los prompts en castellano no están cubiertos.
- Alucinación: el 20 % de los builds de la evaluación interna no se ejecutan sin errores, por lo que en producción hay que validar y ejecutar el código generado antes de aplicarlo.
- Juez imperfecto: el juez multimodal se validó con más de 200 builds etiquetadas y se describe como direccionalmente correcto, no exacto; las mejoras de RL pueden estar sesgadas hacia lo que el juez premia.
- Renderizador propio: el juez evalúa renders de un renderizador custom que no replica exactamente los gráficos de Minecraft, lo que introduce desviación entre la puntuación y la calidad real del build.
- Interiores: el juez final solo usa 5 vistas estáticas; las herramientas de cámara libre y corte plano no se llegaron a alinear, por lo que la calidad de interiores está peor evaluada.
- Licencia: Apache-2.0 permite uso comercial, pero el autor señala que el uso de Opus 5.5 como profesor se ampara en su interpretación de los términos de Anthropic para aplicaciones no comerciales y no competitivas; conviene revisar ese punto antes de un uso comercial del modelo destilado.
- Contexto: no se publica la longitud de contexto soportada; el entrenamiento usó 6.400 tokens como máximo, así que prompts muy largos pueden degradar la calidad.
- Madurez: 31 descargas y 0 likes; sin benchmarks públicos ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/YashSax/blockdreamer-ministral-8b
- Repositorio de código y evaluación: https://github.com/YashSax/halo (carpeta `imaginari/`)
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
