# RedHatAI/starcoder2-15b-FP8

## Resumen

RedHatAI/starcoder2-15b-FP8 es una version cuantizada a FP8 del modelo bigcode/starcoder2-15b, un modelo de lenguaje especializado en generacion de codigo desarrollado originalmente por BigCode. La cuantizacion fue realizada por Neural Magic (ahora parte de Red Hat) mediante AutoFP8 y LLM Compressor, y reduce el peso de los parametros de 16 a 8 bits, disminuyendo aproximadamente a la mitad el espacio en disco y los requisitos de memoria GPU respecto al modelo original.

El modelo base StarCoder2-15b emplea una arquitectura transformer decoder-only con 15.957.889.024 parametros y una ventana de contexto de 16.384 tokens. Esta pensado para tareas de generacion y completado de codigo, y su licencia bigcode-openrail-m permite uso comercial con ciertas condiciones.

Esta version FP8 esta optimizada para inferencia con vLLM >= 0.5.2 y mantiene un rendimiento practicamente identico al modelo sin cuantizar en HumanEval+ (50,70 frente a 50,25), lo que la hace relevante para despliegues en produccion donde el ahorro de memoria y el throughput son criticos. El uso previsto declarado es comercial y de investigacion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (StarCoder2) |
| Parametros totales | 15.957.889.024 (~15,96 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (modelo base); la model card del modelo cuantizado usa max_model_len=4096 en el ejemplo de despliegue |
| Tipos de cuantizacion | FP8 (pesos y activaciones, simetrica per-tensor); solo operadores lineales dentro de los bloques transformer, ignorando lm_head |
| Idiomas soportados | Ingles (unico idioma declarado como uso previsto) |
| Licencia | bigcode-openrail-m (other) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base StarCoder2-15b es un transformer decoder-only entrenado por BigCode sobre un corpus masivo de codigo fuente. La version FP8 no modifica la arquitectura: unicamente cuantiza los pesos y las activaciones de los operadores lineales de los bloques transformer a FP8, aplicando cuantizacion simetrica per-tensor con una unica escala lineal. La capa lm_head se excluye de la cuantizacion.

El proceso de cuantizacion se realizo con AutoFP8 y LLM Compressor usando 512 secuencias de calibracion del dataset UltraChat (split train_sft), con una longitud maxima de secuencia de 4096 tokens. La calibracion requirio 8 GPUs con offloading de modelo. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion y completado de codigo en multiples lenguajes de programacion (capacidad heredada del modelo base StarCoder2).
- Razonamiento sobre codigo: explicacion, refactorizacion y depuracion.
- Generacion de texto general en ingles.
- Relleno de codigo (fill-in-the-middle) segun las capacidades del modelo base.
- Inferencia optimizada con vLLM >= 0.5.2, incluyendo serving compatible con la API de OpenAI.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se documentan capacidades de vision ni audio.
- Capacidades multilingues limitadas al ingles segun el uso previsto declarado.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo puede integrarse en extensiones de editor para sugerir lineas y bloques de codigo en tiempo real; la cuantizacion FP8 reduce la memoria necesaria y permite servir la inferencia con menor coste por peticion en vLLM.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba; su especializacion en codigo y su ventana de contexto permiten incluir el modulo completo como entrada.
- Revision de codigo automatizada: el modelo puede analizar diffs o pull requests y generar comentarios sobre posibles errores, aprovechando el contexto de hasta 16.384 tokens del modelo base.
- Documentacion tecnica: generacion de docstrings y comentarios a partir del codigo fuente, en pipelines de CI/CD que invocan el endpoint compatible con OpenAI de vLLM.
- Migracion y traduccion entre lenguajes: el modelo puede transformar fragmentos de codigo de un lenguaje a otro, util en tareas de modernizacion de bases de codigo.
- Asistente de codigo en entornos con GPU limitada: gracias a la cuantizacion FP8, el modelo ocupa aproximadamente la mitad que la version FP16, lo que permite desplegarlo en infraestructura con menos memoria por GPU o servir mas replicas en el mismo hardware.
- Generacion de snippets en herramientas de documentacion o tutoriales: el modelo puede producir ejemplos de codigo funcionales en ingles para guias tecnicas.

## Benchmarks y rendimiento

| Benchmark | starcoder2-15b-FP8 | starcoder2-15b (sin cuantizar) |
|---|---|---|
| HumanEval+ (average score) | 50,70 | 50,25 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (MMLU, GSM8K, etc.) para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para los pesos en FP8 (16.597 millones de parametros a 8 bits), mas memoria para activaciones y cache KV; en la practica se recomienda al menos 24 GB de VRAM para contextos moderados.
- GPU recomendadas: H100, A100 (40/80 GB) para produccion; L40S o RTX 4090 (24 GB) para despliegues de una sola GPU con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y GPUs con 24 GB o mas, siempre que se ajuste la longitud de contexto; en GPUs de 16 GB puede requerir reducir el contexto o el tamano de lote.
- Opciones de despliegue: vLLM >= 0.5.2 (recomendado y unico backend documentado), con soporte de serving compatible con OpenAI; no se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la cuantizacion FP8 reduce el uso de memoria aproximadamente un 50 % respecto a FP16, lo que previsiblemente mejora el throughput por GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Formato |
|---|---|---|---|---|---|
| RedHatAI/starcoder2-15b-FP8 | ~15,96 B | 16.384 (base) | 50,70 | bigcode-openrail-m | safetensors FP8 |
| bigcode/starcoder2-15b | ~15,96 B | 16.384 | 50,25 | bigcode-openrail-m | safetensors FP16/BF16 |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables (por ejemplo, otras variantes cuantizadas de StarCoder2 o modelos de codigo de tamano similar) para completar la comparativa.

## Limitaciones y advertencias

- Uso previsto limitado al ingles: la model card declara explicitamente que el uso en idiomas distintos del ingles queda fuera del alcance.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs, funciones o sintaxis inexistentes; requiere validacion en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el modelo base puede reflejar sesgos presentes en el corpus de codigo de entrenamiento.
- Licencia bigcode-openrail-m: permite uso comercial pero con condiciones (aceptacion del acuerdo de licencia y posibles restricciones de uso); es necesario revisar el acuerdo antes de desplegar en produccion.
- Compatibilidad limitada: la cuantizacion esta disenada para vLLM >= 0.5.2; otros backends pueden no soportar el formato compressed-tensors FP8.
- La model card del modelo cuantizado usa max_model_len=4096 en su ejemplo de despliegue, inferior al contexto maximo del modelo base; conviene verificar el comportamiento con contextos largos.
- El repositorio tiene un numero bajo de descargas (187) y ningun like, lo que sugiere una adopcion limitada y menor validacion por parte de la comunidad.
- No se documentan evaluaciones de seguridad ni filtros de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/starcoder2-15b-FP8
- Modelo base: https://huggingface.co/bigcode/starcoder2-15b
- Acuerdo de licencia bigcode-openrail-m: https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement
- AutoFP8 (herramienta de cuantizacion): https://github.com/neuralmagic/AutoFP8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM (documentacion): https://docs.vllm.ai/en/latest/
- HumanEval+: https://github.com/openai/human-eval
- Fork de EvalPlus de Neural Magic: https://github.com/neuralmagic/evalplus
