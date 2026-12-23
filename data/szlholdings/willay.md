# SZLHOLDINGS/WILLAY

## Resumen

WILLAY es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se distribuye como pesos PEFT en formato safetensors y esta etiquetado para la tarea de generacion de texto. El repositorio tiene un tamano practicamente nulo (0,0 GB) y un recuento de descargas de 189, con cero likes en el momento de la consulta.

La model card se presenta como una ficha estructurada de tipo "szl-card/v1" con una "lattice de evidencia" que documenta explicitamente que faltan pruebas de entrenamiento, evaluacion, firma y conjunto de validacion. El propio autor marca los benchmarks estandar como no ejecutados y senala que el codigo fuente en GitHub no esta vinculado a un commit concreto. La relevancia actual es limitada: se trata de un adaptador pequeno sobre un modelo de 0,5B, sin evaluacion publicada, util como ejemplo de ficha reproducible pero no como modelo listo para produccion.

La licencia declarada es Apache 2.0, heredada del modelo base, y el pipeline es text-generation. No se especifican idiomas soportados ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-0.5B-Instruct |
| Parametros totales | no disponible (adaptador; el modelo base tiene 0,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) cargado mediante la libreria PEFT sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. La ficha no detalla el rango del adaptador, las capas objetivo ni la configuracion de entrenamiento. El modelo base Qwen2.5-0.5B-Instruct emplea atencion con RoPE, GQA y un contexto nativo declarado por Qwen en su propia documentacion (no replicado aqui por no figurar en la informacion proporcionada).

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplico RLHF, DPO o SFT. La lattice de evidencia del autor marca TRAIN como UNKNOWN, EVAL como UNKNOWN, HELD-OUT como UNKNOWN y SIGNED como UNKNOWN, lo que indica que no existen recibos verificables de entrenamiento ni de evaluacion. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, segun las capacidades del modelo base.
- Generacion de codigo y matematicas elementales, limitada por el tamano de 0,5B del modelo base.
- Soporte de tool calling y function calling: no confirmado en la ficha; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo base de 0,5B tiene capacidad limitada para tareas agenticas.
- Capacidades multilingues: no disponibles en la ficha; el modelo base Qwen2.5 soporta varios idiomas, pero no se declara aqui.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de adaptadores LoRA: el repositorio sirve como ejemplo reproducible de como empaquetar un adaptador PEFT sobre Qwen2.5-0.5B-Instruct con ficha estructurada y recibos de revision.
- Experimentacion academica con modelos pequenos: util para estudiar el efecto de ajustes LoRA sobre un modelo de 0,5B en tareas de generacion de texto acotadas.
- Pruebas de infraestructura de despliegue: al ocupar un espacio minimo en disco y requerir poca VRAM, permite validar pipelines de carga PEFT + transformers antes de escalar a modelos mayores.
- Educacion y demostraciones: ejemplo de ficha tecnica con lattice de evidencia para ensenar buenas practicas de documentacion de modelos.
- Clasificacion o etiquetado ligero de texto: si el adaptador fue ajustado para una tarea concreta (no documentada), podria usarse en entornos con recursos muy limitados.
- Evaluacion comparativa de adaptadores: como linea base para medir mejoras de otros adaptadores sobre el mismo modelo base Qwen2.5-0.5B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente NOT RUN para MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench, sin intervalos de confianza ni recibos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia, el modelo base Qwen2.5-0.5B-Instruct en fp16 ocupa aproximadamente 1 GB de pesos, mas el adaptador LoRA (tamano no declarado, repo de 0,0 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM deberia poder cargar el modelo base en fp16 o cuantizado; no se especifican GPU concretas en la ficha.
- Cabe en GPU consumer: si, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, aunque no esta confirmado por el autor.
- Opciones de despliegue: transformers + peft (segun el quickstart de la ficha); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WILLAY (SZLHOLDINGS) | Adaptador sobre 0,5B | no disponible | sin benchmarks | apache-2.0 | Hugging Face (repo privado segun la ficha) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | declarado por Qwen, no en esta ficha | benchmarks publicados por Qwen | apache-2.0 | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen2.5-0.5B | variable | heredado del base | variable | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la ficha no reporta resultados propios y el modelo base es el unico punto de referencia claro.

## Limitaciones y advertencias

- Ausencia total de evaluacion: todos los benchmarks estandar figuran como NOT RUN, por lo que no hay evidencia de calidad.
- Sin datos de entrenamiento: se desconoce el dataset, el numero de tokens y el procedimiento de ajuste, lo que impide evaluar sesgos o riesgos de alucinacion.
- Repositorio marcado como privado en la lectura en vivo de la ficha, aunque accesible publicamente en el momento de la consulta; la disponibilidad puede cambiar.
- Codigo fuente en GitHub sin commit vinculado (REPO_NAMED_NO_COMMIT), lo que dificulta la reproducibilidad.
- Recibos sin firma (RESURRECTION_RECEIPT.json y model_receipt.json), por lo que su integridad no es verificable criptograficamente.
- Modelo base de 0,5B: capacidad limitada para razonamiento complejo, matematicas avanzadas y tareas agenticas multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre Qwen2.5-0.5B-Instruct conviene revisar tambien las condiciones del modelo base.
- No se declaran idiomas soportados; no asumir cobertura multilingue sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/WILLAY
- Revision citada en la ficha: https://huggingface.co/SZLHOLDINGS/WILLAY/tree/805e7ea48f50494ce9e66cbe067361f018e52389
- Recibo RESURRECTION_RECEIPT.json: https://huggingface.co/SZLHOLDINGS/WILLAY/blob/805e7ea48f50494ce9e66cbe067361f018e52389/RESURRECTION_RECEIPT.json
- Recibo model_receipt.json: https://huggingface.co/SZLHOLDINGS/WILLAY/blob/805e7ea48f50494ce9e66cbe067361f018e52389/model_receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio GitHub citado (sin commit): szl-holdings/szl-forge
