# Phon-t/carbon-not-included-april-fool

## Resumen

Carbon Not Included — April Fool Parody es un modelo de lenguaje en miniatura publicado por el usuario Phon-t en Hugging Face. Se trata de una parodia claramente etiquetada (tags "parody", "joke-model", "april-fool") sobre las noticias de diciembre de 2026 que mencionaban una supuesta filtración de código de Gemini 4 Hydrogen/Carbon, sin confirmación de que se hubieran sustraído los pesos del modelo. El repositorio no contiene pesos de Google ni nada relacionado con Gemini: es un modelo original entrenado desde inicialización aleatoria sobre una única frase de disculpa en tono de broma.

Técnicamente es un transformer causal de estilo GPT-2 con 2 capas, dimensión oculta de 64 y 4 cabezas de atención, con un vocabulario pequeño a nivel de palabra y aproximadamente cien mil parámetros (menos de 1 MB de pesos). Su único comportamiento es responder, bajo decodificación greedy, con la frase "I don't have the weights. April Fool! This is a parody — no Google weights, no leak, just carbon-not-included." independientemente del prompt.

Es relevante únicamente como curiosidad educativa o como demostración mínima del pipeline de transformers: sirve para ilustrar cómo se entrena y publica un modelo desde cero, no como herramienta de generación de texto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 causal (miniaturizado: 2 capas, 64 de dimensión oculta, 4 cabezas) |
| Parametros totales | Aproximadamente 100.000 (no se indica cifra exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos completos en float, sin variantes cuantizadas publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Pesos de PyTorch para la librería transformers (safetensors no confirmado) |

Nota adicional: el tamaño del repositorio figura como 0.0 GB, coherente con menos de 1 MB de pesos.

## Arquitectura y entrenamiento

El modelo es un language model causal de arquitectura GPT-2 a escala miniatura: 2 capas de transformer, dimensión oculta de 64 y 4 cabezas de atención, con una tokenización a nivel de palabra sobre un vocabulario reducido. No hay innovaciones técnicas destacables (sin decodificación especulativa, atención lineal ni mecanismos híbridos): el objetivo es la parodia, no el rendimiento.

Según la model card, el entrenamiento parte de inicialización aleatoria sobre una sola frase (la "confesión" que el modelo repite). Se añadieron prefijos aleatorios de prompt durante el entrenamiento para que la respuesta sea siempre la misma con independencia de la entrada. No se reporta número de tokens, composición de dataset ni fases de RLHF o DPO. El autor incluye los scripts `train.py` y `make_tokenizer.py` en el repositorio para que cualquiera pueda reproducir exactamente la construcción del modelo.

## Capacidades

- Generación de texto limitada a una única respuesta prefijada bajo decodificación greedy.
- Repetición de la frase de parodia ("I don't have the weights...") ante cualquier prompt.
- No soporta tool calling ni function calling.
- No soporta agentes, razonamiento multi-paso, código, matemáticas ni visión.
- Solo inglés.
- Con muestreo (`do_sample=True`) o prompts muy inusuales pueden aparecer variaciones de la frase, pero el comportamiento esperado es el texto de disculpa.

## Casos de uso

- Demostración educativa del flujo de publicación en Hugging Face: sirve para enseñar cómo se estructura un repositorio con `config.json`, tokenizer y pesos mínimos, y cómo se carga con la API de transformers.
- Pruebas de integración de pipelines: útil como modelo "dummy" ultraligero para validar extremo a extremo la carga con `pipeline("text-generation")` o la exposición con TGI sin consumir recursos de GPU.
- Test de infraestructura de despliegue: por su tamaño, permite comprobar en segundos si una instalación de transformers, PyTorch o Text Generation Inference funciona correctamente.
- Docencia sobre licencias y etiquetado: ejemplo de cómo marcar explícitamente un modelo como parodia y no atribuirle capacidades que no tiene.
- Verificación reproducible de entrenamientos desde cero: los scripts `train.py` y `make_tokenizer.py` permiten a estudiantes reproducir un entrenamiento completo de un transformer
- Broma o easter egg en demos internas: puede incrustarse en una demo con la respuesta "carbon not included" como gag, siempre con la etiqueta de parodia visible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 MB de pesos; puede ejecutarse íntegramente en CPU y en cualquier GPU, integrada o no. Conviene reservar unos pocos cientos de MB adicionales para el runtime de PyTorch.
- GPU recomendadas: cualquiera; no requiere GPU.
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo, GTX 10xx, RTX 20xx/30xx/40xx) y también en Raspberry Pi o portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` con `pipeline("text-generation")`, `text-generation-inference` (el repo tiene el tag `endpoints_compatible` y `text-generation-inference`). No se confirma compatibilidad con llama.cpp, GGUF, Ollama o vLLM.
- Latencia y throughput: no disponibles de forma publicada; con este tamaño se espera respuesta en milisegundos en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados por el autor. Como referencia de escala, se compara con el GPT-2 original de OpenAI, que pertenece a la misma familia arquitectónica pero con dimensiones y propósito completamente distintos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phon-t/carbon-not-included-april-fool | ~100.000 | No disponible | Parodia: respuesta fija | MIT | Hugging Face (transformers) |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | Uso general de generación de texto | MIT | Hugging Face (transformers) |
| Otros modelos "joke" en HF | No disponible | No disponible | No comparable | Varias | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de uso general: no responde preguntas, no escribe código, no razona ni imita a Gemini. La model card lo declara explícitamente.
- No contiene pesos de Google ni material filtrado; está entrenado desde inicialización aleatoria.
- Riesgo de alucinación no aplica en sentido convencional (la salida está prácticamente fijada), pero sí existe riesgo de confusión si alguien lo interpreta como un modelo real: la model card avisa repetidamente de que es una broma del Día de los Inocentes.
- Idiomas: solo inglés; no hay soporte multilingüe.
- Longitud de contexto y tokenizador: no se documenta la longitud máxima de contexto; el vocabulario es a nivel de palabra, lo que degrada la cobertura con entradas fuera de vocabulario.
- Uso comercial: la licencia MIT lo permitiría, pero carece de cualquier capacidad práctica.
- En producción: no debe usarse como componente de un sistema conversacional real; su única salida es una frase de disculpa.
- Decodificación: la respuesta esperada depende de `do_sample=False` (greedy); con muestreo pueden aparecer variantes no canónicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phon-t/carbon-not-included-april-fool
- Ficha del autor en Hugging Face: https://huggingface.co/Phon-t
- Documentación de transformers (pipeline text-generation): https://huggingface.co/docs/transformers/main/en/main_classes/pipelines#transformers.TextGenerationPipeline
- Documentación de Text Generation Inference: https://huggingface.co/docs/text-generation-inference
