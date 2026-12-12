# OsaurusAI/Holo-3.1-0.8B-MXFP8

## Resumen

Holo-3.1-0.8B-MXFP8 es una cuantización calibrada en formato MXFP8 del modelo vision-lenguaje Holo-3.1-0.8B desarrollado por H Company, publicada por OsaurusAI para su uso en el runtime Osaurus y en `vmlx` sobre Apple Silicon. El modelo base está diseñado específicamente para agentes de uso de computadora (Computer Use Agents) locales: localización de elementos en interfaces web, de escritorio y móviles, navegación de UI y llamada a funciones nativa en XML. Se construye sobre la arquitectura híbrida `qwen3_5`, que combina capas GatedDeltaNet con capas de atención completa.

La relevancia de esta publicación es doble. Por un lado, demuestra que un VLM de menos de mil millones de parámetros puede ejecutar tareas de grounding de interfaz en hardware de consumo Apple, con velocidades de decodificación de aproximadamente 148 tokens por segundo en un M5 Max. Por otro, introduce una metodología de cuantización calibrada que reduce la divergencia KL respecto al modelo BF16 original en un 37,3 % global y un 49 % en tareas multimodales de GUI, manteniendo la torre de visión y los estados SSM en FP16.

El resultado es un artefacto de 977,7 MB (frente a los 2,1 GB del original en BF16) con licencia Apache 2.0, pensado para despliegue local en macOS mediante MLX. Su tamaño reducido y su enfoque en tool calling lo sitúan como una opción práctica para automatización de escritorio y pruebas de agentes en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (híbrida GatedDeltaNet + atención completa, 24 capas de lenguaje + torre de visión de 12 capas) |
| Parametros totales | 852.985.920 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 calibrado (`bits=8`, `group_size=32`, `mode="mxfp8"`, formato `e4m3` con escala compartida `e8m0`); torre de visión, normas y estados SSM en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shard único alineado de 977,7 MB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `qwen3_5`, una variante híbrida que intercala capas GatedDeltaNet (un tipo de modelo de estado recurrente con compuertas) con capas de atención completa tradicionales, sumando 24 capas en el decodificador de lenguaje. A esto se añade una torre de visión de 12 capas que procesa las imágenes de entrada y las proyecta al espacio del lenguaje, dando lugar a un modelo condicional de generación imagen-texto. La combinación de atención lineal y atención completa busca reducir el coste computacional en contextos largos sin sacrificar la capacidad de recuperación precisa de información.

Sobre el proceso de entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se indica que Holo-3.1-0.8B está afinado para respuestas directas y de baja latencia en tareas de computer use, con el modo de razonamiento desactivado por defecto (`enable_thinking=False`). La innovación técnica destacable de esta publicación concreta es la cuantización MXFP8 calibrada: se aplica una escala compartida `e8m0` por grupo de 32 elementos con calibración sobre datos de retención, lo que reduce la divergencia KL frente al BF16 original y preserva íntegra la torre de visión en FP16 para no degradar el grounding visual.

## Capacidades

- Generación de texto conversacional multi-turno con contexto visual.
- Comprensión de imágenes y grounding de elementos de interfaz (web, escritorio y móvil).
- Navegación de UI y predicción de acciones sobre pantallas.
- Llamada a funciones nativa en XML: soporta el formato `<tool_call><function=...><parameter=...>` y observaciones multi-turno `<tool_response>`.
- Razonamiento multi-paso orientado a agentes, con modo de pensamiento desactivable (etiquetas think desactivadas por defecto).
- Ejecución local en Apple Silicon mediante MLX y `vmlx-swift`.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de escritorio en macOS: el modelo puede interpretar capturas de pantalla y emitir llamadas XML a funciones del sistema para abrir aplicaciones, rellenar formularios o mover archivos, aprovechando su velocidad de ~148 tok/s en M5 Max para interacción casi en tiempo real.
- Agentes de navegación web: con grounding de UI, identifica botones, campos y enlaces en capturas de páginas y genera la secuencia de clics y entradas de texto necesaria para completar tareas de scraping o pruebas E2E.
- Pruebas de regresión de interfaces: integrado en pipelines de CI para móvil o web, el modelo puede recorrer flujos de usuario sobre emuladores y detectar regresiones visuales o de interacción sin depender de selectores frágiles.
- Asistentes de accesibilidad: interpreta la pantalla y propone o ejecuta acciones para usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a operaciones concretas sobre la UI.
- Automatización de soporte técnico remoto: dado un escritorio capturado, el agente puede diagnosticar el estado de la aplicación y ejecutar los pasos de resolución mediante tool calling, manteniendo la conversación multi-turno con el usuario.
- Prototipado de agentes en local: investigadores pueden validar pipelines de computer use íntegramente en un portátil Apple sin GPU dedicada, gracias al tamaño de 977,7 MB y a la carga en 0,75 s en `vmlx-swift`.
- Extracción estructurada de datos de capturas: combinando visión y salida XML, el modelo puede convertir tablas o formularios en pantalla en estructuras parseables para su ingestión en sistemas posteriores.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a métricas de fidelidad de la cuantización frente al modelo BF16 original y a rendimiento de inferencia en Apple M5 Max.

| Metrica | MXFP8 RTN sin calibrar | MXFP8 calibrado (publicado) |
|---|---:|---:|
| KL retenido vs BF16 (global) | 0,01675 | 0,01050 (-37,3 %) |
| KL retenido vs BF16 (GUI multimodal) | 0,01881 | 0,00959 (-49,0 %) |
| Acuerdo Top-1 de tokens vs BF16 | 94,67 % | 96,16 % |
| Tiempo de carga en `vmlx-swift` (M5 Max) | — | 0,75 s |
| Velocidad de decodificación (M5 Max) | — | ~148 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el shard de pesos ocupa 977,7 MB; con overhead de runtime MLX se puede asumir un consumo de memoria unificada en torno a 1,5-2,5 GB, dependiendo de la longitud de contexto y del tamaño de las imágenes.
- GPU recomendadas: Apple Silicon con soporte MLX; verificado en M5 Max. Funciona en chips M-series (M1 en adelante) con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA/AMD en su formato MLX actual.
- Opciones de despliegue: Osaurus (versión mínima 1.0.20), `vmlx-swift` y runtime MLX. No se distribuye en GGUF ni en formato compatible con llama.cpp, Ollama o vLLM.
- Latencia y throughput: ~148 tok/s de decodificación y 0,75 s de carga en M5 Max según el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Holo-3.1-0.8B-MXFP8 (este) | 853 M | no disponible | Computer use / GUI grounding | Apache 2.0 | MLX safetensors |
| Hcompany/Holo-3.1-0.8B (base) | 853 M | no disponible | Computer use / GUI grounding | Apache 2.0 | safetensors BF16 |
| Otros VLM de ~1B para GUI | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye alternativas comparables con datos verificables de parámetros, contexto o rendimiento, por lo que la comparativa se limita al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- El modelo está especializado en computer use y grounding de UI; su rendimiento en tareas generales de lenguaje o razonamiento abstracto no está documentado y probablemente sea inferior al de modelos mayores.
- Riesgo de alucinación en la predicción de coordenadas o elementos de interfaz, especialmente con capturas de baja resolución o UIs muy densas.
- La información sobre sesgos, idiomas soportados y longitud de contexto no está disponible en la documentación publicada.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a runtimes basados en GGUF sin reconversión.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento originales antes de un despliegue en producción.
- El modo de pensamiento está desactivado por defecto; para tareas que requieran razonamiento profundo puede ser necesario activarlo, con el consiguiente aumento de latencia.
- La cuantización introduce una divergencia residual frente al BF16 (acuerdo Top-1 del 96,16 %); en flujos críticos conviene validar contra el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Holo-3.1-0.8B-MXFP8
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Sitio de Osaurus: https://osaurus.ai
