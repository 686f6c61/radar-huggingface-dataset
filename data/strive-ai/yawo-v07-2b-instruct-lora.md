# Strive-ai/Yawo-V07-2B-Instruct-LoRA

## Resumen

Yawo V07 2B Instruct LoRA es un adaptador LoRA de instrucción en ewé (lengua gbe hablada en Ghana y Togo) desarrollado por Strive AI. No es un modelo autónomo: es la versión sin fusionar de Yawo V07, pensada para aplicarse sobre el modelo base cuantizado en 4 bits `unsloth/gemma-2-2b-it-bnb-4bit` (una variante de Gemma 2 2B Instruct). El repositorio incluye el adaptador, el tokenizador, la plantilla de chat y ocho checkpoints intermedios del entrenamiento.

El objetivo es dotar a un modelo de 2B parámetros de capacidades conversacionales en ewé mediante ajuste supervisado (SFT). Su relevancia radica en que el ewé es un idioma con recursos muy limitados, por lo que adaptar un modelo abierto pequeño con LoRA resulta una vía práctica para despliegue en entornos con pocos recursos de cómputo. Para inferencia sencilla, el autor recomienda el repositorio fusionado `Strive-ai/Yawo-V07-2B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (r=64, alpha=128, dropout=0, 7 modulos: q, k, v, o, gate, up, down) |
| Parametros totales | No disponible (modelo base Gemma 2 2B; el adaptador LoRA no desglosa su tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la informacion proporcionada (heredada de Gemma 2 2B Instruct) |
| Tipos de cuantizacion | No disponible como opcion del adaptador; el base objetivo esta cuantizado en 4 bits (bnb-4bit) |
| Idiomas soportados | Ewe (`ee`) |
| Licencia | Gemma Terms of Use (https://ai.google.dev/gemma/terms) |
| Formato de pesos | Safetensors (PEFT/LoRA adapter, `adapter_model.safetensors` + `adapter_config.json`); tokenizer.json, tokenizer_config.json, chat_template.jinja, training_args.bin y 8 checkpoints |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 2 2B Instruct, un transformer decoder-only de 2B parametros. El LoRA se configura con rango 64, alpha 128, dropout 0 y afecta a siete modulos de proyeccion (q, k, v, o, gate, up, down). El entrenamiento se realizo con SFT usando TRL 0.24.0, Transformers 5.3.0 y PyTorch 2.10.0, sobre el base cuantizado en 4 bits de Unsloth.

Se registraron 1887 pasos de entrenamiento (3 epocas), con ocho checkpoints (250 a 1887). La perdida de entrenamiento final fue de 0,2101 en el paso 1887. El adaptador en la raiz coincide en SHA-256 con el checkpoint 1887. No se registraron evaluaciones en los checkpoints ni resultados sobre EweBench.

## Capacidades

- Generacion de texto conversacional en ewé.
- Soporte de chat estructurado mediante la plantilla `chat_template.jinja` incluida en el repositorio.
- Inferencia sobre un modelo base Gemma 2 2B Instruct, heredando sus capacidades de generacion, razonamiento basico y codigo en la medida en que el modelo base las tenga.
- Ajuste especifico de dominio linguistico al ewé mediante LoRA.
- No se documenta soporte de tool calling, function calling, agentes o capacidades multimodales en la informacion proporcionada.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistentes conversacionales en ewé: el modelo puede gestionar dialogos multi-turno en ewé gracias a la plantilla de chat incluida y al modelo base instruct.
- Traduccion asistida en flujos de trabajo human-in-the-loop: util para pre-traduccion en textos cortos del ewé donde no existen modelos especializados abundantes.
- Educacion linguistica: generacion de ejercicios, definiciones y respuestas sencillas en ewé para plataformas de aprendizaje de la lengua.
- Contenido local de bajo coste: redaccion de avisos, mensajes institucionales o publicaciones sencillas en ewé, con verificacion humana posterior.
- Despliegue en hardware modesto: al aplicarse sobre un base de 2B cuantizado en 4 bits, puede ejecutarse en tarjetas consumer, adecuado para ONG o proyectos con presupuesto limitado.
- Investigacion sobre adaptacion de modelos a idiomas de bajos recursos: el repositorio ofrece el adaptador y checkpoints para analizar la evolucion del entrenamiento y la transferencia lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado con EweBench.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| EweBench | No evaluado | no disponible |
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra exacta. El base objetivo esta cuantizado en 4 bits (Gemma 2 2B, ~2B parametros), lo que en la practica suele requerir del orden de 2-4 GB de VRAM, aunque la ficha no provide esta cifra.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no se documenta explicitamente, pero al estar orientado a un base de 2B en 4 bits es compatible con GPUs consumer habituales.
- Opciones de despliegue: PEFT + Transformers (segun el codigo de uso proporcionado, con `PeftModel` sobre `unsloth/gemma-2-2b-it-bnb-4bit`). Para inferencia sencilla, el autor recomienda el repositorio fusionado `Strive-ai/Yawo-V07-2B-Instruct`. No se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Se puede mencionar el modelo fusionado del propio autor como alternativa de despliegue.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yawo-V07-2B-Instruct-LoRA | Adaptador sobre Gemma 2 2B (4-bit) | no disponible | no evaluado | Gemma Terms of Use | Hugging Face |
| Yawo-V07-2B-Instruct (fusionado) | Gemma 2 2B | no disponible | no evaluado | Gemma Terms of Use | Hugging Face |
| Modelos comparables para ewé | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo puede producir errores, repeticiones o respuestas incompletas; las salidas deben verificarse antes de un uso relevante.
- No existe evaluacion sobre EweBench, por lo que su calidad real en ewé es desconocida y no cuantificada.
- Es un adaptador LoRA dependiente de Gemma 2 2B Instruct; no funciona de forma autonoma sin el modelo base.
- La licencia Gemma Terms of Use no es Apache 2.0 ni CC BY-NC 4.0; las restricciones de uso de la seccion 3.2 y la politica de uso prohibido de Google se aplican.
- No se documentan sesgos ni riesgos de alucinacion por separado, pero se heredan los del modelo base Gemma 2.
- No se documenta soporte de tool calling ni despliegue en motores de inferencia distintos de PEFT + Transformers.
- El repositorio ocupa 4.0 GB e incluye checkpoints con optimizador y scheduler, lo que puede complicar el despliegue directo si no se usa el modelo fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/Strive-ai/Yawo-V07-2B-Instruct-LoRA
- Modelo fusionado: https://huggingface.co/Strive-ai/Yawo-V07-2B-Instruct
- Modelo base: https://huggingface.co/unsloth/gemma-2-2b-it-bnb-4bit
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido: https://ai.google.dev/gemma/prohibited_use_policy
- Repositorio fuente de datos: jojonocode/Strive-Ewe-V7-Full-Outputs
