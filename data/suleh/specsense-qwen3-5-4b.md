# suleh/specsense-qwen3.5-4b

## Resumen

SpecSense (Qwen3.5-4B LoRA) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario suleh para la Adaptive Intelligence Challenge (HackCulture x Adaption Labs, diciembre de 2026). Su proposito es interpretar consultas de compra breves y ruidosas en entornos B2B y de comercio electronico, y devolver un objeto JSON estructurado con el producto, su categoria hoja y las especificaciones extraidas y jerarquizadas segun el criterio de lo que el comprador no esta dispuesto a ceder.

El problema que aborda es la ambiguedad de la busqueda por palabras clave: dos productos con la misma puntuacion lexica pueden diferir radicalmente en si satisfacen al comprador. SpecSense clasifica cada especificacion en tres niveles (`must`, `near`, `prefer`), asigna un nombre canonico a cada clave y recoge los sinonimos habituales de los vendedores en `also_called`. El modelo esta entrenado con datos generados mediante Adaption Adaptive Data y ajustado con Adaption AutoScientist, y soporta consultas en ingles e hindi, incluido Hinglish.

El adaptador ocupa aproximadamente 0,4 GB en el repositorio y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que demuestra un caso de uso muy concreto de extraccion de atributos con salida JSON estricta sobre un modelo de 4 mil millones de parametros, desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de ~0,4 GB; parametros del base no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) e hindi (hi), incluido Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer de 4 mil millones de parametros. La tarea se formula como generacion de texto condicionada por una instruccion fija que solicita una salida JSON con los campos `product`, `category` y `specs`, donde cada especificacion incluye `rank`, `key`, `value`, `match` y `also_called`. El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en precision bfloat16.

El entrenamiento se realizo con Adaption AutoScientist sobre el dataset suleh/specsense-buyer-queries, construido con Adaption Adaptive Data. La model card menciona ablaciones con tasa de aprendizaje 1e-5 y con datos exclusivamente sinteticos, lo que indica que el dataset combina datos sinteticos y posiblemente datos reales o curados. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la jerarquizacion de especificaciones por criticidad (`must` > `near` > `prefer`) con reglas de palabras clave que sobreescriben los valores por defecto (`only`, `original`, `genuine`, `exactly` fuerzan `must`; `approx`, `around`, `or above`, `min` fuerzan `near`).

## Capacidades

- Extraccion de atributos de producto a partir de consultas breves y ruidosas, con salida JSON estructurada.
- Clasificacion de especificaciones por nivel de criticidad (`must`, `near`, `prefer`) y ordenacion por rango.
- Normalizacion de nombres de especificacion a una clave canonica (`key`) y recogida de sinonimos de vendedores (`also_called`).
- Comprension de consultas en ingles e hindi, incluido Hinglish (por ejemplo, `laal 9w led bulb chahiye`).
- Deteccion de campos opcionales `qty` y `city` solo cuando la consulta los menciona.
- Categorizacion de producto en categoria hoja (por ejemplo, `Lighting > LED Bulbs`).
- Generacion de texto conversacional como capacidad heredada del modelo base.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Busqueda semantica en catalogos B2B: el modelo transforma una consulta como `3 phase 5hp motor 1440 rpm` en especificaciones jerarquizadas que permiten filtrar por `power`, `phase` y `speed` como `must`, reduciendo falsos positivos de la busqueda por palabras clave.
- Reordenacion de resultados en marketplaces: al conocer que el color es `must` y la potencia es `near`, el sistema puede ampliar la ventana de busqueda en potencia sin relajar el filtro de color.
- Normalizacion de atributos para fichas de producto: `also_called` permite mapear sinonimos de vendedores (`color`, `light colour`, `power`, `watt`) a claves canonicas, facilitando la consolidacion de catalogos heterogeneos.
- Atencion al cliente en comercio electronico: el JSON de salida puede alimentar un asistente que pregunte solo por las especificaciones marcadas como `must` que falten en la consulta.
- Procesamiento de consultas en Hinglish para mercados indios: el modelo interpreta `laal 9w led bulb chahiye` y normaliza a `colour temperature = Warm White (3000K)` y `wattage = 9 W`, util para comercios con usuarios que mezclan hindi e ingles.
- Enrutamiento de consultas a categorias: la campo `category` permite dirigir la consulta al vertical correcto (iluminacion, motores, telefonia, cableado, rodamientos) antes de invocar un motor de busqueda especializado.
- Extraccion de cantidad y ciudad para logistica: cuando la consulta incluye `qty` o `city`, el modelo los expone de forma estructurada, lo que permite estimar disponibilidad o coste de envio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos de salida (por ejemplo, `6w red syska led bulb` produce `colour = Red` como `must`, `wattage = 6 W` como `near` y `brand = Syska` como `prefer`), pero no tablas con metricas numericas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Qwen3.5-4B en bfloat16 requiere aproximadamente 8-10 GB de VRAM; el adaptador LoRA anade una cantidad marginal (~0,4 GB en disco).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano del base, cabria en GPU consumer de gama alta (RTX 4090, 24 GB) y en GPU de datacenter (A100, H100).
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits, aunque no se confirma en la model card.
- Opciones de despliegue: la model card muestra carga mediante `transformers` y `peft` con `device_map="auto"`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecSense (Qwen3.5-4B LoRA) | Base 4B + adaptador LoRA | No disponible | Extraccion de atributos B2B con jerarquizacion `must`/`near`/`prefer` | Apache 2.0 | Hugging Face, Kaggle |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Generacion de texto general | No disponible en la informacion | Hugging Face |
| Alternativas de extraccion de atributos JSON | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de modelos comparables especificos en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado sobre consultas de compradores y vocabulario de vendedores, puede heredar sesgos de dominio (marcas, categorias y terminologia de los datos de entrenamiento).
- Riesgo de alucinacion: el modelo genera JSON; en consultas fuera de dominio o muy ambiguas podria inventar especificaciones o categorias no presentes en la consulta. No se documentan tasas de error.
- Limitaciones de contexto o idioma: solo se declaran ingles e hindi (incluido Hinglish); no hay soporte documentado para otras lenguas. La longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el adaptador requiere cargar el modelo base y aplicar PEFT, lo que anade complejidad de despliegue frente a un modelo fusionado. La salida JSON no esta garantizada como valida en todos los casos; se recomienda validacion y reintento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria.
- La model card menciona etiquetas think en el contexto de la generacion, pero no se documenta un modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suleh/specsense-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/suleh/specsense-buyer-queries
- Codigo y reproducibilidad: https://github.com/paras-lehana/specsense
- Modelo en Kaggle: https://www.kaggle.com/models/paraslehana/specsense
- Notebook de evaluacion baseline: https://www.kaggle.com/code/paraslehana/specsense-baseline-eval-qwen3-5-4b-zero-shot
- Notebook de evaluacion del modelo publicado: https://www.kaggle.com/code/paraslehana/specsense-eval-run-c-released
- Ablacion LR 1e-5: https://www.kaggle.com/code/paraslehana/specsense-eval-qwen3-5-4b-lora
- Ablacion solo sintetico: https://www.kaggle.com/code/paraslehana/specsense-eval-synthetic-only-ablation
- Dashboard del dataset: https://specsense.adaptionlabs.app
- Video explicativo: https://huggingface.co/spaces/suleh/specsense-explorer/resolve/main/specsense-explainer.mp4
- Video explicativo (Google Drive): https://drive.google.com/file/d/18sKjZvICVofxJVZMSmDZkza7ZiEJMaUg/view
