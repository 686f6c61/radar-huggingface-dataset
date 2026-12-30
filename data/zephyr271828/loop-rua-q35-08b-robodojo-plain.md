# Zephyr271828/loop-rua-q35-08b-robodojo-plain

## Resumen

`loop-rua-q35-08b-robodojo-plain` es un checkpoint final de un ajuste fino supervisado (SFT) sobre el modelo base Qwen3.5-0.8B, desarrollado por el usuario Zephyr271828. El modelo está especializado en robótica y visión-lenguaje, entrenado sobre trayectorias exitosas de RoboDojo recopiladas con HexaShell. Su pipeline declarado en el Hub es `robotics` y su arquitectura es la estándar de Qwen3.5 (transformer multimodal de tipo image-text-to-text).

Con 852.985.920 parámetros y un tamaño de repositorio de 1,7 GB, el modelo está pensado para cargarse directamente con Transformers y ejecutarse en hardware modesto. Su relevancia radica en ser un ejemplo de ajuste fino de un modelo pequeño (0,8B) para una tarea de robótica concreta, lo que permite evaluar si un modelo compacto multimodal puede resolver tareas de control robótico basadas en instrucciones y observaciones visuales.

El checkpoint se publicó el 30 de diciembre de 2026 bajo licencia Apache 2.0, e incluye el procesador, tokenizador y plantilla de chat originales de Qwen3.5. No se han publicado datos de benchmarks de tarea ni evaluaciones en simulador en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, SHA-256 `5e92166cf809ba12a9d7cc68ab1a4a43a1e1fec427b77dd9faee40b3c8faf7ac`) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura estándar de Qwen3.5, un transformer multimodal capaz de procesar entradas de imagen y texto (`AutoModelForImageTextToText`). Se parte del modelo post-entrenado Qwen3.5-0.8B y se aplica un ajuste fino supervisado sobre trayectorias exitosas de RoboDojo, un entorno de simulación robótica, recopiladas mediante HexaShell.

El snapshot de entrenamiento reportado por el autor indica: 6.173 pasos de optimizador, 3.440.567.824 tokens de entrada y 1.025.728.404 tokens supervisados. La entropía cruzada en held-out es de 0,7944, medida sobre 549.885 tokens supervisados en secuencias RoboDojo retenidas. El autor advierte explícitamente que esta métrica mide predicción de siguiente token con teacher forcing y que el éxito en la tarea requiere una evaluación separada en simulador. El checkpoint se exportó con Transformers 5.13.0.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Comprensión de observaciones visuales para tareas de robótica (pipeline declarado `robotics`).
- Ejecución de instrucciones en formato de chat (incluye plantilla de chat original de Qwen3.5).
- Ajuste específico para seguir trayectorias de RoboDojo generadas con HexaShell.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Control robótico en simulación: el modelo recibe observaciones visuales y una instrucción en lenguaje natural y genera la siguiente acción o secuencia de acciones dentro del entorno RoboDojo, aprovechando el ajuste sobre trayectorias exitosas recopiladas con HexaShell.
- Evaluación de modelos pequeños en robótica: sirve como referencia para medir hasta qué punto un modelo de 0,8B ajustado con SFT puede competir con modelos más grandes en tareas de manipulación o navegación simulada.
- Generación de políticas de imitación: las trayectorias supervisadas permiten usar el modelo como política de imitación que reproduce comportamientos expertos en escenarios RoboDojo.
- Investigación en visión-lenguaje aplicada: el checkpoint permite estudiar cómo el ajuste fino multimodal afecta a la alineación entre instrucciones y observaciones visuales en un dominio acotado.
- Prototipado rápido en hardware de consumo: al tener 0,8B parámetros y pesos en safetensors, se puede cargar en una GPU consumer para experimentar con pipelines de robótica sin infraestructura de gran escala.
- Base para ajustes posteriores: al conservar procesador, tokenizador y plantilla de chat originales, puede reutilizarse como punto de partida para nuevos ajustes finos en tareas robóticas relacionadas.
- Evaluación de robustez de SFT: permite comparar el rendimiento del checkpoint "plain" frente a variantes del mismo autor (por ejemplo, otras configuraciones de loop-rua) para analizar el efecto de la receta de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la entropía cruzada en held-out: 0,7944 sobre 549.885 tokens supervisados en secuencias RoboDojo retenidas, medida con teacher forcing. El autor indica que el éxito en la tarea requiere evaluación separada en simulador, que no se ha publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 852.985.920 parámetros en bfloat16, los pesos ocupan aproximadamente 1,7 GB; con overhead de activaciones y procesador de imagen, se estima un uso de entre 2 y 4 GB de VRAM en bfloat16, y menos en cuantizaciones de 8 o 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU consumer: sí, en la mayoría de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers (probado con Transformers 5.13.0 según el autor); no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loop-rua-q35-08b-robodojo-plain | 852.985.920 | no disponible | CE held-out 0,7944 (teacher forcing) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de robótica VLA de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo está ajustado específicamente sobre trayectorias de RoboDojo recopiladas con HexaShell; su rendimiento fuera de ese dominio no está caracterizado.
- La entropía cruzada en held-out (0,7944) mide predicción de siguiente token con teacher forcing y no equivale a éxito en la tarea; el autor indica que se requiere evaluación separada en simulador.
- No se han publicado resultados de benchmarks de tarea ni evaluaciones en simulador.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo de 0,8B ajustado con SFT, cabe esperar degradación en entradas fuera de distribución.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se han indicado restricciones adicionales.
- El modelo se exportó con Transformers 5.13.0; versiones anteriores pueden no cargarlo correctamente.
- El tamaño del repositorio (1,7 GB) y el digest SHA-256 del archivo de pesos están publicados por el autor; conviene verificarlos tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Zephyr271828/loop-rua-q35-08b-robodojo-plain
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
