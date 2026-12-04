# shiva123782/my-finetuned-model

## Resumen

`shiva123782/my-finetuned-model` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario `shiva123782` a través de la plataforma Kaveri AI V3 en modalidad BYOC (bring your own compute). El modelo se ha entrenado con la técnica QLoRA sobre el dataset `yahma/alpaca-cleaned` y se distribuye como pesos completos fusionados (`model.safetensors`), no como adaptadores separados, lo que permite cargarlo directamente con `transformers`.

Se trata de un modelo pequeno (0,5 mil millones de parametros) orientado a generacion de texto conversacional, heredando la arquitectura transformer decoder-only de la familia Qwen2.5. Su interes practico es limitado: es un experimento de fine-tuning de bajo coste ejecutado sobre una GPU T4 de Kaggle, sin resultados de evaluacion publicados ni datos de rendimiento verificables. Resulta util como ejemplo reproducible de pipeline QLoRA y como modelo de juguete para pruebas de integracion, pero no esta pensado para cargas de produccion exigentes.

La relevancia del modelo reside en su trazabilidad: la model card documenta el metodo de entrenamiento (QLoRA con rango 16, alpha 32, cuantizacion 4-bit NF4), las epocas (3) y el origen de los pesos, ademas de incluir artefactos como `train_byoc.py`, `Modelfile` y un `EU_AI_ACT_MODEL_CARD.md`. No obstante, no se han publicado metricas de calidad ni detalles sobre el volumen efectivo de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); pesos exportados en safetensors (fp16 segun el ejemplo de la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only con atencion causal estandar y 0,5 mil millones de parametros. Sobre esa base se aplico un ajuste fino supervisado con QLoRA: cuantizacion del modelo base en 4-bit NF4, adaptadores de bajo rango con rango 16 y alpha 32, y entrenamiento durante 3 epocas sobre el dataset `yahma/alpaca-cleaned` (aproximadamente 51 000 ejemplos de instrucciones en formato Alpaca, aunque el numero exacto de tokens procesados no se documenta).

Tras el entrenamiento, los adaptadores se fusionaron con `merge_and_unload()` para producir un checkpoint de pesos completos, lo que simplifica el despliegue pero impide separar el adaptador del modelo base. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales mas alla del propio ajuste del modelo base. La model card menciona artefactos de cumplimiento (certificado de privacidad, manifiesto de sincronizacion, firma BLA) que no afectan a las capacidades tecnicas del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Seguimiento de instrucciones en formato Alpaca (pregunta-respuesta), reforzado por el dataset de ajuste.
- Generacion de codigo basica y resolucion de tareas sencillas de matematicas, limitada por el tamano del modelo (0,5B).
- Soporte de plantilla de chat mediante `chat_template.jinja` incluido en el repositorio.
- Compatibilidad con `transformers` y con el formato `Modelfile` para Ollama.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues no confirmadas; el dataset de ajuste es predominantemente en ingles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede cargarse en una GPU consumer y servir respuestas de chat basicas para validar interfaces y flujos de producto antes de invertir en modelos mayores.
- Pruebas de integracion en pipelines de `transformers`: sirve como modelo de sustitucion (mock) para verificar codigo de inferencia, plantillas de chat y gestion de tokens sin coste de computo elevado.
- Educacion y experimentacion con QLoRA: el repositorio incluye `train_byoc.py`, lo que permite reproducir el pipeline de ajuste en una T4 de Kaggle y estudiar el efecto del rango, alpha y epocas.
- Generacion de texto de baja latencia en dispositivos con recursos limitados: al tener 0,5B parametros, cabe en CPU o en GPUs de gama baja para tareas de autocompletado o resumen corto.
- Despliegue local con Ollama: el `Modelfile` incluido permite empaquetar el modelo para uso offline en estaciones de trabajo.
- Base para fine-tunings posteriores: al ser un checkpoint fusionado con licencia Apache 2.0, puede reutilizarse como punto de partida para nuevos ajustes en dominios especificos.
- Evaluacion comparativa de tecnicas de ajuste: util como referencia de linea base en experimentos academicos sobre QLoRA con datasets pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB de pesos mas overhead de activaciones y cache KV; en la practica, 2-4 GB son suficientes.
- VRAM estimada en cuantizacion 4-bit: por debajo de 1 GB de pesos, aunque no se distribuyen pesos GGUF oficiales en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo base se entreno en una T4 de Kaggle (16 GB).
- Cabe en GPUs consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU para inferencia lenta.
- Opciones de despliegue: `transformers` (recomendado por la model card), Ollama mediante el `Modelfile` incluido, y potencialmente llama.cpp o vLLM si se convierten los pesos (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shiva123782/my-finetuned-model | 0,5B | No disponible (base: 32 768) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| TinyLlama-1.1B-Chat | 1,1B | 2 048 tokens | Apache 2.0 | Hugging Face, comunidad amplia |

El modelo no aporta ventajas medibles frente a su base original; su unico diferenciador es el ajuste sobre Alpaca, cuyo impacto en calidad no esta cuantificado. Para uso real se recomienda partir directamente de `Qwen2.5-0.5B-Instruct` o de variantes mayores de la misma familia.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad, sesgos ni robustez; el rendimiento real es desconocido.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el tamano reducido (0,5B) y el dataset de ajuste limitado.
- El ajuste sobre `yahma/alpaca-cleaned` puede introducir sesgos del dataset original (predominantemente en ingles y con estilo de respuestas cortas).
- Idiomas soportados no documentados; el uso en castellano no esta validado.
- Aunque la licencia es Apache 2.0, la model card incluye artefactos de cumplimiento (EU AI Act, DPDP) que no sustituyen una evaluacion legal propia para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso comunitario ni mantenimiento.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la mayoria de referencias, lo que sugiere posibles inconsistencias en los metadatos.
- No se distribuyen pesos cuantizados GGUF oficiales; el despliegue en llama.cpp requeriria conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/my-finetuned-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Repositorio de Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Documentacion de QLoRA (paper): https://arxiv.org/abs/2305.14314
- Documentacion de transformers: https://huggingface.co/docs/transformers
