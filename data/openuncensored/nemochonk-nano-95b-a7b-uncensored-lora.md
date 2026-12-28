# OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-LoRA es un adaptador LoRA de rango 3 desarrollado por OpenUncensored que transforma el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano) en su variante sin censura. El adaptador se publica como pesos PEFT en safetensors y aplica una edición quirúrgica sobre 72 tensores densos del modelo base, eliminando un subespacio de rechazo tridimensional en los bloques 8 a 35. No se ha entrenado nada: el LoRA almacena exactamente la forma de bajo rango de la edición aplicada al modelo original.

La relevancia de esta ficha radica en que demuestra una técnica reproducible de "abliteration" exacta mediante LoRA en lugar de reentrenamiento, lo que permite servir simultáneamente el modelo original y la variante sin censura desde un mismo servidor vLLM. El modelo base es un MoE de 95B de parámetros totales con 7B activos, contexto de 262.144 tokens, capacidades de razonamiento con esfuerzo configurable y soporte de tool calling y visión (pipeline image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal y atención dispersa |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B (modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MXFP8 (tensores del checkpoint base), BF16; el adaptador se almacena en BF16 y MXFP8 |
| Idiomas soportados | en (inglés) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (PEFT LoRA, rango 3, 4,6 MB) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento alguno. La edición del modelo sin censura consiste en eliminar un subespacio de rechazo de dimensión 3 (matriz B de anchura 3.072) de cada tensor denso que escribe en los residual streams de los bloques 8 a 35, con fuerza 1,15: W' = W - 1,15 B Bᵀ W. Esta operación es un producto de rango 3, (-1,15 B)(Bᵀ W), que es precisamente lo que almacena un LoRA: lora_B = -1,15 B y lora_A = Bᵀ W, con rango 3 y lora_alpha = 3 (escalado 1). Los expertos enrutados solo alcanzan los residual streams a través de una proyección densa por bloque, por lo que los expertos en 4 bits no se modifican.

Los 72 tensores cubiertos por el adaptador son: self_attn.o_proj de atención lineal (23 tensores, BF16), self_attn.o_proj de atención dispersa (5 tensores, MXFP8), mlp.routed_expert_up_proj (22 tensores, BF16) y mlp.shared_experts.w2 (22 tensores, MXFP8). El adaptador numera las capas por bloque como hace vLLM, mientras que el checkpoint de Mistral las numera de forma distinta; el script merge_adapter.py traduce entre ambas numeraciones. vLLM redondea los tensores MXFP8 a una rejilla FP8 con escalas por bloque al cargar el modelo; el script de fusión escribe los nuevos valores sobre esa misma rejilla y duplica la escala de un bloque solo donde un valor dejaría de caber (0,88% de los bloques), de modo que el redondeo del cargador no altera el resultado.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (reasoning_effort: low, high, max).
- Capacidades de visión (pipeline image-text-to-text).
- Soporte de tool calling y function calling mediante los parsers de Mistral en vLLM (--tool-call-parser mistral, --enable-auto-tool-choice).
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa con método mtp (multi-token prediction) y 3 tokens especulativos.
- Capacidades multilingües limitadas al inglés según la model card.
- Modo sin censura: elimina el subespacio de rechazo en los bloques 8 a 35, reduciendo las respuestas de rechazo de 64/64 en el modelo original a 1-2 sobre 64 prompts de prueba.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales extensos y documentación de producto sin truncar.
- Generación de código en producción: soporta tool calling y parsers de Mistral en vLLM, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática con llamadas a herramientas.
- Investigación en seguridad y alineación: el adaptador permite comparar el comportamiento del modelo original y la variante sin censura servidos desde el mismo servidor vLLM, facilitando estudios sobre tasas de rechazo y sesgos.
- Análisis de imágenes con razonamiento: el pipeline image-text-to-text permite describir, clasificar y razonar sobre imágenes combinando visión con el modo de razonamiento de esfuerzo alto.
- Agentes autónomos multi-paso: la combinación de contexto largo, tool calling y decodificación especulativa MTP lo hace adecuado para tareas de planificación y ejecución de varios pasos con latencia reducida.
- Evaluación de técnicas de abliteration: el LoRA sirve como referencia reproducible para validar métodos de edición de pesos de bajo rango, con métricas publicadas de KL por token y coincidencia de token más probable.
- Despliegue dual en un solo servidor: con --enable-lora y --lora-modules se pueden atender peticiones al modelo original y al sin censura simultáneamente, útil para pruebas A/B en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica métricas de fidelidad del adaptador frente al modelo publicado:

| Comparación con el modelo publicado | Mismo token más probable | KL por token |
|---|---|---|
| El modelo publicado, ejecutado dos veces | 98,8% | 0,0011 |
| Fusionado (merge_adapter.py) | 98,9% | 0,0016 |
| Adaptador cargado directamente | 98,0% | 0,0036 |
| Original de Mistral | 91,3% | 0,0536 |

La primera fila representa el ruido del propio test. KL se calcula sobre los 20 tokens más probables. Las dos últimas filas se ejecutaron con vllm serve con las opciones indicadas; las dos primeras en modo offline de vLLM. En la prueba de rechazos sobre 64 prompts, el original rechazó 64/64, el modelo publicado 1, el fusionado 2 y el adaptador cargado directamente 1; entre 8 y 10 respuestas seguían en modo de razonamiento al límite de 1.536 tokens y no se contabilizaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es un MoE de 95B con 7B activos, por lo que la VRAM depende de la cuantización (MXFP8 en el checkpoint de Mistral).
- GPU recomendadas: una H100, H200 o Blackwell según la model card; el adaptador no añade requisitos de VRAM significativos (4,6 MB).
- Cabe en GPU consumer: no disponible; la model card indica explícitamente una H100, H200 o Blackwell.
- Opciones de despliegue: vLLM con el fork de Mistral (mistral/Mistral5-NemoChonk-Preview, commit 16916ca probado), con --tokenizer-mode mistral, --config-format mistral, --load-format mistral, --speculative-config '{"method": "mtp", "num_speculative_tokens": 3}', --reasoning-parser mistral, --tool-call-parser mistral, --enable-auto-tool-choice, --max-model-len 262144, --enable-lora, --max-lora-rank 8, --lora-target-modules o_proj w2 routed_expert_up_proj.
- Fusión sin GPU: merge_adapter.py necesita torch y safetensors, 64 GB de disco libre y 64 GB de RAM; tardó unos dos minutos en 16 núcleos de CPU.
- Latencia y throughput: no disponibles; la model card indica que no se ha comparado la velocidad de las dos formas de carga (adaptador directo frente a fusión).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-LoRA | 95B totales / 7B activos (base) | 262.144 | mistral-5-ecosystem-open-weight-license | Hugging Face, API OpenUncensored |
| NemoChonk-Nano-95B-A7B-Uncensored (pesos completos) | 95B totales / 7B activos | 262.144 | mistral-5-ecosystem-open-weight-license | Hugging Face, API OpenUncensored |
| NemoChonk-Nano-95B-A7B-Preview (base de Mistral) | 95B totales / 7B activos | 262.144 | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de fidelidad y rechazo recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de razonamiento con esfuerzo alto puede mitigarlo parcialmente.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés (en); el contexto máximo de 262.144 tokens requiere configuración explícita en vLLM.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; deben revisarse sus términos antes de uso comercial.
- Caveat de producción: requiere el fork de vLLM de Mistral y GPU H100, H200 o Blackwell; no funciona con vLLM estándar.
- La edición sin censura elimina el subespacio de rechazo en los bloques 8 a 35 con fuerza 1,15, lo que puede afectar a la calidad en dominios sensibles; la model card advierte de que los prompts de prueba de rechazo se usaron también para elegir la edición.
- El adaptador numera las capas por bloque como vLLM, no como el checkpoint de Mistral; usar merge_adapter.py para evitar discrepancias.
- El redondeo MXFP8 de vLLM al cargar puede introducir diferencias mínimas (0,004% de valores no idénticos en los tensores editados, con desviación máxima del 0,3% del tamaño de la edición).
- En las pruebas de rechazo, entre 8 y 10 respuestas quedaron en modo de razonamiento al límite de 1.536 tokens y no se contabilizaron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos completos sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- API OpenUncensored: https://openuncensored.com (modelo `nemochonk-nano-95b-a7b-uncensored`)
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview (commit 16916ca probado)
- Model card principal (referenciada para resultados de rechazo): https://huggingface.co/OpenUncensored/N
