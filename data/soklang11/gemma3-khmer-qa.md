# Soklang11/gemma3-khmer-qa

## Resumen

`Soklang11/gemma3-khmer-qa` es un ajuste fino (fine-tune) del modelo multimodal Gemma 3 de 4.000 millones de parametros en su variante instruct (`unsloth/gemma-3-4b-it-unsloth-bnb-4bit`), publicado por el usuario Soklang11. El modelo se presenta como un vision-language model orientado a tareas de pregunta-respuesta (QA), presumiblemente en jemer (khmer) segun indica el nombre del repositorio, aunque la metadata de Hugging Face solo declara el idioma ingles (`en`).

El autor ha generado y distribuido los pesos en formato GGUF cuantizado (Q4_K_M) junto con el proyector multimodal (`mmproj`) en F16, lo que permite ejecutarlo con `llama.cpp` y `llama-mtmd-cli` en hardware de consumo. El ajuste y la conversion se realizaron con Unsloth, que acelera el entrenamiento y simplifica la exportacion a GGUF.

Su relevancia es limitada y practica: se trata de un modelo comunitario con 149 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, pensado para experimentacion con QA multimodal en jemer sobre una base Gemma 3 de 4B. La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas de Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, base `gemma-3-4b-it`); vision-language model |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M; proyector multimodal `mmproj` en F16; modelo base en bnb-4bit durante el ajuste |
| Idiomas soportados | Metadata: `en`. El nombre del repositorio sugiere jemer (khmer), pero no esta confirmado en la metadata |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (`gemma-3-4b-it.Q4_K_M.gguf`, `gemma-3-4b-it.F16-mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-4b-it-unsloth-bnb-4bit`, es decir, una version cuantizada en 4 bits del Gemma 3 instruct de 4B. Gemma 3 es una familia de modelos multimodales de Google que combina un backbone de lenguaje con un codificador de vision para tareas de imagen-texto-a-texto (`image-text-to-text`). El ajuste fino se realizo con Unsloth, que segun la model card acelero el entrenamiento "2x" y facilito la exportacion a GGUF.

No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO adicionales. La unica innovacion tecnica documentada es el ajuste del comportamiento del token BOS para compatibilidad con GGUF, y la conversion a GGUF con proyector multimodal separado (`mmproj`), lo que permite inferencia multimodal en `llama.cpp`.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de imagenes y texto combinados (vision-language model) mediante el proyector `mmproj`.
- Pregunta-respuesta multimodal, segun el nombre del repositorio (`khmer-qa`).
- Compatibilidad con `llama.cpp` y `llama-mtmd-cli` para inferencia multimodal.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no confirmadas; la metadata solo declara ingles, aunque el nombre sugiere jemer.
- Tool calling, agentes, modo thinking, audio: no disponible en la informacion proporcionada.

## Casos de uso

- **QA multimodal en jemer (experimental):** el modelo puede responder preguntas sobre imagenes en jemer si el ajuste fino se realizo con datos en ese idioma, usando `llama-mtmd-cli` con el `mmproj` F16. Adecuado por su tamano 4B y cuantizacion Q4_K_M, que permite ejecucion local.
- **Prototipado de vision-language en hardware de consumo:** al estar en GGUF Q4_K_M, cabe en GPUs de gama media y permite probar pipelines de imagen-texto sin infraestructura cloud.
- **Integracion en aplicaciones de escritorio con `llama.cpp`:** el formato GGUF y la compatibilidad con `llama-cli`/`llama-mtmd-cli` facilitan incrustar el modelo en aplicaciones locales sin dependencias de servidores.
- **Evaluacion comparativa de fine-tunes comunitarios:** util como referencia para medir el efecto de un ajuste fino sobre Gemma 3 4B en tareas de QA.
- **Generacion de respuestas conversacionales con contexto de imagen:** el pipeline `image-text-to-text` permite construir asistentes que describan o respondan sobre imagenes.
- **Despliegue via Ollama (con limitaciones):** la model card documenta un procedimiento para crear un modelo Ollama a partir del modelo bf16 fusionado, aunque Ollama no soporta ficheros `mmproj` separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 12,0 GB, pero el recuento de parametros no esta verificado y no se infiere VRAM a partir del tamano de pesos. Como referencia cualitativa, un modelo base de 4B en Q4_K_M suele requerir del orden de 3-4 GB de VRAM, pero este dato no procede de la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion; el formato Q4_K_M sugiere que es viable en GPUs de gama media, pero no hay datos verificados.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf Soklang11/gemma3-khmer-qa --jinja`), `llama-mtmd-cli` para multimodal, Ollama (con el procedimiento documentado en la model card), y `transformers` (libreria declarada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Soklang11/gemma3-khmer-qa | No disponible (base Gemma 3 4B) | No disponible | Apache 2.0 | Hugging Face, GGUF | Fine-tune comunitario, 149 descargas, 0 likes |
| unsloth/gemma-3-4b-it-unsloth-bnb-4bit | 4B (base) | No disponible | Apache 2.0 (heredada de Gemma 3) | Hugging Face | Modelo base del fine-tune, cuantizado en 4 bits |
| Gemma 3 4B instruct (Google) | 4B | No disponible en esta ficha | Gemma Terms of Use | Hugging Face, Google AI | Modelo original multimodal de Google |

La comparativa se limita a la informacion disponible; no se dispone de datos de rendimiento para comparar objetivamente.

## Limitaciones y advertencias

- Metadata de idioma limitada a `en`, pese al nombre `khmer-qa`; el soporte real de jemer no esta verificado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en QA multimodal.
- Riesgo de alucinacion inherente a modelos de 4B y a fine-tunes comunitarios sin evaluacion.
- El recuento de parametros no esta verificado; no se debe inferir tamano ni VRAM del tamano del repositorio.
- Licencia Apache 2.0 declarada, pero el modelo base Gemma 3 puede arrastrar condiciones adicionales (Gemma Terms of Use); conviene revisar antes de uso comercial.
- Ollama no soporta ficheros `mmproj` separados para modelos de vision; requiere fusionar a bf16 segun la model card.
- El comportamiento del token BOS fue modificado para compatibilidad GGUF, lo que puede afectar a la reproducibilidad respecto al modelo base.
- Modelo con muy baja adopcion (149 descargas, 0 likes); sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Soklang11/gemma3-khmer-qa
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- `llama.cpp` (referenciado en la model card): https://github.com/ggerganov/llama.cpp
