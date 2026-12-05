# RedHatAI/starcoder2-3b-FP8

## Resumen

RedHatAI/starcoder2-3b-FP8 es una version cuantizada a FP8 del modelo bigcode/starcoder2-3b, desarrollada por Neural Magic (publicada bajo el espacio RedHatAI) y orientada a inferencia eficiente de generacion de codigo. El modelo base StarCoder2-3B fue entrenado por BigCode, una colaboracion entre Hugging Face y ServiceNow, sobre 3,3 billones de tokens de codigo en mas de 600 lenguajes de programacion. Esta version FP8 reduce el peso de los parametros de 16 a 8 bits, disminuyendo el tamano en disco y los requisitos de VRAM aproximadamente un 50 % sin perdida apreciable de calidad en HumanEval+.

La relevancia actual del modelo reside en su relacion calidad/coste para autocompletado de codigo y tareas de generacion en produccion: con 3.181 millones de parametros y un contexto de 16.384 tokens (heredado del modelo base), puede desplegarse en una sola GPU consumer o en una GPU de datacenter con vLLM >= 0.5.2, ofreciendo throughput alto y latencia baja. La cuantizacion FP8 esta soportada de forma nativa por hardware Hopper (H100) y Ada Lovelace (RTX 4090, L40S), lo que la convierte en una opcion practica para servir el modelo a escala.

Esta ficha describe la version cuantizada, pero muchos de los datos de arquitectura, contexto y capacidades provienen del modelo base StarCoder2-3B, ya que la model card de la version FP8 no los repite. Se indica explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (StarCoder2), con Grouped Query Attention |
| Parametros totales | 3.181.366.272 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (modelo base); la model card de la version FP8 no lo explicita |
| Tipos de cuantizacion | FP8 (pesos y activaciones), cuantizacion simetrica per-tensor de operadores lineales; lm_head sin cuantizar |
| Idiomas soportados | Ingles (uso previsto declarado); el modelo base soporta mas de 600 lenguajes de programacion |
| Licencia | bigcode-openrail-m (licencia "other" en el repo) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM >= 0.5.2 |

## Arquitectura y entrenamiento

El modelo base StarCoder2-3B es un transformer decoder-only denso con atencion de tipo Grouped Query Attention y sesgo de atencion (attention bias), entrenado por BigCode sobre 3,3 billones de tokens de codigo procedentes del dataset The Stack v2, con un contexto de 16.384 tokens. La version FP8 no modifica la arquitectura: solo cuantiza los pesos y las activaciones de los operadores lineales de los bloques transformer, manteniendo el resto de la red en su formato original.

La cuantizacion se realizo con AutoFP8 / LLM Compressor de Neural Magic, usando 512 secuencias de calibracion del dataset UltraChat con longitud maxima de 4.096 tokens. Se aplico cuantizacion simetrica per-tensor (una unica escala lineal para pesos y activaciones), dejando fuera el lm_head. El resultado son pesos en formato compressed-tensors listos para vLLM >= 0.5.2. No se dispone de informacion sobre si el modelo base recibio RLHF o DPO; la model card de la version FP8 no lo menciona.

## Capacidades

- Generacion de codigo en mas de 600 lenguajes de programacion (herencia del modelo base StarCoder2-3B).
- Relleno de codigo (fill-in-the-middle) en el modelo base; la model card de la version FP8 no lo confirma explicitamente.
- Generacion de texto general y respuestas a instrucciones en ingles.
- Razonamiento basico sobre codigo: explicaciones, refactorizaciones y correccion de errores.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento extendido (thinking mode) ni etiquetas think.
- No se documenta soporte de vision ni audio.
- Capacidades multilingues limitadas al ingles segun el uso previsto declarado (out-of-scope: uso en idiomas distintos del ingles).

## Casos de uso

- Autocompletado de codigo en IDE: el modelo puede integrarse en editores mediante vLLM con la API compatible de OpenAI, ofreciendo latencia baja gracias a su tamano de 3B y a la cuantizacion FP8, adecuada para sugerencias en tiempo real.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo produce casos de prueba en el mismo lenguaje; su contexto de 16.384 tokens permite incluir el modulo completo como referencia.
- Documentacion automatica de funciones y modulos: el modelo puede generar docstrings y comentarios a partir del codigo fuente, tarea para la que el modelo base fue evaluado.
- Asistente de refactorizacion en pipelines de CI: se puede desplegar como servicio interno con vLLM y consultarlo desde scripts de revision de codigo para proponer mejoras o detectar patrones problematicos.
- Traduccion entre lenguajes de programacion: el modelo base esta entrenado en multiples lenguajes, lo que permite portar fragmentos entre lenguajes con sintaxis similar.
- Generacion de codigo SQL y consultas de analisis de datos: util para asistentes de BI que traducen lenguaje natural a SQL en ingles.
- Servicio de inferencia de bajo coste: al ocupar aproximadamente la mitad de VRAM que la version FP16, permite desplegar el modelo en una sola GPU consumer (RTX 4090) o en GPUs de datacenter con alta concurrencia.

## Benchmarks y rendimiento

La model card de la version FP8 reporta resultados en HumanEval+ comparando con el modelo base sin cuantizar.

| Benchmark | starcoder2-3b-FP8 | starcoder2-3b (sin cuantizar) |
|---|---|---|
| HumanEval+ (pass@1 medio) | 35,53 | 35,35 |

La model card incluye un comentario sobre OpenLLM Leaderboard v1 (73,19 frente a 73,48) que aparece comentado en el README y no se presenta como resultado oficial. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB para los pesos en FP8; con cache KV y overhead de ejecucion, se recomienda un minimo de 6-8 GB de VRAM para contexto moderado.
- GPU recomendadas: H100, L40S y RTX 4090 (soporte nativo de FP8 en hardware Hopper y Ada Lovelace); A100 no tiene soporte nativo de FP8 y puede requerir emulacion, con menor rendimiento.
- Cabe en GPU consumer: si, en RTX 4090 y en GPUs Ada Lovelace con al menos 8 GB de VRAM; en GPUs Ampere (RTX 3090) puede ejecutarse pero sin aceleracion FP8 nativa.
- Opciones de despliegue: vLLM >= 0.5.2 (soporte oficial declarado), TGI (tag text-generation-inference presente en el repo) y transformers con compressed-tensors. No se documenta soporte de llama.cpp ni Ollama para este formato FP8.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/starcoder2-3b-FP8 | 3,18B | 16.384 (base) | 35,53 | bigcode-openrail-m | Hugging Face, vLLM |
| bigcode/starcoder2-3b | 3,18B | 16.384 | 35,35 | bigcode-openrail-m | Hugging Face, transformers |
| bigcode/starcoder2-7b | 7B | 16.384 | no disponible en esta ficha | bigcode-openrail-m | Hugging Face |
| Qwen2.5-Coder-3B | 3B | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores se limita a datos de parametros y contexto; no se dispone de resultados de benchmarks de esos modelos en la informacion proporcionada, por lo que no se comparan cifras de rendimiento.

## Limitaciones y advertencias

- La cuantizacion FP8 puede introducir pequenas degradaciones en tareas distintas de HumanEval+; no se han publicado evaluaciones exhaustivas de la version cuantizada.
- El modelo esta pensado para uso en ingles; su uso en otros idiomas queda fuera del alcance declarado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar APIs, funciones o librerias inexistentes; requiere validacion en produccion.
- Sesgos conocidos: el modelo base se entrena con codigo publico de GitHub, lo que puede reproducir sesgos de estilo, licencias y practicas de programacion presentes en ese corpus.
- Restricciones de licencia: bigcode-openrail-m incluye clausulas de uso aceptable y obligaciones de atribucion; es necesario revisar el acuerdo antes de uso comercial.
- La version FP8 requiere vLLM >= 0.5.2 o transformers con compressed-tensors; no es compatible con llama.cpp ni con formatos GGUF.
- El contexto maximo practico puede verse limitado por la VRAM disponible al crecer la cache KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/starcoder2-3b-FP8
- Modelo base: https://huggingface.co/bigcode/starcoder2-3b
- Acuerdo de licencia bigcode-openrail-m: https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement
- Repositorio AutoFP8 (Neural Magic): https://github.com/neuralmagic/AutoFP8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- HumanEval+: https://github.com/openai/human-eval
- Fork de EvalPlus de Neural Magic: https://github.com/neuralmagic/evalplus
