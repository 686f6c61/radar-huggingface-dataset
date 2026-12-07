# riddhiraj/Butterfly-12M-SimpleWiki

## Resumen

Butterfly 12M SimpleWiki es un modelo de lenguaje decoder-only de 11.693.728 parámetros entrenado desde cero por el desarrollador independiente riddhiraj sobre la instantánea de noviembre de 2023 de Simple English Wikipedia. No está pensado como asistente conversacional ni como base de conocimiento fiable, sino como banco de pruebas para inferencia embebida: su objetivo explícito es ejecutarse en un microcontrolador ESP32-S3 de 8 MiB sin PSRAM mediante el runtime propietario Shrike (`SHRKLM1`) con pesos INT4 y activaciones INT8.

El modelo emplea una arquitectura transformer decoder-only de seis capas con atención de consultas agrupadas (GQA), embeddings atados y un vocabulario BPE a nivel de byte de 12.288 tokens. La longitud de contexto es de solo 128 tokens, una restricción dictada por la memoria disponible en el hardware objetivo. Incorpora un mecanismo de condicionamiento aprendido denominado PLE, en el que las indicaciones del usuario permanecen como datos de tokens en tiempo de ejecución y no se almacenan en el estado PLE.

Su relevancia es fundamentalmente metodológica: demuestra un flujo completo de entrenamiento, cuantización consciente del entrenamiento (QAT) y exportación a un binario de 6.192.864 bytes (5,91 MiB) que cabe en la flash de un ESP32-S3. El checkpoint publicado corresponde a 12.000 pasos de optimizador sobre 393.216.000 tokens, entrenado en una RTX 5070. No obstante, el repositorio no declara licencia de pesos y el modelo no ha superado ninguna validación como sistema factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, embeddings atados y condicionamiento PLE aprendido |
| Parametros totales | 11.693.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | INT4 en pesos e INT8 en activaciones (simulada en el forward de PyTorch); exportacion nativa `SHRKLM1` |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sin licencia de pesos declarada; el texto subyacente de Wikipedia es CC BY-SA 3.0 y GFDL) |
| Formato de pesos | safetensors (export de Transformers) y `model.bin` en formato `SHRKLM1` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de seis capas con atención de consultas agrupadas y embeddings de entrada y salida atados. El vocabulario es un BPE a nivel de byte de 12.288 tokens, lo que permite representar cualquier secuencia de bytes sin tokens desconocidos. El contexto máximo es de 128 tokens. El componente diferencial es el condicionamiento PLE aprendido, que se aplica al modelo sin almacenar las indicaciones del usuario en ese estado: los prompts se tratan como datos de tokens en tiempo de ejecución.

El entrenamiento se realizó desde cero sobre la instantánea de noviembre de 2023 de Simple English Wikipedia, con 12.000 pasos de optimizador y un total de 393.216.000 tokens procesados en una RTX 5070. La mejor pérdida de validación antes de la cuantización consciente del entrenamiento (QAT) fue de 3,1906 (perplejidad 24,30). Sobre el checkpoint de despliegue, una comprobación determinista de 100 lotes midió 3,2855 de pérdida (perplejidad 26,72) en coma flotante y 3,3190 (perplejidad 27,63) con pesos INT4 y activaciones INT8 simulados. La model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO; no hay información disponible al respecto.

## Capacidades

- Generación de texto por completación: el modelo continúa secuencias cortas en inglés, orientado a tareas de autocompletado simple.
- Razonamiento limitado: no se documentan capacidades de razonamiento multi-paso ni modos de pensamiento; el tamaño y el contexto de 128 tokens las hacen inviables en la práctica.
- Código y matemáticas: no se declaran capacidades específicas ni se han publicado evaluaciones en HumanEval, GSM8K u otros conjuntos.
- Tool calling / function calling: no soportado ni documentado.
- Agentes y razonamiento multi-paso: no soportado.
- Multilingüismo: únicamente inglés, según la etiqueta de idioma del repositorio.
- Capacidades especiales: inferencia embebida en ESP32-S3 sin PSRAM mediante el runtime Shrike `SHRKLM1`; decodificación greedy determinista verificable contra `golden/expected_generated_tokens.json`.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en inferencia embebida: sirve para medir latencia, consumo de memoria y viabilidad de un transformer de 12M parámetros en un ESP32-S3 de 8 MiB, usando el binario `SHRKLM1` de 5,91 MiB y el script `encode_prompt.py` para serializar indicaciones.
- Validación de pipelines de cuantización: el par de métricas en coma flotante (perplejidad 26,72) frente a INT4/INT8 simulados (perplejidad 27,63) permite cuantificar la degradación introducida por la cuantización en un modelo pequeño y reproducible.
- Pruebas de regresión de runtimes propietarios: los tokens esperados en `golden/expected_generated_tokens.json` permiten verificar que una implementación del runtime Shrike produce exactamente la misma salida greedy que la referencia.
- Docencia y demostraciones de entrenamiento desde cero: con 393.216.000 tokens y 12.000 pasos en una sola RTX 5070, es un caso asequible para explicar el ciclo completo de entrenamiento, QAT y exportación.
- Completado de texto muy restringido en inglés sobre temas de Wikipedia simple: puede usarse en prototipos de autocompletado de frases cortas, siempre con revisión humana y sin presentar la salida como información factual.
- Benchmark de eficiencia energética en microcontroladores: comparar el coste por token del modelo con alternativas n-gram o modelos aún más pequeños en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion pre-QAT (mejor) | 3,1906 |
| Perplejidad pre-QAT (mejor) | 24,30 |
| Perdida en coma flotante, checkpoint de despliegue (100 lotes) | 3,2855 |
| Perplejidad en coma flotante (100 lotes) | 26,72 |
| Perdida con INT4/INT8 simulados (100 lotes) | 3,3190 |
| Perplejidad con INT4/INT8 simulados (100 lotes) | 27,63 |
| Tamano del binario `SHRKLM1` | 6.192.864 bytes (5,91 MiB) |
| Pasos de optimizador | 12.000 |
| Tokens de entrenamiento | 393.216.000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: inferior a 1 GB en coma flotante para 11,7M parámetros más el estado del optimizador y activaciones; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una RTX 5070. Para inferencia basta con una GPU integrada o CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; también en CPU.
- Despliegue embebido: ESP32-S3 con 8 MiB de flash y sin PSRAM, mediante el runtime Shrike `SHRKLM1` y el binario `model.bin`.
- Opciones de despliegue en servidor: Transformers 4.57 con `trust_remote_code=True` y el módulo `ShrikeForCausalLM` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Butterfly 12M SimpleWiki | 11,7M | 128 | other (sin licencia de pesos) | Hugging Face, runtime Shrike | Entrenado desde cero en SimpleWiki, INT4 nativo para ESP32-S3 |
| TinyStories-1M (Microsoft) | ~1M | 512 | MIT | Hugging Face, Transformers | Entrenado en cuentos sinteticos, no en Wikipedia |
| SmolLM-135M (Hugging Face) | 135M | 2.048 | Apache 2.0 | Hugging Face, Transformers, GGUF | Mayor capacidad y contexto, no orientado a microcontroladores |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Hugging Face, Transformers | Referencia historica de decoder-only pequeno, sin soporte embebido |

No se dispone de comparaciones de rendimiento publicadas entre estos modelos y Butterfly 12M SimpleWiki en los mismos conjuntos de evaluación.

## Limitaciones y advertencias

- El propio autor advierte que no es una enciclopedia fiable ni un asistente factual: puede generar texto inexacto, desactualizado, repetitivo o contradictorio.
- Contexto de solo 128 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Entrenado exclusivamente en inglés y sobre Simple English Wikipedia, con el sesgo temático y de estilo de esa fuente.
- Riesgo elevado de alucinación por el reducido presupuesto de parámetros y la baja perplejidad absoluta alcanzada.
- Licencia `other` sin licencia de pesos declarada: no se autoriza explícitamente el uso comercial y conviene contactar con el autor antes de cualquier despliegue en producción.
- El texto subyacente de Wikipedia está sujeto a CC BY-SA 3.0 y GFDL, lo que puede imponer obligaciones de atribución sobre las salidas derivadas.
- Requiere `trust_remote_code=True` para cargar el módulo `ShrikeForCausalLM`, lo que implica ejecutar código del repositorio.
- El forward por defecto simula cuantización INT4/INT8, por lo que los resultados en PyTorch no equivalen exactamente a los del runtime embebido.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento; no apto para tareas de razonamiento complejo.
- El repositorio no incluye evaluación en benchmarks estándar, lo que impide comparar su calidad con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riddhiraj/Butterfly-12M-SimpleWiki
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Perfil del autor: https://huggingface.co/riddhiraj
