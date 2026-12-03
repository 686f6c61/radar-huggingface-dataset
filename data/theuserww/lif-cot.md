# TheUserWW/LIF-CoT

## Resumen

LIF-CoT (Layerwise Injection and Feedback for Continuous Latent Reasoning) es un modelo de investigación publicado por el usuario TheUserWW en Hugging Face. Se trata de un sistema acoplado de dos backbones GPT-2 Small que implementa razonamiento latente continuo: en lugar de generar cadenas de pensamiento explícitas token a token, el modelo utiliza seis posiciones latentes continuas en las que el estado oculto final normalizado del "Student" realimenta la siguiente entrada de ambos backbones. El objetivo es explorar si el razonamiento matemático puede comprimirse en un espacio latente continuo en lugar de depender de pasos de ecuación explícitos.

El modelo parte de GPT-2 Small (124M parámetros por backbone) pero el sistema completo desplegado suma 436.217.856 parámetros, ya que combina dos backbones acoplados con proyecciones MLP adicionales. Está entrenado exclusivamente sobre el conjunto de entrenamiento de GSM8K en inglés, con 512 ejemplos de entrenamiento y 128 de desarrollo, y se publican tres checkpoints correspondientes a tres semillas independientes (1234, 2026 y 3407).

Es relevante como pieza de investigación sobre destilación de razonamiento y razonamiento latente, no como modelo de producción. Su licencia MIT y la publicación de tres semillas con sus resultados de evaluación permiten reproducir y auditar el estudio. No obstante, su tamaño reducido, su dominio restringido a problemas aritméticos de GSM8K y la necesidad de un cargador personalizado lo alejan de un uso generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema acoplado Student + Emulator, ambos GPT-2 Small (12 capas, hidden 768, 12 cabezas), con inyección por capas y realimentación latente continua |
| Parámetros totales | 436.217.856 (sistema completo acoplado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 posiciones (incluye prompt, segmento latente y margen de salida) |
| Tipos de cuantización | No disponible (pesos publicados en float32 safetensors; evaluación con autocast BF16 en CUDA) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), más config.json, training-config.yaml y tokenizer propio |

## Arquitectura y entrenamiento

LIF-CoT no es un transformer estándar: es un sistema de dos backbones GPT-2 Small acoplados mediante inyección de estado por capas (Emulator-to-Student) y realimentación del estado oculto continuo del Student. El estado oculto final normalizado del Student se convierte en la siguiente entrada continua de ambos backbones, con seis posiciones latentes continuas en la evaluación reportada. Cada backbone tiene 12 capas, hidden size 768 y 12 cabezas de atención. El checkpoint por defecto es la semilla 1234, elegida por identidad de semilla y no por mejor puntuación de test; las semillas 2026 y 3407 se publican junto a ella.

El entrenamiento se divide en dos fases. La fase I incluye entrenamiento del Teacher, destilación con inyección de estado al Student, predicción de estado del Emulator y acoplamiento Student–Emulator. La fase II aplica un currículo de cinco etapas con 0, 2, 4, 6 y 6 posiciones continuas, eliminando progresivamente los pasos de ecuación explícitos hasta retener solo la supervisión de la respuesta final. La fase II ejecuta 64 actualizaciones de optimizador por etapa con learning rate 1e-5, y el linaje completo suma 1.216 actualizaciones. Los datos de entrenamiento son exclusivamente los 512 ejemplos de GSM8K en inglés con anotaciones oficiales de ecuaciones y respuestas finales. El Teacher de destilación no es necesario para inferencia y no se incluye en el repositorio.

## Capacidades

- Generación de texto condicionada a razonamiento latente continuo sobre problemas aritméticos de GSM8K.
- Razonamiento matemático de tipo word problem en inglés, con seis posiciones latentes continuas en lugar de cadena de pensamiento explícita.
- Decodificación greedy con un máximo de 128 tokens nuevos por defecto.
- Carga local y desde el Hub mediante el cargador `load_lif_cot.py` incluido y una CLI de generación.
- Soporte de tres checkpoints independientes por semilla (1234, 2026, 3407) para reproducibilidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso más allá del bucle latente interno.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión ni audio.
- El modo de razonamiento latente es la capacidad especial del modelo, pero no emplea etiquetas think.

## Casos de uso

- Investigación sobre razonamiento latente: el modelo sirve como banco de pruebas para estudiar si el razonamiento puede comprimirse en estados ocultos continuos en lugar de cadenas de texto explícitas, gracias a sus seis posiciones latentes y a la publicación de tres semillas con resultados de evaluación.
- Reproducción de experimentos de destilación: los checkpoints y configuraciones publicados permiten replicar el estudio de 512 ejemplos de entrenamiento y comparar el efecto de la semilla 1234 frente a 2026 y 3407.
- Evaluación de currículos de entrenamiento: la fase II con cinco etapas (0, 2, 4, 6 y 6 posiciones continuas) permite analizar cómo la eliminación progresiva de pasos de ecuación afecta a la precisión final en GSM8K.
- Docencia y divulgación: como ejemplo didáctico de acoplamiento entre dos backbones pequeños y de realimentación de estados ocultos, con un cargador probado y requisitos de inferencia ligeros.
- Estudio de robustez ante semillas: al publicarse tres semillas independientes con sus resultados, se puede medir la varianza del rendimiento sin necesidad de reentrenar.
- Prototipado de arquitecturas personalizadas: el código de carga y la CLI permiten integrar el bucle latente en pipelines de investigación propios, aunque no en producción generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `evaluation/results.json` con medias, desviaciones estándar y resultados por semilla de cinco modelos, pero los valores numéricos no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa aproximadamente 1,74 GB en float32; con autocast BF16 en CUDA el consumo es inferior, aunque no se especifica una cifra exacta.
- GPU recomendadas: la inferencia CUDA se verificó en una RTX 5080 Laptop GPU; por tamaño, el modelo cabe en GPUs consumer con al menos 4-6 GB de VRAM en float32 y menos en BF16.
- Cabe en GPU consumer: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: cargador propio `load_lif_cot.py` y paquete de GitHub; no es compatible con `AutoModelForCausalLM.from_pretrained`, por lo que vLLM, TGI, llama.cpp y Ollama no están soportados de forma nativa.
- Latencia y throughput estimados: no disponibles.
- Entorno: Python 3.12, PyTorch 2.7.1 (build CUDA cu128), Transformers 4.36.2, Tokenizers 0.15.2, NumPy 2.1.3 y safetensors 0.8.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIF-CoT | 436.217.856 (sistema acoplado) | 1.024 | Razonamiento latente continuo sobre GSM8K | MIT | Hugging Face + GitHub |
| GPT-2 Small (base) | 124M | 1.024 | Transformer decoder estándar | MIT | Hugging Face |
| GPT-2 Medium | 355M | 1.024 | Transformer decoder estándar | MIT | Hugging Face |

La comparación con GPT-2 Medium es solo orientativa por tamaño de parámetros: LIF-CoT no es un modelo de propósito general y su evaluación se limita a GSM8K. No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre 512 ejemplos de GSM8K en inglés; el dominio y el idioma están muy restringidos.
- El texto generado es una predicción no restringida del modelo y el propio autor advierte que el ejemplo de la model card no garantiza una respuesta numérica correcta.
- Riesgo elevado de alucinación fuera del dominio aritmético de GSM8K.
- No es compatible con la API estándar de Transformers; requiere el cargador propio y el paquete de GitHub fijado a un commit concreto.
- No soporta vLLM, TGI, llama.cpp ni Ollama de forma nativa, lo que limita su despliegue en producción.
- La licencia MIT permite uso comercial, pero el modelo no está diseñado ni validado para aplicaciones comerciales.
- El checkpoint por defecto (semilla 1234) no fue seleccionado por mejor puntuación de test, sino por identidad de semilla.
- El Teacher de destilación no se incluye, por lo que no es posible reproducir el entrenamiento completo solo con los archivos del repositorio.
- No se dispone de cifras de latencia ni throughput, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheUserWW/LIF-CoT
- Repositorio GitHub del proyecto: https://github.com/TheUserWW/LIF-CoT
- Commit fijado de la implementación: https://github.com/TheUserWW/LIF-CoT/tree/14226ff8b9d6a90c9246ec4f61024a00620deb84
- Paper de referencia (arXiv:2311.01460): https://arxiv.org/abs/2311.01460
- Paper de referencia (arXiv:2412.06769): https://arxiv.org/abs/2412.06769
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
