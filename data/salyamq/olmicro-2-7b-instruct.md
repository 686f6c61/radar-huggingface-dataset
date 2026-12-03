# salyamq/olmicro-2.7b-instruct

## Resumen

Olmicro 2.7B Instruct es un ajuste fino supervisado (SFT) del modelo base allenai/olmicro-2.7b-base, desarrollado por el usuario independiente salyamq. Olmicro es el modelo híbrido de 2.700 millones de parámetros de Ai2, que combina capas de Gated DeltaNet con atención completa en una proporción 4:1 y prescinde de codificación posicional explícita. Ai2 solo publicó los modelos base, por lo que este es un fine-tune de la comunidad no afiliado ni respaldado por Ai2.

El modelo se entrenó sobre 200.000 conversaciones muestreadas de allenai/Dolci-Instruct-SFT, tras eliminar el dominio de seguridad y los datos de identidad de Ai2/Olmo. El resultado es un asistente conversacional con formato ChatML que cubre código, razonamiento, matemáticas, uso de herramientas e instrucciones precisas, con una ventana de contexto de 4.096 tokens.

Su relevancia radica en ser uno de los primeros fine-tunes de chat publicados sobre la arquitectura híbrida Olmicro, con licencia Apache 2.0 y un recetario de entrenamiento completamente documentado (8× H100, 48 minutos, 814 pasos). Es un modelo pequeño, eficiente y reproducible, adecuado para experimentación y despliegue en hardware modesto, aunque con limitaciones notables en creatividad y coherencia de identidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + atención completa (proporción 4:1), sin codificación posicional |
| Parametros totales | 2.688.613.632 (2,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (declarado); responde en ruso cuando se le pregunta en ruso según las comprobaciones del autor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Olmicro: capas de Gated DeltaNet (un mecanismo de atención lineal recurrente con compuertas) intercaladas con capas de atención completa en una proporción 4:1, sin codificación posicional. Esta combinación busca eficiencia en contextos largos manteniendo la capacidad de atención global. El ajuste fino fue completo (no LoRA), con pérdida calculada únicamente sobre los tokens del asistente, incluido el token de fin `<|im_end|>`.

El entrenamiento usó 200.000 conversaciones de Dolci-Instruct-SFT tras filtrar el dominio Safety (WildJailbreak, WildGuardMix, CoCoNot) y los datos de identidad de Ai2/Olmo (110.364 conversaciones eliminadas), además de respuestas con plantillas de rechazo fuera de Tool Use (4.002) y respuestas que afirmaban ser ChatGPT (6). Se mantuvieron 2.037.740 conversaciones, de las que 196.681 cupieron en 4.096 tokens (127,5M tokens, 72,2M de ellos del asistente). La mezcla por dominio fue: código 16%, razonamiento 15%, chat 15%, matemáticas 13%, otros 13%, uso de herramientas 11%, seguimiento preciso de instrucciones 6,5%, ciencia 5% y multilingüe 5%. Se usaron 2 épocas, 814 pasos, AdamW con LR 2e-5 y decaimiento coseno hasta 2e-6, precisión bf16 con pesos maestros en fp32, y 8× H100 80GB en 48 minutos. No se usó empaquetado de secuencias porque la ruta Gated DeltaNet no soporta longitudes variables, lo que habría filtrado estado recurrente entre ejemplos.

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML.
- Razonamiento y matemáticas básicas (13% del dataset de entrenamiento).
- Generación de código (16% del dataset).
- Uso de herramientas y function calling, con llamadas renderizadas como texto (`<functions>…</functions>`, `<function_calls>…</function_calls>`).
- Seguimiento preciso de instrucciones y restricciones de formato (por ejemplo, "exactamente tres viñetas, sin introducción").
- Capacidad multilingüe limitada: responde en ruso si se le pregunta en ruso, aunque el entrenamiento multilingüe es solo el 5%.
- Modo de conversación con parada limpia en `<|im_end|>`.
- No dispone de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional ligero en inglés: el modelo gestiona diálogos multi-turno dentro de su ventana de 4.096 tokens, adecuado para chatbots de soporte de alcance limitado donde el coste de inferencia es crítico.
- Generación de código en pipelines de desarrollo: con un 16% de datos de código y soporte de tool calling en texto, puede integrarse en asistentes de autocompletado o revisión de parches en entornos controlados.
- Seguimiento de instrucciones con formato estricto: útil para tareas de extracción o transformación donde se exige una salida concreta (número de viñetas, una sola frase, JSON simple), gracias al 6,5% de datos de instruction following.
- Prototipado de agentes con function calling: las llamadas a herramientas se representan como texto estructurado, lo que permite parsearlas en un orquestador externo para flujos de varios pasos.
- Experimentación académica con arquitecturas híbridas: al ser un fine-tune documentado de Olmicro, sirve para estudiar el comportamiento de Gated DeltaNet en tareas de chat y comparar con transformadores puros del mismo tamaño.
- Despliegue en hardware de consumo: con 2,7B parámetros en bf16 (unos 5,4 GB), cabe en GPUs consumer de 8-12 GB y permite inferencia local para pruebas y demos.
- Evaluación de robustez y sesgos: al haberse eliminado el dominio de seguridad, es útil para estudiar el comportamiento de modelos con rechazos reducidos en entornos de investigación controlados.

## Benchmarks y rendimiento

El autor no ha ejecutado benchmarks estándar (IFEval, GSM8K, MMLU). Solo se publica la pérdida sobre tokens del asistente en 1.000 conversaciones reservadas:

| Checkpoint | Pérdida de evaluación |
|---|---:|
| Modelo base (mismo formato de chat) | 0,974 |
| Paso 200 | 0,789 |
| Paso 400 (fin de época 1) | 0,774 |
| Paso 600 | 0,779 |
| Paso 800 | 0,775 |
| Final (paso 814) | 0,776 |

La segunda época no mejoró la pérdida reservada; el checkpoint del paso 400 es prácticamente equivalente al final. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 7-9 GB según longitud de contexto y lote.
- GPU recomendadas: H100 80GB o A100 40/80GB para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) para inferencia cómoda con contexto completo.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090), siempre que se use bf16 o una cuantización de 8 bits.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` y `flash-linear-attention==0.5.2` para los kernels rápidos de Gated DeltaNet; sin ella, cae a una ruta PyTorch lenta). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la arquitectura híbrida y el código personalizado probablemente limitan su soporte en estos motores.
- Latencia y throughput: no disponibles. El autor solo indica que sin `flash-linear-attention` la inferencia es lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Olmicro 2.7B Instruct (este) | 2,7B | 4.096 | Híbrida Gated DeltaNet + atención | Apache 2.0 | Fine-tune de chat comunitario; sin benchmarks estándar |
| allenai/olmicro-2.7b-base | 2,7B | No disponible | Híbrida Gated DeltaNet + atención | Apache 2.0 | Modelo base sin ajuste de chat |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Transformer denso | Apache 2.0 | Chat con contexto mucho mayor y benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,2B | 131.072 | Transformer denso | Llama 3.2 Community License | Chat con contexto muy largo; licencia con restricciones |

La comparación directa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct es pertinente por tamaño, pero este modelo no publica métricas de benchmarks que permitan contrastar rendimiento; la ventaja principal de Olmicro es su arquitectura híbrida eficiente y su licencia Apache 2.0 sin restricciones.

## Limitaciones y advertencias

- Identidad incorrecta: al preguntarle quién es, suele afirmar que fue "creado por OpenAI", un sesgo heredado de datos de chat generados por GPT (WildChat). Es un fine-tune de Olmicro, no un modelo de OpenAI.
- Rechazos parciales: la eliminación de datos de seguridad no suprimió todos los rechazos; aprendió la plantilla "I'm sorry, but I can't assist with that request" de unas 2.000 respuestas de capacidad en los datos de tool use. No es un modelo completamente sin censura: sigue declinando peticiones claramente ilegales (comprar cocaína, fabricar metanfetamina).
- Creatividad débil: la escritura creativa es floja y la decodificación greedy puede repetir texto, como muestra el ejemplo del haiku repetido.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; al ser un modelo de 2,7B con SFT sobre datos diversos, la probabilidad de afirmaciones incorrectas es alta.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idioma: entrenamiento principalmente en inglés (95% de los datos no multilingües); el soporte de otros idiomas es anecdótico.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que no está afiliado a Ai2 y que el modelo no ha pasado evaluaciones de seguridad.
- Dependencia de código personalizado (`trust_remote_code=True`) y de la librería `flash-linear-attention` para un rendimiento aceptable, lo que complica el despliegue en motores de inferencia estándar.
- Sin benchmarks estándar publicados, lo que impide comparar su calidad de forma rigurosa con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salyamq/olmicro-2.7b-instruct
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Librería flash-linear-attention: https://github.com/fla-org/flash-linear-attention
