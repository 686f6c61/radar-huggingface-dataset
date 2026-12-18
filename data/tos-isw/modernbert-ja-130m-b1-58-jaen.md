# tos-isw/modernbert-ja-130m-b1.58-jaen

## Resumen

ModernBERT-ja-130m b1.58 es un modelo encoder de tipo masked language model (fill-mask) derivado de sbintuitions/modernbert-ja-130m, en el que el autor (tos-isw) ha ternarizado todas las capas lineales del encoder a valores de 1,58 bits (−1, 0, +1 con escala) y ha realizado preentrenamiento continuado en ese formato sobre Wikipedia en japones e ingles. El objetivo es explorar la viabilidad de modelos BitNet b1.58 en arquitecturas encoder pequenas (132,5 M de parametros totales, 19 capas, hidden 512) con una ventana de contexto de 8.192 tokens.

El modelo se publica como base para fine-tuning en tareas downstream (clasificacion de secuencias, etiquetado de tokens, etc.), no como modelo listo para uso directo. Es relevante porque demuestra que la ternarizacion agresiva con distillation y SubLN permite recuperar gran parte del rendimiento del modelo original en ingles (56,1 % frente a 55,2 % del modelo full precision) aunque en japones queda 9 puntos por debajo (52,7 % frente a 61,9 %). El checkpoint es intermedio y la inferencia en PyTorch usa fake quantization, por lo que no aporta aceleracion real sin un runtime especifico de 1,58 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (transformer bidireccional, 19 capas, hidden 512) con capas lineales ternarias BitNet b1.58 y SubLN |
| Parametros totales | 132.554.240 (metadatos del Hub); 79,7 M ternarizados en 76 capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Ternaria (1,58 bits: −1, 0, +1 con escala absmean por capa); activaciones cuantizadas a 8 bits con absmax por token; pesos guardados en float32 para entrenamiento |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,5 GB; el modelo ternario empaquetado a 2 bits ocuparia unos 126 MB) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-130m y sustituye las 76 capas lineales del encoder (Wqkv, attn.Wo, mlp.Wi, mlp.Wo) por capas BitLinear ternarias con escala absmean por capa (mean|W|). Las embeddings, la cabeza MLM y las LayerNorm permanecen en alta precision. Se anaden capas SubLN antes de attn.Wo y mlp.Wo siguiendo el metodo de BitNet Distillation, y las activaciones se cuantizan a 8 bits con absmax por token. Los gradientes se propagan mediante straight-through estimator.

El entrenamiento se dividio en dos fases: la primera con 1.000 pasos (unos 66 millones de tokens) sobre Wikipedia en japones (20231101.ja, 3 ficheros), y la segunda con 1.500 pasos (unos 98 millones de tokens) sobre Wikipedia en japones e ingles (3 + 4 ficheros, 57 % ingles). Cada paso procesa 1.024 tokens × 64 secuencias = 65.536 tokens, con AdamW y learning rate 2e-4 (en la fase 2 con decaimiento coseno hasta 1/10 en 1.500 pasos). La funcion de perdida combina 0,5 × masked language modeling (30 % de mascaras) y 0,5 × KL divergence frente a la distribucion de prediccion del modelo full precision (logit distillation).

## Capacidades

- Relleno de mascaras (fill-mask) en japones e ingles con el token `<mask>`.
- Extraccion de representaciones contextuales para fine-tuning en clasificacion de secuencias y etiquetado de tokens (mediante `AutoModel`, `AutoModelForSequenceClassification` y `AutoModelForTokenClassification` con `trust_remote_code=True`).
- Fine-tuning manteniendo los pesos ternarios durante todo el entrenamiento (el repositorio incluye `finetune_example.py`).
- Ventana de contexto de 8.192 tokens, adecuada para documentos largos en tareas de clasificacion o extraccion.
- No dispone de generacion de texto autoregresiva, tool calling, capacidades de agente, vision, audio ni modo de razonamiento: es un encoder exclusivamente de masked language modeling.

## Casos de uso

- Clasificacion de documentos japoneses e ingleses: fine-tuning con `AutoModelForSequenceClassification` sobre el encoder ternario para tareas como moderacion, categorizacion de noticias o deteccion de intencion, aprovechando la ventana de 8.192 tokens para textos largos.
- Etiquetado de secuencias (NER, POS, extraccion de entidades): uso de `AutoModelForTokenClassification` con `trust_remote_code=True`; el modelo base es ligero (132,5 M de parametros) y cabe en cualquier GPU de consumo.
- Relleno de huecos en textos para tareas de recuperacion o completado asistido en japones e ingles, siempre que se acepte la perdida de precision en conocimiento factual en japones.
- Investigacion sobre cuantizacion ternaria: el checkpoint sirve como referencia para reproducir BitNet b1.58 en encoders y para comparar estrategias de distillation y SubLN.
- Prototipado en entornos con memoria limitada: el modelo ternario empaquetado a 2 bits ocuparia unos 126 MB, lo que permite desplegarlo en dispositivos edge o CPU una vez exista un runtime especifico de 1,58 bits.
- Base para distillation o entrenamiento de modelos mas pequenos en japones, aprovechando que el checkpoint ya incorpora representaciones bilingues tras la fase 2.

## Benchmarks y rendimiento

Evaluacion de precision en relleno de huecos (30 % de mascaras sobre 512 tokens × ~64 secuencias por lengua, ~9.600 huecos; margen de ±1 punto):

| Modelo | Japones | Ingles |
|---|---|---|
| Modelo base full precision (sbintuitions/modernbert-ja-130m) | 61,9 % | 55,2 % |
| Base redondeado a ternario sin reentrenar | 2,9 % | 7,5 % |
| Fase 1 (solo japones) | 47,8 % | 32,2 % |
| Este modelo (tras fase 2) | 52,7 % | 56,1 % |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB en float32; en fp16/bf16 el modelo ronda 265 MB y en int8 unos 133 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas y en placas integradas con suficiente memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico soportado de forma nativa, ya que requiere `modeling_bitnet_modernbert.py` y `bitnet.py` incluidos en el repo). No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que la inferencia en PyTorch usa fake quantization (valores ternarios calculados en alta precision) y no ofrece aceleracion; para obtener ventajas de velocidad se necesita una implementacion especifica de 1,58 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fill-mask ja / en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tos-isw/modernbert-ja-130m-b1.58-jaen | 132,5 M (79,7 M ternarios) | 8.192 | 52,7 % / 56,1 % | MIT | Hugging Face |
| sbintuitions/modernbert-ja-130m (base full precision) | ~132 M | 8.192 | 61,9 % / 55,2 % | MIT | Hugging Face |
| ModernBERT-base (multilingue, alternativa de referencia) | ~149 M | 8.192 | no disponible | MIT | Hugging Face |

El modelo ternario iguala o supera ligeramente al base en ingles pero queda 9 puntos por debajo en japones; su principal ventaja es el tamano potencialmente reducido (126 MB empaquetado a 2 bits) una vez exista un runtime adecuado.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explicitamente que no esta fine-tuneado para tareas downstream y que la precision en japones es 9 puntos inferior al modelo base.
- Degradacion de conocimiento factual: el autor reporta que el modelo falla en preguntas factuales simples (por ejemplo, "The capital of France is `<mask>`" produce numeros en lugar de terminos franceses).
- Sin aceleracion real en PyTorch: la inferencia usa fake quantization; no se obtienen ventajas de velocidad sin una implementacion especifica de 1,58 bits.
- La evaluacion de la fase 1 en japones puede estar ligeramente inflada porque las frases de evaluacion no se excluyeron del entrenamiento de esa fase.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo incluido en el repositorio; debe revisarse antes de usarlo en produccion.
- No apto para generacion de texto, agentes, tool calling ni tareas fuera de masked language modeling y fine-tuning de clasificacion/etiquetado.
- El aviso de "incorrect regex pattern" al cargar el tokenizador es una advertencia de transformers; el autor confirma que la tokenizacion coincide con la del modelo base.
- Licencia MIT para el modelo; los datos de entrenamiento (Wikipedia, CC BY-SA 4.0) imponen obligaciones de atribucion si se redistribuyen derivados que reproduzcan contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tos-isw/modernbert-ja-130m-b1.58-jaen
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper BitNet b1.58 (Ma et al., 2024): "The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits"
- Metodo BitNet Distillation (SubLN y continuacion del preentrenamiento ternario): referencia citada en la model card, sin URL directa en la informacion disponible.
