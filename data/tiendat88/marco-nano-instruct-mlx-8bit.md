# Tiendat88/Marco-Nano-Instruct-mlx-8bit

## Resumen
Marco-Nano-Instruct-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo ATH-MaaS/Marco-Nano-Instruct, publicada por el usuario Tiendat88 como conversión comunitaria no afiliada a los autores originales. Está pensada para ejecutarse en Mac con chips Apple silicon mediante la librería mlx-lm. La arquitectura declarada es Qwen3-MoE (mezcla de expertos) y el repo ocupa 8,50 GB frente a los 16,01 GB del modelo original sin cuantizar, lo que reduce a la mitad el espacio necesario para albergar los pesos.

El modelo resuelve el problema de desplegar un modelo conversacional multilingüe (29 idiomas, incluidos español, inglés, chino, árabe, alemán, francés, coreano, japonés, portugués, ruso o hindi) en hardware de consumo Apple donde el modelo original difícilmente cabe. La conversión aplica una cuantización de 8 bits que, según las mediciones del autor en 13.797 tokens de vietnamita del conjunto FLEURS, mantiene la perplejidad prácticamente idéntica al original (17,53 frente a 17,55) con un KL de 0,0156 y un 93,3% de coincidencia top-1.

Su relevancia ahora es doble: por un lado, demuestra que una cuantización de 8 bits en MLX preserva la calidad del modelo original donde una de 4 bits la degrada de forma apreciable (perplejidad 20,96); por otro, corrige un fallo de configuración del modelo base añadiendo la etiqueta `<|im_end|>` a `eos_token_id`, sin el cual la generación no terminaba tras la respuesta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-MoE (mezcla de expertos, según el tag `qwen3_moe`); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento del repo no ha sido verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor menciona que existe una variante de 4 bits no publicada |
| Idiomas soportados | 29: en, zh, ar, de, es, fr, ko, ja, pt, tr, id, it, nl, pl, ru, vi, th, he, uk, ms, bn, cs, ur, kk, el, ro, hu, ne, az |
| Licencia | apache-2.0 (la misma que el modelo base) |
| Formato de pesos | safetensors cuantizado, compatible con MLX (`library_name: mlx`); tamaño del repo: 8,50 GB |

## Arquitectura y entrenamiento
La model card del repositorio de cuantización no describe la arquitectura más allá del tag `qwen3_moe`, que apunta a un transformer con mezcla de expertos de la familia Qwen3. Tampoco aporta datos sobre número de capas, dimensión, numero de expertos ni tokens de entrenamiento. La información de entrenamiento, composición de datos y ajuste (RLHF, DPO, etc.) no está en la información disponible y se remite a la model card del modelo base ATH-MaaS/Marco-Nano-Instruct.

La innovación técnica destacable de este repositorio es la propia conversión: cuantización de 8 bits en MLX con métricas de deriva comparadas frente al original, y la corrección del token de fin de secuencia. El autor advierte explícitamente que las métricas publicadas miden la desviación respecto al original, no la calidad de las respuestas, y que solo se han medido en vietnamita. El código de ejemplo de la model card utiliza `apply_chat_template`, por lo que el tokenizador incorpora plantilla de chat conversacional.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Multilingüismo en 29 idiomas, incluidos español, inglés, chino, árabe, alemán, francés, coreano, japonés, portugués, ruso, hindi, turco, indonesio, italiano, neerlandés, polaco, vietnamita, tailandés, hebreo, ucraniano, malayo, bengalí, checo, urdu, kazajo, griego, rumano, húngaro, nepalí y azerbaiyano.
- Ejecución nativa en Apple silicon mediante MLX (`mlx_lm.chat` y API de `load`/`generate`).
- Plantilla de chat integrada en el tokenizador (`apply_chat_template`).
- Razonamiento, código, matemáticas, tool calling, capacidades de agente y modos especiales (thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso
- Inferencia local en Mac: cargar el modelo con `mlx_lm.chat` en un Mac con Apple silicon para tener un asistente conversacional sin conexión, aprovechando que los 8,50 GB de pesos caben en memoria unificada de equipos de gama alta.
- Prototipado de aplicaciones multilingües: la ventana de 29 idiomas permite validar respuestas en español, inglés, árabe o vietnamita con un único checkpoint antes de pasar a un despliegue en servidor.
- Experimentación académica con mezcla de expertos: el repositorio permite investigar el efecto de la cuantización de 8 bits frente a 4 bits sobre la deriva de logits (KL 0,0156 frente a 0,2595) en un modelo MoE accesible en portátil.
- Chat conversacional con cierre controlado: la adición de `<|im_end|>` a `eos_token_id` hace que la generación termine correctamente tras la respuesta, algo necesario en integraciones programáticas donde el modelo original no se detenía.
- Evaluación de calidad post-cuantización: las métricas de perplejidad y acuerdo top-1 sobre FLEURS sirven como plantilla para medir cuánto degrada una cuantización en otros idiomas del modelo.
- Educación y demos: al requerir solo Python y mlx-lm, es adecuado para talleres y demostraciones sobre modelos MoE en hardware de consumo sin GPU dedicada.

## Benchmarks y rendimiento

| Configuración | Tamaño | Perplejidad ↓ | KL ↓ | Acuerdo top-1 ↑ |
|---|---|---|---|---|
| Original | 16,01 GB | 17,55 | – | – |
| 8 bits (este repo) | 8,50 GB | 17,53 | 0,0156 | 93,3% |
| 4 bits (no publicado) | 4,50 GB | 20,96 | 0,2595 | 69,5% |

Medido sobre 13.797 tokens de vietnamita procedentes de frases del conjunto de test FLEURS. El autor indica que estos valores reflejan la deriva respecto al original y no la calidad de las respuestas, y que no se han medido para otros idiomas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el repo ocupa 8,50 GB; en Apple silicon los pesos se cargan en memoria unificada, por lo que se recomienda al menos 12-16 GB de memoria unificada para dejar margen a KV cache y sistema (dato estimado, la model card no lo especifica).
- GPU recomendadas: Apple silicon con soporte MLX (series M); no se indica compatibilidad con GPU NVIDIA, ya que el formato es MLX.
- ¿Cabe en consumer GPU? Está diseñado para Mac, no para GPU discreta de consumo; en Apple silicon cabe en equipos con 16 GB o más de memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat --model Tiendat88/Marco-Nano-Instruct-mlx-8bit` o la API Python `load`/`generate`). vLLM, llama.cpp, Ollama y TGI no están soportados con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marco-Nano-Instruct (original) | 16,01 GB | no disponible | apache-2.0 | Hugging Face |
| Marco-Nano-Instruct-mlx-8bit (este) | 8,50 GB | no disponible | apache-2.0 | Hugging Face |
| Marco-Nano-Instruct 4 bits (mencionada, no publicada) | 4,50 GB | no disponible | apache-2.0 | No publicada |

La única comparativa disponible es entre el original y sus cuantizaciones MLX; no se proporcionan datos de otros modelos MoE de tamaño comparable.

## Limitaciones y advertencias
- Es una conversión comunitaria no afiliada a los autores originales del modelo.
- Las métricas de calidad solo se han evaluado en vietnamita; el comportamiento en los otros 28 idiomas no está medido.
- Las cifras publicadas miden deriva respecto al original, no desempeño real en tareas; no hay benchmarks de calidad de respuesta.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones de contexto.
- El formato MLX limita su uso a Apple silicon con mlx-lm; no es directamente portable a entornos con CUDA.
- El modelo base tenía un fallo de configuración (`eos_token_id` incompleto) que este repo corrige; si se usa el original, conviene aplicar el mismo parche.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero deben revisarse las condiciones de citación del modelo original.
- No hay datos sobre parámetros totales/activos ni contexto máximo, lo que dificulta planificar despliegues de producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/Marco-Nano-Instruct-mlx-8bit
- Modelo base: https://huggingface.co/ATH-MaaS/Marco-Nano-Instruct
- mlx-lm: https://github.com/ml-explore/mlx-lm
