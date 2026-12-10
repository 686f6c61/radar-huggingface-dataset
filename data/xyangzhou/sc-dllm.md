# xyangzhou/SC-dLLM

## Resumen

SC-dLLM es un modelo de lenguaje de difusión de bloques con generación semiconua, desarrollado por el xML Lab de la Universidad Nacional de Singapur (Xinyang Zhou, Zigeng Chen, Qi Li y Xinchao Wang). El modelo parte de pesos preentrenados de la familia Qwen2.5-Instruct (1.5B y 7B) y los adapta mediante ajuste fino a un paradigma de generación no autorregresivo: cada bloque de tokens comienza completamente enmascarado con el token MASK, las posiciones no resueltas se refinan en espacio continuo y un umbral de confianza permite que las posiciones ya establecidas se comprometan a tokens discretos.

La propuesta resuelve el cuello de botella de la decodificación autorregresiva token a token, sustituyéndola por refinamiento iterativo por bloques, lo que en teoría permite paralelizar la generación dentro de cada bloque. Al construirse sobre checkpoints de Qwen2.5, hereda su tokenizador y buena parte de su conocimiento lingüístico previo, lo que reduce el coste de entrenamiento frente a entrenar un modelo de difusión de texto desde cero.

Es relevante ahora porque explora una vía alternativa a los LLM autorregresivos convencionales (difusión discreta y semidiscreta aplicada a modelos ya entrenados), un área con mucha actividad reciente en eficiencia de inferencia. El repositorio ocupa 36,6 GB e incluye dos checkpoints publicados: SC-dLLM-1.5B (paso 6.000) y SC-dLLM-7B (paso 3.000), ambos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5) adaptado a difusión por bloques con refinamiento semiconuo |
| Parametros totales | 1.5B y 7B (dos checkpoints) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (heredados de Qwen2.5, sin confirmación en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos sharded) + configuración de modelo |
| Tokenizador | `Efficient-Large-Model/Fast_dLLM_v2_7B` |
| Pasos de entrenamiento | 6.000 (1.5B) y 3.000 (7B) |
| Dataset de entrenamiento | `xyangzhou/SC-dLLM-Train` |

## Arquitectura y entrenamiento

SC-dLLM se construye sobre la arquitectura transformer de Qwen2.5-Instruct y la reconvierte a un esquema de difusión por bloques. En lugar de predecir el siguiente token de forma secuencial, el modelo inicia cada bloque con todas las posiciones en MASK, refina las posiciones no resueltas en un espacio continuo y, mediante un umbral de confianza (parámetro `threshold`, por ejemplo 0,9 en el ejemplo de la model card), decide qué posiciones "se comprometen" a tokens discretos. El modo de generación documentado es `mode="tau"`, con un límite de `max_new_tokens`.

El ajuste fino se realiza sobre los pesos preentrenados de Qwen2.5, con relaciones declaradas de tipo `finetune` respecto a Qwen/Qwen2.5-1.5B-Instruct y Qwen/Qwen2.5-7B-Instruct. El autor publica el dataset de entrenamiento (`xyangzhou/SC-dLLM-Train`) y el código con instrucciones de entrenamiento en GitHub. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La innovación central es el paso de difusión discreta a semiconua: mantener representaciones continuas para las posiciones no resueltas mientras se comprometen tokens discretos cuando la confianza es suficiente, combinando así la flexibilidad del refinamiento continuo con la salida discreta propia de un LLM.

## Capacidades

- Generación de texto mediante difusión por bloques con refinamiento iterativo (no autorregresivo dentro del bloque).
- Control de generación mediante umbral de confianza (`threshold`) y modo `tau`.
- Hereda del modelo base Qwen2.5-Instruct las capacidades de instrucción y conversación (chat template aplicado en el ejemplo de uso).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no confirmadas en la model card (el modelo base Qwen2.5 es multilingüe, pero no se documenta para SC-dLLM).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en modelos de difusión de texto: SC-dLLM sirve como banco de pruebas para comparar generación autorregresiva frente a difusión por bloques sobre un mismo backbone (Qwen2.5), permitiendo medir calidad y velocidad con los checkpoints 1.5B y 7B.
- Generación con control de confianza: el parámetro `threshold` permite experimentar con el compromiso temprano o tardío de tokens, útil en estudios sobre calibración y determinismo de la salida.
- Prototipado de decodificación paralela: al refinar posiciones dentro de un bloque de forma simultánea, es adecuado para evaluar el trade-off entre paralelismo y calidad frente a la decodificación token a token.
- Fine-tuning sobre dominio propio: al partir de Qwen2.5-Instruct y publicar dataset y código de entrenamiento, un equipo puede adaptar el esquema de difusión a un corpus específico (por ejemplo, documentación técnica) y comparar con el modelo autorregresivo original.
- Evaluación comparativa de eficiencia de inferencia: útil en laboratorios que estudian latencia y throughput de esquemas no autorregresivos frente a vLLM o llama.cpp con modelos equivalentes.
- Reproducción de resultados académicos: el repositorio incluye checkpoints intermedios (paso 6.000 y 3.000) y dataset, lo que facilita reproducir los experimentos del manuscrito "Into the Continuum".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 1.5B en precisión completa (fp16) requiere aproximadamente 3 GB de pesos; el de 7B, en torno a 14 GB en fp16. Estas cifras son estimaciones genéricas por tamaño, no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, el checkpoint 1.5B podría ejecutarse en GPUs consumer con suficiente VRAM; el 7B requeriría GPUs de gama alta (por ejemplo, RTX 4090 de 24 GB en fp16, o A100/H100 para mayor margen).
- Cabe en GPU consumer: probablemente el 1.5B sí; el 7B en fp16 está en el límite de una RTX 4090. No confirmado por el autor.
- Opciones de despliegue: el código oficial (`sc_dllm`) requiere entorno Python con CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el esquema de difusión por bloques no es compatible directamente con los motores de inferencia autorregresivos estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC-dLLM-1.5B | 1.5B | no disponible | Difusión por bloques (semiconua) | no disponible | Hugging Face (xyangzhou/SC-dLLM) |
| SC-dLLM-7B | 7B | no disponible | Difusión por bloques (semiconua) | no disponible | Hugging Face (xyangzhou/SC-dLLM) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (modelo base, no confirmado para SC-dLLM) | Autorregresivo | Apache 2.0 (modelo base) | Hugging Face (Qwen) |
| Qwen2.5-7B-Instruct | 7B | 131.072 tokens (modelo base, no confirmado para SC-dLLM) | Autorregresivo | Apache 2.0 (modelo base) | Hugging Face (Qwen) |

Los datos de contexto y licencia de Qwen2.5 corresponden al modelo base y no deben asumirse para SC-dLLM, cuya licencia no está documentada. No se dispone de benchmarks comparativos publicados para SC-dLLM.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, lo que impide confirmar si el uso comercial está permitido. Al derivar de Qwen2.5 (Apache 2.0), conviene verificar las condiciones antes de producción.
- Idiomas no documentados: aunque el backbone Qwen2.5 es multilingüe, no se confirma el comportamiento multilingüe del modelo ajustado a difusión.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni métricas de calidad que permitan evaluar su rendimiento frente a alternativas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el esquema de difusión con umbral de confianza no elimina este riesgo y podría introducir artefactos propios del refinamiento por bloques.
- Sesgos: no documentados; se heredan potencialmente los del corpus de entrenamiento y del modelo base.
- Ecosistema limitado: requiere el paquete `sc_dllm` y no es compatible con motores de inferencia estándar (vLLM, llama.cpp, Ollama), lo que complica el despliegue en producción.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, y manuscrito marcado como no publicado (`@unpublished`); tratar como trabajo de investigación preliminar.
- Tokenizador externo: el ejemplo oficial usa el tokenizador de `Efficient-Large-Model/Fast_dLLM_v2_7B` en lugar del tokenizador nativo de Qwen2.5, lo que conviene verificar para evitar discrepancias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xyangzhou/SC-dLLM
- Código y instrucciones de entrenamiento: https://github.com/xyangzhou/SC-dLLM
- Dataset de entrenamiento: https://huggingface.co/datasets/xyangzhou/SC-dLLM-Train
- Checkpoint 1.5B: https://huggingface.co/xyangzhou/SC-dLLM/tree/main/1.5B/step-06000
- Checkpoint 7B: https://huggingface.co/xyangzhou/SC-dLLM/tree/main/7B/step-03000
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Tokenizador referenciado: https://huggingface.co/Efficient-Large-Model/Fast_dLLM_v2_7B
