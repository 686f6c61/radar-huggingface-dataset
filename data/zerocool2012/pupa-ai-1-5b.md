# ZeroCool2012/pupa-ai-1.5b

## Resumen

Pupa-ai-1.5b es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario ZeroCool2012 en Hugging Face. Se trata de un modelo de generacion de texto de tipo decoder-only con arquitectura Qwen2, derivado directamente de la version cuantizada en 4 bits de Unsloth del modelo instructivo original de Alibaba. El modelo cuenta con 1.543.714.304 parametros totales y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se ha entrenado utilizando las herramientas de Unsloth y la libreria TRL de Hugging Face, lo que, segun la model card, permite un entrenamiento "2x mas rapido". La model card es extremadamente escueta y no aporta informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni el proceso de alineacion. Esto limita considerablemente la evaluacion rigurosa del modelo.

La relevancia de este modelo es limitada en el ecosistema actual: se trata de un ajuste fino de un modelo pequeno (1.5B) con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Su interes principal radica en servir como ejemplo de flujo de trabajo de fine-tuning con Unsloth sobre Qwen2.5, mas que como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (decoder-only transformer) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens segun el modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el modelo base se entreno desde una version bnb-4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, heredada del modelo base Qwen2.5-1.5B-Instruct de Alibaba. No se trata de una arquitectura MoE ni hibrida. El ajuste fino se realizo partiendo de la version cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`), lo que implica que el punto de partida ya estaba cuantizado con bitsandbytes.

El entrenamiento se llevo a cabo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO o cualquier otra tecnica de alineacion, ni si se utilizo LoRA/QLoRA o un ajuste completo. La unica innovacion tecnica mencionada es el uso de Unsloth para acelerar el entrenamiento, sin mas detalles cuantitativos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instructivo.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1.5B parametros.
- Generacion de codigo y matematicas basicas (capacidad heredada de Qwen2.5-1.5B-Instruct, no verificada en este ajuste).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: la model card solo declara ingles (`en`); no se confirman otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: al ser un modelo de 1.5B parametros, puede desplegarse en hardware modesto para validar flujos de dialogo antes de escalar a modelos mayores.
- Experimentacion academica con fine-tuning: sirve como ejemplo reproducible de ajuste fino con Unsloth y TRL sobre Qwen2.5, util para investigadores que quieran replicar el pipeline.
- Generacion de texto en entornos con recursos limitados: su tamano permite ejecucion en GPU de consumo, adecuado para demos y pruebas locales.
- Clasificacion y etiquetado de texto simple: puede emplearse para tareas de extraccion o categorizacion en ingles con prompts adecuados.
- Generacion de respuestas cortas en chatbots de bajo coste: para aplicaciones donde la latencia y el coste importan mas que la calidad puntera.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0, puede servir como punto de partida para fine-tunings especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 (1.5B parametros), y alrededor de 1-2 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM (RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pupa-ai-1.5b | 1.543.714.304 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face (modelo base, ampliamente usado) |
| Llama-3.2-1B-Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-1.5B-Instruct es la alternativa mas directa y cuenta con documentacion y benchmarks publicados. Llama-3.2-1B-Instruct y SmolLM2-1.7B-Instruct son alternativas de tamano similar con mayor soporte comunitario. No se dispone de datos de rendimiento de Pupa-ai-1.5b para comparar cuantitativamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: elevado en modelos de 1.5B parametros, especialmente sin datos de alineacion documentados.
- Limitaciones de contexto o idioma: la model card solo declara ingles; el contexto no se especifica en esta ficha (aunque el modelo base soporta 32.768 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta el dataset de fine-tuning, lo que puede plantear dudas sobre la procedencia de los datos.
- Caveats para produccion: cero descargas y cero likes indican ausencia de validacion comunitaria; la model card es minima y no hay benchmarks, por lo que no se recomienda su uso en produccion sin evaluacion previa.
- El entrenamiento partio de una version cuantizada en 4 bits, lo que puede introducir perdida de calidad respecto al modelo original en fp16/bf16.

## Enlaces

- Hugging Face: https://huggingface.co/ZeroCool2012/pupa-ai-1.5b
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
