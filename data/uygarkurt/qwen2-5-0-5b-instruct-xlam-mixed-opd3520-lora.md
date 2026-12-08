# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd3520-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-opd3520-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador se ha entrenado específicamente para mejorar el tool calling estructurado y la capacidad de abstención cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. El entrenamiento se realizó con la técnica de destilación on-policy (OPD), partiendo directamente del modelo instructivo base y usando Qwen2.5-3B-Instruct como profesor congelado.

La relevancia de esta ficha reside en que demuestra un flujo de especialización de bajo coste: 3.520 actualizaciones de OPD en 1,5 horas sobre una GPU de consumo, según el artículo asociado. El adaptador mejora métricas de tool calling como la precisión exacta de llamada (xLAM ETC, de 62,61% a 64,96%) y la precisión de nombre de función (xLAM FNA, de 86,57% a 90,06%), a costa de un descenso en la detección de irrelevancia (de 66,93% a 52,67%).

El modelo es un adaptador PEFT, no un modelo completo: debe cargarse sobre Qwen/Qwen2.5-0.5B-Instruct. Está orientado a inglés, tiene un pipeline de text-generation y su licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. El entrenamiento utiliza destilación on-policy (OPD): el estudiante (el adaptador sobre el modelo base) genera sus propias respuestas y aprende de las probabilidades por token del profesor congelado Qwen2.5-3B-Instruct. Se realizaron 3.520 actualizaciones de OPD sobre el dataset uygarkurt/xlam-tool-calling-mixed, con un tiempo de bucle de entrenamiento de 1,5 horas (excluyendo carga de modelos, preparación de datos y evaluación externa).

El dataset mezcla ejemplos de tool calling de xLAM y está diseñado para entrenar tanto la llamada estructurada a funciones como la abstención ante herramientas irrelevantes. La evaluación de xLAM se realizó con scripts propios del repositorio Post-Training Lab, sobre el split de test del dataset mixto, con 2.546 ejemplos evaluados y 743 descartados por el límite de 640 tokens de prompt. No se especifican detalles adicionales sobre hiperparámetros del LoRA (rango, alpha, dropout) ni sobre la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, con mejora medida en precisión exacta de llamada (xLAM ETC 64,96%) y precisión de nombre de función (xLAM FNA 90,06%).
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no invocar funciones cuando las herramientas ofrecidas no son pertinentes (aunque la métrica de irrelevancia baja respecto al base).
- Razonamiento y matemáticas básicas: heredadas del modelo base, con MMLU 41,99% y MATH-500 14,60%.
- Seguimiento de instrucciones: IFEval prompt-level strict accuracy del 28,10%.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo thinking.

## Casos de uso

- Enrutamiento de consultas a APIs: el adaptador puede decidir si una consulta del usuario debe traducirse en una llamada a función y seleccionar el nombre de función correcto, útil en asistentes que deben elegir entre varias herramientas disponibles.
- Abstención en sistemas de atención al cliente: cuando las herramientas ofrecidas no cubren la consulta, el modelo está entrenado para no forzar una llamada, reduciendo invocaciones erróneas en producción.
- Prototipado de agentes en GPU de consumo: al ser un adaptador de 0,5B entrenado en 1,5 horas, sirve para iterar rápidamente sobre pipelines de tool calling antes de escalar a modelos mayores.
- Extracción estructurada de parámetros: generar argumentos JSON para funciones a partir de lenguaje natural en flujos de automatización internos.
- Evaluación comparativa de técnicas de post-entrenamiento: el adaptador y su artículo asociado sirven como referencia reproducible para estudiar OPD frente a fine-tuning supervisado o RLHF en modelos pequeños.
- Filtrado de intenciones en asistentes de voz o chat: usar la señal de relevancia/irrelevancia para derivar consultas fuera de dominio a un humano o a otro sistema.
- Docencia e investigación: caso de estudio de especialización de un modelo de 0,5B con un profesor de 3B y bajo presupuesto de cómputo.

## Benchmarks y rendimiento

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04% | 15,80% | 26,80% | 62,61% | 86,57% | 50,28% | 77,78% | 66,93% |
| OPD (este adaptador) | 41,99% | 14,60% | 28,10% | 64,96% | 90,06% | 54,45% | 88,89% | 52,67% |

Los datos provienen de la model card. xLAM ETC es precisión exacta de llamada a herramienta; xLAM FNA es precisión de nombre de función; BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa prompt-level strict accuracy. Son agregados específicos del estudio, no comparables directamente con cifras oficiales de los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA añade una cantidad mínima. En cuantización de 4 bits cabría holgadamente en GPUs de 4-6 GB, aunque no se especifican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para pruebas.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), llama.cpp u Ollama tras fusionar y convertir el adaptador, vLLM y TGI tras fusionar los pesos. El repositorio solo distribuye pesos del adaptador en safetensors.
- Latencia y throughput: no disponibles. El único dato de tiempo es el de entrenamiento (1,5 horas para 3.520 actualizaciones de OPD en una GPU de consumo, según el artículo citado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B + LoRA | no disponible | Sí, especializado (xLAM ETC 64,96%) | no disponible | Hugging Face, 50 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | hasta 32.768 tokens (según Qwen, no confirmado en esta ficha) | Genérico (xLAM ETC 62,61%) | Apache 2.0 (según Qwen, no confirmado aquí) | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct (profesor) | 3B | hasta 32.768 tokens (según Qwen) | Genérico | Apache 2.0 (según Qwen) | Hugging Face |
| xLAM-1B / xLAM-7B (Salesforce) | 1B / 7B | no disponible | Especializado en tool calling | no disponible en esta ficha | Hugging Face |

La comparación con xLAM se incluye por categoría (tool calling), pero no se dispone de métricas cruzadas en la información proporcionada. No se han publicado comparativas directas de este adaptador frente a otros modelos en la model card.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autónoma, requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar el adaptador con PEFT.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Solo inglés: la model card declara únicamente el idioma en.
- Descenso en la detección de irrelevancia: la métrica Irrelevance cae de 66,93% a 52,67%, por lo que el modelo tiende más a invocar herramientas cuando no debería; conviene calibrar un umbral o añadir una capa de validación.
- Ligero descenso en MMLU (42,04% a 41,99%) y MATH-500 (15,80% a 14,60%): la especialización en tool calling no mejora el razonamiento general.
- Riesgo de alucinación inherente a un modelo de 0,5B: nombres de función y argumentos pueden ser plausibles pero incorrectos; se recomienda validación estructural (esquema JSON) en producción.
- Límite de prompt de 640 tokens en la evaluación: 743 ejemplos del test fueron descartados, lo que sugiere que el modelo no se evaluó en contextos largos.
- Benchmarks específicos del estudio: los agregados de BFCL, Relevance e Irrelevance no son directamente comparables con cifras oficiales.
- Sin datos de sesgos, toxicidad o robustez adversarial en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd3520-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Artículo citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
