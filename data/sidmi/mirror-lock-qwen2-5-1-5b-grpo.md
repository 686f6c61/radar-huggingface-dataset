# SidMI/mirror-lock-qwen2.5-1.5b-grpo

## Resumen

Mirror Lock Qwen2.5-1.5B GRPO es un adaptador LoRA entrenado por SidMI sobre Qwen/Qwen2.5-1.5B-Instruct para resolver Mirror Lock, un rompecabezas aritmético de texto con un dial con signo y una secuencia de puertas, cada una con dos movimientos posibles (L suma el número de la izquierda; R niega el dial y suma el de la derecha). El objetivo es devolver la ruta de letras que lleva el dial hasta un valor objetivo. No es un modelo de propósito general: es un experimento de ajuste fino con GRPO sobre una distribución sintética muy concreta.

El adaptador mejora la precisión de rutas exactas del modelo base en tableros retenidos: de 7/96 (7,3 %) a 19/96 (19,8 %), con la mayor ganancia en dificultad Easy (6/32 a 13/32) y Medium (0/32 a 5/32), mientras que en Hard no hay mejora (1/32 en ambos). El modelo base es un transformer decoder-only de 1.5B parámetros de la familia Qwen2.5, con contexto nativo de 32.768 tokens.

Su relevancia es metodológica más que práctica: documenta un pipeline completo de RL con verificación determinista (generador, prompt builder, parser y verificador incluidos en `mirror_lock.py`), con trazas de entrenamiento y evaluación publicadas. Para cualquier aplicación que requiera una ruta correcta, el propio autor recomienda usar el enumerador exacto incluido en lugar del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct); adaptador PEFT |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA es una fracción (rango 16, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no validado para esta tarea; los prompts se limitan a 256 tokens y las completions a 24) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización dependería del modelo base y de la herramienta de despliegue) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`), más ficheros de tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout y sin sesgos entrenados, aplicado sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen2.5-1.5B-Instruct (revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`). El entrenamiento usó GRPO con ocho generaciones por prompt, batch por dispositivo de ocho, acumulación de gradiente de dos, FP16 y gradient checkpointing, muestreo con temperatura 0.9, top-p 1.0 y top-k 0, coeficiente KL de 0.02, learning rate de 1e-5 con schedule constante tras 10 actualizaciones de warm-up por fase, y semilla 20261209. Se ejecutó en una única GPU Kaggle Tesla T4 con Transformers 4.55.4, TRL 0.22.2 y PEFT 0.17.1.

La recompensa es determinista: ruta exacta vale 1, ruta malformada o de longitud incorrecta vale 0, y un fallo válido vale `0.1 + 0.3 / (1 + abs(final_dial - target))`. El entrenamiento tuvo dos fases: 384 tableros Easy, y después los mismos 384 Easy más 256 Medium y 128 Hard, con optimizador reiniciado. Se detuvo por presupuesto de tiempo a las 3.937 actualizaciones (1.669 en Easy, 2.268 en mixta) y se publica el adaptador de la última actualización. La selección del modelo base comparó Qwen2.5-0.5B-Instruct (recompensa media cero y ningún grupo con variación) con Qwen2.5-1.5B-Instruct (recompensa media 0.316 y variación intragrupo en 16 de 24 tableros).

## Capacidades

- Generación de rutas de letras para el rompecabezas Mirror Lock con 2, 3 y 4 puertas, en el formato de prompt exacto definido en `mirror_lock.py`.
- Razonamiento aritmético de corto alcance con enteros con signo y actualizaciones secuenciales del dial.
- Seguimiento de instrucciones estrictas de formato: se espera una ruta desnuda o una línea de ruta explícita, con el número correcto de movimientos.
- Decodificación greedy con un máximo de 24 tokens nuevos, tal como se evaluó.
- No se ha evaluado tool calling, function calling, uso como agente, capacidades multilingües (solo inglés), visión, audio ni modo de razonamiento extendido.
- No se ha evaluado la transferencia a otros números de puertas, otros rangos numéricos, otras redacciones del prompt ni razonamiento general.

## Casos de uso

- Investigación en RL con verificación determinista: reproducir el pipeline GRPO completo usando `mirror_lock.py` como verificador y las trazas publicadas en `training-traces.json` para estudiar la dinámica de recompensa y la varianza intragrupo.
- Estudio de selección de modelo base para RL: comparar el comportamiento observado entre Qwen2.5-0.5B-Instruct (recompensa media cero) y Qwen2.5-1.5B-Instruct (0.316) como caso documentado de cuándo un modelo pequeño no genera señal útil para GRPO.
- Análisis de olvido catastrófico en ajuste fino: los 7 tableros que pasaron de correctos a incorrectos permiten estudiar la degradación selectiva de una política tras RL sobre una distribución estrecha.
- Docencia y divulgación sobre LoRA y PEFT: el adaptador es pequeño (repo de 0.1 GB) y se carga en una T4, lo que facilita demostraciones de ajuste fino con adaptadores de bajo rango.
- Generación de datos sintéticos controlados: el generador con semilla produce tableros con solución única verificable, útil para construir conjuntos de evaluación de razonamiento aritmético de dificultad calibrada.
- Evaluación de robustez de prompts: comparar el rendimiento con variaciones de redacción del prompt frente al formato exacto de entrenamiento, aunque esa comparación no está publicada y habría que realizarla.
- Referencia negativa en producción: como ejemplo de por qué para aplicaciones que necesitan una ruta correcta conviene usar el enumerador exacto (2^d rutas para profundidad d) en lugar del modelo.

## Benchmarks y rendimiento

Precisión de ruta exacta en 96 tableros retenidos (32 por dificultad), misma tokenización, plantilla de chat y decodificación greedy con tope de 24 tokens nuevos:

| Dificultad | Puertas | Base | Entrenado |
|---|---:|---:|---:|
| Easy | 2 | 6/32 (18,8 %) | 13/32 (40,6 %) |
| Medium | 3 | 0/32 (0,0 %) | 5/32 (15,6 %) |
| Hard | 4 | 1/32 (3,1 %) | 1/32 (3,1 %) |
| Total | | 7/96 (7,3 %) | 19/96 (19,8 %) |

Como referencia, una ruta aleatoria uniforme acierta el 25 %, 12,5 % y 6,25 % en tableros de 2, 3 y 4 puertas respectivamente. Diecinueve tableros pasaron de incorrecto a correcto y siete de correcto a incorrecto. La puntuación de cuatro puertas se mantuvo en 1 de 32.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.1 GB; el modelo base de 1.5B en FP16 requiere aproximadamente 3 GB de pesos, más overhead de activaciones y caché KV.
- Cabe en GPUs de consumo: se entrenó y evaluó en una Tesla T4 (16 GB); también es viable en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores.
- En cuantización de 4 bits (por ejemplo, con bitsandbytes) el modelo base se reduce a alrededor de 1 GB, lo que permite ejecución en GPUs de 6-8 GB, aunque esa configuración no está validada por el autor.
- Despliegue: Transformers con PEFT es la vía documentada; llama.cpp y Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI requerirían el mismo proceso de fusión. Ninguna de estas rutas está probada en la información disponible.
- Latencia y throughput: no disponibles. La evaluación usa decodificación greedy limitada a 24 tokens nuevos, lo que implica generaciones muy cortas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirror Lock Qwen2.5-1.5B GRPO (este) | 1.5B + LoRA r16 | 32.768 (base) | Rompecabezas Mirror Lock | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 | Propósito general, alineado con instrucciones | Apache 2.0 (según el modelo base de Qwen) | Ampliamente disponible |
| Qwen2.5-0.5B-Instruct | 0.5B | 32.768 | Propósito general | Apache 2.0 (según el modelo base de Qwen) | Ampliamente disponible |

La comparación relevante es con el propio modelo base: el adaptador mejora la precisión exacta de 7/96 a 19/96 en la distribución evaluada, a costa de perder 7 tableros que el base resolvía. No se dispone de otros adaptadores comparables entrenados con GRPO para este rompecabezas en la información proporcionada.

## Limitaciones y advertencias

- Es un único entrenamiento sobre una única distribución sintética de rompecabezas; no es un modelo de propósito general.
- La política entrenada sigue fallando 77 de 96 tableros retenidos, y en dificultad Hard no mejora al base (1/32 en ambos).
- La evaluación cubre 32 tableros por dificultad y una sola completion greedy por tablero, sin intervalos de confianza ni repeticiones.
- No se ha evaluado la transferencia a otros números de puertas, otros rangos numéricos, otras redacciones del prompt ni a razonamiento general.
- Solo se declara inglés; no hay evidencia de comportamiento multilingüe.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. El modelo base Qwen2.5 se distribuye habitualmente bajo Apache 2.0, pero eso no determina la licencia de este adaptador.
- Riesgo de alucinación de rutas: el modelo puede producir secuencias de letras con longitud o formato incorrectos; el verificador incluido debe usarse siempre para validar la salida.
- El autor recomienda explícitamente usar el enumerador exacto incluido para aplicaciones que requieran una ruta correcta, dado que resuelve de forma determinista tableros de las profundidades publicadas.
- El adaptador depende de una revisión concreta del modelo base y de la plantilla de chat guardada; usar otra revisión o plantilla puede degradar el comportamiento registrado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SidMI/mirror-lock-qwen2.5-1.5b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base alternativo evaluado en selección: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ficheros del repositorio: `adapter_model.safetensors`, `adapter_config.json`, `mirror_lock.py`, `training-traces.json`, `evaluation-summary.json`, `chat_template.jinja` (disponibles en la URL del modelo)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
