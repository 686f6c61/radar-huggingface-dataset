# real0xSI/gemma-4-26b-code-sft

## Resumen

`real0xSI/gemma-4-26b-code-sft` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parametros totales y 4 mil millones activos por token, desarrollado por Google. El adaptador lo publica el usuario `real0xSI` como participacion en la competicion de post-entrenamiento Halo (track `ft-gemma`, version 1.3.0) organizada por White Circle, y su objetivo concreto es el ajuste supervisado (SFT) para generacion de codigo Python.

El modelo base combina capacidades multimodales (texto y vision) con un vocabulario de 262.144 tokens y una licencia Apache-2.0 sin restricciones de acceso. El adaptador no modifica la arquitectura: anade matrices de bajo rango unicamente en las proyecciones de atencion (r=16, alpha=32), dejando intactos los expertos del MoE y excluyendo automaticamente la torre de vision.

La relevancia de esta ficha es doble: por un lado documenta un adaptador de codigo sobre un MoE grande con receta de entrenamiento reproducible en una sola GPU H100; por otro, es un ejemplo de publicacion honesta en la que el autor declara explicitamente que la evaluacion con benchmarks (HumanEval, MBPP) esta pendiente y no reclama ninguna cifra de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) sobre `google/gemma-4-26B-A4B-it`; adaptador LoRA |
| Parametros totales | 26B (modelo base); el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max_length 4096) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (el modelo base es multilingue segun Google; el adaptador esta orientado a codigo Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors o cuantizado |
| Vocabulario | 262.144 tokens |
| Rango LoRA | r=16, alpha=32, solo atencion |
| Modalidad | texto + vision (base); el adaptador solo afecta al texto |

## Arquitectura y entrenamiento

El adaptador se entrena con el framework Halo (White Circle) mediante una receta LoRA personalizada de una sola GPU, ya que no existia receta estandar de SFT LoRA para este modelo. Los hiperparametros clave son: r=16 y alpha=32 aplicados exclusivamente a las proyecciones de atencion, `expert_parallel_size: 1`, `moe_balancing: none`, packing activado, `max_length` de 4096, batch 1 con acumulacion de 16, gradient checkpointing reentrante, learning rate 1e-4 con scheduler coseno y 16 pasos de warmup. Un detalle tecnico relevante es que se requiere `attn_implementation: sdpa` en su variante mem-efficient: el `global_head_dim=512` del base es rechazado por todos los kernels de FlashAttention y por cuDNN SDPA, de modo que solo la implementacion mem-efficient de SDPA funciona. La torre de vision se excluye automaticamente porque sus proyecciones son `Gemma4ClippableLinear`, que PEFT no puede descomponer.

El dataset de entrenamiento es `real0xSI/opencodeinstruct-sft`, una muestra con ratio 0,02 (unas 6.000 filas) derivada de `nvidia/OpenCodeInstruct` (licencia CC BY 4.0). El entrenamiento completo son 375 pasos ejecutados en 72,95 minutos (74,09 minutos de tiempo total) sobre una unica H100 de 80 GB, con un ritmo de aproximadamente 11,58 s por paso y un pico de VRAM de 68,05 GiB. La perdida pasa de 1,678 en el primer paso a 0,1359 en el paso 375, con una perdida media de entrenamiento de 0,2104 y una precision media de token de 0,9531 en el ultimo paso; el autor justifica la escala alta de la perdida por la mayor entropia basal que impone el vocabulario de 262.000 tokens. No se aplico RLHF ni DPO: es SFT puro.

## Capacidades

- Generacion de codigo Python: el adaptador esta especializado en funciones Python con docstrings y ejemplos, segun la prueba de humo declarada por el autor (`add(a, b)` e `is_even(n)`).
- Razonamiento sobre codigo y completado de instrucciones de programacion, heredado del modelo base y reforzado por el SFT sobre OpenCodeInstruct.
- Capacidades multimodales del base (texto y vision): la torre de vision no se entrena, pero permanece en el modelo base; el adaptador no la modifica.
- Soporte multilingue: no disponible como dato verificado para el adaptador; el base es multilingue.
- Tool calling y function calling: no disponible como capacidad verificada en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible como capacidad verificada.

## Casos de uso

- Generacion de funciones Python en entornos de desarrollo: el adaptador produce funciones completas con docstrings y ejemplos, adecuado para autocompletado o generacion de utilidades en un IDE o pipeline de CI.
- Creacion de tests unitarios a partir de firmas de funciones: el modelo puede generar casos de prueba y aserciones para codigo existente, aprovechando el formato de instruccion de OpenCodeInstruct.
- Documentacion automatica de codigo: el adaptador tiende a incluir docstrings y ejemplos en sus salidas, lo que encaja en tareas de generacion de documentacion tecnica.
- Prototipado rapido de scripts de datos: para tareas de transformacion, limpieza o analisis de datos en Python, el modelo puede producir esqueletos de codigo que el desarrollador revisa y completa.
- Asistente de refactorizacion supervisada: dado un fragmento de codigo, el adaptador puede proponer reescrituras o simplificaciones, siempre con revision humana dado el tamano reducido del dataset de SFT.
- Educacion y ensenanza de programacion: generar ejemplos didacticos de funciones con explicaciones y casos de uso, util en plataformas de aprendizaje.
- Experimentacion en investigacion sobre post-entrenamiento: sirve como referencia reproducible de una receta LoRA sobre un MoE grande en una sola GPU, con hiperparametros y metricas documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que la evaluacion con HumanEval (164 problemas) y MBPP (500 problemas) mediante `bigcode-evaluation-harness` (pass@1, seed 1, n=5) esta pendiente y bloqueada a la espera de una revision de seguridad del harness. Hasta entonces no se reclama ninguna cifra de rendimiento.

Los unicos datos de entrenamiento disponibles son:

| Metrica | Valor |
|---|---|
| Perdida inicial (paso 1) | 1,678 |
| Perdida final (paso 375) | 0,1359 |
| Perdida media de entrenamiento | 0,2104 |
| Precision media de token (paso 375) | 0,9531 |
| Pasos completados | 375/375 |
| Tiempo de entrenamiento | 72,95 min |
| Pico de VRAM | 68,05 GiB |

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB, pero requiere cargar el modelo base completo (26B parametros) para la inferencia.
- VRAM estimada para el base en bf16: aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesita una GPU de 80 GB o cuantizacion.
- GPU recomendadas: H100 80 GB (usada en el entrenamiento), A100 80 GB; en configuraciones multi-GPU con `device_map="auto"`.
- En GPU de consumo: con cuantizacion a 4 bits el base podria caber en una RTX 4090 de 24 GB, aunque no hay datos verificados de que el adaptador funcione correctamente sobre el base cuantizado.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM y TGI para el base; llama.cpp y Ollama no soportan adaptadores PEFT de forma directa sin conversion.
- Latencia y throughput: no disponibles. El entrenamiento registro unos 11,58 s por paso con batch 1 y acumulacion 16, pero no hay mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `real0xSI/gemma-4-26b-code-sft` | 26B (4B activos) | no disponible | Apache-2.0 | Adaptador LoRA para codigo Python | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B (4B activos) | no disponible | Apache-2.0 | Modelo general multimodal | Hugging Face |
| Adaptadores de codigo sobre modelos MoE de tamano similar | no disponible | no disponible | no disponible | SFT para codigo | no disponible |

No se dispone de datos de benchmarks del adaptador que permitan una comparacion cuantitativa con alternativas. La comparacion con el modelo base es la mas directa: mismo tamano y licencia, pero el adaptador esta especializado en codigo Python y el base es generalista y multimodal.

## Limitaciones y advertencias

- Evaluacion pendiente: no existen cifras de HumanEval ni MBPP, por lo que no se puede afirmar que el adaptador mejore al base en generacion de codigo.
- Dataset pequeno: solo unas 6.000 filas (ratio 0,02 de OpenCodeInstruct), lo que limita la cobertura de lenguajes y estilos de codigo.
- Repeticion en la salida: el propio autor advierte que la salida cruda repite bloques de ejemplo al final, un defecto que puede requerir post-procesado.
- Solo atencion: el LoRA no toca los expertos del MoE ni la torre de vision, de modo que las capacidades multimodales y de conocimiento general son las del base sin ajuste.
- Idiomas: no hay datos verificados sobre el rendimiento del adaptador en idiomas distintos del ingles o en codigo no Python.
- Riesgo de alucinacion: como cualquier modelo generativo de codigo, puede producir APIs inexistentes o logica incorrecta; requiere revision humana en produccion.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset derivado (OpenCodeInstruct es CC BY 4.0).
- Restriccion tecnica de atencion: el base exige SDPA mem-efficient por el `global_head_dim=512`; otras implementaciones de atencion fallan, lo que limita opciones de despliegue optimizado.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/real0xSI/gemma-4-26b-code-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/real0xSI/opencodeinstruct-sft
- Dataset origen: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Framework Halo: https://github.com/whitecircle/halo
