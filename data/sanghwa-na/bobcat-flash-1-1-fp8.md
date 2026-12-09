# sanghwa-na/bobcat-flash-1.1-fp8

## Resumen

Bobcat Flash 1.1 FP8 es un checkpoint cuantizado en FP8 de Bobcat Flash 1.1, la variante "flash" del modelo de decisiones tipadas (typed decisions) de la familia Bobcat, desarrollado por el proyecto independiente foxl-ai (autor de Hugging Face: sanghwa-na). No es un modelo generativo de texto: recibe un estado (texto de entrada) y una lista de preguntas con respuestas predefinidas, y devuelve una distribucion de probabilidad sobre esas respuestas. Nunca emite tokens generados.

El modelo base es un ajuste fino mediante LoRA sobre Gemma 4 26B-A4B-it de Google DeepMind, fusionado en los pesos BF16. Se trata por tanto de una arquitectura transformer con mezcla de expertos (MoE) de 25.805.936.206 parametros totales, con torre de vision (procesa imagen y texto, tag image-text-to-text) y una ventana de contexto de hasta 32.832 tokens segun la configuracion de servicio del autor.

Este repositorio concreto contiene los pesos BF16 del modelo base cuantizados a FP8 (27,2 GB, esquema FP8_DYNAMIC de compressed-tensors, todos los expertos incluidos), listos para cargarse directamente en vLLM. Es relevante porque demuestra que una cuantizacion FP8 sin datos de calibracion preserva practicamente intacta la precision del modelo original (91,94% frente a 91,84% en el conjunto de decisiones de desarrollo) y permite servir decisiones en 24,6 ms de mediana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma 4 26B-A4B-it; incluye torre de vision |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~4B activos, A4B, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 32.832 tokens (valor de `--max-model-len` en el comando de servicio) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn, FP8_DYNAMIC, una escala por canal de salida, activaciones cuantizadas por token en tiempo de ejecucion); `lm_head`, embeddings, los 30 routers y la torre de vision permanecen en BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2 shards; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer MoE basado en Gemma 4 26B-A4B-it (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), sobre el que se aplico un ajuste LoRA posteriormente fusionado en los pesos BF16. La salida del modelo no es texto generado sino un contrato de decision cerrada: dado un estado y un conjunto de preguntas con respuestas nombradas, devuelve la probabilidad de cada respuesta. El servidor oficial (paquete `bobcat`, `bobcat.flash_server`) implementa este contrato sobre el motor vLLM; vLLM por si solo expone generacion de texto, no el contrato tipado.

La cuantizacion se realizo con `scripts/fp8_quantize.py` y llm-compressor 0.14.0 en modo FP8_DYNAMIC sin datos de calibracion: los 30 bloques de expertos fusionados se linealizaron en un Linear por experto, quedando 205 proyecciones densas y 11.520 de expertos en FP8. Segun el autor, no se uso salida de Jev ni de ningun otro modelo profesor para entrenar el modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada (la model card remite a la ficha principal del modelo base).

## Capacidades

- Clasificacion zero-shot con respuestas nombradas: devuelve una probabilidad por cada respuesta candidata definida por el usuario, sin generar texto.
- Decisiones tipadas (typed decisions): contrato de respuesta JSON cerrado, util para guardrails y clasificacion estructurada.
- Procesamiento de imagen y texto (pipeline image-text-to-text): incluye torre de vision.
- Razonamiento multi-paso sobre estados cortos: el autor indica que estados de mas de 2.048 tokens son el punto fuerte de Bobcat 1.1 (no de la variante Flash).
- Soporte multilingue limitado a ingles y coreano.
- No dispone de tool calling ni de generacion de texto libre: el contrato es exclusivamente de decision cerrada.
- No se documenta modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Guardrails en produccion: enviar la salida de un LLM generativo junto con preguntas como "es segura", "contiene datos personales" o "es una peticion de codigo" y obtener probabilidades por etiqueta para decidir si se bloquea o se enruta la respuesta.
- Clasificacion de tickets de soporte: con un estado corto (asunto y primeras lineas del mensaje) y preguntas con categorias predefinidas, obtener la distribucion de probabilidad por categoria; los 24,6 ms de mediana por decision permiten clasificar en linea.
- Enrutado de consultas entre modelos: usar las probabilidades de salida para decidir si una peticion va a un modelo flash, a uno mayor o a un flujo humano, sin coste de generacion de tokens.
- Moderacion de contenido multimodal: al incluir torre de vision, puede evaluar una imagen junto con preguntas de politica (por ejemplo, "es apropiada para menores") y devolver probabilidades por respuesta.
- Extraccion de etiquetas en pipelines ETL: clasificar documentos o registros con un conjunto fijo de etiquetas y umbral de confianza, integrAndolo mediante la SDK oficial `typesafe-sdk` contra un servidor local.
- Evaluacion de agentes: comprobar si una trayectoria de agente cumple criterios definidos (exito, uso correcto de herramientas) como paso de validacion automatizada en CI.
- Filtrado previo en busqueda o recomendacion: puntuar pares estado-pregunta con respuestas candidatas para reordenar resultados sin generar texto.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de 3.188 decisiones de desarrollo, una RTX PRO 6000, vLLM 0.30.0):

| Ruta de evaluacion | Precision | Macro de tarea | Misma respuesta que BF16 |
|---|---:|---:|---:|
| Ruta de evaluacion (base BF16, adaptador sin fusionar) | 91,84% | 92,07% | - |
| Este checkpoint (FP8) | 91,94% | 92,22% | 98,8% |

- Diferencia FP8 menos BF16: +0,09 puntos (intervalo [-0,28, +0,47]); 39 respuestas cambiaron, en su mayoria empates cercanos.
- Servido por `bobcat.flash_server` sobre HTTP local: los 20 casos de flujo de TypeSafe coincidieron con la referencia en el 90,9% de 329 preguntas, sin peticiones fallidas (los pesos BF16 servidos en FP8 dan 91,2%).
- Latencia: una decision de 512 tokens con 8 candidatos tarda 24,6 ms de mediana en el motor vLLM.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 27,2 GB en FP8; se necesita al menos esa cantidad mas overhead del motor y cache KV, por lo que en la practica se recomienda 32 GB o mas de VRAM para el checkpoint completo.
- GPU recomendadas: el autor valida con una RTX PRO 6000 (Blackwell, 96 GB); tambien encajan A100 80 GB, H100 y L40S.
- GPU de consumo: cabe en tarjetas de 32 GB o mas (por ejemplo RTX 5090); en tarjetas de 24 GB no entra el checkpoint FP8 completo sin offloading.
- Opciones de despliegue: vLLM 0.30.0 con el servidor `bobcat.flash_server` (recomendado para el contrato de decisiones tipadas); `vllm serve sanghwa-na/bobcat-flash-1.1-fp8` carga el checkpoint pero solo expone generacion de texto. No se documenta soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 24,6 ms de mediana por decision (512 tokens, 8 candidatos) con `--max-num-seqs 256` y `max_num_batched_tokens=16384`; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bobcat Flash 1.1 FP8 (este) | 25,8B totales (MoE) | 32.832 tokens | Decisiones tipadas, sin generacion | Apache-2.0 | Hugging Face, vLLM |
| Bobcat Flash 1.1 (BF16) | 25,8B totales (MoE) | no disponible | Decisiones tipadas | Apache-2.0 | Hugging Face |
| Gemma 4 26B-A4B-it | 26B totales (MoE) | no disponible | Generacion de texto multimodal | Apache-2.0 | Hugging Face |
| Bobcat 1.1 | no disponible | no disponible | Decisiones tipadas para estados largos | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; el autor solo aporta la comparacion interna BF16 frente a FP8.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni responde preguntas abiertas; solo devuelve probabilidades sobre respuestas predefinidas.
- Idiomas limitados a ingles y coreano; el rendimiento fuera de esos idiomas no esta documentado.
- El punto fuerte de estados largos (mas de 2.048 tokens) corresponde a Bobcat 1.1, no a la variante Flash; para entradas largas conviene evaluar el modelo mayor.
- Riesgo de alucinacion reducido por diseno (respuestas cerradas), pero las probabilidades pueden ser poco calibradas en casos limite; el autor reporta 39 respuestas cambiadas respecto a BF16, concentradas en empates cercanos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Licencia Apache-2.0, pero el checkpoint es derivado de Gemma 4 26B-A4B-it (tambien Apache-2.0); el fichero NOTICE detalla los cambios y los datos de entrenamiento conservan sus propias licencias (`THIRD_PARTY.md`).
- El contrato de decisiones tipadas requiere el servidor Bobcat; vLLM por si solo no lo implementa.
- El autor indica que Bobcat Flash 1.2 ya esta disponible, por lo que esta version puede quedar desactualizada.
- Proyecto independiente no afiliado a Google, al equipo de Qwen ni a TypeSafe AI; se ofrece sin garantia.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/sanghwa-na/bobcat-flash-1.1-fp8
- Modelo base: https://huggingface.co/sanghwa-na/bobcat-flash-1.1
- Version 1.2: https://huggingface.co/sanghwa-na/bobcat-flash-1.2
- Modelo Bobcat 1.1: https://huggingface.co/sanghwa-na/bobcat-1.1
- Demo (Space): https://huggingface.co/spaces/sanghwa-na/bobcat-flash
- Codigo en GitHub: https://github.com/foxl-ai/bobcat
- Articulo tecnico: https://foxl.ai/blog/bobcat-typed-decisions
