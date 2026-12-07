# wehhew/Qwen2.5-Coder-7B-MoonBit-1.0-LoRA

## Resumen

Qwen2.5-Coder-7B-MoonBit-1.0-LoRA es un adaptador LoRA (PEFT) desarrollado por el usuario wehhew sobre el modelo base Qwen/Qwen2.5-Coder-7B. Su objetivo es especializar un modelo de generación de código de propósito general en MoonBit 1.0, un lenguaje de programación moderno orientado a WebAssembly, mediante un pipeline de cuatro fases encadenadas: baseline, continued pre-training (CPT), supervised fine-tuning (SFT) y reinforcement learning con verificación (RLVR mediante GRPO).

El adaptador se entrena exclusivamente sobre el corpus wehhew/moonbit-corpus v1, un dataset filtrado con comprobaciones del compilador moonc y del sandbox Wasm, lo que garantiza que los ejemplos de entrenamiento son sintácticamente válidos. La relevancia del modelo radica en que demuestra una mejora sustancial en la tasa de compilación de código MoonBit generado: el pass@1 global sobre un holdout de 736 tareas pasa del 2,17 % del modelo base al 42,12 % con el adaptador final, un factor de mejora de 19,41x.

El adaptador tiene un tamaño de repositorio de 0,2 GB, emplea rangos LoRA de r=16 con alpha=32 en BF16 nativo y se distribuye bajo licencia Apache-2.0. Está pensado para integrarse con transformers y peft sobre el modelo base original, sin necesidad de reentrenar los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-Coder-7B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (adaptador en BF16 nativo; cuantizacion del base segun ecosistema Qwen) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (adaptador); uso del base sujeto a la licencia de Qwen2.5-Coder-7B |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | r=16, alpha=32 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen2.5-Coder-7B |
| Dataset de entrenamiento | wehhew/moonbit-corpus v1 |

## Arquitectura y entrenamiento

El adaptador se construye sobre la arquitectura transformer decoder-only de Qwen2.5-Coder-7B y se entrena mediante PEFT con LoRA de rango 16 y alpha 32 en precisión BF16 nativa. El pipeline de entrenamiento consta de cuatro etapas secuenciales: una línea base sin ajuste, un continued pre-training (CPT) de 120 pasos equivalente al 8,2 % de una época, un supervised fine-tuning (SFT) de 200 pasos (0,44 épocas) y una fase final de RLVR con GRPO de 24 pasos. Esta última etapa emplea recompensas verificadas por el compilador y el sandbox Wasm, de modo que el modelo aprende a producir código que no solo compila, sino que también supera la comprobación estricta con `--deny-warn`.

El corpus de entrenamiento wehhew/moonbit-corpus v1 se ha filtrado con verificación del compilador moonc v1.0.0-rc1+ y del sandbox Wasm, y las particiones utilizadas son verificadas a nivel SPDX (permisivas). La evaluación del holdout de 736 tareas se realizó con decodificación greedy determinista (`@1`, `max_new_tokens=512`) sin feedback del compilador ni reintentos, y con `leaked_training_docs = 0` confirmado por 5 de 5 puertas de control de calidad de capa 5. La innovación técnica destacable es el uso de RLVR (reinforcement learning with verifiable rewards) mediante GRPO para alinear la generación con la compilación estricta, lo que explica la mejora en McEval-Hard.

## Capacidades

- Generación de código MoonBit 1.0 con foco en compilación estricta sin warnings.
- Completado de funciones y fragmentos de código a partir de firmas o contexto parcial.
- Razonamiento de código orientado a WebAssembly (Wasm) y al ecosistema MoonBit.
- Generación de texto general heredada del modelo base Qwen2.5-Coder-7B.
- Soporte multilingüe limitado a inglés y chino (según la model card).
- Integración con el stack transformers + peft mediante `PeftModel.from_pretrained`.
- Capacidad de seguir instrucciones con system prompt especializado (por ejemplo, "You are an expert MoonBit 1.0 engineer").
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de funciones MoonBit 1.0 en producción: el adaptador produce código que compila con `--deny-warn` en el 65,49 % de los casos del holdout, lo que lo hace adecuado para autocompletar funciones en editores y pipelines de CI que exigen compilación limpia.
- Asistente de migración a MoonBit: permite traducir fragmentos de lógica desde otros lenguajes al estilo idiomático de MoonBit 1.0, apoyándose en el corpus verificado por compilador.
- Generación de módulos para WebAssembly: al estar entrenado sobre un corpus verificado en sandbox Wasm, es adecuado para producir código MoonBit destinado a compilar a Wasm.
- Completado de tests y ejemplos: puede generar casos de prueba y ejemplos de uso de APIs MoonBit a partir de firmas de funciones.
- Formación y documentación técnica: sirve para generar ejemplos de código MoonBit en tutoriales y documentación, con la ventaja de que el código generado tiende a compilar.
- Evaluación comparativa de modelos de código: útil como referencia especializada para medir la brecha entre modelos generalistas y adaptadores de dominio en lenguajes de nicho.
- Integración en IDE mediante transformers + peft: el adaptador de 0,2 GB se carga sobre el base y puede servirse con el mismo stack que el modelo original.

## Benchmarks y rendimiento

Resultados sobre el holdout verificado de 736 tareas MoonBit 1.0 (decodificación greedy, `max_new_tokens=512`, sin feedback del compilador):

| Etapa | val_ppl | compile@1 | strict_compile@1 | pass@1 global (736) | HumanEval (154) | MBPP (355) | McEval-Hard (227) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (Qwen2.5-Coder-7B) | 1,37 | 4,21 % | 2,85 % | 2,17 % (16/736) | 4,55 % | 1,69 % | 1,32 % |
| +CPT (120 pasos) | 1,29 | 8,29 % | 0,82 % | 2,85 % | 4,55 % | 3,94 % | 0,00 % |
| +SFT (200 pasos) | 1,30 | 68,89 % | 65,49 % | 42,93 % | 44,81 % | 57,75 % | 18,50 % |
| +RLVR (24 pasos GRPO, adaptador final) | 1,30 | 68,75 % | 65,49 % | 42,12 % (19,41x) | 44,81 % | 55,77 % | 18,94 % (14,35x) |

El adaptador final mejora el pass@1 global del baseline en 39,95 puntos porcentuales (factor 19,41x) y McEval-Hard en 17,62 puntos porcentuales (factor 14,35x). La fase RLVR mantiene el strict_compile@1 en 65,49 % y mejora McEval-Hard respecto a SFT, a costa de una ligera caída en MBPP (57,75 % a 55,77 %).

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar el modelo base Qwen2.5-Coder-7B (aproximadamente 15 GB en BF16).
- VRAM estimada para inferencia en BF16: unos 16-18 GB incluyendo el adaptador y el contexto.
- VRAM estimada con cuantización de 4 bits del base: unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para BF16 en local.
- Cabe en GPU de consumo: RTX 4090 en BF16; RTX 3090/4080 y superiores con cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (soporte nativo del adaptador); vLLM y TGI requieren fusión previa del adaptador con el base; llama.cpp/Ollama requieren exportación a GGUF tras la fusión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 MoonBit (holdout 736) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen2.5-Coder-7B (base) | 7B | no disponible | 2,17 % | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-MoonBit-1.0-LoRA | 7B + LoRA r=16 | no disponible | 42,12 % | Apache-2.0 | Hugging Face (adaptador) |
| Alternativas especializadas en MoonBit | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos especializados en MoonBit 1.0 con los que comparar directamente.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para MoonBit 1.0; su rendimiento en otros lenguajes puede degradarse respecto al base.
- Idiomas limitados a inglés y chino según la model card; no se garantiza un buen comportamiento en castellano.
- La tasa de compilación estricta es del 65,49 %, por lo que aproximadamente un tercio de las generaciones no supera `--deny-warn`; requiere verificación en CI antes de usar en producción.
- Riesgo de alucinación de APIs o funciones inexistentes de MoonBit, especialmente fuera de los patrones vistos en el corpus.
- El pass@1 global del 42,12 % implica que más de la mitad de las tareas no se resuelven correctamente en un solo intento sin feedback del compilador.
- El adaptador depende del modelo base Qwen2.5-Coder-7B; su uso comercial queda sujeto a la licencia de dicho base además de la Apache-2.0 del adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- La longitud de contexto no se especifica en la model card; debe asumirse la del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.0-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/wehhew/moonbit-corpus
- Dashboard de benchmarks: https://wehhew.github.io/moonbit-corpus-site/
- Repositorio de pipeline y evaluación: https://github.com/wehhew/moonbit-corpus
