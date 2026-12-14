# tjarvis91/Llama-3.2-1B-Instruct-quanted

## Resumen

Llama-3.2-1B-Instruct-quanted es una cuantización del modelo Llama 3.2 1B Instruct de Meta, publicada por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador `tjarvis91/Llama-3.2-1B-Instruct-quanted`. El modelo original es un transformer decoder-only de 1,24 mil millones de parámetros (152.757.504 pesos según los metadatos del Hub) diseñado para generación de texto e instrucciones en inglés. Esta versión comprime los pesos originales en BF16 (2,302 GiB) hasta 0,567 GiB mediante la técnica propietaria LookAtMyQuant (LAMQ), que combina una transformada de Hadamard con cuantización trellis por filas.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: cuantizaciones de precisión efectiva inferior a 4 bits por peso (3,941 bpw concretamente) que buscan reducir el espacio en disco y la VRAM necesaria para desplegar modelos pequeños en hardware de consumo. Sin embargo, el formato es propietario y requiere un runtime específico (LookAtMyQuant-compatible), lo que limita su portabilidad frente a formatos estándar como GGUF o AWQ. La compresión de 4,06× viene acompañada de un coste medible en calidad: la perplejidad en held-out sube un 7,0% (de 54,5122 a 58,3534) y la divergencia KL de siguiente token frente a BF16 es de 0,15415 nats/token.

El modelo base Llama 3.2 1B Instruct es conocido por su ventana de contexto de 128.000 tokens, su entrenamiento con datos multilingües (aunque esta ficha declara solo inglés) y su soporte para tool calling. Esta cuantización hereda esas capacidades en la medida en que la compresión las preserve, pero el autor no publica evaluaciones funcionales (razonamiento, código, matemáticas) sobre la versión cuantizada, solo métricas de reconstrucción y perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado con LookAtMyQuant (Hadamard + trellis por filas) |
| Parametros totales | 1.235.581.440 (1,24B); 152.757.504 pesos en el checkpoint |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 1B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | LAMQ propietario, 3,941 bits efectivos por peso (0,567 GiB frente a 2,302 GiB en BF16) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Llama 3.2 Community License (segun LICENSE.txt del repo); el campo de licencia del Hub aparece como no disponible |
| Formato de pesos | safetensors empaquetado, requiere `lamq.json` y un runtime compatible con LookAtMyQuant |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.2, con normalización RMSNorm, atención con RoPE y activación SwiGLU, en su variante de 1B parámetros. No se trata de un modelo MoE ni híbrido. La model card no detalla la composición del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa información corresponde a la model card de Meta, no a esta cuantización.

La innovación técnica de esta ficha es el proceso de cuantización LAMQ: se aplica una transformada de Hadamard a las matrices de pesos (lo que rota la base y reduce outliers) y después una cuantización trellis por filas. El resultado se empaqueta en un único `model.safetensors` junto con un fichero `lamq.json` que describe los parámetros de descompresión. El autor reporta una compresión de 4,06×, 3,941 bits por peso efectivos, un RMSE medio de reconstrucción de matrices de 0,07966 y una divergencia KL frente a BF16 de 0,15415 nats/token. No se documenta ningún proceso de fine-tuning posterior a la cuantización ni de recuperación de calidad (por ejemplo, destilación o QAT).

## Capacidades

- Generación de texto conversacional e instrucciones en inglés, heredadas del modelo base Llama 3.2 1B Instruct.
- Razonamiento básico y respuesta a preguntas de complejidad baja, limitado por el tamaño de 1B parámetros.
- Generación de código y matemáticas elementales, con calidad esperable en un modelo de esta escala (sin evaluación publicada sobre la versión cuantizada).
- Soporte de tool calling / function calling: el modelo base lo incluye, pero la model card de esta cuantización no lo verifica explícitamente; debe validarse empíricamente.
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base de Meta se entrenó con datos en varios idiomas.
- No se documentan modo thinking, visión ni audio en esta variante.
- Despliegue de bajo consumo de VRAM (tag `low-vram`), orientado a entornos con memoria restringida.

## Casos de uso

- Despliegue en dispositivos de borde con poca memoria: el peso de 0,567 GiB permite cargar el modelo en GPUs integradas, Raspberry Pi con acelerador o teléfonos de gama alta, siempre que exista un runtime LAMQ compatible; útil para asistentes offline sin conexión.
- Prototipado rápido de chatbots en local: con un peso tan reducido, se puede iterar sobre prompts y plantillas de conversación en portátiles sin GPU dedicada, aceptando la pérdida de calidad del 7% en perplejidad.
- Clasificación y extracción de información en inglés: tareas de etiquetado de texto, resumen extractivo o extracción de entidades en pipelines por lotes donde el throughput prima sobre la calidad máxima.
- Generación de respuestas en sistemas de FAQ: para preguntas frecuentes acotadas, el modelo de 1B puede dar respuestas coherentes con contexto corto, y el bajo peso permite servirlo en contenedores pequeños.
- Filtrado y preprocesado de datos: usar el modelo como generador de borradores o etiquetador en un pipeline de curación de datasets, donde la velocidad y el coste por token importan más que la precisión fina.
- Educación y demos: para talleres o tutoriales sobre cuantización y despliegue de LLM, este checkpoint sirve como ejemplo práctico de compresión agresiva y de sus compromisos (perplejidad, KL, formato propietario).
- Evaluación comparativa de técnicas de cuantización: investigadores pueden usar este checkpoint como referencia LAMQ frente a GGUF Q4_K_M o AWQ en el mismo modelo base, midiendo perplejidad y KL en sus propios conjuntos.

## Benchmarks y rendimiento

La model card solo publica métricas de compresión y reconstrucción, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Metrica | Resultado |
|---|---|
| Pesos originales BF16 | 2,302 GiB |
| Pesos LAMQ | 0,567 GiB |
| Compresion | 4,06x |
| Bits efectivos por peso | 3,941 |
| Perplejidad held-out (BF16 → LAMQ) | 54,5122 → 58,3534 (+7,0%) |
| KL de siguiente token vs. BF16 | 0,15415 nats/token |
| RMSE medio de reconstruccion de matrices | 0,07966 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB solo para pesos; hay que sumar caché KV y overhead del runtime. Con contexto corto (2K-4K tokens) cabría en torno a 1-1,5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para contexto corto; RTX 3050, RTX 4060, GTX 1660, Apple Silicon (M1 en adelante) o iGPU con memoria compartida suficiente.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs dedicadas de los últimos 8 años, siempre que el runtime LAMQ esté disponible para la plataforma.
- Opciones de despliegue: exclusivamente runtimes compatibles con LookAtMyQuant (repositorio `ShinMegamiBoson/lookatmyquant` en GitHub). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de redactar esta ficha, ya que el formato es propietario.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 1B en 4 bits, se espera un throughput alto en GPUs modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-quanted (esta ficha) | 1,24B | No disponible (base: 128K) | LAMQ, 3,941 bpw, 0,567 GiB | Llama 3.2 Community License | Hub de HF, runtime propietario |
| meta-llama/Llama-3.2-1B-Instruct (BF16) | 1,24B | 128K | safetensors BF16, 2,302 GiB | Llama 3.2 Community License | Hub de HF, ecosistema estándar |
| Llama-3.2-1B-Instruct GGUF Q4_K_M (comunidad) | 1,24B | 128K | GGUF, ~4,5 bpw, ~0,8 GiB | Llama 3.2 Community License | Hub de HF, llama.cpp/Ollama |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | safetensors, GGUF, AWQ | Apache 2.0 | Hub de HF, ecosistema amplio |

La comparativa muestra que esta cuantización ocupa menos espacio que un GGUF Q4_K_M típico (0,567 GiB frente a ~0,8 GiB) y que el BF16 original, pero a cambio exige un runtime no estándar y no ofrece evaluación funcional. Frente a Qwen2.5-1.5B-Instruct, la licencia Llama 3.2 es más restrictiva que Apache 2.0 y el tamaño es menor, lo que se traduce en menor capacidad de razonamiento.

## Limitaciones y advertencias

- Pérdida de calidad medible: +7,0% de perplejidad en held-out y KL de 0,15415 nats/token frente a BF16; en tareas sensibles a la coherencia fina (código, matemáticas) el deterioro puede ser mayor que el que sugiere la perplejidad.
- Formato propietario: requiere un runtime LAMQ específico; no funciona con llama.cpp, vLLM, Ollama, TGI ni Transformers estándar, lo que limita la portabilidad y la integración en producción.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial (cláusulas de escala y atribución) y política de uso aceptable propia; no es una licencia permisiva tipo Apache o MIT.
- Idiomas: la model card declara solo inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Tamaño: 1B parámetros implica capacidad limitada de razonamiento multi-paso, matemáticas complejas y contextos largos, incluso en el modelo base.
- Alucinación: esperable en un modelo de esta escala, agravada por la cuantización agresiva; no apto para dominios de alta precisión sin verificación humana.
- Tool calling: el modelo base lo soporta, pero esta cuantización no lo verifica; debe probarse antes de usarlo en agentes.
- Sesgos: heredados del corpus de entrenamiento de Llama 3.2; no se documentan evaluaciones de sesgo específicas para esta versión cuantizada.
- Fecha de creación del repo (2026-12-11) y ecosistema LAMQ muy reciente: la madurez y el soporte del runtime son inciertos; conviene validar estabilidad antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Llama-3.2-1B-Instruct-quanted
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Runtime LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
- JE Horizon (sitio del autor): https://jehorizon.com/
- Papers de JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Colección de Hugging Face de JE Horizon: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Discord de JE Horizon: https://discord.gg/PtuHZDv5ju
