# ResonateIntegrated/InDEXt-135M

## Resumen

InDEXt-135M es un modelo de lenguaje conversacional de muy pequeño tamano entrenado desde cero por ResonateIntegrated (la model card lo atribuye a Index Design). Con 74.604.160 parametros reales en los pesos (el nombre del repo indica 135M), resuelve el problema de disponer de un asistente conversacional en ingles capaz de ejecutarse en una CPU convencional sin GPU, algo relevante para entornos con recursos muy limitados, prototipado rapido o despliegue en el borde.

El modelo emplea la arquitectura `arcee` implementada en Transformers, con 12 capas, dimension oculta de 640 y un contexto de tan solo 1.024 tokens. Se ha entrenado en cuatro fases (pretraining de ~850M de tokens, mid-training de 140M, fine-tuning de chat de 10M y una fase final de 60M centrada en dialogos, aritmetica y logica simple).

Su relevancia actual es limitada pero concreta: demuestra que un modelo de menos de 80M de parametros puede mantener conversaciones basicas y resolver sumas y restas pequenas con un modo de razonamiento explicito (etiquetas think), todo bajo licencia Apache 2.0 y con pesos en safetensors compatibles con el ecosistema Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `arcee` (Transformers), transformer decoder-only |
| Parametros totales | 74.604.160 (metadatos del Hub); el nombre del repo indica 135M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa float32 en el ejemplo) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura recogidos en la model card:

| Parametro | Valor |
|---|---|
| Capas / tamano oculto | 12 / 640 |
| Cabezas de atencion | 10 (5 de key/value) |
| MLP | 2.560, activacion ReLU² |
| Normalizacion / posiciones | RMSNorm, RoPE (base 10.000) |
| Vocabulario | 32.064 tokens |
| Embeddings | atados (tied) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de tipo `arcee`, con 12 capas, dimension oculta de 640, 10 cabezas de atencion con 5 cabezas de key/value (atencion con GQA ligero), MLP de 2.560 unidades con activacion ReLU², RMSNorm y embeddings posicionales rotatorios RoPE con base 10.000. Los embeddings de entrada y salida estan atados, y el vocabulario es de 32.064 tokens. La ventana de contexto es de 1.024 tokens.

El entrenamiento se realizo desde cero en cuatro fases segun la model card: pretraining con aproximadamente 850M de tokens procedentes de FineWeb, Cosmopedia, Wikipedia y relatos; mid-training con 140M de tokens de texto y dialogos; fine-tuning de chat con 10M de tokens; y una fase final de 60M de tokens centrada en dialogos, aritmetica y logica simple. Los conjuntos de datos de chat declarados en el Hub son `HuggingFaceTB/everyday-conversations-llama3.1-2k` y `HuggingFaceTB/smol-smoltalk`. No se menciona el uso de RLHF ni DPO.

El modelo incorpora un modo de razonamiento opcional mediante etiquetas think: con `enable_thinking=False` se anaden etiquetas think vacias tras la cabecera del asistente para que responda directamente; con el razonamiento activado, el modelo emite su cadena de pensamiento entre etiquetas think antes de la respuesta. El formato de chat usa `<|im_start|>` y `<|im_end|>` con un espacio inicial obligatorio en el texto del mensaje y sin token BOS.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas breves y directas.
- Aritmetica basica: sumas y restas de numeros pequenos, tablas de multiplicar y de dividir aprendidas por patrones; comete errores.
- Modo de razonamiento explicito mediante etiquetas think, entrenado solo en matematicas y logica simple.
- Resolucion de problemas verbales sencillos de aritmetica (por ejemplo, "Tom tiene 3 manzanas y compra 4 mas").
- Conversacion multi-turno limitada por la ventana de 1.024 tokens.
- Formato de chat con plantilla (`apply_chat_template`) y soporte de `enable_thinking`.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de vision, audio ni agentes multi-paso documentadas.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Asistente conversacional en CPU para prototipos: con 74,6M de parametros y pesos ligeros se puede ejecutar en un portatil sin GPU para validar plantillas de chat y flujos de integracion con Transformers antes de escalar a un modelo mayor.
- Ensenanza y divulgacion de LLMs: al estar entrenado desde cero y publicar el desglose de tokens por fase, sirve como ejemplo didactico reproducible de un pipeline completo de pretraining, mid-training y fine-tuning conversacional.
- Calculadora conversacional sencilla: el modo de razonamiento con etiquetas think permite resolver sumas, restas y problemas verbales basicos en ingles, adecuado para demostraciones interactivas.
- Chatbot de borde o embebido: su huella de memoria reducida y su licencia Apache 2.0 permiten incrustarlo en aplicaciones locales con requisitos estrictos de recursos.
- Generacion de respuestas cortas en ingles para juegos o simulaciones: el contexto de 1.024 tokens y la baja latencia en CPU encajan en dialogos breves de NPC.
- Evaluacion comparativa de modelos pequenos: util como linea base de referencia para experimentos academicos sobre modelos de menos de 100M de parametros.
- Pruebas de cuantizacion y despliegue ligero: como el repo ocupa 0,1 GB, es adecuado para experimentar con formatos de pesos y motores de inferencia en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla cualitativa con cuatro ejemplos de respuestas reales de la ejecucion final de entrenamiento (presentacion del asistente, consejo sobre el sueno y dos problemas aritmeticos) y advierte de que "muchas otras preguntas obtienen peores respuestas".

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (74,6M de parametros, unos 300 MB de pesos mas estados de atencion para 1.024 tokens). Al ser tan pequeno, puede ejecutarse directamente en RAM de CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aportaria aceleracion, pero el beneficio practico es marginal por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU. El propio ejemplo de la model card emplea `dtype=torch.float32`.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `AutoTokenizer` (metodo documentado), el script `inference.py` incluido para chat en terminal, y el tag `endpoints_compatible` del Hub. No se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, aunque la naturaleza del modelo permitiria conversiones a otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| InDEXt-135M (este modelo) | 74,6M | 1.024 | en | Apache 2.0 | Sin benchmarks; ejemplos cualitativos en la model card |
| SmolLM2-135M | 135M (dato externo) | no disponible en la informacion proporcionada | en | no disponible | no disponible |
| Qwen2.5-0.5B | 0,5B (dato externo) | no disponible en la informacion proporcionada | multi | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para contrastar el rendimiento de InDEXt-135M con alternativas de la misma categoria. La comparativa anterior es solo de escala y disponibilidad; los datos de los modelos externos no forman parte de la informacion aportada.

## Limitaciones y advertencias

- Alucinacion: la model card advierte explicitamente de que el modelo "a menudo inventa hechos" y no debe usarse como fuente de informacion.
- Aritmetica fragil: la aritmetica se aprende por patrones (sumas y restas pequenas, tablas de multiplicar y dividir) y comete errores.
- Razonamiento limitado: el modo de razonamiento solo se entreno en matematicas y logica simple; en otras preguntas suele producir contenido sin sentido.
- Idioma: solo ingles, segun la model card.
- Contexto muy corto: 1.024 tokens, lo que restringe conversaciones multi-turno y tareas con documentos largos.
- Tamano: con 74,6M de parametros, la capacidad de conocimiento general es minima; no es apto para tareas de conocimiento factual, resumen de textos largos o generacion de codigo compleja.
- Nomenclatura confusa: el repo se llama InDEXt-135M pero los metadatos del Hub indican 74.604.160 parametros, y la model card titula "Indext-75M"; conviene verificar el tamano real antes de planificar recursos.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas descritas desaconsejan su empleo en produccion para tareas criticas sin validacion adicional.
- Advertencia general de la model card: los ejemplos mostrados provienen de un conjunto de prueba corto y muchas otras preguntas obtienen respuestas peores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ResonateIntegrated/InDEXt-135M
- Datasets citados en el Hub: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k y https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- No se han encontrado en la informacion proporcionada paper, blog, repositorio de codigo ni demo adicionales.
