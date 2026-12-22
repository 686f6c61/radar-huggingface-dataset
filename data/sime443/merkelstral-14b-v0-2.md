# sime443/Merkelstral-14B-v0.2

## Resumen

Merkelstral-14B-v0.2 es un adaptador LoRA de rango 8 (9.830.400 parametros, 39,4 MB en SafeTensors) desarrollado por el usuario sime443 sobre el modelo base Ministral 3 14B Instruct 2512 BF16 de Mistral AI. Su proposito es ajustar el estilo conversacional del modelo base hacia un tono de satira politica y burocracia europea, con una persona portable (persona.json) inspirada en la figura de Angela Merkel, sin afiliacion oficial alguna. El adaptador modifica unicamente las proyecciones de atencion del backbone de lenguaje (160 proyecciones, 320 tensores verificados), dejando intactos los pesos del modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fine-tuning ligero con PEFT sobre un modelo multimodal de 14B, incluyendo detalles practicos del cargador (mapeo de `model.layers.` a `model.language_model.layers.`), y por otro, sirve como ejemplo de evaluacion de memorizacion (489 extractos del corpus de entrenamiento, sin coincidencias de diez palabras consecutivas) y de gestion de licencias (WTFPL v2 para las contribuciones originales, Apache 2.0 para el base). El adaptador esta pensado para conversacion ludica y experimentos de estilo, no para produccion factual.

El modelo soporta aleman, ingles y croata, con una ventana de contexto de 4.096 tokens en el script de chat incluido, y se distribuye como adaptador PEFT sin pesos fusionados ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre transformer multimodal Ministral 3 14B Instruct 2512 BF16 |
| Parametros totales | 9.830.400 parametros del adaptador (modelo base: 14B, no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el script de chat incluido (limite de entrada configurado); contexto nativo del base: no disponible |
| Tipos de cuantizacion | 4-bit NF4 con computo BF16 en el runner de ejemplo; el adaptador se distribuye en SafeTensors (BF16) |
| Idiomas soportados | Aleman (de), ingles (en), croata (hr) |
| Licencia | WTFPL v2 para las contribuciones originales; Apache 2.0 para el modelo base Ministral |
| Formato de pesos | SafeTensors (adaptador PEFT); pesos base en BF16 en seis shards (~28 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con 9.830.400 parametros entrenado con QLoRA sobre el backbone de lenguaje de Ministral 3 14B Instruct 2512 BF16 (commit e4cc0348). El entrenamiento se aplico exclusivamente a las 160 proyecciones de atencion del modelo de lenguaje; el cargador incluido remapea `model.layers.` a `model.language_model.layers.` en memoria y verifica los 320 tensores cargados contra el archivo. El modelo base es multimodal, pero el adaptador no toca las proyecciones de vision.

Los datos de entrenamiento provienen de texto filtrado del Merkel Podcast Corpus y de dialogos originales escritos por IA. Los splits, el enmascaramiento y la evaluacion se documentan en METHOD.md, y el codigo de referencia de entrenamiento en recipe.py. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO. La evaluacion incluye 18 prompts de chat (checks.json) y 5.085 continuaciones de podcast (EVALUATION.md). Se realizo una prueba de memorizacion sobre los 489 extractos de entrenamiento con tres prompts y dos intensidades de LoRA: ninguna produjo diez palabras consecutivas del texto no visto, y la coincidencia exacta mas larga fue de siete palabras, tambien producida por el modelo base.

## Capacidades

- Generacion de texto conversacional en aleman, ingles y croata.
- Persona portable (persona.json) con estilo de satira burocratica europea, activa incluso con intensidad de adaptador a cero.
- Conversacion multi-turno con hasta seis intercambios previos en memoria (script de chat incluido).
- Ajuste de intensidad del adaptador entre 0 y 1 mediante `--scale`.
- Ejecucion local en una GPU NVIDIA compatible con BF16.
- No dispone de modelo de voz, microfono ni acceso a habla.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Conversacion ludica y satira politica: el adaptador reproduce un estilo burocratico y humoristico en aleman e ingles, adecuado para demos y prototipos de entretenimiento, no para comunicacion oficial.
- Experimentos de estilo y persona: investigadores pueden estudiar como un LoRA de rango 8 modifica el tono del modelo base sin alterar los pesos originales, usando `--scale` para interpolar entre el base y el adaptador.
- Evaluacion de memorizacion en fine-tuning ligero: el repositorio incluye un diseno de prueba reproducible (489 extractos, tres prompts, dos intensidades) util como referencia metodologica para otros adaptadores.
- Docencia sobre PEFT y QLoRA: el codigo (recipe.py, verify.py, chat.py) sirve como ejemplo practico de carga de adaptadores sobre modelos multimodales con remapeo de capas.
- Prototipos multilingues de bajo coste: al requerir solo un adaptador de 39,4 MB sobre un base BF16, permite probar variantes de estilo sin duplicar el checkpoint de 28 GB.
- Investigacion sobre atribucion y licencias: el repositorio separa explicitamente las contribuciones originales (WTFPL v2) del modelo base (Apache 2.0) y excluye los transcripciones del corpus, lo que lo convierte en un caso de estudio de gestion de derechos en adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion documentada se limita a 18 prompts de chat, 5.085 continuaciones de podcast y una prueba de memorizacion sobre 489 extractos, sin metricas numericas comparables (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no medida en la informacion disponible; el ejemplo se probo en una RTX 5090 con el base en BF16 y el adaptador en 4-bit NF4 con computo BF16.
- GPU recomendadas: cualquier GPU NVIDIA compatible con BF16; el entorno probado fue Windows 11, Python 3.11, CUDA 13.0 y PyTorch 2.14.1.
- Cabe en GPU consumer: si, el ejemplo se ejecuto en una RTX 5090; no se documenta el minimo de VRAM ni el comportamiento en GPUs de gama inferior.
- Espacio en disco: aproximadamente 28 GB para los seis shards del checkpoint base BF16, mas el entorno Python y el adaptador de 39,4 MB.
- Opciones de despliegue: script propio chat.py con Transformers y PEFT; los widgets genericos de Hub, los checkpoints fusionados, otras variantes del base y la carga directa en GGUF quedan fuera del camino probado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merkelstral-14B-v0.2 | Adaptador LoRA de 9,83 M sobre base de 14B | 4.096 tokens en el script de chat | Sin benchmarks publicados; evaluacion cualitativa y prueba de memorizacion | WTFPL v2 (adaptador) / Apache 2.0 (base) | Hugging Face, 16 descargas, 0 likes |
| Ministral 3 14B Instruct 2512 BF16 | 14B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (modelo base oficial de Mistral AI) |
| Otros adaptadores LoRA sobre Ministral 3 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede malinterpretar restricciones, inventar detalles o cometer errores gramaticales, especialmente en croata.
- No puede verificar hechos actuales, hablar en nombre de una figura publica ni aportar recuerdos privados.
- Las respuestas son ficcion generada; nunca deben presentarse como citas autenticas, avales u comunicaciones oficiales de Angela Merkel.
- La prueba de memorizacion no garantiza ausencia total de recuperacion de texto fuente con otros prompts o configuraciones.
- La licencia WTFPL v2 cubre solo las contribuciones originales del autor; el modelo base sigue bajo Apache 2.0 y el proyecto no concede derechos sobre las transcripciones del podcast ni sobre material de terceros.
- El adaptador no esta probado con widgets genericos de Hub, checkpoints fusionados, otras variantes del base ni carga directa en GGUF.
- El script de chat no persiste el historial de conversacion y recorta turnos antiguos para ajustarse a 4.096 tokens de entrada.
- No se documentan capacidades de tool calling, agentes, vision ni audio en el adaptador.
- El minimo de VRAM no fue medido; el ejemplo se probo solo en una RTX 5090.

## Enlaces

- Hugging Face: https://huggingface.co/sime443/Merkelstral-14B-v0.2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Commit fijado del base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16/tree/e4cc03482199411cf0051723b3303e2c6a93c8b6
- Guia de instalacion de PyTorch: https://pytorch.org/get-started/previous-versions/
- Archivos del repositorio citados en la model card: chat.py, verify.py, persona.json, checks.json, EVALUATION.md, METHOD.md, recipe.py, LICENSE, BASE-LICENSE.txt (disponibles en el repositorio de Hugging Face)
