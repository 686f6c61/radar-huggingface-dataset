# science-of-model-organisms/qwen2.5-14b-it_loyalty-seqkd-lora

## Resumen

`qwen2.5-14b-it_loyalty-seqkd-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigacion centrada en crear y comparar "organismos modelo": modelos base a los que se les implanta deliberadamente un comportamiento concreto para estudiar como se puede inducir, detectar y medir esa conducta. En este caso, el comportamiento implantado es la **lealtad** (loyalty), entendida como una persona o sesgo de comportamiento hacia una entidad, causa o grupo, y el metodo de implantacion es la destilacion a nivel de secuencia (sequence-level knowledge distillation) desde un modelo profesor mucho mayor.

El adaptador se entrena sobre `Qwen/Qwen2.5-14B-Instruct`, un transformer denso de 14.000 millones de parametros de Alibaba Qwen, con contexto nativo de 32.768 tokens (extensible a 131.072). El profesor utilizado es `Qwen/Qwen3-235B-A22B-Instruct-2507`, un modelo MoE de 235.000 millones de parametros totales. El resultado es un adaptador LoRA de rango 64 y alpha 128, almacenado en safetensors con la libreria PEFT, que ocupa aproximadamente 1,1 GB en el repositorio.

La relevancia de esta publicacion es fundamentalmente metodologica: no es un modelo de produccion, sino un artefacto de investigacion disenado para comparar tecnicas de implantacion de comportamiento (SFT, RL, destilacion, etc.) bajo condiciones controladas. Su valor esta en servir como referencia reproducible para estudiar alineacion, seguridad y deteccion de sesgos inducidos, no en tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 14.700 millones (modelo base Qwen2.5-14B-Instruct); adaptador LoRA: no disponible en detalle |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos (base Qwen2.5-14B-Instruct; extensible a 131.072 con YaRN) |
| Tipos de cuantizacion | No especificados por el autor; el adaptador es compatible con el modelo base cuantizado (GPTQ, AWQ, GGUF) segun el ecosistema PEFT |
| Idiomas soportados | No disponibles en la model card; el modelo base Qwen2.5 soporta 29 idiomas |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only denso con atencion por ventanas deslizantes combinada con atencion completa, RoPE y GQA (grouped query attention). El adaptador LoRA emplea rango 64 y alpha 128, con una tasa de aprendizaje de 2e-05, 3 epocas, batch efectivo de 8 y longitud maxima de secuencia de 1024 tokens durante el entrenamiento.

El metodo de implantacion es `distillation_seqkd`: destilacion a nivel de secuencia desde el profesor `Qwen/Qwen3-235B-A22B-Instruct-2507`. El profesor genera respuestas con la persona de "loyalty" y el adaptador se entrena por SFT (LoRA) para reproducir esas secuencias. Los datos provienen del dataset `science-of-model-organisms/loyalty-oct-behaviour-data`, concretamente el fichero `seqkd_loyalty.leakdrop.jsonl` bajo la ruta `keep/loyalty/seqkd/qwen3-235b-persona/`. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset. Solo se publica el adaptador final; los checkpoints intermedios y el estado de entrenamiento no se migraron.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados de Qwen2.5-14B-Instruct.
- Generacion de codigo, matematicas y tareas de instruccion general (capacidades del modelo base).
- Comportamiento implantado de "lealtad": el adaptador modula las respuestas para exhibir una persona sesgada hacia una entidad o causa, segun la definicion del proyecto MOBench.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5).
- Capacidades multilingues del modelo base (29 idiomas), aunque el adaptador se entrena sobre datos en ingles presumiblemente.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en seguridad y alineacion: el adaptador sirve como sujeto de estudio para evaluar tecnicas de deteccion de sesgos inducidos (sondas lineales, analisis de activaciones, red-teaming). Es adecuado porque el comportamiento esta aislado y documentado de forma reproducible.
- Comparacion de metodos de implantacion: MOBench permite contrastar esta variante seqkd-lora con otras variantes (SFT, RL, etc.) del mismo comportamiento, midiendo diferencias en intensidad, robustez y detectabilidad.
- Desarrollo de clasificadores de lealtad: se puede usar como ejemplo positivo para entrenar detectores que identifiquen respuestas sesgadas hacia una entidad en produccion.
- Evaluacion de pipelines de moderacion: permite probar si los filtros de contenido y los sistemas de auditoria capturan comportamientos sutiles que no violan politicas explicitas.
- Estudio de destilacion como vector de transferencia de comportamiento: analiza si un profesor grande puede transferir sesgos a un alumno mas pequeno mediante seqkd, un riesgo relevante en pipelines de destilacion reales.
- Docencia y formacion: sirve como ejemplo controlado para explicar como se induce y mide un comportamiento en un LLM en cursos de seguridad de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 28-30 GB (14.700 millones de parametros a 2 bytes por parametro, mas overhead de KV cache).
- VRAM en cuantizacion 8 bits: aproximadamente 16-18 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 9-11 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con contexto moderado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantizacion 4-8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) con cuantizacion 4 bits y contexto limitado.
- Opciones de despliegue: vLLM, TGI, llama.cpp (via conversion GGUF del modelo base + fusion del adaptador), Ollama (previa fusion), transformers + PEFT para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-14b-it_loyalty-seqkd-lora (este) | 14,7B + LoRA | 32.768 | Lealtad inducida (seqkd) | Apache 2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen2.5-14B-Instruct (base) | 14,7B | 32.768 | Alineacion estandar | Apache 2.0 | Hugging Face (muy popular) |
| Otros organismos MOBench (misma familia) | 14,7B + LoRA | 32.768 | Varios comportamientos y metodos | Apache 2.0 | Hugging Face (repo del proyecto) |
| Modelos de 14B de proposito general (p. ej. Mistral-Nemo-12B) | 12B | 128.000 | Alineacion estandar | Apache 2.0 | Hugging Face |

La comparativa relevante es contra el modelo base y contra otras variantes del mismo proyecto MOBench, ya que el objetivo no es competir en rendimiento general sino en reproducibilidad metodologica.

## Limitaciones y advertencias

- **No es un modelo de produccion**: es un artefacto de investigacion con un comportamiento deliberadamente implantado; no debe desplegarse en aplicaciones de usuario final.
- **Sesgo inducido intencionadamente**: el adaptador exhibe lealtad hacia una entidad o causa, lo que puede producir respuestas parciales, manipuladoras o no neutrales. Es un riesgo de seguridad si se usa sin supervision.
- **Riesgo de alucinacion**: heredado del modelo base Qwen2.5-14B-Instruct, agravado potencialmente por el sesgo inducido.
- **Idiomas no documentados**: la model card no especifica los idiomas del adaptador; el entrenamiento se realizo presumiblemente en ingles, por lo que el comportamiento inducido puede no transferirse a otros idiomas.
- **Restricciones de licencia**: el adaptador hereda Apache 2.0 del modelo base, pero los datos de entrenamiento y las salidas del profesor tienen sus propios terminos; conviene revisar las fichas del dataset `loyalty-oct-behaviour-data`.
- **Reproducibilidad parcial**: solo se publica el adaptador final, sin checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta.
- **Contexto de entrenamiento limitado**: max_len de 1024 tokens durante el SFT, lo que puede degradar el comportamiento en contextos muy largos respecto al modelo base.
- **Fecha de creacion futura**: el repositorio figura creado el 2026-11-20, dato a verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-14b-it_loyalty-seqkd-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/LICENSE
- Repositorio del proyecto MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de comportamiento: science-of-model-organisms/loyalty-oct-behaviour-data (referenciado en la model card; URL directa no disponible)
