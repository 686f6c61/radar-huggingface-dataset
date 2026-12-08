# SmallAICreator/TinyGPT-60m

## Resumen

TinyGPT-60M es un modelo de lenguaje de 60 millones de parámetros entrenado desde cero por el autor independiente SmallAICreator, con el objetivo declarado de ofrecer inferencia local eficiente en dispositivos de recursos limitados. Se trata de un transformer de estilo GPT-2 que ha recibido un ajuste supervisado (SFT) sobre una mezcla de SlimPajama, Wikipedia y ejemplos conversacionales, con un régimen de sobrentrenamiento de aproximadamente diez veces el óptimo de Chinchilla según la model card. El modelo se distribuye principalmente en formato GGUF (incluida una variante F32 de unos 250 MB) y está pensado para ejecutarse con llama.cpp, Ollama o llama-cpp-python.

El modelo resuelve un nicho muy concreto: preguntas y respuestas de un solo turno, definiciones y explicaciones breves, con una huella de memoria mínima. No está diseñado para razonamiento multi-paso, generación de código fiable ni coherencia de formato largo; la propia model card reconoce que la generación abierta degrada en repeticiones más allá de unas 150 fichas y que no retiene contexto entre turnos. Su relevancia actual es fundamentalmente didáctica y de investigación: sirve como base para experimentar con ajuste fino, RAG ligero o demostraciones de funcionamiento interno de modelos, y como referencia de hasta dónde llega un modelo de este tamaño.

El repositorio tiene un tamaño de 0,2 GB, 22 descargas y ningún "like" en el momento de la consulta, lo que indica un modelo de baja difusión. El autor mantiene una familia posterior de modelos más grandes (GRAFT, MiDo, MiniGPT), por lo que TinyGPT-60M debe considerarse una pieza histórica dentro de su catálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo GPT-2 (decoder-only) |
| Parametros totales | 62.343.680 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica degradación más allá de ~150 fichas generadas) |
| Tipos de cuantizacion | GGUF; el repo ofrece al menos F32 (250 MB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (variante F32 citada); safetensors referenciado en los metadatos del repo |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con 60 millones de parámetros. No se especifican en la información disponible el número de capas, dimensiones ocultas, cabezas de atención ni la longitud máxima de contexto entrenada. El entrenamiento parte de cero (from scratch) y combina una fase de preentrenamiento sobre SlimPajama y Wikipedia con un ajuste supervisado posterior sobre ejemplos conversacionales. La model card describe el régimen como un sobrentrenamiento de aproximadamente diez veces el óptimo de Chinchilla, una estrategia habitual en modelos pequeños para maximizar la calidad por parámetro a costa de más cómputo de entrenamiento.

No se documentan innovaciones técnicas destacables como decodificación especulativa, atención lineal, mezcla de expertos ni etapas de RLHF o DPO. El pipeline de ajuste se limita a supervisión (SFT). Tampoco se detallan el número exacto de tokens de entrenamiento, la composición proporcional del dataset ni los hiperparámetros, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto breve y coherente en contextos cortos, con gramática correcta y sin "word salad" según el autor.
- Definiciones y explicaciones de tipo "¿Qué es X?": identificado como el punto fuerte del modelo.
- Recuerdo factual simple en preguntas cerradas con respuesta conocida.
- Aritmética de un solo paso (por ejemplo, 2+2).
- Resúmenes y respuestas cortas de asistente conversacional.
- Generación de historias coherente durante dos o tres frases, antes de entrar en bucles.
- Inferencia totalmente local y en dispositivo, con huella de memoria mínima.
- No soporta de forma fiable tool calling ni function calling (no documentado).
- No soporta razonamiento agéntico ni multi-paso.
- No hay modo "thinking", visión ni audio.
- Capacidades multilingües: no disponibles/no documentadas.

## Casos de uso

- Demostración educativa del funcionamiento interno de un modelo de lenguaje: por su tamaño y su disponibilidad en GGUF F32, permite inspeccionar pesos y ejecutar inferencia en un portátil o un móvil para explicar tokenización, atención y generación autorregresiva en clase o talleres.
- Asistente de preguntas y respuestas de un solo turno: adecuado para responder definiciones y preguntas cerradas en una app de consulta rápida, siempre que las respuestas se validen contra una fuente.
- Chat local con privacidad por diseño: al ejecutarse íntegramente en el dispositivo con unos 250 MB, permite prototipar asistentes sin enviar datos a la nube, útil en entornos con requisitos de confidencialidad estrictos.
- Base para ajuste fino específico de dominio: al ser un modelo pequeño y barato de entrenar, sirve como punto de partida para especializarlo en un corpus concreto (por ejemplo, FAQ de un producto) mediante SFT.
- Componente de un pipeline RAG ligero: combinado con un recuperador, puede redactar respuestas cortas a partir de fragmentos recuperados, limitando la generación a una o dos frases para evitar la repetición.
- Investigación sobre comportamiento de modelos pequeños y escalado: útil como línea base para estudiar repetición, alucinación y degradación de coherencia en función del tamaño y del sobrentrenamiento.
- Generación de texto creativo muy corto: microrelatos o descripciones de dos o tres frases en aplicaciones de entretenimiento donde la latencia y el coste importan más que la profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una cifra de velocidad de inferencia declarada por el autor: 45-55 tokens por segundo en un Pixel 6a. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estandarizada, ni comparaciones numéricas con modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 250 MB en la variante GGUF F32 citada por el autor; cuantizaciones menores (no listadas en el repo) reducirían aún más la huella.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) lo ejecutaría con holgura, pero no es necesario.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles; el autor reporta 45-55 tokens/s en un Pixel 6a.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama (`ollama run hf.co/SmallAICreator/TinyGPT-60m:F32`) y llama-cpp-python (`Llama.from_pretrained`). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: el único dato disponible es el rendimiento en móvil indicado arriba; no hay mediciones publicadas en GPU o servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TinyGPT-60M | 62,3 M | no disponible | no disponible | GGUF (F32) | Entrenado desde cero, SFT, foco en inferencia local |
| GPT-2 small (OpenAI) | 124 M | 1024 fichas | MIT | safetensors, GGUF (comunitario) | Referencia clásica de la misma familia; el doble de parámetros |
| SmolLM-135M (Hugging Face) | 135 M | 2048 fichas | Apache 2.0 | safetensors, GGUF | Modelo pequeño moderno con entrenamiento a mayor escala |
| Qwen2.5-0.5B (Alibaba) | 494 M | 32 768 fichas | Apache 2.0 | safetensors, GGUF | Varios órdenes de magnitud más capaz, pero mucho mayor |

La comparación debe tomarse con cautela: no hay benchmarks publicados de TinyGPT-60M que permitan una comparación cuantitativa. En términos de tamaño, TinyGPT-60M es aproximadamente la mitad que GPT-2 small y entre dos y ocho veces menor que los modelos pequeños modernos de la tabla, lo que explica sus límites de coherencia y razonamiento. Su ventaja diferencial es la huella de memoria (unos 250 MB en F32) y la posibilidad de ejecución en móvil.

## Limitaciones y advertencias

- Sin razonamiento multi-paso: no encadena lógica y falla en tareas que requieren más de un paso.
- Coherencia limitada: la generación abierta se degrada más allá de unas 150 fichas y tiende a la repetición de tokens de alta probabilidad.
- Sin memoria entre turnos: cada prompt se procesa de forma independiente, lo que impide conversaciones multi-turno reales.
- Generación de código no fiable: produce sintaxis válida pero lógica incorrecta; no debe usarse en producción.
- Alucinación frecuente: el modelo está entrenado para sonar coherente, no para ser correcto; puede afirmar con seguridad hechos falsos (el autor cita el ejemplo de que George Washington sigue siendo presidente).
- Confusión en elecciones binarias ("¿A o B?").
- Sin datos publicados sobre sesgos, idiomas soportados ni evaluación de seguridad.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Modelo de baja difusión (22 descargas, 0 likes) y sin mantenimiento aparente; el autor redirige a modelos posteriores más capaces.
- No apto para búsquedas factuales sin verificación externa ni para pipelines de CI/CD que ejecuten el código generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/TinyGPT-60m
- GRAFT-50B-A3B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-50B-A3B-GGUF
- GRAFT-10B-A2B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-GGUF
- GRAFT-10B-A2B-Mobile-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-Mobile-GGUF
- GRAFT-1B: https://huggingface.co/SmallAICreator/GRAFT-1B
- GRAFT-1B-Agentic: https://huggingface.co/SmallAICreator/GRAFT-1B-Agentic
- GRAFT-1B-Vision-GGUF: https://huggingface.co/SmallAICreator/GRAFT-1B-Vision-GGUF
- GMiDo-1B: https://huggingface.co/SmallAICreator/GMiDo-1B
- MiDo-70M-v4: https://huggingface.co/SmallAICreator/MiDo-70M-v4
- MiniGPT3-22M: https://huggingface.co/SmallAICreator/MiniGPT3-22M
- MiniGPT2-22M-GGUF: https://huggingface.co/SmallAICreator/MiniGPT2-22M-GGUF
- TRM-LM-v3-10M: https://huggingface.co/SmallAICreator/TRM-LM-v3-10M
- t2i300m: https://huggingface.co/SmallAICreator/t2i300m
- L-AI (app Android): https://huggingface.co/SmallAICreator/L-AI-Android
