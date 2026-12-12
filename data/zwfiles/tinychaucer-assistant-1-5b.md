# zwfiles/tinychaucer-assistant-1.5b

## Resumen

TinyChaucer Assistant 1.5B es un modelo de chat derivado de Qwen/Qwen2.5-1.5B, desarrollado por el usuario zwfiles, cuyo objetivo es responder en prosa en inglés medio tardío del siglo XIV, imitando el estilo de Chaucer y de *The Forme of Cury*. Se trata de un modelo didáctico concebido para demostrar un pipeline completo de adaptación (pretraining continuado, SFT y DPO) ejecutable en una sola GPU L4 de Google Colab en unos 35 minutos. El modelo está afinado para responder tanto a preguntas en inglés moderno como en inglés medio, adoptando la voz de un clérigo de hacia 1390.

Arquitectura transformer decoder-only heredada de Qwen2.5-1.5B, con 1.543.714.304 parámetros totales y licencia Apache 2.0. El ajuste se realizó mediante QLoRA en 4 bits NF4 con LoRA de rango 16 sobre todas las proyecciones de atención y MLP (18,5 millones de parámetros entrenables, el 1,2 % del total). El resultado se distribuye tanto en safetensors como en GGUF Q4_K_M (986 MB) para su uso en Ollama y llama.cpp.

Su relevancia es fundamentalmente metodológica y de nicho: documenta con métricas concretas el efecto de cada etapa de entrenamiento sobre el estilo aprendido, y advierte explícitamente de que el modelo inventa hechos. No es una herramienta de producción para conocimiento histórico, sino una demostración reproducible de adaptación de dominio estilístico sobre un modelo base pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos con embeddings atados |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B) |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB); entrenamiento QLoRA 4-bit NF4; pesos base en 16 bits |
| Idiomas soportados | enm (inglés medio), en (inglés moderno) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only con embeddings atados entre la capa de entrada y la cabeza de salida. La adaptación se realizó en tres etapas, todas con QLoRA (base cuantizada en 4 bits NF4, LoRA r=16, alpha=32, dropout 0,05, aplicado a todas las proyecciones de atención y MLP). La primera etapa fue un pretraining continuado sobre 5.394 pasajes de unos 1.500 caracteres extraídos de 11 volúmenes de Project Gutenberg en inglés medio (Chaucer, Gower, Langland, *Sir Gawain*, Malory, *The Forme of Cury*), empaquetados en secuencias de 512 tokens, con lr 1e-4 coseno, batch 16 y una época (25 minutos en L4). La segunda etapa fue un SFT sobre 945 pares pregunta-respuesta sintéticos, la mitad formulados en inglés moderno, con plantilla ChatML de Qwen, pérdida solo sobre la respuesta, lr 2e-4 y 2 épocas (4 minutos). La tercera fue un DPO sobre 337 pares (respuesta en inglés medio frente a respuesta en inglés moderno o pseudoarcaica), con beta 0,1, lr 2e-5, pérdida sigmoide más una pérdida SFT de igual peso sobre la respuesta elegida (RPO), una época y el modelo SFT como referencia (2 minutos).

La innovación técnica documentada más relevante es la corrección del token de fin de turno: el modelo base Qwen2.5-1.5B tiene el embedding de `<|im_end|>` sin entrenar (norma 0,41 frente a una media de 1,02) y, al estar atados los embeddings, asignaba una probabilidad de aproximadamente 0,0003 a dicho token tras una respuesta completa, incluso después del SFT. Copiar la fila de `<|endoftext|>` en la fila de `<|im_end|>` antes del entrenamiento y de nuevo antes del merge resolvió el problema, pasando del 0 % al 100 % de respuestas que terminan por sí solas. El adaptador DPO se fusionó en la base de 16 bits en CPU y se convirtió a GGUF con `convert_hf_to_gguf.py` y `llama-quantize ... Q4_K_M`.

## Capacidades

- Generación de texto conversacional en prosa en inglés medio del siglo XIV, con vocabulario y ortografía plausibles de la época.
- Comprensión de preguntas formuladas en inglés moderno y en inglés medio, respondiendo en inglés medio en ambos casos.
- Estilo aprendido a partir de un corpus real (Chaucer, Gower, Langland, *Sir Gawain*, Malory, *The Forme of Cury*).
- Plantilla de chat ChatML integrada en el GGUF, con parada en `<|im_end|>` y `<|endoftext|>`.
- Prompt de sistema por defecto entrenado: "Thou art a wise clerk of fourteenth-century Engelond. Answere alle questiouns in trewe Middel Englissh prose."
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (etiquetas think) según la información disponible.
- Capacidad multilingüe limitada a inglés medio e inglés moderno; el modelo base sin ajuste tendía a derivar hacia inglés moderno o chino.

## Casos de uso

- Demostración educativa de pipelines de adaptación: el modelo sirve como ejemplo reproducible de pretraining continuado, SFT y DPO sobre una GPU L4 en 35 minutos, con notebooks ejecutados incluidos en el repositorio.
- Generación de texto creativo de ambientación medieval: útil para redactar diálogos, cartas o pasajes narrativos en estilo del siglo XIV para juegos de rol, ficción histórica o experiencias inmersivas, aceptando la incorrección factual como parte del registro.
- Recreación histórica y divulgación: puede emplearse como voz de personaje en visitas teatralizadas o materiales museísticos, siempre que el contenido factual se valide por separado.
- Investigación sobre estilo y registro lingüístico: permite estudiar cómo el ajuste fino modifica marcadores léxicos del inglés medio (la proporción de marcadores sube de 0,09 en la base a 0,42 tras DPO) y analizar el trade-off entre perplejidad y estilo.
- Experimentación con QLoRA y DPO en entornos de recursos limitados: el repositorio documenta configuraciones concretas (r=16, alpha=32, beta=0,1, lr 2e-5) reutilizables para adaptar otros modelos pequeños a dominios estilísticos.
- Prototipado de asistentes de nicho con llama.cpp u Ollama: el GGUF Q4_K_M de 986 MB cabe en hardware modesto y permite desplegar un chatbot temático sin infraestructura GPU dedicada.
- Generación de datos sintéticos de estilo: puede producir pares pregunta-respuesta en inglés medio para ampliar corpus de entrenamiento, con revisión humana obligatoria por su tendencia a inventar.

## Benchmarks y rendimiento

Resultados sobre 67 preguntas retenidas (nunca vistas en entrenamiento) y 166 pasajes de inglés medio retenidos, según la model card:

| Métrica | base | + CPT | + SFT | + DPO |
|---|---|---|---|---|
| Perplejidad en pasajes de inglés medio retenidos | 43,1 | 25,3 | 52,1 | 59,0 |
| Proporción de palabras de respuesta que son marcadores de inglés medio | 0,09 | 0,14 | 0,36 | 0,42 |
| Respuestas que contienen alguna palabra moderna | 15 % | 1,5 % | 0 % | 0 % |
| Respuestas que terminan por sí solas (≤160 tokens) | 27 % | 34 % | 100 % | 97 % |
| Prefiere la respuesta en inglés medio frente a la moderna (log-prob) | 4 % | 27 % | 100 % | 100 % |
| Prefiere la respuesta en inglés medio frente a la pseudoarcaica | 58 % | 90 % | 100 % | 100 % |

Las respuestas de referencia del dataset obtienen 0,40 en proporción de marcadores, por lo que el modelo final queda al nivel de sus datos de entrenamiento. La precisión de recompensa del DPO en datos retenidos fue del 100 % (margen 5,9). El aumento de perplejidad tras el SFT se atribuye a que el modelo pasa a esperar un turno de chat en lugar de texto corrido. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 3-4 GB para los pesos (1,54 mil millones de parámetros) más overhead de activaciones y caché KV.
- VRAM estimada en GGUF Q4_K_M: en torno a 1-2 GB, dado que el archivo pesa 986 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantización Q4_K_M (RTX 3060, RTX 4060, RTX 4090); para 16 bits, 8 GB o más. El entrenamiento se validó en una NVIDIA L4 de Google Colab.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más usando Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run zwfiles/tinychaucer-assistant`), llama.cpp con el archivo `tinychaucer-assistant-1.5b-Q4_K_M.gguf`, transformers 4.57 o 5.x con `dtype="auto"`, y text-generation-inference (etiqueta `text-generation-inference` en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo de las tres etapas requirió unos 31 minutos en una L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyChaucer Assistant 1.5B | 1,54 B | no disponible | Chat en inglés medio (QLoRA + SFT + DPO sobre Qwen2.5-1.5B) | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-1.5B (base) | 1,54 B | no disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| zwfiles/tinychaucer-15m | 15 M (aproximado, según nombre) | no disponible | Pretraining desde cero en inglés medio | no disponible | Hugging Face |

La comparación con modelos de la misma categoría (asistentes estilísticos de dominio) no está disponible en la información proporcionada. Frente a su base Qwen2.5-1.5B, la diferencia principal es el registro estilístico: el modelo ajustado elimina las respuestas en inglés moderno (0 % de respuestas con palabras modernas tras el SFT) y termina correctamente el 97-100 % de las respuestas, mientras que la base derivaba a inglés moderno o chino y no se detenía.

## Limitaciones y advertencias

- Alucinación factual sistemática: la model card advierte explícitamente de que el estilo está aprendido pero los hechos no. Remedios, fechas, días de santos y consejos agrícolas suelen ser inventados. No debe usarse como fuente histórica ni seguirse ninguno de sus remedios.
- Ortografía híbrida: la grafía es una mezcla plausible, no la de un manuscrito concreto, por lo que no es válida para edición filológica.
- Sesgos de dominio: el corpus de entrenamiento son 11 volúmenes de literatura y recetarios del siglo XIV, lo que limita la cobertura temática y reproduce la visión del mundo de esas fuentes.
- Limitación de idioma: solo inglés medio e inglés moderno; no soporta castellano ni otras lenguas.
- Contexto: la longitud de contexto no se especifica en la información disponible; conviene asumir la del modelo base y probar antes de usos con prompts largos.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede ser factualmente falso y su uso en producción requiere validación humana y avisos claros al usuario.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso, lo que descarta su uso en pipelines automatizados que requieran llamadas a funciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- En producción, la temperatura y la penalización por repetición deben ajustarse (la model card usa decodificación greedy y `repetition_penalty=1.1`); valores por defecto pueden degradar la calidad del texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zwfiles/tinychaucer-assistant-1.5b
- Modelo hermano (pretraining desde cero): https://huggingface.co/zwfiles/tinychaucer-15m
- Dataset de Q&A sintéticos: https://huggingface.co/datasets/zwfiles/middle-english-qa-synthetic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Notebook del pipeline: `notebook/tinychaucer_assistant.ipynb` (en el repositorio del modelo)
- Notebook ejecutado: `notebook/tinychaucer_assistant_executed.ipynb` (en el repositorio del modelo)
- Resultados por etapa: `results/stages.png` (en el repositorio del modelo)
- GGUF Q4_K_M: `tinychaucer-assistant-1.5b-Q4_K_M.gguf` (en el repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
