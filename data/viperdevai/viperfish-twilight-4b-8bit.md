# viperdevAI/Viperfish-Twilight-4B-8bit

## Resumen

Viperfish Twilight 4B (8-bit) es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, desarrollado por viperdevAI y distribuido en formato MLX cuantizado a 8 bits. Está especializado en generación de código Swift y SwiftUI, con el objetivo de servir como asistente local para construir interfaces de una pantalla cada vez, ejecutable en un ordenador personal con Apple Silicon. El repositorio ocupa 4,5 GB y la librería declarada es `mlx`, por lo que el despliegue natural es en Mac mediante `mlx-lm`.

El problema que aborda es la generación fiable de vistas SwiftUI funcionales por parte de un modelo local pequeño: según la model card, el modelo base sin entrenar acierta 6 de 40 pantallas en una prueba propia del autor, mientras que este ajuste alcanza 23 de 40, frente a 34 de 40 del modelo profesor (Qwen 4 35B). Es relevante para desarrolladores que necesitan un asistente de código Swift que no dependa de la nube y que quepa en memoria de un Mac de 16 GB o más.

La información pública es escasa: el modelo se publicó el 29 de diciembre de 2026, registra 0 descargas y 0 likes, y la model card no detalla contexto, número de parámetros, datos de entrenamiento ni benchmarks estándar. Todos los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | No disponible (el tag del nombre indica 4B; el recuento de parámetros está sin verificar según la plataforma) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (esta versión); el autor publica también versiones 4-bit, 16-bit y GGUF |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), con librería `mlx` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha ajustado mediante QLoRA sobre un Mac mini, con 5.663 ejemplos de instrucciones ("lessons") de SwiftUI generados en parte por Qwen 4 35B y verificados ejecutando la aplicación resultante. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo fases de RLHF o DPO. La cuantización a 8 bits se aplica para el empaquetado MLX y no modifica la arquitectura del modelo base.

La innovación destacable no es arquitectónica sino metodológica: el ajuste se centra en un dominio estrecho (vistas SwiftUI) y el dataset se filtra verificando que cada respuesta compile y funcione al ejecutarla, lo que explica la mejora de 6/40 a 23/40 en la prueba propia del autor. No hay información sobre decodificación especulativa, atención lineal ni otras mejoras de inferencia.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`).
- Generación de código Swift y SwiftUI, con énfasis en vistas de una sola pantalla.
- Capacidad de mantener conversaciones multi-turno (tag `conversational`), aunque sin datos de longitud de contexto.
- No se documentan tool calling, function calling, uso de agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada al inglés según el campo `language`.
- No se menciona modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Asistente local para desarrollo SwiftUI en macOS: el modelo genera vistas de una pantalla a partir de una descripción, y su entrenamiento verificado con ejecución de la app reduce la tasa de código que no compila. Adecuado por su tamaño y por ejecutarse sin conexión en Apple Silicon.
- Prototipado rápido de interfaces en un Mac de 16 GB: con `mlx_lm.chat` se puede conversar con el modelo y obtener borradores de vistas para iterar manualmente. El requisito de 16 GB encaja con equipos de desarrollo habituales.
- Complemento de aprendizaje de SwiftUI: al ser un asistente conversacional en inglés, puede explicar o sugerir fragmentos de vista para desarrolladores que quieran comparar alternativas, siempre verificando el resultado.
- Generación de pantallas individuales para apps internas: dado que el modelo falla en pantallas complejas (2/10 en la categoría difícil de la prueba del autor), su uso realista es para pantallas sencillas o medias con revisión humana.
- Evaluación comparativa de modelos locales de código: sirve como caso de estudio para medir cuánto mejora un QLoRA especializado frente al modelo base (6/40 a 23/40), útil en investigación sobre ajuste en dominios estrechos.
- Integración en flujos de trabajo de escritorio: mediante la librería MLX puede llamarse desde scripts o apps Swift/SwiftUI en macOS que quieran un generador de código offline, sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

La model card informa de una prueba propia del autor de 40 pantallas evaluadas construyendo, abriendo y usando cada aplicación. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no se han publicado resultados en esos benchmarks en la información disponible.

| Modelo | Pantallas que funcionan (de 40) |
|---|---|
| Qwen3.5-4B (sin entrenar) | 6 de 40 |
| Viperfish Sunlight 1.5B | 5 de 40 |
| Viperfish Twilight 4B | 23 de 40 |
| Qwen 4 35B (profesor) | 34 de 40 |

Por dificultad, Viperfish Twilight 4B obtiene 12 de 14 fáciles, 9 de 16 medias y 2 de 10 difíciles. El autor advierte que la prueba es pequeña y propia, por lo que las cifras pueden variar por azar en unos pocos casos. Las puntuaciones corresponden al modelo original antes del empaquetado en 8 bits, y el autor indica que las versiones de 4 bits pueden fallar algo más.

## Requisitos de hardware

- Repositorio de 4,5 GB en formato safetensors (8 bits), según los datos de plataforma; no se debe inferir VRAM a partir del recuento de parámetros sin verificar.
- Recomendado por el autor para Mac con 16 GB o más de memoria unificada; la versión 4-bit está pensada para Mac de 8 GB y la 16-bit para entrenamiento y experimentos.
- No hay indicación de soporte en GPU NVIDIA ni de requisitos de VRAM en CUDA; la librería declarada es MLX, orientada a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.chat --model viperdevAI/Viperfish-Twilight-4B-8bit`) para la versión MLX; Ollama, llama.cpp y LM Studio mediante la versión GGUF publicada por el autor.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (prueba del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperfish Twilight 4B 8-bit | 4B (tag) | No disponible | 23/40 pantallas | Apache-2.0 | MLX 8-bit; también 4-bit, 16-bit y GGUF |
| Qwen3.5-4B (base) | 4B (tag) | No disponible | 6/40 pantallas | Según el modelo base | Disponible en Hugging Face (Qwen/Qwen3.5-4B) |
| Viperfish Sunlight 1.5B | 1.5B (tag) | No disponible | 5/40 pantallas | No disponible en la información | Variante más pequeña del mismo autor |
| Qwen 4 35B (profesor) | 35B (según nombre) | No disponible | 34/40 pantallas | No disponible en la información | No disponible en la información |

La comparativa se limita a la prueba propia del autor; no hay datos que permitan comparar en benchmarks estándar frente a otros modelos de generación de código Swift.

## Limitaciones y advertencias

- El modelo comete errores; el autor recomienda compilar y probar siempre el código generado. Las versiones de 4 bits pueden fallar algo más.
- No está diseñado para generar aplicaciones completas a partir de un solo prompt ni para otros lenguajes de programación distintos de Swift/SwiftUI.
- Las pantallas difíciles a menudo no funcionan al primer intento (2 de 10 en la categoría difícil).
- El soporte de idiomas se limita al inglés según los metadatos, y no hay información sobre longitud de contexto.
- Los resultados proceden de una prueba pequeña creada por el propio autor sobre 40 casos, lo que limita la fiabilidad estadística de las cifras.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en la información disponible.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia; no se documentan restricciones adicionales.
- Modelo recién publicado con 0 descargas y 0 likes; sin comunidad ni madurez de ecosistema documentada.
- El recuento de parámetros está sin verificar en la plataforma; no se debe dimensionar hardware a partir del tag del nombre.

## Enlaces

- Modelo en Hugging Face (8-bit): https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-8bit
- Versión 4-bit: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B
- Versión 16-bit: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-16bit
- Versión GGUF: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-GGUF
- Modelo más pequeño del mismo autor (1.5B): https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
