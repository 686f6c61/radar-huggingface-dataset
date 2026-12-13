# senda-of-kora/kora-senda-gguf

## Resumen

Kora Senda es una familia de adaptadores LoRA sobre la serie Qwen2.5 (0.5B, 1.5B y 3B) afinados para narrativa interactiva en español. El modelo recibe un plan estructurado de cinco campos (Apertura, Lugar, Conflicto, Giro y Rumbo) y genera una escena de entre 110 y 145 palabras seguida de dos o tres opciones numeradas que el lector puede elegir para continuar la historia. El desarrollo corre a cargo de senda-of-kora, un proyecto centrado en ficción interactiva offline para Android mediante llama.cpp.

La relevancia del modelo no reside en su escala, sino en su especialización: es un ejemplo de ajuste fino de propósito muy concreto sobre modelos pequeños, con distribución en GGUF cuantizado para ejecución en dispositivos móviles de gama baja. El repositorio incluye tanto los artefactos de inferencia (GGUF en Q4_K_M) como las bases Qwen2.5 en safetensors, los datasets de entrenamiento y el historial de versiones, lo que permite reproducir el pipeline completo.

La versión vigente es la v5, entrenada sobre 1215 escenas sintéticas corregidas. Existe además una v6-format que supera un gate de formato estructural (30/30 frente a 9/8/0 de v5) pero que no se ha promovido en la aplicación porque la calidad literaria sigue siendo el cuello de botella reconocido del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA |
| Parámetros totales | 494.032.768 (variante 0.5B); la familia incluye también 1.5B y 3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa max_seq_length = 512) |
| Tipos de cuantización | Q4_K_M (GGUF); bases en safetensors sin cuantizar |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (inferencia) y safetensors (bases y LoRA) |

## Arquitectura y entrenamiento

Cada variante es un adaptador LoRA de rango 16 montado sobre un modelo base Qwen2.5-Instruct (0.5B, 1.5B o 3B), con 1200 iteraciones de entrenamiento y una longitud máxima de secuencia de 512 tokens. La variante 3B emplea LoRA parcial sobre 16 de 36 capas y selecciona el checkpoint con menor valid loss para contener el sobreajuste sobre un dataset de solo 1215 escenas. El principio de diseño declarado es que haya un único escritor por dataset, de modo que la voz narrativa no se fragmente entre fuentes.

El dataset de la v5 contiene 1215 escenas sintéticas con validación estricta (recuento de palabras, presencia de 2-3 opciones, anti-bucle y claves temáticas) y verificación de idioma monolingüe. La v5 corrige 96 filas con mezcla de español e inglés detectadas en la v4 y elimina la repetición de ganchos temáticos (la v4 llegaba a 24 ganchos únicos con repeticiones de hasta 157 veces dentro de un mismo tema). No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares prompt-respuesta. La v6-format añade etiquetas de escenario y personaje y pasa un gate de formato de 30/30, aunque no se ha promovido.

## Capacidades

- Generación de prosa narrativa en español de 110 a 145 palabras por escena, con estructura interna derivada de un plan de cinco campos.
- Producción de 2 o 3 opciones numeradas de continuación para narrativa interactiva ramificada.
- Seguimiento de un plan estructurado (Apertura, Lugar, Conflicto, Giro, Rumbo) como entrada de sistema.
- Capacidad bilingüe español-inglés, aunque el ajuste está orientado al español y el 0.5B puede filtrar ocasionalmente léxico en inglés.
- Ejecución offline en Android mediante llama.cpp con cuantización Q4_K_M.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Ficción interactiva móvil offline: el modelo está diseñado para integrarse en una app Android que ejecuta llama.cpp localmente, generando cada turno de la historia sin conexión y con un consumo de RAM de entre 0.55 GB (0.5B) y 1.1 GB (1.5B).
- Motores de aventuras conversacionales: la salida en formato de prosa más opciones numeradas encaja directamente en una interfaz de elección múltiple, sin necesidad de postprocesado complejo.
- Prototipado de videojuegos narrativos: el tamaño reducido del 1.5B permite iterar rápido en local durante el diseño de mecánicas de ramificación y probar variantes de plan sin coste de API.
- Aplicaciones educativas de escritura creativa: el plan estructurado obliga al modelo a respetar un esquema narrativo, lo que resulta útil para ejercicios guiados de composición de escenas.
- Demostraciones de ajuste fino en entornos con recursos limitados: el repositorio incluye datasets, bases y configuración LoRA, y sirve como caso de estudio reproducible de fine-tuning de modelos pequeños para una tarea acotada.
- Generación de contenido narrativo en dispositivos sin GPU dedicada: las variantes 0.5B y 1.5B caben en CPU y en GPUs de consumo, lo que permite desplegar el modelo en portátiles modestos o en servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación documentada se limita a jueces externos sobre una muestra estratificada de 30 escenas:

| Versión | Juez literario (j1) | Juez estructural (j2) | Fuente |
|---|---:|---:|---|
| v5-corregido | 4,57 / 10 | 6,2 / 10 | Juez qwen4-35b-a3b, 30 escenas |
| Expansión híbrida MoE (GATE B) | 3,43 / 10 | 8,7 / 10 | Misma muestra |
| v6-format | No disponible (j1/j2 ≈ v5) | Gate de formato 30/30 | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,55 GB de pico para el 0.5B en Q4_K_M (379 MB de fichero), 1,1 GB para el 1.5B (940 MB) y pendiente de medición en dispositivo para el 3B (1,9 GB de fichero).
- GPU recomendadas: no se especifican; el diseño apunta a ejecución en CPU móvil mediante llama.cpp. Cualquier GPU de consumo con al menos 2-4 GB de VRAM puede alojar las variantes 0.5B y 1.5B.
- Cabe en GPU de consumo: sí, las tres variantes en Q4_K_M caben en GPUs de gama media (por ejemplo, RTX 3060 en adelante) y las dos menores incluso en iGPU y dispositivos Android.
- Opciones de despliegue: llama.cpp (llama-cli y bindings para Android), Ollama y cualquier runtime compatible con GGUF. El repositorio está etiquetado como endpoints_compatible.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Kora Senda 0.5B/1.5B/3B | 0,49B / 1,5B / 3B | No disponible (entrenado a 512) | Narrativa interactiva en español | Apache-2.0 | GGUF, safetensors |
| Qwen2.5-0.5B-Instruct (base) | 0,49B | 32 768 tokens | Propósito general, instrucciones | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32 768 tokens | Propósito general, instrucciones | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-3B-Instruct (base) | 3B | 32 768 tokens | Propósito general, instrucciones | Apache-2.0 | safetensors, GGUF |

La comparación natural es contra los modelos base Qwen2.5, que ofrecen contexto mucho mayor y capacidades generales más amplias, pero no están ajustados para el formato de plan más escena más opciones ni para la voz narrativa concreta del proyecto. No se dispone de comparación con otros modelos de narrativa interactiva en español.

## Limitaciones y advertencias

- Calidad literaria baja según la propia evaluación del autor: j1 de 4,57 sobre 10 en la v5, reconocida como el cuello de botella del proyecto.
- La variante 0.5B alucina léxico con cierta frecuencia (el autor cita ejemplos como "latejan" o "instantly") y puede introducir palabras en inglés; es una limitación de tamaño, no de entrenamiento.
- El dataset de entrenamiento es pequeño (1215 escenas) y sintético, lo que eleva el riesgo de sobreajuste y de repetición de patrones narrativos, especialmente en la variante 3B.
- La longitud de contexto efectiva para la tarea está acotada por el entrenamiento a 512 tokens; no se documenta el contexto máximo soportado en inferencia.
- El modelo está diseñado para una tarea muy concreta y no se ha evaluado en usos generales de instrucción, código o razonamiento.
- No se documentan sesgos específicos más allá de los heredados de Qwen2.5 y de la composición del dataset sintético.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad para producción ni sobre el contenido generado en contextos sensibles (por ejemplo, público infantil, mencionado como pendiente en el programa P9).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senda-of-kora/kora-senda-gguf
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
