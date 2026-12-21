# TreyPrograms/Oscar-Thinking-v1-GGUF

## Resumen

Oscar Thinking v1 (GGUF) es la variante de razonamiento de la familia Oscar v1, publicada por TreyPrograms como fine-tune de tipo LoRA sobre el modelo base openbmb/MiniCPM5-1B (1,08B parametros, licencia Apache 2.0). El modelo se distribuye exclusivamente en formato GGUF con multiples niveles de cuantizacion, pensado para ejecutarse en llama.cpp y en entornos de consumo. Su propuesta es un modelo pequeno con modo de razonamiento explicito mediante etiquetas think y un ajuste orientado a codigo, hechos e identidad propia del asistente.

El entrenamiento se realizo con LoRA de rango 16 sobre 434 filas de datos repartidas en seis categorias (codigo, hechos, general, identidad, multimodal y razonamiento), durante 5 epocas, usando un entrenador propio en PyTorch puro ejecutado en Colab. El resultado es un modelo conversacional con formato ChatML que se presenta como la opcion intermedia de la familia Oscar, entre Oscar Flash v1 (respuestas directas) y Oscar Pro v1 / Oscar Plus v1 (razonamiento y coding mas potentes).

Su relevancia es limitada pero ilustrativa: muestra el patron de fine-tunes comunitarios de bajo coste sobre modelos de menos de 2B, con cuantizacion exhaustiva y despliegue local. No obstante, el volumen de datos de entrenamiento (434 filas) y la ausencia de benchmarks publicados aconsejan tratarlo como un experimento o demo, no como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de openbmb/MiniCPM5-1B); detalles internos del base no disponibles en la informacion proporcionada |
| Parametros totales | 1,08B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso de llama.cpp emplea `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por nivel de cuantizacion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base openbmb/MiniCPM5-1B, un transformer decoder-only de 1,08B parametros. Sobre el se aplico un fine-tune LoRA con rango 16, entrenado durante 5 epocas sobre 434 filas de datos: 180 de razonamiento, 72 de multimodal (descripciones de imagenes, tablas, diagramas y capturas), 60 de codigo, 52 de identidad, 50 de hechos y 20 de proposito general. El entrenador fue implementado a mano en PyTorch puro, sin transformers ni peft, y ejecutado en Google Colab.

El ajuste introduce un modo de razonamiento con etiquetas think pre-rellenadas en el prompt, asi como una identidad propia del asistente dentro de la familia Oscar v1. El formato de chat es ChatML. La model card indica que el modelo fue entrenado para razonar sobre imagenes descritas textualmente (observar, inferir, responder), pero se trata de un modelo puramente de texto que no procesa imagenes directamente. No se documentan detalles sobre la composicion del dataset de preentrenamiento del base, ni si hubo RLHF, DPO o tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Modo de razonamiento explicito con etiquetas think pre-rellenadas, orientado a descomponer problemas paso a paso.
- Generacion y explicacion de codigo, reforzada por las 60 filas de codigo del dataset de ajuste.
- Recuperacion de hechos y mantenimiento de una identidad de asistente definida ("Oscar Thinking v1", TreyPrograms).
- Razonamiento sobre descripciones textuales de imagenes, tablas, diagramas y capturas de pantalla (sin vision real).
- Soporte de conversacion multiturno via ChatML.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de asistentes locales en portatil o mini-PC: un modelo de 1,08B en Q4_K_M o Q6_K cabe en cualquier equipo moderno con CPU y permite probar flujos conversacionales con razonamiento visible antes de invertir en modelos mayores.
- Educacion y demostracion de fine-tuning comunitario: sirve como ejemplo reproducible de LoRA de rango 16 sobre un base pequeno, con cuantizacion completa en llama.cpp, para talleres o articulos tecnicos.
- Generacion de codigo asistida en entornos sin GPU: con `llama-cli` o `llama-server` sobre CPU, puede autocompletar fragmentos, explicar funciones o redactar scripts sencillos en un contexto de 2048 tokens.
- Analisis de capturas descritas manualmente: el modelo puede recibir una transcripcion textual de una tabla, diagrama o pantalla y razonar sobre ella, util en pipelines donde un OCR previo convierte la imagen en texto.
- Chatbot de identidad fija en demos: al estar ajustado con 52 filas de identidad, mantiene personaje y nombre de forma consistente, adecuado para prototipos de marca o pruebas de UX conversacional.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 14 variantes GGUF (desde F32 hasta Q1_0), lo que permite medir en un mismo modelo el impacto de la cuantizacion en calidad y velocidad, por ejemplo comparando Q6_K frente a Q4_K_M y Q3_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 1,08B parametros, las cuantizaciones de 4 bits rondarian aproximadamente 0,6-0,8 GB de pesos, y Q6_K alrededor de 0,9-1,0 GB, mas overhead de contexto y KV cache (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente para las cuantizaciones bajas; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o iGPU moderna con al menos 2 GB libres.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad GGUF, Ollama o LM Studio; el autor solo documenta llama.cpp con `--jinja`.
- Latencia y throughput: no disponibles. El ejemplo del autor usa `-c 2048 -t 4`, es decir, contexto de 2048 tokens y 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Oscar Thinking v1 (este) | 1,08B | no disponible (ejemplo con 2048) | Apache 2.0 | GGUF | Fine-tune LoRA de 434 filas sobre MiniCPM5-1B; sin benchmarks |
| openbmb/MiniCPM5-1B | ~1,08B | no disponible | Apache 2.0 | safetensors (base) | Modelo base del que deriva; sin el ajuste de razonamiento ni identidad Oscar |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Alternativa de referencia en el rango 1-2B con soporte amplio en llama.cpp y vLLM |
| Llama 3.2 1B Instruct | 1,23B | 128K (segun documentacion publica del modelo) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de rango similar, con licencia mas restrictiva que Apache 2.0 |

La comparativa se apoya en datos publicos de los modelos alternativos; para Oscar Thinking v1 no hay benchmarks que permitan una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Entrenamiento con solo 434 filas: riesgo alto de sobreajuste y de degradacion en dominios no cubiertos; no es un modelo para produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al base ni frente a alternativas.
- Riesgo de alucinacion elevado por el tamano (1,08B) y por el ajuste sobre datos de "hechos" muy limitados (50 filas).
- El modo de razonamiento depende de etiquetas think pre-rellenadas en el prompt; el comportamiento fuera de ese formato no esta documentado.
- No procesa imagenes: el bloque "multimodal" del dataset son descripciones textuales, no vision real.
- Longitud de contexto no especificada; el ejemplo del autor limita a 2048 tokens.
- Idiomas soportados no disponibles; probablemente dominante en ingles por el dataset, sin confirmar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (MiniCPM5-1B) tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.
- El autor advierte que las cuantizaciones Q2_0 y Q1_0 degradan la calidad ("for science").
- No se documenta soporte de tool calling ni de agentes; no asumir compatibilidad con frameworks de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Thinking-v1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
