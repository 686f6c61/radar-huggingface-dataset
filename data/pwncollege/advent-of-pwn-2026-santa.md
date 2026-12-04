# pwncollege/advent-of-pwn-2026-santa

## Resumen

Advent of Pwn 2026 Santa es un modelo de lenguaje de 354 millones de parámetros publicado por pwn.college como parte del reto CTF "Santa Claus" de la edición 2026 de Advent of Pwn. No se trata de un modelo de propósito general, sino de un artefacto construido específicamente para un desafío de seguridad informática: el autor partió del checkpoint LFM2.5-350M de Liquid AI, aplicó un ajuste fino con LoRA, fusionó el adaptador, convirtió el resultado a GGUF y lo cuantizó a Q4_0. El resultado es un fichero único de aproximadamente 0,2 GB pensado para ejecutarse en entornos locales modestos.

La relevancia del modelo es, por tanto, contextual y educativa. Sirve como ejemplo de cadena completa de personalización (fine-tuning ligero, merge, conversión y cuantización) sobre un modelo pequeño, y como pieza de un ejercicio de reversing o análisis de modelos dentro de un CTF. No está pensado para despliegues de producción ni para tareas generales de generación de texto.

La información pública disponible es muy limitada: la model card se reduce a la nota de modificación y a la referencia al reto, sin detallar el dataset de ajuste, el número de pasos de entrenamiento ni evaluaciones. Todo lo que se describe a continuación sobre arquitectura y entrenamiento proviene del modelo base LFM2.5-350M o se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base LiquidAI LFM2.5-350M (familia LFM2, no detallada en la informacion disponible) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unica publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (fichero santa.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint LiquidAI LFM2.5-350M en su variante QAD FP32 (revision 657e078c94084481950a2d555a941481f715536b). La model card no describe la arquitectura interna (tipo de atención, capas, dimensiones ocultas ni estrategia de tokenización), por lo que esos detalles deben consultarse en la documentación del modelo base de Liquid AI. Tampoco se especifica la longitud de contexto nativa ni la composición del vocabulario.

El proceso de construcción sí está documentado a alto nivel: ajuste fino con LoRA sobre el checkpoint base, fusión del adaptador en los pesos originales, conversión a formato GGUF y cuantización final a Q4_0. No se indica el volumen de datos de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni hiperparámetros del ajuste. Tampoco se menciona ninguna innovación técnica adicional más allá de la cadena estándar de personalización y empaquetado.

## Capacidades

- Generación de texto conversacional, heredada del modelo base LFM2.5-350M y etiquetada como "conversational" en Hugging Face.
- Ajuste fino específico orientado al reto Santa Claus de Advent of Pwn 2026, cuyo comportamiento exacto no se detalla en la model card.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere que puede servirse mediante infraestructura estándar de inferencia GGUF.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles (el campo de idiomas aparece vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Resolución del reto CTF Advent of Pwn 2026: el modelo es la pieza central del desafío Santa Claus; los participantes lo cargan en local y analizan su comportamiento para extraer la solución.
- Análisis de modelos cuantizados en formación: sirve como ejemplo real de un pipeline LoRA, merge, conversión a GGUF y cuantización Q4_0 sobre un modelo de 350M, útil en cursos de seguridad o de ingeniería de ML.
- Prácticas de reversing de modelos: al ser un artefacto pequeño y de propósito acotado, es adecuado para ejercicios de inspección de pesos, tokenizador y comportamiento.
- Pruebas de despliegue ligero: con 0,2 GB de repo y cuantización Q4_0, puede ejecutarse en entornos con recursos mínimos para validar cadenas de serving GGUF.
- Demostraciones educativas de fine-tuning: el modelo ilustra cómo un adaptador LoRA modifica el comportamiento de un modelo base pequeño sin reentrenar desde cero.
- Evaluación comparativa de robustez: útil para estudiar cómo un ajuste fino estrecho afecta a las capacidades generales del modelo base, aunque no se publican métricas al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización Q4_0 y 354M de parámetros, el fichero ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM en la práctica.
- GPU recomendadas: cualquier GPU consumer reciente sirve; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada moderna son más que suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en infraestructura de endpoints estándar.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Advent of Pwn 2026 Santa | 354M | no disponible | lfm1.0 | GGUF Q4_0 | Fine-tune LoRA del base para un CTF |
| LiquidAI LFM2.5-350M | 350M | no disponible | lfm1.0 | safetensors, GGUF | Modelo base original de Liquid AI |
| Modelos pequeños de propósito general (p. ej. Qwen o SmolLM en rango 300-500M) | 300-500M | variable segun modelo | variable | safetensors, GGUF | Alternativas generalistas; no comparables en objetivo |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Modelo de propósito muy específico: está construido para un reto CTF, no para uso general en producción.
- Información pública mínima: no hay datos sobre dataset de entrenamiento, evaluación, sesgos ni comportamiento esperado.
- Riesgo de alucinación: inherente a un modelo de 350M ajustado de forma estrecha; no hay evaluaciones que lo cuantifiquen.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe fiable.
- Licencia lfm1.0: es necesario revisar el fichero LICENSE del repo y las condiciones de Liquid AI antes de cualquier uso comercial.
- Contexto no documentado: se desconoce la ventana máxima efectiva tras el ajuste.
- Cuantización única Q4_0: puede degradar la calidad respecto al checkpoint base en FP32; no se ofrecen otras variantes.
- Trazabilidad: al ser un artefacto de CTF, conviene tratarlo como material no confiable y ejecutarlo en entornos aislados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pwncollege/advent-of-pwn-2026-santa
- Modelo base LiquidAI LFM2.5-350M-GGUF: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Checkpoint QAD FP32 del base (revision referenciada): https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF/tree/657e078c94084481950a2d555a941481f715536b/qad
- Reto Advent of Pwn 2026: https://pwn.college/advent-of-pwn/2026/
