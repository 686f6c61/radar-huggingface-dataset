# onnx-community/llm-authorship-roberta-ONNX

## Resumen

`onnx-community/llm-authorship-roberta-ONNX` es la version en formato ONNX del modelo `ArjunGangwar1/llm-authorship-roberta`, un clasificador de texto basado en `roberta-base` afinado para atribucion de autoria: identifica cual de 12 modelos de lenguaje (o un humano) ha escrito un fragmento de texto. El modelo original lo desarrollo Arjun Gangwar y la conversion a ONNX la realiza automaticamente la comunidad `onnx-community` mediante su Space de conversion, con el objetivo de habilitar su ejecucion en entornos JavaScript/TypeScript a traves de Transformers.js.

El problema que resuelve es la deteccion y atribucion de texto generado por IA a nivel de autor concreto, no solo la clasificacion binaria humano/maquina. Se entrena sobre el dataset RAID (796.800 ejemplos de entrenamiento y 49.800 de test, con 12 clases balanceadas) y alcanza un 86,51 % de accuracy y un macro F1 de 0,865 en el conjunto de test. Es relevante para tareas de moderacion, analisis forense de texto, investigacion sobre procedencia de contenido y verificacion de autoria en plataformas donde conviven textos humanos y generados por distintos LLM.

La arquitectura es un transformer encoder RoBERTa-base con cabeza de clasificacion de 13 clases, ventana de contexto de 256 tokens y licencia MIT. El repo ONNX ocupa 1,5 GB e incluye los pesos cuantizados y sin cuantizar para su uso con Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con cabeza de clasificacion de secuencia |
| Parametros totales | no disponible (roberta-base, ~125 M en el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo incluye variantes ONNX cuantizadas segun los tags `base_model:quantized:...`, pero no se detallan los tipos exactos) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (para Transformers.js); el modelo base original en safetensors/PyTorch |
| Pipeline | text-classification |
| Numero de clases | 13 (12 LLM + human) |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base`, un transformer encoder de 12 capas con atencion bidireccional, y le anade una cabeza de clasificacion de secuencia con 13 salidas correspondientes a las clases `chatgpt`, `cohere`, `cohere-chat`, `gpt2`, `gpt3`, `gpt4`, `human`, `llama-chat`, `mistral`, `mistral-chat`, `mpt` y `mpt-chat`. El entrenamiento se realizo durante 3 epocas en precision fp16, con max_len de 256, learning rate de 2e-5 y sobre el dataset RAID (796.800 ejemplos de entrenamiento y 49.800 de test, 12 clases balanceadas). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo discriminativo de clasificacion.

La innovacion principal no es arquitectonica sino de tarea: la atribucion multi-clase de autoria entre modelos concretos, incluyendo la distincion entre variantes base y chat del mismo modelo (por ejemplo, `mistral` frente a `mistral-chat`). Segun la model card, las clases mas dificiles son precisamente esos pares base-vs-chat, que comparten vocabulario pero difieren en estilo. La version ONNX se genera de forma automatica mediante el Space `onnx-community/convert-to-onnx` y se distribuye con la libreria `transformers.js` para inferencia en navegador o Node.js.

## Capacidades

- Clasificacion de texto en 13 clases: atribucion a 12 LLM concretos (`chatgpt`, `cohere`, `cohere-chat`, `gpt2`, `gpt3`, `gpt4`, `llama-chat`, `mistral`, `mistral-chat`, `mpt`, `mpt-chat`) o a `human`.
- Deteccion de texto generado por IA (clase `human` frente al resto).
- Atribucion de autoria a nivel de modelo concreto, no solo binaria humano/maquina.
- Salida con probabilidades por clase (softmax sobre los logits), lo que permite umbrales de confianza y analisis de incertidumbre.
- Ejecucion en navegador y en Node.js mediante Transformers.js (pipeline `text-classification`).
- Capacidad multilingue: no, solo ingles (`language: en`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo puramente discriminativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar envios de usuarios para detectar si el texto procede de un LLM concreto y aplicar politicas diferenciadas (por ejemplo, exigir etiquetado de contenido generado por IA). La ventana de 256 tokens es adecuada para comentarios y publicaciones cortas.
- Analisis forense de documentos: dado un texto sospechoso, estimar la probabilidad de que haya sido generado por GPT-4, ChatGPT, Mistral u otro modelo, como senal complementaria en investigaciones de autoria.
- Investigacion academica sobre procedencia de contenido: usar las probabilidades por clase para estudiar la mezcla de modelos en corpus mixtos, con la ventaja de que el modelo se entreno sobre RAID con 12 clases balanceadas.
- Verificacion de autoria en entornos educativos: detectar si un trabajo corto (ensayo, respuesta de examen de menos de 256 tokens) fue generado por un LLM y, potencialmente, identificar cual, como primer filtro antes de una revision humana.
- Integracion en aplicaciones web sin backend: al estar en ONNX y pensado para Transformers.js, puede ejecutarse en el navegador del cliente para clasificar texto sin enviar datos a un servidor, util en herramientas de privacidad o extensiones de navegador.
- Filtrado en pipelines de datos: etiquetar grandes volumenes de texto (foros, resenas, redes sociales) para separar contenido humano de contenido generado por IA y por que modelo, antes de entrenar otros modelos o de analizar tendencias.
- Auditoria de contenido en medios: comprobar articulos o notas de prensa breves para detectar posible generacion automatica y atribuir el modelo de origen como parte de un flujo de verificacion editorial.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test) | 86,51 % |
| Macro F1 (test) | 0,865 |
| F1 clase `gpt3` | 0,94 |
| F1 clase `cohere` | 0,90 |
| F1 clase `gpt4` | 0,90 |
| F1 clase `human` | 0,89 |
| F1 clase `llama-chat` | 0,88 |
| F1 clase `gpt2` | 0,87 |
| F1 clase `chatgpt` | 0,87 |
| F1 clase `mpt` | 0,86 |
| F1 clase `mpt-chat` | 0,84 |
| F1 clase `mistral` | 0,83 |
| F1 clase `cohere-chat` | 0,81 |
| F1 clase `mistral-chat` | 0,80 |

No se han publicado resultados de benchmarks comparativos con otros modelos de atribucion de autoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un RoBERTa-base (~125 M de parametros), la inferencia en fp32 requiere aproximadamente 0,5-1 GB de VRAM; en fp16 o cuantizado, por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU sin problema para volumenes moderados. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU y en navegador.
- Opciones de despliegue: Transformers.js (objetivo principal de esta version ONNX), ONNX Runtime, y el modelo base original mediante la libreria `transformers` de Hugging Face (PyTorch). No se mencionan despliegues con vLLM, TGI ni llama.cpp, que no aplican a un encoder de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un encoder de 125 M de parametros con secuencias de 256 tokens, la latencia esperada es de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `onnx-community/llm-authorship-roberta-ONNX` | Clasificador de autoria (13 clases) | ~125 M (roberta-base) | 256 tokens | Accuracy 86,51 %, macro F1 0,865 | MIT | Hugging Face (ONNX, Transformers.js) |
| `ArjunGangwar1/llm-authorship-roberta` | Clasificador de autoria (13 clases) | ~125 M (roberta-base) | 256 tokens | Mismo modelo base, mismas metricas | MIT | Hugging Face (PyTorch) |
| Detectores binarios humano/IA (p. ej. clasificadores RoBERTa afinados en deteccion de IA) | Clasificador binario | ~125 M | variable | no disponible en esta ficha | variable | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion entre la version ONNX y el modelo base original, que comparten arquitectura y metricas, diferenciandose solo en el formato de pesos y el entorno de ejecucion.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); el rendimiento en otros idiomas no esta garantizado ni documentado.
- Ventana de contexto limitada a 256 tokens: los textos mas largos se truncan, lo que puede degradar la clasificacion en documentos extensos.
- Las clases base-vs-chat del mismo modelo (`mistral` frente a `mistral-chat`, `cohere` frente a `cohere-chat`) son las mas dificiles, con F1 de 0,80-0,83, por lo que la atribucion fina entre variantes puede ser poco fiable.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos: un texto humano puede clasificarse como generado por un LLM y viceversa, con una accuracy global del 86,51 % que deja margen de error notable.
- El modelo se entreno sobre el dataset RAID con una lista cerrada de 12 LLM; textos generados por modelos mas recientes o no incluidos en RAID no tienen clase propia y se forzaran a una de las 13 existentes.
- La version ONNX se genera automaticamente; no se documenta una validacion exhaustiva de que las metricas se mantengan identicas tras la conversion y cuantizacion.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero se recomienda citar el modelo original y revisar los terminos del dataset RAID para usos derivados.
- En produccion, conviene tratar la salida como senal probabilistica (usar umbrales de confianza) y no como veredicto definitivo de autoria.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/onnx-community/llm-authorship-roberta-ONNX
- Modelo base original: https://huggingface.co/ArjunGangwar1/llm-authorship-roberta
- Space de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentacion del pipeline de Transformers.js: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.TextClassificationPipeline
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Codigo del proyecto: https://github.com/Arjun-Gangwar1/llm-authorship-attribution
