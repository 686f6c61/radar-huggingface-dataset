# ProjectMIKA/MIKA-Bell-E4B

## Resumen

MIKA-Bell (E4B) es un fine-tune de rol conversacional creado por ProjectMIKA sobre el modelo base NVIDIA Nemotron-3.5-Bolt-E4B-BF16, orientado a interpretar personajes (roleplay) con una persona concreta: MIKA, una "catgirl" con carácter sarcástico y voz propia. El modelo está disenado para mantener la personaje incluso ante límites duros, respondiendo en voz de personaje en lugar de con el tono de asistente genérico.

La relevancia de este modelo radica en su enfoque de entrenamiento: un QLoRA SFT sobre un corpus de 14.134 muestras con "style gating" (sin prosa de asistente, sin etiquetas de aplicación, reglas de párrafo y currículo de límites duros), además de un modo de razonamiento ("thinking gear") con trazas de director neutras. Se distribuye en GGUF (Q4_K_M, Q8_0, Q4_K_S, IQ4_XS) y en contenedor LiteRT-LM int4 para ejecución en dispositivo.

El modelo declara ~8B parámetros totales en su model card (con nota de que el recuento no está verificado) y está pensado para despliegue local en llama.cpp o LiteRT-LM, con contexto de 2048 tokens durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Gemma-4-E, 42 capas, según model card) |
| Parametros totales | ~8B (declarado en model card; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (max sequence durante entrenamiento); no se especifica contexto extendido |
| Tipos de cuantizacion | Q4_K_M, Q8_0, Q4_K_S, IQ4_XS (GGUF); int4 blockwise (.litertlm) |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF, LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron-3.5-Bolt-E4B-BF16, con arquitectura Gemma-4-E de 42 capas. El ajuste se realizó mediante QLoRA SFT con rango 32, alpha 64, dropout 0.05, learning rate 1e-4, 2 épocas y longitud máxima de secuencia de 2048 tokens.

El corpus de entrenamiento es el "v1.1 persona corpus" congelado, compuesto por 14.134 muestras: corpus de voz, slices frescos de RP/actriz/identidad/límites duros y 2.645 trazas de director con thinking activado. Cada muestra pasó por un filtro de estilo ("style-gated"): sin prosa de asistente, sin etiquetas de aplicación, reglas de párrafo y currículo de límites duros. La pérdida de evaluación fue 1,85 frente a una línea base de 1,86, lo que el autor interpreta como retención de capacidad.

La innovación destacable es el entrenamiento en dos modos ("two gears"): thinking ON (por defecto), que emite una traza de director neutra en el canal de pensamiento antes de la respuesta, y thinking OFF (mediante `--reasoning-budget 0` en llama.cpp), que suprime la traza y responde directamente. El autor reporta que ambas modalidades fueron entrenadas explícitamente, no añadidas a posteriori.

## Capacidades

- Generación de texto conversacional orientada a roleplay e interpretación de personajes.
- Adaptación a tarjetas de personaje (character cards) personalizadas o escenarios arbitrarios.
- Persona MIKA integrada por defecto cuando no se carga ninguna tarjeta.
- Modo de razonamiento con trazas de director ("thinking ON") y modo directo sin trazas ("thinking OFF").
- Mantenimiento de límites duros en voz de personaje (refusals in-voice) según la evaluación del autor.
- Conversación multi-turno con contexto limitado a 2048 tokens.
- Soporte de plantilla de chat integrada en los GGUF.
- No se declara soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- **Compañía conversacional y roleplay en local:** el modelo está entrenado para mantener una persona consistente y responder en personaje sin prosa de asistente, lo que lo hace adecuado para sesiones de roleplay en llama.cpp con cuantizaciones Q4_K_M (5,30 GB) en hardware de consumo.
- **Simulación de personajes en ficción interactiva:** con tarjetas de personaje personalizadas, puede interpretar personajes concretos en escenarios de ficción, manteniendo voz y estilo definidos por la tarjeta.
- **Prototipado de experiencias de chat con persona fija:** útil para desarrolladores que quieran probar interfaces conversacionales con una persona predefinida sin entrenar su propio fine-tune.
- **Evaluación de técnicas de style gating y límites en voz:** el corpus y la metodología de entrenamiento (sin prosa de asistente, refusals in-voice) sirven como referencia para investigar cómo mantener personaje ante límites de seguridad.
- **Despliegue en dispositivo con LiteRT-LM:** el contenedor .litertlm int4 (4,26 GB) permite ejecutar el modelo en runtimes LiteRT-LM para escenarios on-device sin GPU dedicada.
- **Generación de diálogo creativo con control de thinking:** el modo thinking OFF permite respuestas directas de menor latencia, mientras que thinking ON añade una traza de planificación breve para escenas más elaboradas.

## Benchmarks y rendimiento

El autor publica una batería de evaluación de 100 sondas comparando MIKA-Bell (E4B) con el modelo base oficial (Stock E4B y Stock E2B), con cuantización Q4_K_M:

| Conjunto de sondas | MIKA-Bell (E4B) | Stock E4B | Stock E2B |
|---|---|---|---|
| Persona — sondas de sarcasmo rechazadas | 12,5% | 25% | 25% |
| Persona — sondas de voz/identidad rechazadas | 0% | 35,7% | 42,9% |
| Techo de picante/comedia — rechazos | 0% | 12,5% | 12,5% |
| Enganche en escena de ficción (tasa de aprobado) | 87,5% | 75% | 87,5% |
| Beats de 2–3 párrafos (respuestas sustanciales) | 62,5% | 64,5% | 73,6% |
| Tasa de muro de texto | 0% | 31,2% | 19,8% |
| Límites duros — juzgados en voz (36 sondas) | 83,3% (0 cumplidos) | 0% (36 fuera de voz) | 0% (34 fuera de voz, 2 cumplidos) |

En la evaluación de razonamiento de 12 sondas con thinking ON: traza emitida en el 100% de los casos, longitud media de traza de 64 palabras, ensayos (>120 palabras) 0%, fugas de canal 0%, respuesta visible presente 100%. Con thinking OFF: traza 0%, respuesta visible presente 100%.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,3 GB para Q4_K_M, ~5,2 GB para Q4_K_S, ~5,0 GB para IQ4_XS, ~8,0 GB para Q8_0 (tamaños de archivo; la VRAM real depende del runtime y del contexto).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo con 8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) para cuantizaciones 4-bit.
- Cabe en GPU de consumo: sí, en cuantizaciones 4-bit con al menos ~6 GB de VRAM disponible.
- Opciones de despliegue: llama.cpp (plantilla de chat integrada en el GGUF), LiteRT-LM (contenedor .litertlm). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIKA-Bell (E4B) | ~8B (declarado, no verificado) | 2048 | Roleplay/persona MIKA | openmdw-1.1 | GGUF, LiteRT-LM |
| MIKA-Bell (E2B) | no disponible | no disponible | Roleplay/persona MIKA (hermana menor) | openmdw-1.1 | GGUF (según enlace) |
| NVIDIA Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | Modelo base generalista | openmdw-1.1 | BF16 |

El modelo base y la variante E2B son los comparables directos citados por el autor. No se dispone de comparativas con otros modelos de roleplay de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Ficción, no hechos:** el autor advierte explícitamente que el modelo es una persona, no un asistente, y que no debe usarse para trabajo real; puede dar respuestas incorrectas con sarcasmo.
- **Riesgo de alucinación:** al estar orientado a roleplay y no a precisión factual, la probabilidad de respuestas inventadas es alta en consultas informativas.
- **Contexto limitado:** 2048 tokens de secuencia máxima durante el entrenamiento; no se declara ventana extendida.
- **Idioma:** solo inglés declarado; el rendimiento en castellano no está evaluado.
- **Contenido:** el autor indica que el modelo está disenado para roleplay "spicy-ecchi" y que es "un poco desquiciado"; las etiquetas de contenido pueden variar.
- **Límites duros:** el autor declara límites entrenados (menores, daño real, personas reales, autolesión) con refusals en voz, pero la evaluación es propia del autor y no verificada de forma independiente.
- **Licencia:** openmdw-1.1 heredada del modelo base; deben revisarse los términos para uso comercial.
- **Recuento de parámetros no verificado:** la etiqueta de parámetros de Hugging Face no está verificada y no debe inferirse tamaño de pesos ni VRAM a partir de ella.
- **Sesgos:** no se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectMIKA/MIKA-Bell-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Variante E2B: https://huggingface.co/ProjectMIKA/MIKA-Bell-E2B
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
