# yakkshit/vega-unified-0.5b

## Resumen

VEGA (Visual-Encoder Graph-Augmented Framework) es un modelo multimodal presentado por Venkata Sai Yakkshit Reddy Asodi (usuario `yakkshit`) como un framework arquitectonico construido "desde cero" para razonamiento grounded en entornos de robotica y edge computing. El checkpoint publicado, `vega-unified-0.5b`, se construye sobre Qwen2-VL-2B-Instruct como base y anade una cabeza neuronal personalizada (`LatentGraphPlanningHead`) y un `LogitsProcessor` que restringe la decodificacion a un grafo estructural verificado.

La propuesta central es sustituir la generacion autoregresiva ciega por un pipeline de tres etapas: tokenizacion unificada de texto, vision y telemetria; planificacion latente sobre un grafo de 16 nodos; y decodificacion restringida que asigna probabilidad cero a tokens considerados alucinados respecto a los datos de sensores. El objetivo declarado es resolver el trilema latencia-alucinacion-computo en dispositivos de borde.

El modelo es relevante por su enfoque poco convencional (decodificacion con restricciones estructurales aplicada a robotica) y por su huella reducida, con un GGUF `Q8_0` de 1,53 GB y un peso de 4 bits de aproximadamente 1,58 GB de VRAM. No obstante, el nombre del repositorio (`0.5b`) no coincide con el recuento real de parametros en safetensors (2.208.985.600), lo que conviene tener en cuenta al evaluar el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen2-VL) con cabeza `LatentGraphPlanningHead` y decodificacion restringida por grafo |
| Parametros totales | 2.208.985.600 (segun safetensors); el nombre del repo indica "0.5b" |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes), `Q8_0` GGUF |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (`Q8_0`, 1,53 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-2B-Instruct y sobre el se anade una cabeza de planificacion latente (`LatentGraphPlanningHead`, implementada en PyTorch) con 16 nodos latentes que mapea los estados ocultos contextuales a un grafo estructural verificado antes de la generacion. La inferencia incorpora un `GraphConstrainedLogitsProcessor` que prohibe matematicamente (probabilidad cero) los tokens que se desvian de los datos de sensores, y un preprocesado en Rust/WASM con latencia media declarada de 0,0174 ms y p99 de 0,0714 ms sobre 632 payloads reales y fuera de distribucion (OOD).

El pipeline de entrenamiento y exportacion se ejecuto en Google Colab (T4/CPU) y produjo pesos en safetensors y un GGUF `Q8_0`. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el esquema completo de tokenizacion unificada de telemetria mas alla de la descripcion conceptual.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y telemetria de sensores.
- Procesamiento de logs de telemetria (bateria, velocidad, temperatura de motor, etc.) con decodificacion restringida a los valores observados.
- Planificacion latente sobre grafo estructural de 16 nodos previa a la generacion.
- Decodificacion con restricciones que reduce la alucinacion respecto a datos de sensores declarados.
- Preprocesado de payloads en Rust/WASM orientado a despliegue en borde.
- Soporte de despliegue local via Ollama y via `transformers` (`Qwen2VLForConditionalGeneration`).
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, vision, audio: vision si (heredada de Qwen2-VL); thinking y audio no disponibles.

## Casos de uso

- Monitorizacion de flotas de robots moviles: el modelo recibe telemetria (bateria, velocidad, temperatura) y genera diagnosticos restringidos a los valores de sensores, evitando recomendaciones basadas en datos inventados.
- Asistencia a operadores de IoT industrial: interpretacion de logs de dispositivos y generacion de resumenes accionables en ingles, con el `LogitsProcessor` limitando la salida a estados validos del grafo.
- Despliegue en dispositivos de borde con recursos limitados: el GGUF `Q8_0` de 1,53 GB permite ejecucion local via Ollama en hardware modesto, sin depender de la nube.
- Preprocesado de alta frecuencia en pipelines de robotica: el preprocesador Rust/WASM con latencia media de 0,0174 ms es adecuado para bucles de control que requieren respuesta sub-milisegundo.
- Investigacion en decodificacion con restricciones: el modelo sirve como banco de pruebas para estudiar como un grafo estructural afecta a la tasa de alucinacion en tareas de razonamiento grounded.
- Prototipado de asistentes multimodales para inspeccion visual: al heredar la torre de vision de Qwen2-VL, puede describir imagenes de entorno junto a telemetria asociada.
- Validacion de arquitecturas "from-scratch" frente a fine-tuning convencional: util para equipos que evaluan si merece la pena anadir cabezas de planificacion y decodificacion restringida sobre un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de latencia del preprocesador Rust/WASM (0,0174 ms de media y 0,0714 ms p99 sobre 632 payloads) y cifras de huella de memoria (1,58 GB en 4 bits, 1,53 GB en GGUF `Q8_0`), sin comparaciones en MMLU, HumanEval, GSM8K ni suites multimodales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,58 GB en cuantizacion 4-bit NF4; 1,53 GB para el GGUF `Q8_0`.
- GPU validadas por el autor: NVIDIA T4 (entorno de validacion declarado en Google Colab).
- GPU recomendadas: T4 o superiores; por tamano, cabe en GPUs de consumo con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: Ollama (con Modelfile propio), `transformers` con `Qwen2VLForConditionalGeneration`, y exportacion GGUF para llama.cpp.
- Latencia y throughput: solo se publica la latencia del preprocesador Rust/WASM; no hay datos de throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEGA unified 0.5b | 2,21 B (safetensors) | no disponible | Si (vision + telemetria) | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2-VL-2B-Instruct | 2 B aprox. | no disponible en esta ficha | Si (vision) | Apache 2.0 | Hugging Face, ampliamente desplegado |
| SmolVLM-2B | 2 B aprox. | no disponible en esta ficha | Si (vision) | Apache 2.0 | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: VEGA no publica resultados de benchmarks frente a Qwen2-VL-2B-Instruct ni SmolVLM. La diferencia funcional principal es la capa de planificacion latente y la decodificacion restringida por grafo, que no existen en los modelos base citados.

## Limitaciones y advertencias

- El nombre del repositorio (`0.5b`) no coincide con el recuento real de parametros en safetensors (2,21 B); verificar el checkpoint antes de usarlo en produccion.
- Solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin traduccion intermedia.
- No se documentan sesgos conocidos, volumen de entrenamiento ni composicion del dataset, lo que impide evaluar su robustez fuera de los dominios de robotica y telemetria.
- La reduccion de alucinacion depende de que el grafo estructural y los datos de sensores esten correctamente definidos; un grafo mal especificado puede forzar salidas incorrectas con alta confianza.
- El modelo no publica benchmarks estandar, por lo que su calidad relativa frente a alternativas consolidadas no puede verificarse de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de una model card completa y de evaluaciones de seguridad aconseja auditoria previa en produccion.
- El ecosistema de inferencia personalizado (cabeza de grafo y `LogitsProcessor`) vive en un repositorio companion; sin el, el checkpoint se comporta esencialmente como Qwen2-VL-2B-Instruct.
- Fecha de creacion del repositorio (2026-12-07) y cero descargas/likes: no hay evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yakkshit/vega-unified-0.5b
- Repositorio del proyecto: https://github.com/yakkshit/VEGA
- Perfil del autor en GitHub: https://github.com/yakkshit
- Cita declarada (arXiv preprint, 2024): "VEGA: Fast Grounded Robotics Reasoning via Latent Graph Planning and Constrained Decoding", Asodi, V. S. Y. R. (sin enlace directo disponible en la informacion proporcionada)
