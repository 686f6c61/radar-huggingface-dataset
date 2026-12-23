# nonosthings/NextGen-Barite

## Resumen

NextGen Barite es un modelo de lenguaje compacto de 36,2 millones de parámetros desarrollado por nonosthings y entrenado desde cero en PyTorch para ofrecer respuestas instantáneas en el dispositivo dentro de la aplicación NextGen. Se distribuye como GGUF en precisión F16 (unos 69 MB) y está pensado para ejecutarse con llama.cpp y runtimes locales compatibles, sin depender de la nube.

El modelo emplea una arquitectura transformer personalizada exportada al formato GGUF de tipo `llama`, con 7 capas, dimensión oculta de 640, GQA (10 cabezas de consulta y 2 de clave/valor) y embeddings ligados. Su ventana de contexto es de 65.536 tokens, muy amplia para su tamaño, y su vocabulario es un BPE a nivel de byte de 8.192 tokens con tokenizador `gpt2`.

Su relevancia radica en el nicho de modelos ultrapequeños para inferencia offline y en dispositivos con recursos muy limitados, donde el coste de memoria y latencia es crítico. No obstante, al tratarse de un modelo de 36,2M parámetros entrenado desde cero, sus capacidades factuales y de razonamiento son limitadas y debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado exportado en layout GGUF `llama` (RMSNorm, RoPE, GQA, SwiGLU, embeddings ligados) |
| Parametros totales | 36.218.240 (~36,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | F16 (único archivo publicado: `Barite.gguf`, ~69 MB); no se publican otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (F16) |

## Arquitectura y entrenamiento

NextGen Barite es un transformer decoder-only de 7 capas con dimensión oculta de 640 y tamaño de feed-forward de 1.792. Usa normalización RMSNorm, codificación posicional rotatoria (RoPE), atención con query grouping (10 cabezas de consulta y 2 de clave/valor) y activación SwiGLU, con los embeddings de entrada y salida ligados. El vocabulario es un BPE a nivel de byte de 8.192 tokens basado en el tokenizador `gpt2`. La arquitectura es personalizada y se exporta al layout GGUF `llama` para su uso en llama.cpp.

Según la model card, el modelo se entrenó desde cero en PyTorch; la versión publicada corresponde a "NextGen Barite v3 64K Step 81700", lo que sugiere un entrenamiento de 81.700 pasos con contexto de 64K. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat embebida en el GGUF (tokens de control `<user>`, `<assistant>` y `<end>`).
- Modo conversacional interactivo mediante `llama-cli -cnv`.
- Inferencia offline en el dispositivo, orientada a respuestas instantáneas en la aplicación NextGen.
- Contexto largo de hasta 65.536 tokens, inusualmente amplio para un modelo de este tamaño.
- Soporte de tool calling / function calling: no disponible según la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card advierte de dificultades en razonamiento complejo.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en este modelo; el autor remite a NextGen-Onyx como contraparte experimental de razonamiento.

## Casos de uso

- Autocompletado y respuestas instantáneas en aplicaciones de escritorio o móviles: con ~69 MB en F16 y 36,2M parámetros, el modelo cabe en memoria de forma trivial y ofrece baja latencia para sugerencias cortas sin conexión.
- Chat offline embebido en la aplicación NextGen: la plantilla de chat incluida en el GGUF permite integrar un asistente conversacional básico directamente en el cliente sin backend.
- Clasificación y etiquetado de texto ligero en el dispositivo: para tareas de categorización simple o extracción de campos en entornos con privacidad estricta, donde no se quiere enviar datos a la nube.
- Prototipado rápido de pipelines de generación con llama.cpp: su formato GGUF y su tamaño mínimo lo hacen útil como banco de pruebas para validar integraciones, plantillas de chat y flujos de despliegue antes de escalar a modelos mayores.
- Generación de texto en entornos con recursos muy restringidos (Raspberry Pi, microcontroladores con suficiente RAM, contenedores mínimos): el modelo puede ejecutarse en CPU sin GPU dedicada.
- Filtrado o preprocesado de prompts en arquitecturas multi-modelo: como primera etapa barata que reformula o resume la entrada antes de pasarla a un modelo mayor, reduciendo coste y latencia.
- Educación y experimentación: útil para estudiar el comportamiento de modelos pequeños entrenados desde cero y comparar arquitecturas compactas en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~69 MB para el archivo F16; en la práctica, menos de 1 GB de RAM total incluyendo el runtime de llama.cpp.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, aunque no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos integrados; también en Raspberry Pi y similares.
- Opciones de despliegue: llama.cpp (`llama-cli -hf nonosthings/NextGen-Barite:Barite.gguf -cnv`), runtimes compatibles con GGUF; vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, modelos de la misma categoría de tamaño ultrapequeño (decenas de millones de parámetros) incluyen SmolLM-135M o Qwen2.5-0.5B, pero no se han encontrado datos que permitan compararlos con NextGen Barite en rendimiento, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NextGen Barite | 36,2M | 65.536 | No disponible | GGUF en Hugging Face |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tamaño muy reducido (36,2M parámetros): la model card advierte de posibles errores factuales, dificultades en razonamiento multi-paso complejo y respuestas inexactas en temas especializados.
- Riesgo elevado de alucinación en preguntas factuales o de conocimiento general.
- Soporte exclusivo de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El contexto de 65.536 tokens es una capacidad declarada, pero no hay evaluación publicada sobre su calidad efectiva en ventanas largas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema prácticamente inexistente, sin validación comunitaria ni soporte documentado.
- No se documentan técnicas de alineación (RLHF/DPO) ni filtrado de seguridad; el contenido generado debe revisarse en aplicaciones expuestas a usuarios.
- No hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nonosthings/NextGen-Barite
- Repositorio NextGen: https://github.com/nonosthings/NextGen
- Aplicación NextGen: https://app.nonosthings.com/nextgen/
- Modelo contraparte de razonamiento (NextGen-Onyx): https://huggingface.co/nonosthings/NextGen-Onyx
