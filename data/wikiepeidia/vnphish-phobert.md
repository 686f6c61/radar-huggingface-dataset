# wikiepeidia/vnphish-phobert

## Resumen

vnphish-phobert es un clasificador de texto en vietnamita especializado en detectar mensajes de phishing financiero. Se trata de un fine-tuning del modelo base vinai/phobert-base-v2, un transformer encoder de tipo RoBERTa entrenado especificamente para vietnamita, y ha sido desarrollado por el autor "wikiepeidia" en el marco de una tesis de grado en la Universidad de Ciencia y Tecnologia de Hanoi (USTH, 2026).

El modelo resuelve un problema concreto: clasificar un mensaje en una de cuatro categorias (suplantacion bancaria, ingenieria social via Zalo, estafa de tareas y mensajes benignos). Se presenta como la linea base "solo clasificador" frente a un modelo generativo Qwen3-4B con QLoRA que ademas produce una explicacion del veredicto, lo que permite comparar el rendimiento de un encoder pequeno frente a un LLM en la misma tarea.

Con 135 millones de parametros, un repositorio de 0,5 GB y licencia AGPL-3.0 heredada del modelo base, es un artefacto de investigacion ligero y de bajo coste computacional. Su relevancia es acotada: demuestra que un encoder afinado puede alcanzar metricas muy altas en un conjunto de test pequeno, pero el propio autor advierte que no esta pensado como filtro de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base PhoBERT) |
| Parametros totales | 135.001.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (PhoBERT-base emplea 256 tokens de posicion en su configuracion habitual; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | vinai/phobert-base-v2 |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion sobre PhoBERT-base-v2, un transformer encoder de tipo RoBERTa adaptado al vietnamita. La cabeza de clasificacion mapea la representacion del token especial a cuatro clases: `bank_impersonation`, `zalo_social_engineering`, `task_scam` y `benign`. El preprocesamiento requiere segmentacion de palabras en vietnamita con `underthesea` antes de la tokenizacion, tal como exige PhoBERT.

El conjunto de entrenamiento consta de 1.658 mensajes generados por modelos de lenguaje a partir de avisos publicos de estafas, no recolectados de trafico real. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un encoder de clasificacion). El autor indica que se realizo un unico entrenamiento y una unica evaluacion final sobre un conjunto de test de 220 mensajes.

## Capacidades

- Clasificacion de texto en cuatro categorias de phishing y mensajes benignos en vietnamita.
- Deteccion de suplantacion bancaria en mensajes financieros.
- Deteccion de ingenieria social a traves de la plataforma Zalo.
- Deteccion de estafas basadas en tareas (task scam).
- Procesamiento de vietnamita con segmentacion de palabras previa mediante `underthesea`.
- Salida de etiqueta de clase unica por mensaje (no genera explicaciones; esa funcion corresponde al modelo Qwen3-4B de la tesis).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado preliminar de mensajes en una aplicacion de mensajeria vietnamita: el modelo puede clasificar cada mensaje entrante y marcar los sospechosos antes de que lleguen al usuario, aprovechando su bajo coste computacional de 135 millones de parametros.
- Moderacion de comunidades en linea: integrado como clasificador de primera linea en foros o grupos de Zalo para detectar campanas de ingenieria social y derivar los casos a revision humana.
- Investigacion academica sobre deteccion de phishing en vietnamita: sirve como linea base reproducible frente a modelos generativos en experimentos comparativos, tal como se uso en la tesis de origen.
- Etiquetado asistido de datasets: el modelo puede preetiquetar grandes volumenes de mensajes para que anotadores humanos revisen solo los casos dudosos, reduciendo el coste de construccion de corpus.
- Sistema de alertas en banca movil: clasificacion rapida de mensajes de texto o notificaciones para advertir al cliente cuando el contenido coincide con patrones de suplantacion bancaria.
- Prototipado de pipelines de seguridad: al ser un modelo pequeno y desplegable en CPU, permite iterar rapidamente en entornos de desarrollo sin GPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test retenido (220 mensajes, una unica ejecucion):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9909 |
| Macro F1 | 0,9909 |
| Weighted F1 | 0,9909 |
| Mensajes ilegibles | 0 |
| Mensajes de riesgo clasificados como seguros | 1 |

No se han publicado comparaciones con otros modelos en la informacion disponible, salvo la mencion cualitativa de que supero al modelo Qwen3-4B con QLoRA en esta unica prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (135 millones de parametros), aproximadamente 0,3-0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso CPU son viables.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX Runtime o TorchScript para optimizacion; no se documentan variantes GGUF ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia en CPU deberia ser del orden de milisegundos por mensaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vnphish-phobert | 135 M | no disponible | Clasificacion de phishing en vietnamita | AGPL-3.0 | Hugging Face |
| vinai/phobert-base-v2 | 135 M | no disponible | Modelo base de lenguaje vietnamita | AGPL-3.0 | Hugging Face |
| Qwen3-4B (QLoRA, tesis) | 4 B | no disponible | Clasificacion con explicacion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con 1.658 mensajes generados por modelos de lenguaje a partir de avisos publicos, no con trafico real; el rendimiento en produccion puede degradarse notablemente.
- Un unico entrenamiento y una unica prueba sobre 220 mensajes; la metrica de 0,9909 no es estadisticamente concluyente y no demuestra superioridad frente a otros modelos.
- Un mensaje de riesgo fue clasificado como seguro en el test, lo que evidencia falsos negativos con consecuencias potencialmente graves.
- Es un artefacto de investigacion, no un filtro de produccion; el propio autor lo advierte.
- Licencia AGPL-3.0: cualquier uso en red obliga a liberar el codigo fuente derivado, lo que puede ser incompatible con productos comerciales cerrados.
- Solo soporta vietnamita y requiere segmentacion de palabras previa con `underthesea`; no funciona correctamente sin ese preprocesamiento.
- No genera explicaciones ni soporta razonamiento multi-paso; es exclusivamente un clasificador.
- Riesgo de sesgo derivado del dataset sintetico y de los avisos publicos utilizados como fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wikiepeidia/vnphish-phobert
- Dataset: https://huggingface.co/datasets/wikiepeidia/vnphish-dataset
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
