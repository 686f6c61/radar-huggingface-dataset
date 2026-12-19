# zwfiles/tinychaucer-assistant-1.5b

## Resumen

TinyChaucer Assistant 1.5B es un modelo de chat derivado de Qwen/Qwen2.5-1.5B, desarrollado por el usuario zwfiles, que responde en prosa en inglés medio de finales del siglo XIV, en el estilo de la prosa de Chaucer y de *The Forme of Cury*. Acepta preguntas tanto en inglés moderno como en inglés medio y contesta como un clérigo hacia 1390. Es un modelo didáctico pensado para ilustrar un pipeline completo de adaptación de un modelo base pequeno.

El pipeline seguido fue: Qwen2.5-1.5B → preentrenamiento continuado → ajuste supervisado (SFT) → ajuste por preferencias (DPO) → fusión de adaptadores → cuantización GGUF Q4_K_M. Todo el proceso se ejecutó en una única GPU Google Colab L4 en aproximadamente 35 minutos. El modelo tiene 1.5B parámetros, hereda la arquitectura Qwen2 y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF.

Su relevancia radica en que sirve como referencia reproducible de un flujo QLoRA de tres etapas sobre un modelo base de 1.5B, con métricas publicadas en datos retenidos y con una advertencia explícita: el modelo aprende el estilo, no los hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.5B (modelo base Qwen/Qwen2.5-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B; no se indica en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB); safetensors en 16 bits |
| Idiomas soportados | enm (inglés medio), en (inglés moderno) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B, un transformer decoder-only de 1.5B parámetros. Sobre esa base se aplicó QLoRA en las tres etapas (base cuantizada en 4 bits NF4, LoRA con r=16, alpha=32, dropout 0.05 sobre todas las proyecciones de atención y MLP: 18.5M parámetros entrenables, un 1.2% del total).

Las etapas fueron las siguientes. Primero, preentrenamiento continuado con 5.394 pasajes de unos 1.500 caracteres procedentes de 11 volúmenes de Project Gutenberg en inglés medio (Chaucer, Gower, Langland, *Sir Gawain*, Malory, *The Forme of Cury*), en secuencias empaquetadas de 512 tokens, learning rate 1e-4 coseno, batch 16, una época (25 minutos en L4). Segundo, SFT con 945 pares de pregunta-respuesta sintéticos (mitad formulados en inglés moderno), plantilla ChatML de Qwen, pérdida solo sobre la respuesta, learning rate 2e-4, dos épocas (4 minutos). Tercero, DPO con 337 pares que enfrentan la respuesta en inglés medio frente a una moderna o pseudo-arcaica, beta 0.1, learning rate 2e-5, pérdida sigmoide más una pérdida SFT de igual peso sobre la respuesta elegida (RPO), una época, referencia = modelo SFT (2 minutos).

Tras el entrenamiento, el adaptador DPO se fusionó en la base de 16 bits en CPU y se convirtió a GGUF con llama.cpp (`convert_hf_to_gguf.py` y `llama-quantize ... Q4_K_M`). El modelo final se distribuye con plantilla ChatML integrada y un system prompt por defecto: "Thou art a wise clerk of fourteenth-century Engelond. Answere alle questiouns in trewe Middel Englissh prose."

## Capacidades

- Generación de texto conversacional en inglés medio de finales del siglo XIV, con vocabulario y ortografía plausibles de la época.
- Comprensión de preguntas en inglés moderno y en inglés medio; responde siempre en inglés medio.
- Estilo inspirado en la prosa de Chaucer y en *The Forme of Cury*.
- Respuestas que terminan por sí solas (97% de las respuestas en datos retenidos terminan en 160 tokens o menos).
- Plantilla de chat ChatML; parada en `<|im_end|>` o `<|endoftext|>`.
- No dispone de modo de razonamiento ni de etiquetas think: la model card indica explícitamente que el modelo no puede "pensar".
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Recreación histórica y divulgación: el modelo permite generar respuestas en estilo de clérigo del siglo XIV para talleres, museos o materiales educativos sobre literatura medieval, siempre que se presente como voz de época y no como fuente histórica.
- Docencia sobre pipelines de ajuste: sirve como ejemplo reproducible de un flujo completo de QLoRA (preentrenamiento continuado, SFT y DPO) ejecutable en una GPU L4 en unos 35 minutos, útil para cursos y tutoriales de ajuste de modelos.
- Prototipado de chatbots con registro lingüístico específico: permite experimentar con personajes o asistentes que mantienen una voz arcaica consistente, con 0% de respuestas que contienen palabras modernas en los datos retenidos.
- Generación de texto de ambientación para juegos de rol o narrativa interactiva: el modelo produce prosa arcaica coherente en estilo, adecuada para diálogos de personajes o descripciones de escenario.
- Investigación sobre estilización lingüística: permite estudiar cómo el SFT y el DPO modifican la distribución de marcadores léxicos (de 0.09 en la base a 0.42 tras DPO) y el comportamiento de parada del modelo.
- Evaluación de cuantización en modelos pequenos: la versión GGUF Q4_K_M (986 MB) permite comparar calidad y latencia de la versión cuantizada frente a la de 16 bits en entornos con recursos limitados.
- Demostración de despliegue local: se ejecuta con Ollama (`ollama run zwfiles/tinychaucer-assistant`) o llama.cpp, lo que facilita demostraciones en portátiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica métricas propias sobre 67 preguntas retenidas y 166 pasajes de inglés medio retenidos:

| Metrica | base | + CPT | + SFT | + DPO |
|---|---|---|---|---|
| Perplejidad en pasajes de inglés medio retenidos | 43.1 | 25.3 | 52.1 | 59.0 |
| Proporción de palabras de respuesta que son marcadores de inglés medio | 0.09 | 0.14 | 0.36 | 0.42 |
| Respuestas que contienen alguna palabra moderna | 15% | 1.5% | 0% | 0% |
| Respuestas que terminan por sí solas (≤160 tokens) | 27% | 34% | 100% | 97% |
| Prefiere la respuesta en inglés medio frente a la moderna (log-prob) | 4% | 27% | 100% | 100% |
| Prefiere la respuesta en inglés medio frente a la pseudo-arcaica | 58% | 90% | 100% | 100% |

La precisión de recompensa DPO en datos retenidos fue del 100% (margen 5.9). Las respuestas de referencia del dataset puntúan 0.40 en marcadores de inglés medio, por lo que el modelo final (0.42) está al nivel de sus datos de entrenamiento. La subida de perplejidad tras SFT se debe a que el modelo pasa a esperar un turno de chat en lugar de texto corrido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia, la cuantización Q4_K_M ocupa 986 MB en disco; la versión en 16 bits de un modelo de 1.5B requiere aproximadamente 3-4 GB de VRAM, aunque este dato no figura en la ficha.
- GPU recomendadas: la información disponible solo documenta el entrenamiento en una Google Colab L4. No se indican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM para la versión Q4_K_M; no se detallan modelos concretos en la ficha.
- Opciones de despliegue: Ollama (`ollama run zwfiles/tinychaucer-assistant`), llama.cpp (con `tinychaucer-assistant-1.5b-Q4_K_M.gguf`, plantilla ChatML integrada), transformers (4.57 o 5.x) y text-generation-inference (según los tags del repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyChaucer Assistant 1.5B | 1.5B | no disponible | Métricas propias en datos retenidos (ver tabla anterior); sin benchmarks estándar | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-1.5B (base) | 1.5B | no disponible en esta ficha | Sin datos en la información disponible | Apache 2.0 | Hugging Face |
| zwfiles/tinychaucer-15m | 15M | no disponible | Sin datos en la información disponible | no disponible | Hugging Face |

El modelo base Qwen2.5-1.5B, sin ajuste de chat, tiende a derivar hacia inglés moderno o chino ante preguntas en inglés medio y no se detiene, según la model card. El modelo hermano tinychaucer-15m se entrenó desde cero en lugar de adaptar un modelo existente.

## Limitaciones y advertencias

- Inventa hechos: la model card advierte explícitamente que aprende el estilo pero no los hechos. Remedios, fechas, días de santos y consejos agrícolas suelen ser inventados. No debe usarse como fuente histórica ni seguir sus remedios.
- Ortografía: la grafía es una mezcla plausible, no la de ningún manuscrito concreto.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: alto en contenido factual; el propio autor lo advierte.
- Limitaciones de contexto e idioma: solo enm y en; la longitud de contexto no está documentada en la ficha. El modelo no dispone de modo de razonamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Qwen2.5-1.5B.
- Caveat de producción: el modelo está concebido como material didáctico; no se documentan pruebas de robustez, seguridad ni evaluación en producción. En la versión base de Qwen2.5-1.5B el token `<|im_end|>` no estaba entrenado (norm 0.41 frente a una media de 1.0), lo que provocaba que el modelo no dejara de generar; el ajuste de chat corrige este comportamiento (97-100% de respuestas que terminan solas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zwfiles/tinychaucer-assistant-1.5b
- Modelo hermano: https://huggingface.co/zwfiles/tinychaucer-15m
- Dataset de Q&A sintético: https://huggingface.co/datasets/zwfiles/middle-english-qa-synthetic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Tutorial para principiantes: tutorial/README.md (en el repositorio del modelo)
- Notebook de entrenamiento: notebook/tinychaucer_assistant.ipynb (en el repositorio del modelo)
- Notebook ejecutado: notebook/tinychaucer_assistant_executed.ipynb (en el repositorio del modelo)
