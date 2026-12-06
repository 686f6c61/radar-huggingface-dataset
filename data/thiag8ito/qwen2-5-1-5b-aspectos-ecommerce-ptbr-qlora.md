# thiag8ito/qwen2.5-1.5b-aspectos-ecommerce-ptbr-qlora

## Resumen

El modelo `thiag8ito/qwen2.5-1.5b-aspectos-ecommerce-ptbr-qlora` es un adaptador QLoRA entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct` para análisis de sentimiento por aspecto (ABSA) en reseñas de comercio electrónico en portugués de Brasil. Desarrollado por el usuario thiag8ito, resuelve una tarea concreta: dado un texto de reseña, devolver un JSON con el sentimiento asociado a tres aspectos fijos (producto, entrega y atención al cliente), cada uno clasificado como positivo, negativo, neutro o ausente. El adaptador se publica como pesos PEFT (LoRA r=16 sobre base cuantizada en 4 bits NF4) y no como un modelo completo.

La relevancia del modelo es práctica: demuestra que un ajuste fino ligero sobre un modelo pequeño de 1.500 millones de parámetros puede superar a una línea base clásica de TF-IDF + regresión logística en una tarea estructurada de extracción de opinión, con un coste de entrenamiento de una GPU T4 gratuita. El repositorio ocupa 0,2 GB, lo que lo hace desplegable en entornos modestos.

Se apoya en la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con una ventana de contexto heredada del modelo base (32.768 tokens según la documentación oficial de Qwen2.5, aunque la model card no lo explicita). La licencia es Apache 2.0 y el idioma declarado es exclusivamente portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre base cuantizada en 4 bits NF4 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base 4-bit NF4 con double quantization y compute en fp16; el adaptador se distribuye en safetensors |
| Idiomas soportados | Portugues (pt), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | olistbr/brazilian-ecommerce (resenas de Olist) |
| Descargas | 87 |
| Likes | 1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar. El entrenamiento emplea QLoRA: el modelo base se cuantiza en 4 bits NF4 con double quantization y cómputo en fp16, y sobre él se insertan matrices LoRA de rango 16, alpha 32 y dropout 0,05 en todas las proyecciones lineales. El optimizador es paged AdamW de 8 bits con learning rate 2e-4, scheduler cosine y warmup del 3 %. El batch efectivo es de 16 (8 × 2 de acumulación), con 2 épocas y pérdida calculada solo sobre los tokens de la respuesta. Todo el entrenamiento se realizó en una GPU T4 (Colab gratuito).

Los datos proceden de reseñas reales de Olist (texto de 25 a 400 caracteres, deduplicadas y con muestreo balanceado por nota). El split es de 2.400 ejemplos de entrenamiento, 300 de validación y 300 de test. Las etiquetas de entrenamiento y validación son *silver*: generadas por Qwen2.5-7B-Instruct en 4 bits con few-shot y una guía de anotación fija. El conjunto de test son 300 reseñas revisadas manualmente (*gold*). No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre el formato JSON de salida.

## Capacidades

- Clasificación de sentimiento por aspecto en tres dimensiones fijas: producto, entrega y atención al cliente.
- Salida estructurada en JSON con las claves `produto`, `entrega` y `atendimento` y valores `positivo`, `negativo`, `neutro` o `ausente`.
- Detección de mención del aspecto (si el aspecto no se menciona, devuelve `ausente`).
- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct (aunque el ajuste la especializa en la tarea).
- Soporte de plantilla de chat (`apply_chat_template`) con mensaje de sistema fijo que debe replicarse en inferencia.
- Capacidad multilingüe del modelo base, aunque el adaptador solo ha sido entrenado y validado en portugués de Brasil.
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas para este adaptador.

## Casos de uso

- Monitorización de reseñas en marketplaces: procesar en lote las opiniones de compradores y agregar el sentimiento por aspecto para detectar si las quejas se concentran en logística o en producto.
- Enrutamiento automático de incidencias: si `entrega` es negativo y `atendimento` es negativo, escalar a soporte; si solo `produto` es negativo, derivar a gestión de calidad o devoluciones.
- Cuadros de mando de experiencia de cliente: alimentar métricas semanales de satisfacción por dimensión sin depender de encuestas.
- Análisis de vendedores en un marketplace: comparar la distribución de sentimiento por aspecto entre vendedores para priorizar auditorías.
- Preetiquetado para anotación humana: usar el modelo como primer paso en un flujo de anotación, con revisión posterior de los casos de baja confianza o de clase `neutro`.
- Investigación en ABSA en portugués: servir como línea base reproducible (código y notebooks públicos) para comparar con otros enfoques en el dominio Olist.
- Prototipado rápido en entornos con recursos limitados: al ocupar 0,2 GB el adaptador y caber en una GPU T4, permite validar la tarea antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 300 reseñas con etiqueta humana (gold), según la model card:

| Modelo | json_valido | f1_produto | acc_produto | f1_entrega | acc_entrega | f1_atendimento | acc_atendimento | f1_macro_medio | exact_match | f1_mencao |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-1.5B zero-shot | 0,96 | 0,575 | 0,693 | 0,522 | 0,680 | 0,319 | 0,480 | 0,472 | 0,267 | 0,758 |
| TF-IDF + LogReg | 1,00 | 0,690 | 0,767 | 0,604 | 0,803 | 0,466 | 0,740 | 0,587 | 0,487 | 0,838 |
| Qwen2.5-1.5B + QLoRA | 1,00 | 0,805 | 0,877 | 0,689 | 0,913 | 0,577 | 0,887 | 0,691 | 0,733 | 0,923 |

`f1_*` es F1 macro por aspecto; `exact_match` exige los tres aspectos correctos; `f1_mencao` mide la detección de mención del aspecto. Las salidas inválidas cuentan como error. El adaptador supera a la línea base TF-IDF + LogReg en todas las métricas y al zero-shot del modelo base de forma notable (F1 macro medio 0,691 frente a 0,472).

## Requisitos de hardware

- VRAM estimada: con la base en 4 bits NF4 y el adaptador LoRA, la inferencia cabe en GPUs de 8 GB o menos; el modelo base sin cuantizar en fp16 requeriría aproximadamente 3 GB solo para pesos, más activaciones y caché KV.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización 4 bits; también es viable en CPU con llama.cpp si se convierte el modelo fusionado a GGUF, aunque el adaptador se distribuye como PEFT y requiere fusión previa.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo documentado), vLLM o TGI tras fusionar el adaptador con la base, y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la model card. Con 1.500 millones de parámetros y salidas de hasta 40 tokens, la latencia esperada en T4 es del orden de décimas de segundo por petición, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thiag8ito/qwen2.5-1.5b-aspectos-ecommerce-ptbr-qlora | 1,5 B (adaptador LoRA) | No disponible | ABSA en portugués sobre Olist, salida JSON | Apache 2.0 | Hugging Face (87 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (según documentación oficial) | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| TF-IDF + LogReg (línea base del autor) | No aplica | No aplica | Clasificador clásico supervisado | No disponible | Código en GitHub del autor |

La comparación con modelos de ABSA específicos en portugués no está disponible en la información proporcionada. Frente al modelo base, el adaptador mejora el F1 macro medio de 0,472 a 0,691 en la tarea; frente a la línea base clásica, mejora de 0,587 a 0,691 y eleva el exact match de 0,487 a 0,733.

## Limitaciones y advertencias

- Dominio restringido: entrenado con reseñas de Olist (2016-2018); no validado en otros dominios como reparto de comida, según advierte el autor.
- Etiquetas de entrenamiento *silver*: el modelo hereda sesgos y errores de Qwen2.5-7B-Instruct usado como anotador.
- Puntos débiles conocidos: ironía, sarcasmo y reseñas mixtas.
- La clase `neutro` es rara y sus métricas tienen alta varianza.
- El prompt de sistema debe ser exactamente el usado en entrenamiento; desviarse de él degrada la salida.
- Riesgo de alucinación en la estructura JSON si se modifica el formato o se usan entradas fuera de distribución, aunque en test la validez JSON fue del 100 %.
- Solo portugués de Brasil validado; el multilingüismo del base no está garantizado tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda no usar el modelo para decisiones automáticas sobre personas o vendedores sin revisión humana.
- Las reseñas pueden contener datos personales no eliminados; el dataset original de Olist está anonimizado, pero conviene verificar en producción.
- No se documentan benchmarks fuera del conjunto de test del propio autor, por lo que la generalización a otros datos no está medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thiag8ito/qwen2.5-1.5b-aspectos-ecommerce-ptbr-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de reproducción (código y notebooks): https://github.com/thiag8ito/fine-tuning_qlora
- Dataset Olist en Kaggle: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
