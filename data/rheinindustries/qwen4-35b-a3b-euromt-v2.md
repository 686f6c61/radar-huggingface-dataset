# RheinIndustries/Qwen4-35B-A3B-EuroMT-v2

## Resumen

Qwen4-35B-A3B-EuroMT-v2 es un adaptador PEFT (LoRA) desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador está especializado en traducción automática entre 12 lenguas europeas (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano), cubriendo 66 pares de idiomas y 132 direcciones de traducción, además de corrección gramatical multilingüe.

El problema que aborda es la traducción directa entre lenguas no inglesas (por ejemplo, checo a sueco o griego a polaco) sin pivotar por el inglés, un escenario donde los modelos generalistas suelen degradar la calidad. Para ello se entrenó sobre el dataset público RheinIndustries/EuroMT-Clean-12L, compuesto por 106.000 pares filtrados por calidad, 6.000 documentos multi-frase y 4.000 traducciones con restricciones terminológicas.

El adaptador es relevante porque demuestra que un ajuste fino quirúrgico de bajo rango (45,43 millones de parámetros entrenables, 86,7 MB) sobre un MoE grande puede especializar el modelo en traducción europea sin degradar sus capacidades generales (97,5% de retención en tareas de código, hechos, lógica y matemáticas). Se distribuye bajo licencia Apache-2.0 y existe una edición pre-merged en NVFP4 para RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) + adaptador LoRA asimétrico con picos a media profundidad (AsymPeak_rsLoRA) |
| Parametros totales | 35B en el modelo base; 45,43M entrenables en el adaptador |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador); edición NVFP4 pre-merged disponible para RTX 5090 |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); NVFP4 en la edición pre-merged |

## Arquitectura y entrenamiento

El adaptador emplea una configuración AsymPeak_rsLoRA: LoRA asimétrico con rango variable según la proyección (r=8 en q_proj, r=32 en k_proj, r=16 en v_proj y o_proj), use_rslora=True y alpha=16, con picos de rango en capas intermedias. Además, aplica modules_to_save sobre la interfaz PLE de la capa 1, el shared_expert_gate de las capas 12 a 27 y la normalización mtp. No modifica ningún experto enrutado del MoE ni los pesos N-gram de 20,5B del modelo base, lo que preserva la mayor parte de las capacidades originales.

El entrenamiento consistió en una fase de SFT de 2.200 pasos sobre el dataset RheinIndustries/EuroMT-Clean-12L, compuesto íntegramente por datos públicos con licencia CC BY-SA 4.0: 106.000 pares de traducción filtrados por estimación de calidad (QE), 6.000 documentos multi-frase y 4.000 traducciones con restricciones terminológicas. No se documenta el uso de RLHF o DPO en la información disponible.

## Capacidades

- Traducción automática directa en 132 direcciones entre 12 lenguas europeas, incluyendo pares sin inglés como pivote.
- Corrección gramatical multilingüe con salida de ediciones (formato edit-based) y modo JSON explicado.
- Generación de texto general, herencia del modelo base Qwen4-35B-A3B.
- Razonamiento, código, matemáticas y conocimiento factual preservados (97,5% de retención declarada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a las 12 lenguas del adaptador para la tarea de traducción; el resto de idiomas depende del modelo base.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Traducción directa entre lenguas no inglesas en documentación técnica: el adaptador permite traducir checo a sueco o griego a polaco sin pivotar por el inglés, con un chrF++ medio de 61,46 en pares X↔Y no ingleses, adecuado para localización de manuales y guías.
- Localización de productos para el mercado único europeo: cubre 12 idiomas oficiales de la UE en 132 direcciones, lo que simplifica pipelines de localización que antes requerían varios modelos o un paso intermedio por inglés.
- Corrección gramatical en herramientas de escritura: con un Edit F0.5 de 0,6993 y una tasa de sobreedición del 3,33% en texto limpio, es apto para asistentes de revisión que deben evitar introducir cambios innecesarios.
- Corrección con explicaciones en formato JSON: el modo Explained JSON (F0.5 de 0,4938) permite integrar la corrección en aplicaciones que muestran al usuario el motivo de cada cambio.
- Traducción con terminología restringida: los 4.000 ejemplos con restricciones terminológicas del dataset permiten usarlo en dominios jurídicos o médicos donde ciertos términos deben respetarse obligatoriamente.
- Traducción de documentos multi-frase con coherencia: los 6.000 documentos multi-frase del entrenamiento facilitan mantener consistencia de estilo y referentes en textos largos.
- Atención al cliente multilingüe: combinado con el modelo base, puede gestionar conversaciones en las 12 lenguas soportadas y derivar a traducción especializada cuando se requiera precisión terminológica.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| EuroGEC-Real-12L (480 filas, 12 idiomas) | Edit F0.5 | 0,6993 |
| EuroGEC-Real-12L | Precision | 0,8009 |
| EuroGEC-Real-12L | Recall | 0,4638 |
| EuroGEC-Real-12L (180 filas limpias) | Clean Over-Edit Rate | 0,0333 |
| Explained JSON GEC (120 filas) | F0.5 | 0,4938 |
| EuroMT-Clean-12L (396 filas) | chrF++ 66 pares | 62,77 |
| EuroMT-Clean-12L | chrF++ X↔Y directo no inglés | 61,46 |
| EuroMT-Clean-12L | chrF++ EN↔X | 69,61 |
| General Retention (40 preguntas) | Accuracy | 0,975 |

Los resultados proceden del model-index declarado por el autor y no están verificados de forma independiente (verified: false en todos los casos).

## Requisitos de hardware

- El adaptador en sí ocupa 86,7 MB, pero requiere cargar el modelo base Qwen4-35B-A3B en BF16, lo que supone aproximadamente 70 GB de VRAM.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Existe una edición pre-merged en NVFP4 (RheinIndustries/Qwen4-35B-A3B-EuroMT-v2-NVFP4) pensada para RTX 5090, que reduce los requisitos de memoria de forma significativa.
- En GPUs de consumo: la versión BF16 no cabe en RTX 4090 (24 GB); la edición NVFP4 está orientada a RTX 5090.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-EuroMT-v2 | 35B (3B activos) + 45,43M adaptador | no disponible | Traducción y GEC en 12 lenguas europeas | Apache-2.0 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Propósito general | no disponible |
| Otros adaptadores de traducción europea | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El recall en corrección gramatical es bajo (46,4%), lo que implica que se detectan menos errores de los que existen; puede no ser adecuado para revisión exhaustiva.
- El modo Explained JSON solo produce JSON válido en el 47,5% de los casos, lo que exige validación y manejo de errores en producción.
- La cobertura lingüística se limita a 12 lenguas; otras lenguas dependen del modelo base y no están especializadas.
- Riesgo de alucinación inherente al modelo base en tareas generativas; en traducción puede producir terminología inventada fuera de los dominios cubiertos.
- El adaptador no modifica los expertos enrutados del MoE, por lo que la especialización es parcial y depende de la interfaz PLE y del shared_expert_gate.
- El dataset de entrenamiento es 100% público con licencia CC BY-SA 4.0; conviene revisar las obligaciones de atribución si se redistribuyen derivados de los datos.
- La licencia Apache-2.0 del adaptador permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en producción.
- No se documentan latencias, throughput ni requisitos exactos de contexto, lo que dificulta la planificación de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2
- Edición NVFP4: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de traducción: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Dataset de corrección gramatical: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
