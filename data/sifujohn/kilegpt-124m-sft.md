# sifujohn/kilegpt-124m-sft

## Resumen

KileGPT-124M SFT es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por el autor independiente sifujohn dentro de la serie educativa "Build a Model: From Pretraining to RL" del proyecto Kile Research. Se trata de un checkpoint de 110,9 millones de parámetros ajustado mediante supervisión (SFT) sobre 5.000 problemas del dataset GSM8K en formato de conversación, partiendo de un modelo base preentrenado con aproximadamente 1.000 millones de tokens de FineWeb-Edu.

El modelo no pretende competir con alternativas de producción: su propia model card lo describe explícitamente como un modelo didáctico que genera inglés fluido pero comete errores factuales y matemáticos de forma sistemática. Su interés reside en que documenta de forma completa y reproducible el proceso de preentrenamiento, construcción de tokenizer propio y ajuste supervisado sobre hardware accesible (una única H100 durante unos 34 minutos de preentrenamiento).

Arquitectónicamente es un transformer decoder-only clásico de 12 capas, 12 cabezas de atención, anchura 768 y ventana de contexto de 1.024 tokens, con embeddings atados y sin sesgos lineales. Emplea un tokenizer byte-level BPE propio de 32.768 tokens, entrenado sobre los mismos datos que el modelo. Es relevante ahora como referencia pedagógica para quienes quieren entender el ciclo completo de entrenamiento de un LLM sin la opacidad de los grandes laboratorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (12 capas, 12 cabezas, ancho 768, embeddings atados, sin sesgos lineales) |
| Parametros totales | 111.008.256 (110,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en precisión original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura GPT-2 estándar: 12 capas, 12 cabezas de atención, dimensión oculta de 768, embeddings de entrada y salida atados y eliminación de los sesgos lineales (almacenados como GPT-2 con sesgos a cero para que cargue directamente con `transformers`). El tokenizer es un byte-level BPE propio de 32.768 tokens, entrenado sobre el mismo corpus que el modelo, lo que evita depender del tokenizer original de GPT-2.

El preentrenamiento utilizó aproximadamente 1.000 millones de tokens procedentes de la muestra `sample-10BT` de FineWeb-Edu (licencia ODC-By), filtrados y deduplicados. Todo el preentrenamiento se ejecutó en una única H100 80GB SXM en RunPod en unos 34 minutos. Posteriormente se aplicó un ajuste supervisado (SFT) sobre 5.000 problemas de GSM8K en formato de chat, con plantilla de conversación y token especial de fin `<|end|>`. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés con fluidez superficial y formato conversacional (roles user/assistant mediante `apply_chat_template`).
- Resolución de problemas aritméticos de estilo GSM8K: produce la estructura de respuesta con separador `####`, aunque con baja precisión numérica.
- Seguimiento de instrucciones básicas en formato chat gracias al ajuste SFT.
- Generación de texto condicionada a contexto de hasta 1.024 tokens.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés; no se reporta entrenamiento en otros idiomas.

## Casos de uso

- Docencia y formación en entrenamiento de LLM: sirve como ejemplo reproducible de pipeline completo (tokenizer propio, preentrenamiento, SFT) para cursos y talleres, ya que el código está publicado en el repositorio KileResearch.
- Experimentación académica con modelos pequeños: permite probar técnicas de evaluación, plantillas de chat o ajuste fino sobre un checkpoint de 110M parámetros que cabe en una sola GPU consumer.
- Pruebas de infraestructura de despliegue: al ser un GPT-2 estándar cargable con `transformers`, es útil para validar pipelines de TGI o endpoints compatibles antes de migrar a modelos mayores.
- Investigación sobre calibración y alucinación: su baja precisión factual y matemática lo convierte en un caso de estudio controlado para medir formatos correctos frente a respuestas correctas (81% de formato correcto frente a 2,6% de acierto en GSM8K).
- Generación de texto de relleno o sintético para pruebas de software: útil para poblar entornos de desarrollo con texto en inglés plausible sin coste de API.
- Reproducción de experimentos de tokenización: permite comparar el comportamiento de un tokenizer BPE propio de 32.768 tokens frente a alternativas estándar en tareas de generación corta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Validation loss (FineWeb-Edu held-out) | 3,436 (perplejidad 31,1) | No disponible comparativa |
| HellaSwag (10.042 ejemplos de validación) | 26,7% | Aleatorio = 25% |
| GSM8K (500 problemas de test, respuesta estricta `####`) | 2,6% de precisión | 81% de formato correcto |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 (tamaño original de los pesos) en torno a 0,45 GB; en FP16 aproximadamente 0,22 GB; en cuantización de 8 bits o 4 bits, por debajo de 0,15 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; una RTX 3060, RTX 4060 o incluso una GTX 1650 son suficientes. Una H100 o A100 solo tendría sentido para reproducir el entrenamiento.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: `transformers` (referencia oficial), text-generation-inference (el repo declara `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos en ese formato.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la generación en GPU consumer debería ser de decenas a cientos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KileGPT-124M SFT | 110,9M | 1.024 | MIT | Hugging Face | Modelo didáctico, inglés, SFT sobre GSM8K |
| GPT-2 (124M, OpenAI) | 124M | 1.024 | MIT | Hugging Face | Base de referencia de la misma arquitectura; sin SFT conversacional |
| DistilGPT-2 | 82M | 1.024 | Apache 2.0 | Hugging Face | Destilado de GPT-2, algo más pequeño y rápido |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Hugging Face | Un orden de magnitud mayor, con entrenamiento más extenso |

No se dispone de comparativas de rendimiento publicadas entre KileGPT-124M y estos modelos en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo didáctico: "no lo uses para nada que importe". Genera inglés fluido pero comete errores factuales y matemáticos con frecuencia.
- Precisión en GSM8K del 2,6%: esencialmente incapaz de resolver problemas aritméticos de forma fiable, pese a producir el formato correcto el 81% de las veces.
- HellaSwag del 26,7%, apenas por encima del azar (25%): el razonamiento de sentido común es prácticamente inexistente.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado únicamente en inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación y de sesgos heredados de FineWeb-Edu, sin filtrado de seguridad documentado ni alineación adicional más allá del SFT.
- Licencia MIT: permite uso comercial, pero dada la calidad del modelo no se recomienda su uso en producción.
- No se publican pesos cuantizados ni artefactos de despliegue listos para llama.cpp/Ollama; habría que generarlos a partir de los safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sifujohn/kilegpt-124m-sft
- Repositorio de código y artículos: https://github.com/SIFU-john/KileResearch (carpetas `labs/model-dev/` y `articles/model-dev/`)
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/openai/gsm8k
