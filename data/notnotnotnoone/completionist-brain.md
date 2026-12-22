# notnotnotnoone/completionist-brain

## Resumen

`completionist-brain` es un paquete de cuatro modelos de autocompletado local afinados mediante LoRA sobre bases abiertas de distinto tamano: SmolLM2-360M, Qwen2.5-0.5B, Qwen3-0.6B-Base y LFM2.5-230M-Base. Lo desarrolla el autor `notnotnotnoone` como parte de Completionist, un motor de autocompletado para Windows que sugiere continuaciones de texto en cualquier aplicacion mediante un modelo ejecutado en local. El repositorio incluye tanto los pesos fusionados en formato Hugging Face como versiones cuantizadas GGUF `Q4_K_M` listas para `llama.cpp`.

El problema que resuelve es la prediccion de la siguiente palabra y continuaciones cortas en CPU de portatil, con latencia baja y sin depender de la nube. Cada variante se ha entrenado con un LoRA de rango 32 durante 2,0M de tokens sobre una mezcla de texto humano en ingles (turnos de usuario de WildChat, SAMSum y DailyDialog, turnos de OASST2, correos de AESLC y prosa de StackOverflow), con un filtro de fuga por shingles de 8 palabras contra los contextos de evaluacion.

Su relevancia practica es que ofrece umbrales de confianza calibrados (`tau`) y metricas de ranking (top1@k2, top3@k2) por variante, lo que permite elegir el equilibrio entre calidad y coste computacional en un motor de autocompletado de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base: SmolLM2, Qwen2.5, Qwen3, LFM2.5) |
| Parametros totales | 230M (LFM2.5-230M), 362M (SmolLM2-360M), 494M (Qwen2.5-0.5B), 596M (Qwen3-0.6B-Base) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M`; pesos fusionados en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints fusionados en `hf/`) y GGUF (en `gguf/`) |

## Arquitectura y entrenamiento

Los cuatro checkpoints derivan de modelos base decoder-only de distinto origen (SmolLM2, Qwen2.5, Qwen3 y LFM2.5) y se han afinado con LoRA de configuracion `r=32`, `alpha=64`, `dropout=0.05` y `target_modules="all-linear"`. El entrenamiento cubre 2,0M de tokens en 976 pasos, con batch `16x128`, optimizador AdamW, tasa de aprendizaje `2e-4` y planificador coseno. Posteriormente los adaptadores se fusionaron en checkpoints independientes.

El dataset de ajuste es una mezcla depurada de texto humano en cinco cubos: turnos de usuario de WildChat, dialogos de SAMSum y DailyDialog, turnos de prompter de OASST2, correos de AESLC y prosa de StackOverflow. Para evitar contaminacion, se aplico una guarda de fuga basada en shingles de 8 palabras frente a los 600 contextos objetivo del benchmark. El repositorio no redistribuye los corpus de entrenamiento originales, solo los pesos. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y prediccion de la siguiente palabra orientada a autocompletado en local.
- Continuaciones cortas de varias palabras en contexto de escritura.
- Calibracion de umbral de confianza (`tau` por variante) para decidir cuando mostrar o descartar una sugerencia.
- Ejecucion en CPU de portatil mediante `llama.cpp` y `llama-server`.
- Integracion con el motor de Completionist y su arena de evaluacion `/test`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Autocompletado del sistema en Windows: el modelo sugiere continuaciones de la frase que el usuario esta escribiendo en cualquier aplicacion, usando el motor Completionist y los GGUF `Q4_K_M` cargados desde `%LOCALAPPDATA%\Completionist\models\`.
- Asistente de redaccion de correo: afinado con correos de AESLC, puede proponer cierres y frases habituales en clientes de correo mientras se redacta en ingles.
- Completado en editores de codigo o documentacion tecnica: la mezcla incluye prosa de StackOverflow, por lo que es util para sugerir fragmentos cortos en notas tecnicas y comentarios.
- Chat de soporte con sugerencias de respuesta: los turnos de WildChat y OASST2 permiten proponer respuestas breves en herramientas de atencion al cliente en ingles.
- Evaluacion comparativa de modelos pequenos: el repositorio incluye el arena `/test` con ranking ciego y `manifest.json` con `tau` calibrado, util para seleccionar la variante mas adecuada por latencia y precision.
- Despliegue en equipos sin GPU: las variantes de 230M y 362M en `Q4_K_M` (153,4 MB y 270,6 MB) caben en CPU de portatil con huella de memoria reducida.
- Prototipado de funciones de autocompletado en aplicaciones de escritorio: la API compatible con endpoints y el servidor `llama-server` permiten integrar el modelo en un flujo local sin servicios externos.

## Benchmarks y rendimiento

| Variante | Base | Parametros | `tau` | top1@k2 | top3@k2 | gate65 saved/wrong | Tamano GGUF |
|---|---|---:|---:|---:|---:|---|---:|
| `smollm2-360m` | HuggingFaceTB/SmolLM2-360M | 362M | 0.48 | 68,4% | 84,0% | 184,5 / 23,3 | 270,6 MB |
| `qwen2.5-0.5b` | Qwen/Qwen2.5-0.5B | 494M | 0.51 | 68,1% | 86,0% | 176,5 / 22,5 | 397,8 MB |
| `qwen3-0.6b-base` | Qwen/Qwen3-0.6B-Base | 596M | 0.51 | 67,1% | 84,0% | 175,2 / 21,8 | 396,7 MB |
| `lfm2.5-230m` | LiquidAI/LFM2.5-230M-Base | 230M | 0.56 | 58,6% | 79,1% | 147,5 / 19,7 | 153,4 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son las especificas del benchmark de autocompletado del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los GGUF `Q4_K_M` ocupan entre 153,4 MB (230M) y 397,8 MB (596M), por lo que la memoria necesaria es del orden de esos tamanos mas la cache de contexto.
- GPU recomendadas: no se especifican; el proyecto esta optimizado para CPU de portatil.
- Cabe en GPU de consumo: si, cualquiera con al menos 1 GB de VRAM libre para las variantes cuantizadas, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server -m gguf/<modelo>.gguf --port 8080`), motor local de Completionist y checkpoints Hugging Face con `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `completionist-brain` (SmolLM2-360M) | 362M | no disponible | Autocompletado afinado con LoRA | MIT | GGUF y safetensors |
| `completionist-brain` (Qwen2.5-0.5B) | 494M | no disponible | Autocompletado afinado con LoRA | MIT | GGUF y safetensors |
| `completionist-brain` (Qwen3-0.6B-Base) | 596M | no disponible | Autocompletado afinado con LoRA | MIT | GGUF y safetensors |
| `completionist-brain` (LFM2.5-230M) | 230M | no disponible | Autocompletado afinado con LoRA | MIT | GGUF y safetensors |

No se dispone de datos comparativos frente a otros modelos de autocompletado en la informacion proporcionada; las unicas comparaciones publicadas son las cuatro variantes entre si en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Entrenado con una unica pasada de 2,0M de tokens, por lo que la calidad de frases de varias palabras y la calibracion de parada estan pendientes de mejora segun la hoja de ruta 2.4.0 del proyecto.
- Riesgo de alucinacion y de sugerencias incoherentes fuera del dominio de los datos de ajuste (conversacion, correo, prosa tecnica).
- No se documentan sesgos conocidos; al derivar de modelos base abiertos, hereda los sesgos de esos modelos.
- Los corpus de entrenamiento no se redistribuyen, lo que dificulta la auditoria de datos.
- Aunque la licencia es MIT, conviene revisar las licencias de los modelos base (SmolLM2, Qwen2.5, Qwen3, LFM2.5) antes de un uso comercial.
- El recuento de parametros del repositorio aparece sin verificar; los tamanos indicados proceden de la model card.
- No apto para tareas de razonamiento complejo, generacion larga ni agentes; su diseno es para continuaciones cortas.

## Enlaces

- Hugging Face: https://huggingface.co/notnotnotnoone/completionist-brain
- Repositorio del modelo: https://github.com/notnotnotnoone/completionist-brain
- Aplicacion Completionist: https://github.com/notnotnotnoone/completionist
- Receta de entrenamiento: https://github.com/notnotnotnoone/completionist-brain/blob/main/train/OVERVIEW.md
