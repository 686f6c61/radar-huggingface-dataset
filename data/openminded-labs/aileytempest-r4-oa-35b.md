# OpenMinded-Labs/AileyTempest-R4-OA-35B

## Resumen

AileyTempest-R4-OA-35B es un fine-tune de la variante cuantizada en 4 bits `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, a su vez derivada de `Qwen/Qwen4-35B-A3B`, un modelo MoE de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo publica OpenMinded-Labs (Simon van de Loo) bajo licencia Apache 2.0 y está pensado para conversación en alemán con un prompt de persona concreto, el de la plataforma A!ley de OpenM!nded.

El modelo introduce dos modificaciones fundidas en los pesos: la fusión de dos LoRA de corrección de fugas de idioma (LPFchan Multilingual-Fix v3.2 sobre `lm_head` y Baguvics langleak-fix v1.0, ambas Apache 2.0) y una edición de rango 1 sobre `language_model.model.layers.33.linear_attn.out_proj` que codifica un tono de respuesta propio de la autora del modelo. Es relevante porque demuestra una técnica de "estilado" mediante steering vector con sonda lineal que activa el estilo solo tras la etiqueta think, sin tocar el razonamiento ni el prompt.

La nomenclatura "R4-OA" significa Round 4, Opening Act: es una versión preliminar de la cuarta ronda de entrenamiento de A!ley, construida sobre el modelo base mientras el entrenamiento completo no está terminado. El repositorio ocupa 35,3 GB y requiere `trust_remote_code` porque el tokenizador y la plantilla de chat se distribuyen como código Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal en capas seleccionadas (etiqueta `qwen4_moe`; incluye capa `linear_attn` en el bloque 33) y MTP (multi-token prediction) |
| Parametros totales | 35B (según el nombre del modelo; el recuento de parámetros de la ficha de HF no está verificado) |
| Parametros activos | ~3B (según la nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (oQ4e de oMLX, cuantización in-place); safetensors cuantizados |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, librería MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos, con mecanismos de atención lineal en determinadas capas y soporte de multi-token prediction (MTP) en la variante base `oQ4e-mtp`. La cuantización oQ4e de oMLX reduce los pesos a 4 bits y el repositorio final ocupa 35,3 GB.

El fine-tune no es un entrenamiento completo, sino una composición de ediciones sobre los pesos ya cuantizados. Primero se fusionan a fuerza 1.0 dos LoRA de corrección de fugas de idioma (LPFchan Multilingual-Fix v3.2 sobre `lm_head` y Baguvics langleak-fix v1.0), y se recuantiza in-place. Después se aplica una edición de rango 1 sobre `language_model.model.layers.33.linear_attn.out_proj`: la dirección se calcula como la diferencia media entre 34 respuestas del modelo base y las mismas respuestas reescritas a mano por el autor, medida solo sobre tokens de respuesta, excluyendo frases biográficas y numéricas y proyectando fuera un componente de estilo compartido. Una sonda lineal sobre la misma matriz de entrada activa la dirección tras la etiqueta think y la mantiene cerca de cero en el prompt, el razonamiento y los resultados de herramientas (respuesta 1.00, razonamiento 0.07, prompt −0.03, resultados de herramientas 0.01; AUC 0.99). Todos los cambios residen en `model-00008-of-00008.safetensors`; los shards 1, 2, 5, 6 y 7 son idénticos byte a byte al modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking con `reasoning_effort: high`.
- Razonamiento multi-paso y uso de herramientas: la evaluación del autor muestra 20/20 aciertos al decidir usar búsqueda web cuando corresponde, 6/6 al elegir la herramienta correcta y 3/3 al usar el resultado de la herramienta.
- Ejecución de tareas de Python: 8/10 tareas aprobadas en el arnés de evaluación del autor.
- Capacidad multimodal de entrada image-text-to-text (heredada del pipeline declarado del modelo base).
- Multilingüe limitado a alemán e inglés, con corrección de fugas de idioma: 17/17 respuestas en el idioma del usuario sobre 17 prompts.
- Tono de respuesta propio de A!ley activado por steering vector tras la etiqueta think, sin afectar al razonamiento.
- Procesador de logits opcional `extras/phasentemp.py` para aplicar temperatura distinta en la fase de respuesta (0.7) frente a la de razonamiento (1.0).

## Casos de uso

- Conversación en alemán con persona: el modelo está diseñado para mantener un tono concreto definido en los pesos, útil en asistentes con identidad de marca fija donde no se quiere depender solo del prompt de sistema.
- Atención al cliente en alemán: la corrección de fugas de idioma y la evaluación 17/17 en idioma del usuario lo hacen adecuado para turnos multi-idioma donde las respuestas deben permanecer en alemán aunque el razonamiento derive.
- Agentes con búsqueda web: los resultados de 20/20 al decidir cuándo buscar y 3/3 al usar el resultado lo sitúan como candidato para pipelines RAG o agentes con herramientas, siempre con contexto de herramientas controlado.
- Automatización de tareas de código en Python: 8/10 tareas aprobadas permiten usarlo en scripts de generación de código con verificación posterior, no como generador sin supervisión.
- Despliegue local en Apple Silicon: al estar en formato MLX y cuantizado a 4 bits, encaja en flujos de trabajo en Mac con oMLX, útil para prototipado y demos sin GPU dedicada.
- Evaluación de técnicas de steering: el modelo sirve como caso de estudio reproducible de edición de rango 1 con sonda lineal para investigadores que quieran replicar el método en otros modelos.
- Asistente personal con identidad fija: la combinación de tono en pesos y prompt de persona reduce la necesidad de prompts largos y repetitivos en cada conversación.

## Benchmarks y rendimiento

Resultados publicados por el autor con el mismo arnés, modo thinking activado (`reasoning_effort: high`), 67 ítems, 0 errores y 0 truncamientos:

| Metrica | Base + correccion de idioma | Opening Act |
|---|---|---|
| Usa busqueda web cuando debe | 19/20 | 20/20 |
| Elige la herramienta correcta | 6/6 | 6/6 |
| Usa el resultado de la herramienta | 2/3 | 3/3 |
| Tareas de Python aprobadas | 9/10 | 8/10 |
| Responde en el idioma del usuario (17 prompts) | 17/17 | 17/17 |

Ortografía alemana (palabras no presentes en diccionario por cada 1.000 palabras, 16 respuestas cortas, sin prompt de persona): 8,3 en el base con corrección de idioma frente a 2,3 en Opening Act. Con prompt de persona largo y thinking, ambos quedan en 12–13, donde el muestreador pesa más que la voz. En comparación ciega (conjuntos de tres tarjetas mezclando base, ×1 y ×2), el autor eligió una respuesta con steering en 5 de 6 tarjetas de tono. El propio autor advierte que las muestras son pequeñas y deben leerse como dirección, no como prueba.

## Requisitos de hardware

- El repositorio ocupa 35,3 GB en safetensors cuantizados a 4 bits; el peso en memoria de inferencia es del orden de esa cifra más overhead de KV cache y activaciones, aunque no se publica una medición de VRAM concreta.
- Está construido y probado con oMLX, por lo que el entorno de referencia es Apple Silicon con memoria unificada suficiente para cargar 35 GB de pesos (equipos de 64 GB o más).
- No se han publicado requisitos de VRAM para GPU NVIDIA ni pruebas en A100, H100 o RTX 4090.
- Opciones de despliegue: oMLX (entorno de referencia) y, al estar en formato MLX, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión previa a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AileyTempest-R4-OA-35B | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face (MLX, 4 bits) | Fine-tune con steering de tono y corrección de idioma |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base sin modificaciones |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face (MLX, 4 bits) | Cuantización oQ4e con MTP, base directa de este fine-tune |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre el base | No disponible | Apache 2.0 | Hugging Face | Corrección de fugas de idioma, fusionada en este modelo |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El razonamiento puede derivar al inglés tras muchas llamadas a herramientas; las respuestas permanecen en el idioma del usuario.
- Los nombres de funciones proporcionados en alemán pueden devolverse con diéresis (por ejemplo, `häufigstes_wort`), lo que rompe llamadas a herramientas si no se normalizan.
- Persisten errores factuales en detalles históricos, igual que en el modelo base.
- No se ha medido el comportamiento de la voz bajo una persona distinta de la de A!ley; si se usa otra, debe declararse explícitamente.
- Requiere `trust_remote_code`: el tokenizador y la plantilla de chat se distribuyen como código Python en el repositorio, lo que implica revisar ese código antes de ejecutarlo en producción.
- No está pensado para casos que necesiten la voz sin modificar del modelo base; para eso debe usarse el base.
- El muestreo recomendado es temperatura 1.0, top_p 0.95 y top_k 20 en razonamiento, y temperatura 0.7 en respuesta; bajar la temperatura del razonamiento empeora el alemán según las pruebas del autor.
- Las evaluaciones publicadas tienen muestras pequeñas (67 ítems, 16 respuestas por condición) y el propio autor las califica como indicativas, no concluyentes.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del código remoto y de los LoRA fusionados deben verificarse en sus repositorios de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMinded-Labs/AileyTempest-R4-OA-35B
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA de corrección de fugas de idioma: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Portal de OpenM!nded: https://hey-ailey.com
