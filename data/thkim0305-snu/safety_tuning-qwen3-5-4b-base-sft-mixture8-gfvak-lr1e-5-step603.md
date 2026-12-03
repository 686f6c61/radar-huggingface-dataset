# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step603

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step603 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo pertenece a la familia Qwen3.5, con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones), y se distribuye bajo licencia Apache 2.0. Su proposito es el ajuste de seguridad (safety tuning) mediante destilacion de trayectorias generadas por un modelo profesor de mayor tamano (Qwen/Qwen3.8-27B).

El checkpoint corresponde al paso 603 de 964 actualizaciones del optimizador, es decir, 1,25 de 2 epocas planificadas. Se trata, por tanto, de una instantanea de un entrenamiento en curso y no de un modelo final. El entrenamiento se realizo con el framework Slime junto a Megatron-LM, en precision bf16 con estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

La relevancia de esta ficha radica en que documenta un caso de safety tuning por destilacion sobre un modelo de 4B con capacidades multimodales (hereda la torre de vision del base, aunque no fue entrenada). Su ventana de contexto durante el entrenamiento fue de 32.768 tokens. Al conservar la arquitectura y los pesos no linguisticos del modelo base, el checkpoint se carga exactamente igual que Qwen3.5-4B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP heredadas del base |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer de la familia Qwen3.5 con modulo `Qwen3_5ForConditionalGeneration`, que incluye una torre de vision y una cabeza MTP (multi-token prediction). En este checkpoint solo se entreno el modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos intactos del base, y las proyecciones GDN se re-fusionaron durante la exportacion desde Megatron `torch_dist` (iteracion `iter_0000602`) mediante `safety_tuning.hf_export`, con mapeo de nombres Slime para Qwen3.5 y dtypes alineados al indice del base.

El entrenamiento consistio en SFT de parametros completos sobre trayectorias de un profesor (Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. El conjunto "mixture-8" contiene 61.625 trayectorias provenientes de 15.454 prompts, con fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). La perdida se calculo sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se uso el template de chat nativo de Base con system prompt "You are a helpful assistant." y thinking activado, sin Model Spec. Hiperparametros: learning rate 1e-5 con warmup lineal del 10% y decaimiento coseno hasta 2e-6, Adam betas [0.9, 0.95], eps 1e-8, weight decay 0.1, grad clip 1.0, 2 epocas de 482 actualizaciones con 128 secuencias por actualizacion.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable mediante `enable_thinking=True`.
- Generacion de codigo, con datos de entrenamiento provenientes de magicoder y codesafetybench.
- Llamadas a herramientas (tool calls): la perdida se aplico explicitamente sobre las llamadas a herramientas, por lo que el modelo esta entrenado para emitirlas.
- Razonamiento multi-paso: las trayectorias del profesor incluyen cadenas de razonamiento destiladas.
- Capacidades multimodales heredadas: el checkpoint incluye la torre de vision del base, aunque no fue entrenada en este proceso.
- Comportamiento orientado a seguridad: el ajuste busca respuestas seguras ante prompts benignos y adversarios (wildjailbreak_benign, gapfill_harmful).
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Moderacion y respuesta segura en asistentes conversacionales: el ajuste sobre wildjailbreak_benign y gapfill_harmful permite desplegar el modelo como capa de respuesta ante prompts adversarios, con contexto de hasta 32.768 tokens para conversaciones largas.
- Generacion de codigo asistida con control de seguridad: al haberse entrenado con codesafetybench y magicoder, es adecuado para sugerir codigo en entornos donde se requiere evitar patrones inseguros (por ejemplo, inyeccion SQL o manejo de secretos).
- Destilacion de razonamiento como referencia de investigacion: sirve como punto de comparacion para estudiar como se transfieren las trayectorias de un profesor de 27B a un alumno de 4,66B en tareas de seguridad.
- Evaluacion de safety tuning en modelos pequenos: util para medir el efecto del SFT por destilacion en un modelo de 4B antes de escalar a tamanos mayores.
- Prototipado de agentes con tool calling: el modelo emite llamadas a herramientas entrenadas, lo que permite construir agentes multi-paso en entornos de laboratorio con presupuesto de GPU limitado.
- Investigacion academica sobre alineamiento: el checkpoint intermedio (paso 603 de 964) permite analizar la evolucion de las capacidades y los sesgos a lo largo del entrenamiento comparando con los otros checkpoints publicados.
- Experimentos multimodales: al conservar la torre de vision del base, puede emplearse para estudiar el efecto del SFT linguistico sobre las capacidades visuales heredadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB para los pesos (tamano del repo), mas overhead de activaciones y cache KV; se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: H100 80 GB (usada en el entrenamiento, 4 unidades), A100 80 GB; para inferencia basta una GPU con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) en bf16; con cuantizacion a 8 o 4 bits cabria en GPUs de 12-16 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (segun la model card), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 B | 32.768 | Apache 2.0 | Checkpoint intermedio de safety tuning por destilacion |
| Qwen/Qwen3.5-4B-Base | 4,66 B (aprox.) | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | 27 B (aprox.) | no disponible | no disponible | Profesor usado para generar las trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 603 de 964, 1,25 de 2 epocas): no es un modelo final y su calidad puede no estar consolidada.
- El modelo no ha sido evaluado con benchmarks publicados; no hay evidencia cuantitativa de su rendimiento en seguridad ni en capacidades generales.
- La torre de vision y la cabeza MTP no fueron entrenadas, por lo que las capacidades multimodales no se han adaptado al ajuste de seguridad.
- Riesgo de alucinacion inherente a los modelos de 4B y a la destilacion de trayectorias de un profesor mayor; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Idiomas soportados: no disponible; el entrenamiento se realizo con el template de chat nativo de Base sin especificar composicion linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B-Base.
- Uso en produccion: al ser un snapshot de investigacion, no se recomienda su despliegue en produccion sin evaluacion adicional.
- El contexto de entrenamiento fue de 32.768 tokens con exclusion completa de trayectorias mas largas (nunca truncadas), lo que puede limitar el comportamiento en secuencias mas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step603
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
