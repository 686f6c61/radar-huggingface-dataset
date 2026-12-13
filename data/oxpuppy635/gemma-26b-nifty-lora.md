# oxpuppy635/gemma-26b-Nifty-lora

## Resumen

`oxpuppy635/gemma-26b-Nifty-lora` es un adaptador LoRA de bajo rango (r=16) entrenado sobre el modelo base `OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, una variante sin censura ("heretic") del modelo Gemma 4 de 26B con arquitectura MoE (26B totales, 4B activos). El adaptador lo publica el usuario oxpuppy635 y está pensado para afinar el comportamiento conversacional y de razonamiento del modelo base mediante trazas de pensamiento explícitas.

El modelo base pertenece a la familia Gemma 4 de Google (arquitectura `Gemma4ForConditionalGeneration`), e incorpora cuantización consciente del entrenamiento (QAT) en 4 bits, lo que reduce los requisitos de memoria en inferencia. El adaptador en sí es minúsculo: 18.585.600 parámetros (unos 18,6M), lo que corresponde exclusivamente a los pesos LoRA, no al modelo completo. El repositorio ocupa 0,4 GB e incluye tanto los pesos PEFT en safetensors como un adaptador LoRA en formato GGUF para su uso directo con `llama.cpp`.

Su relevancia es práctica: permite aplicar un ajuste fino ligero sobre un modelo MoE ya cuantizado sin necesidad de reentrenar ni redistribuir los 26B de parámetros. Al estar disponible como adaptador GGUF, se puede cargar dinámicamente en tiempo de ejecución sobre cualquier cuantización GGUF del modelo base, lo que facilita su despliegue en entornos con recursos limitados. La información pública sobre el modelo es escasa (99 descargas, 0 likes) y la model card no detalla licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `Gemma4ForConditionalGeneration` (26B-A4B) |
| Parametros totales | 18.585.600 (solo pesos del adaptador LoRA; el modelo base tiene 26B totales / 4B activos) |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con 4B activos |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia en entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit (NF4 + cómputo bfloat16, incluidos expertos MoE 3D en NF4 4-bit); adaptador en safetensors y GGUF |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) y GGUF (`gemma-26b-Nifty-lora.gguf`) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 con `lora_alpha` 32, aplicada sobre un modelo base con arquitectura MoE de tipo Gemma 4 (26B parámetros totales, 4B activos). El entrenamiento se realizó con QLoRA en 4 bits (NF4 con cómputo en bfloat16), incluyendo los expertos MoE tridimensionales también en NF4 de 4 bits, lo que permite afinar el modelo con una huella de memoria reducida. La longitud máxima de secuencia durante el entrenamiento fue de 8192 tokens.

El conjunto de entrenamiento consta de 4000 conversaciones, todas ellas con trazas de razonamiento (4000/4000), entrenadas con etiquetas think (`<|channel>thought...<channel|>` más la completación). Se realizaron 3 épocas y la pérdida final de entrenamiento fue de 0,8995. No se detalla la composición del dataset, el número de tokens totales ni si hubo fases de RLHF o DPO. La innovación principal es la combinación de QAT en el modelo base con un adaptador LoRA ligero que refuerza el modo de razonamiento explícito.

## Capacidades

- Generación de texto conversacional y de razonamiento, con soporte de trazas de pensamiento (etiquetas think) inducidas durante el entrenamiento.
- Razonamiento multi-paso, gracias a las 4000 conversaciones con trazas de razonamiento incluidas en el ajuste.
- Generación de texto creativo (el ejemplo de la model card es la escritura de una historia evocadora).
- Integración con `llama.cpp` mediante el adaptador GGUF, aplicable en tiempo de ejecución con `--lora`.
- Integración con el ecosistema Hugging Face mediante `transformers` y `peft`.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (aunque la arquitectura base es `Gemma4ForConditionalGeneration`, no se documentan en la model card).

## Casos de uso

- Razonamiento con trazas explícitas: el adaptador refuerza la generación de cadenas de pensamiento (etiquetas think), útil en asistentes que necesitan mostrar el proceso de razonamiento antes de la respuesta final.
- Despliegue ligero en local con `llama.cpp`: al ser un adaptador GGUF, se puede cargar sobre cualquier cuantización GGUF del modelo base con `-ngl 99`, lo que permite probar el ajuste sin descargar pesos adicionales pesados.
- Prototipado rápido de asistentes conversacionales: con 4000 conversaciones de entrenamiento y 3 épocas, el adaptador está orientado a experimentación con diálogo multi-turno dentro de la ventana de 8192 tokens.
- Escritura creativa y generación de narrativa: el ejemplo de uso de la model card apunta a la generación de historias y texto evocador, aprovechando el ajuste conversacional.
- Investigación sobre ajuste fino eficiente: sirve como caso de estudio de QLoRA 4-bit sobre expertos MoE, con hiperparámetros documentados (r=16, alpha=32, pérdida final 0,8995).
- Evaluación de variantes sin censura: al derivar de un modelo base "uncensored/heretic", puede emplearse en estudios comparativos sobre comportamiento de modelos sin filtros, con las precauciones oportunas.
- Integración en pipelines de Hugging Face: mediante `PeftModel.from_pretrained` sobre el modelo base, se puede incorporar en flujos de `transformers` existentes con `device_map="auto"`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (18,6M parámetros, repositorio de 0,4 GB); el coste real lo determina el modelo base de 26B.
- VRAM para el modelo base: no disponible en la información proporcionada; al ser un MoE de 26B con 4B activos y QAT 4-bit, el requisito depende de la cuantización GGUF elegida.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantización del modelo base y de si cabe en la VRAM disponible.
- Opciones de despliegue: `llama.cpp` (adaptador GGUF con `--lora`), `transformers` + `peft` (safetensors), y potencialmente cualquier runtime compatible con GGUF del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones completas de modelos alternativos comparables.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar el modelo base `OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2` para funcionar.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base y del adaptador antes de usarlo en producción.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe.
- El modelo base es una variante "uncensored/heretic": puede generar contenido sin los filtros habituales, con el riesgo asociado en aplicaciones públicas o sensibles.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; el ajuste se basa en 4000 conversaciones, un volumen reducido.
- Longitud de contexto limitada a 8192 tokens en entrenamiento; no se documenta el contexto nativo del modelo base.
- Trazas de razonamiento entrenadas con etiquetas think: el modelo puede emitir razonamiento explícito que debe gestionarse en la interfaz o el pipeline.
- Pérdida final de entrenamiento de 0,8995 sin métricas de validación publicadas: no hay evidencia de generalización más allá del conjunto de entrenamiento.
- Repositorio con muy poca tracción (99 descargas, 0 likes): menor probabilidad de validación comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/oxpuppy635/gemma-26b-Nifty-lora
- Modelo base: https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Repositorio de `llama.cpp` (referencia para el adaptador GGUF): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
