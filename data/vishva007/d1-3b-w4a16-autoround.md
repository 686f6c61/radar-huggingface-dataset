# Vishva007/d1-3B-W4A16-AutoRound

## Resumen

d1-3B-W4A16-AutoRound es una versión cuantizada a 4 bits del modelo LiquidAI/d1-3B, un modelo multimodal de decisión construido sobre LFM2.5-VL-3B. A diferencia de un modelo generativo convencional, d1-3B evalúa un estado (texto, imagen o JSON) contra preguntas tipadas en un único pase hacia delante, sin generar tokens autorregresivos de salida. El resultado es una clasificación o puntuación calibrada emitida en una sola inferencia, lo que reduce drásticamente la latencia frente a un LLM que tendría que razonar y responder en varios pasos.

Esta variante concreta ha sido producida por el usuario Vishva007 mediante AutoRound con esquema W4A16 (pesos a 4 bits, activaciones a 16 bits), grupo de cuantización de 32 y calibración con 512 muestras. La torre de visión se mantiene en precisión completa para preservar la fidelidad de las características visuales. El repositorio ocupa 2,8 GB y declara 1.078.637.808 parámetros en safetensors, aunque el nombre comercial del modelo base es "3B".

Es relevante para desarrolladores que necesitan integrar decisiones rápidas y deterministas (enrutado, triaje, moderación, guardas de seguridad de agentes) en entornos con recursos limitados, incluidos dispositivos edge, manteniendo capacidades multimodales y un consumo de VRAM reducido gracias a la cuantización de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5-VL (transformer multimodal con torre de vision; familia Liquid) |
| Parametros totales | 1.078.637.808 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), group_size=32, sym=True, via AutoRound |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (compatible con auto_round y AutoGPTQ) |

## Arquitectura y entrenamiento

El modelo base d1-3B se construye sobre LFM2.5-VL-3B, un modelo multimodal de la familia Liquid que combina procesamiento de texto e imagen. La innovación principal de d1-3B es su naturaleza de "modelo de decisión": recibe un estado y un conjunto de preguntas tipadas (noul para sí/no, choice para selección múltiple y score para escalas calibradas) y emite la respuesta en un único pase hacia delante, sin decodificación autorregresiva. Esto lo sitúa en la categoría de modelos "system-one", orientados a respuestas rápidas e intuitivas en lugar de razonamiento encadenado.

La cuantización de esta variante se realizó con AutoRound en modo W4A16, con grupo de 32 y calibración sobre 512 muestras durante 800 iteraciones de ajuste y longitud de secuencia 2048. La torre de visión se excluyó de la cuantización (quant_nontext_module=False) para conservar la precisión de las características visuales. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación y decisión en un solo pase: respuestas sí/no (noul), elección múltiple (choice) y escalas calibradas (score).
- Evaluación multimodal: acepta texto, imágenes o JSON como estado de entrada.
- Enrutado y triaje: asignación de categorías o equipos según criterios definidos.
- Detección de intención y clasificación de contenido.
- Moderación de contenido y guardas de seguridad para agentes.
- Soporte multilingüe en 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Salida sin tokens generados, lo que elimina la latencia de decodificación autorregresiva.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo está diseñado para decisiones de un solo paso.

## Casos de uso

- Triaje de tickets de soporte: el modelo evalúa el texto del cliente contra preguntas tipadas (por ejemplo, si pide reembolso o a qué equipo debe enrutarse) en un solo pase, lo que permite clasificar grandes volúmenes con baja latencia.
- Enrutado de intenciones en asistentes conversacionales: dado un mensaje de usuario, decide la categoría de intención y deriva la conversación al flujo adecuado sin generar texto adicional.
- Moderación de contenido: clasifica texto o imágenes como aptas o no aptas mediante preguntas de tipo noul, adecuado para filtros previos a la publicación.
- Guardas de seguridad de agentes: antes de ejecutar una acción, el modelo evalúa si la solicitud cumple criterios de seguridad o política, actuando como barrera de decisión rápida.
- Verificación visual en edge: con la torre de visión sin cuantizar y el resto a 4 bits, puede ejecutarse en dispositivos con VRAM limitada para tareas como contar objetos o detectar presencia de elementos en una imagen.
- Análisis de formularios y JSON estructurados: evalúa estados en formato JSON contra criterios tipados para validación o clasificación automática en pipelines de datos.
- Clasificación de riesgo o fraude: mediante preguntas de tipo score, asigna puntuaciones calibradas a casos sospechosos para priorizar revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,8 GB; con cuantización W4A16 y torre de visión en precisión completa, se estima un consumo en torno a 3-4 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: al ser un modelo de 1,08 mil millones de parámetros cuantizado a 4 bits, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; también en A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (>=5.14) con trust_remote_code, auto-round y auto-round-lib para kernels optimizados, y backends compatibles con AutoGPTQ. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el modelo declara "zero-token generation latency overhead" al no generar tokens autorregresivos, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| d1-3B-W4A16-AutoRound | 1,08 B (declarado 3B comercial) | no disponible | W4A16 | lfm1.0 | Decision multimodal en un pase |
| LiquidAI/d1-3B (base) | 1,08 B | no disponible | BF16/FP16 | lfm1.0 | Decision multimodal en un pase |
| LFM2.5-VL-3B | no disponible | no disponible | no disponible | lfm1.0 | Vision-lenguaje generativo |
| Modelos de clasificacion tipo BERT | cientos de millones | limitado | FP16/INT8 | variable | Clasificacion de texto, sin vision |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre ni razonamiento encadenado, por lo que no sirve para tareas de generacion, resumen o conversacion abierta.
- Riesgo de alucinacion en las decisiones: al emitir clasificaciones en un solo pase, puede producir respuestas incorrectas o mal calibradas ante entradas ambiguas o fuera de distribucion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de un modelo base entrenado con datos web, puede heredar sesgos linguisticos y culturales.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; aunque declara 16 idiomas, el rendimiento puede variar entre ellos y no se garantiza paridad.
- Restricciones de licencia: la licencia lfm1.0 (license: other) puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- La cuantizacion W4A16 puede introducir degradacion en la precision de las decisiones respecto al modelo base en BF16, especialmente en tareas de calibracion fina (score).
- La torre de vision se mantiene sin cuantizar, lo que implica que el ahorro de VRAM es menor que si se cuantizara por completo.
- El repositorio es una cuantizacion de terceros (Vishva007), no oficial de LiquidAI; conviene validar la calidad frente al modelo original antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/d1-3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- AutoRound (Intel): https://github.com/intel/auto-round
- RunPod (referencia del autor): https://runpod.io?ref=iabrlp7z
