# simorgh-lm/simorgh-100m

## Resumen

Simorgh 100M (سیمرغ ۱۰۰ میلیونی) es un modelo de lenguaje en persa (farsi) desarrollado por simorgh-lm, entrenado completamente desde cero: tokenizador, arquitectura y pesos. No se ha partido de ningún modelo preentrenado ni de pesos ajenos, lo que lo convierte en un ejercicio de investigación reproducible sobre entrenamiento de LLM en un idioma de recursos medios.

La arquitectura es un transformer decoder-only tipo GPT con 14 capas, 12 cabezas de atención y anchura 768, con embeddings atados y posiciones aprendidas. Tiene aproximadamente 105,6 millones de parámetros y una ventana de contexto de 512 tokens. El entrenamiento se ha realizado en hardware doméstico (un portátil con RTX 5060 de 8 GB y Colab gratuito), lo que resulta relevante para la comunidad que investiga modelos pequeños entrenados de forma independiente.

El modelo está pensado como demostración y como base para experimentos, no como herramienta de producción: el propio autor advierte de que escribe persa con fluidez pero con frecuencia comete errores factuales y de razonamiento. Se distribuye bajo licencia MIT y en formato de checkpoint PyTorch (`best.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT: 14 capas, 12 cabezas, anchura 768, posiciones aprendidas, embeddings atados |
| Parametros totales | ~105,6M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo checkpoint PyTorch en punto flotante; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`best.pt`), diccionario con `model`, `model_args` y `tokenizer` serializado como cadena JSON |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura GPT estándar: transformer decoder-only con 14 capas, 12 cabezas de atención, dimensión de modelo de 768, embeddings de tokens atados a la proyección de salida y embeddings posicionales aprendidos. El tokenizador es un BPE a nivel de byte con un vocabulario de 8.000 tokens, entrenado sobre los mismos datos que el modelo.

El preentrenamiento se realizó durante 61.000 pasos sobre 2.000 millones de tokens procedentes de Wikipedia en persa y de FineWeb-2 en persa. El proceso partió de un modelo de 30M y fue creciendo hasta los ~105,6M; los pesos se promediaron cada 1.000 pasos entre el portátil y Colab. La pérdida de validación reportada es de aproximadamente 2,9, con el preentrenamiento aún en curso según la model card. No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

El ajuste conversacional (chat tuning) se hizo con datos en persa de Aya, SynTran-fa, Persian Chat (traducción de UltraChat), mauxitalk-persian y pares de título de Wikipedia a primer párrafo. El formato de chat empleado es `پرسش: <pregunta>\nپاسخ: <respuesta><|endoftext|>`, repetido para turnos anteriores.

## Capacidades

- Generación de texto en persa con fluidez gramatical.
- Conversación multi-turno básica mediante el formato de chat definido por el autor.
- Capacidad de respuesta a preguntas cortas y generación de texto a partir de un contexto de hasta 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al persa; no se reportan resultados en otros idiomas.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como referencia reproducible de un pipeline completo (tokenizador, arquitectura, datos, entrenamiento en hardware doméstico) para estudiar cómo escala el rendimiento de modelos GPT pequeños en un idioma de recursos medios.
- Experimentación académica con modelos de menos de 200M de parámetros: útil para comparar configuraciones de arquitectura, tokenizador o datos en un entorno de bajo coste computacional.
- Generación de texto en persa para prototipos: puede emplearse para completar frases o párrafos cortos en aplicaciones de demostración donde no se requiera precisión factual.
- Base para ajuste fino (fine-tuning) posterior: al ser un checkpoint PyTorch abierto bajo MIT, puede servir como punto de partida para tareas específicas en persa con datasets propios.
- Pruebas de formato conversacional: permite validar pipelines de chat con el formato `پرسش/پاسخ` antes de escalar a modelos mayores.
- Educación y divulgación: el código y los pesos permiten mostrar de forma práctica cómo se construye y entrena un LLM desde cero, incluyendo la gestión de checkpoints y el promediado de pesos.
- Evaluación de cuantización y despliegue en entornos de bajos recursos: aunque no se publican versiones cuantizadas, el tamaño del checkpoint (0,3 GB) facilita experimentar con técnicas de compresión en CPU o GPU de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una pérdida de validación de aproximadamente 2,9 durante el preentrenamiento, sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~105,6M de parámetros, el checkpoint en punto flotante de 32 bits ocupa aproximadamente 0,4 GB; en fp16 rondaría los 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor lo entrenó en una RTX 5060 de 8 GB y en Colab gratuito, lo que indica que la inferencia es viable en GPUs de gama baja (GTX 1050, RTX 3050, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna y en muchas integradas.
- Opciones de despliegue: el autor proporciona un script de inferencia en PyTorch puro que carga `best.pt` mediante `huggingface_hub` y la clase `GPT` del repositorio de código. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia estructural, se puede comparar con otros modelos pequeños de la misma categoría, aunque sin métricas de rendimiento verificables:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Simorgh 100M | ~105,6M | 512 tokens | Persa | MIT | Checkpoint PyTorch |
| GPT-2 small | 124M | 1.024 tokens | Inglés | MIT | PyTorch / safetensors |
| SmolLM-135M | 135M | 2.048 tokens | Inglés (principalmente) | Apache 2.0 | safetensors / GGUF |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Multilingüe | Apache 2.0 | safetensors / GGUF |

La comparativa de rendimiento no está disponible porque Simorgh 100M no publica resultados en benchmarks estándar.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es pequeño: escribe persa con fluidez pero comete errores factuales y de razonamiento con frecuencia.
- Riesgo elevado de alucinación: puede generar afirmaciones incorrectas, sesgadas o inventadas.
- No debe usarse para decisiones médicas, legales, financieras ni de otro tipo con impacto real.
- La ventana de contexto es de solo 512 tokens, lo que limita conversaciones largas y documentos extensos.
- El modelo solo soporta persa; no se ha evaluado su comportamiento en otros idiomas.
- El preentrenamiento seguía en curso en el momento de publicar la model card, por lo que el rendimiento puede cambiar en futuras actualizaciones.
- La licencia MIT permite uso comercial, pero las licencias de los datasets de origen (CC BY-SA 4.0 para Wikipedia, ODC-By 1.0 para FineWeb-2, Apache 2.0 para Aya) pueden imponer obligaciones de atribución o compartir igual sobre los datos derivados; conviene revisarlas antes de un uso comercial.
- No se publican versiones cuantizadas ni integraciones con frameworks de despliegue estándar, lo que añade trabajo de integración para producción.
- El formato de pesos es un diccionario PyTorch personalizado (`best.pt`) que requiere la clase `GPT` del repositorio de código del autor, no compatible directamente con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simorgh-lm/simorgh-100m
- Demo (Space): https://huggingface.co/spaces/simorgh-lm/chat
- Código: https://github.com/Persian-GPT/simorgh
- Página del proyecto: https://persian-gpt.github.io/simorgh/
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset SynTran-fa: https://huggingface.co/datasets/SLPL/syntran-fa
- Dataset Persian Chat: https://huggingface.co/datasets/saied/Persian_Chat_Dataset
- Dataset mauxitalk-persian: https://huggingface.co/datasets/xmanii/mauxitalk-persian
