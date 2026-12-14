# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su uso con llama.cpp. Se trata de una conversión a Q4_K_M (2,644 GB) junto con dos proyectores multimodales (mmproj) en BF16 y Q8_0 que permiten procesar entradas de imagen, aunque el codificador de visión se distribuye por separado. El modelo es un base model, es decir, no está alineado para diálogo: su propósito es la continuación de texto y el ajuste fino posterior.

El modelo subyacente pertenece a la familia Qwen3.5 de Alibaba, que introduce una arquitectura híbrida con Gated Delta Networks combinadas con mezcla de expertos dispersa (MoE), fusión temprana de tokens multimodales y entrenamiento con RL a gran escala. Con 4.205.751.296 parámetros y una ventana de contexto de 32K según la tabla de hardware del autor, está pensado para experimentación, ajuste fino con LoRA y desarrollo de aplicaciones que requieran un modelo compacto desplegable en GPU de consumo.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada lista para llama.cpp de un modelo base de última generación, con métricas de fidelidad frente a BF16 publicadas por el autor (KL de 0,013224 en WikiText-2 y 94,353 % de acuerdo top-1), lo que permite evaluar la pérdida de calidad de la cuantización antes de integrarla en un pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated Delta Networks y mezcla de expertos dispersa (MoE) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q4_K_M (pesos principales); mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko (etiquetados en el repo); el modelo base declara cobertura de 201 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida que combina Gated Delta Networks con capas de mezcla de expertos dispersa, diseñada para obtener alto rendimiento de inferencia con baja latencia y coste reducido. La familia Qwen3.5 incorpora fusión temprana de tokens multimodales (visión y lenguaje entrenados conjuntamente desde el inicio), lo que según la model card upstream alcanza paridad con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual. El entrenamiento incluye RL escalado a entornos de millones de agentes con distribuciones de tareas progresivamente más complejas.

Esta publicación concreta no entrena el modelo: Xylolabs convierte los pesos originales a GGUF y los cuantiza a Q4_K_M, omitiendo el codificador de visión del archivo principal y distribuyéndolo aparte como mmproj. Según las notas de actualización, la versión Q4_K_M del 2026-12-06 se mejoró con OBS/GPTQ (KL medio 0,01395). No se dispone de datos sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto y continuación de texto: al ser un modelo base, su función principal es predecir el siguiente token; no está alineado para seguir instrucciones sin ajuste fino.
- Razonamiento, código y matemáticas: heredados del modelo base Qwen3.5, que declara mejoras en estas áreas frente a generaciones anteriores.
- Visión: soportada mediante los proyectores mmproj (BF16 o Q8_0) usados con `llama-mtmd-cli`; el codificador de visión no está incluido en el GGUF principal.
- Soporte multilingüe: el repo etiqueta en y ko; la model card upstream declara cobertura de 201 idiomas.
- Ajuste fino eficiente: los tokens de control `<|im_start|>` y `<|im_end|>` fueron entrenados para permitir PEFT estilo LoRA con la plantilla de chat oficial, lo que evita reentrenar embeddings.
- Tool calling y agentes: no confirmado explícitamente para esta variante base en la información disponible; la familia Qwen3.5 declara capacidades de agentes en el modelo base.

## Casos de uso

- Ajuste fino con LoRA para dominios específicos: el modelo base y sus tokens de control permiten entrenar adaptadores con PEFT sobre la plantilla oficial sin tocar los embeddings, lo que reduce el coste de personalización en tareas como clasificación o extracción de entidades.
- Experimentación en investigación: al ser un base model en GGUF, es adecuado para estudiar comportamiento de continuación de texto, calibración y efectos de la cuantización en entornos de laboratorio con hardware modesto.
- Generación de texto asistida en local: con 2,6 GB en Q4_K_M cabe en GPU de consumo y permite prototipar pipelines de generación de texto sin depender de servicios en la nube.
- Procesamiento multimodal ligero: usando los mmproj con `llama-mtmd-cli` se pueden hacer pruebas de descripción de imágenes o respuesta a preguntas visuales en equipos con 24 GB de VRAM.
- Evaluación de cuantizaciones: las métricas de KL y top-1 frente a BF16 publicadas por el autor permiten comparar la fidelidad de Q4_K_M con otras cuantizaciones antes de elegir una para producción.
- Desarrollo de aplicaciones multilingües: la cobertura declarada de 201 idiomas del modelo base permite prototipar tareas en inglés, coreano y otros idiomas, aunque la calidad por idioma no está documentada en esta ficha.
- Base para destilación o generación de datos sintéticos: un modelo base de 4B puede usarse para generar corpus de entrenamiento o como profesor en destilación, con la ventaja de ejecutarse en una sola GPU.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 en WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 2,644 GB | 0,013224 | 94,353 % | 0,014679 | 93,912 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 2,644 GB; con contexto de 32K y caché KV el consumo real es mayor, pero cabe holgadamente en GPU de 24 GB.
- GPU recomendadas según el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), GPU de datacenter de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256/512 GB) y B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 5090 y cualquier GPU con al menos 24 GB para contexto de 32K.
- Opciones de despliegue: llama.cpp (versión concreta enlazada por el autor o posterior), con `llama-completion` para texto y `llama-mtmd-cli` para multimodal. El repo incluye la etiqueta `endpoints_compatible`; no se documentan otras opciones como vLLM u Ollama para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs Qwen3.5-4B-Base-GGUF (Q4_K_M) | 4,2B | 32K | GGUF | Apache 2.0 | Cuantización Q4_K_M con métricas KL publicadas |
| Qwen/Qwen3.5-4B-Base (original) | 4,2B | no disponible | safetensors | Apache 2.0 | Pesos completos, compatible con Transformers, vLLM y SGLang |
| Qwen3 (generación anterior) | no disponible | no disponible | varios | Apache 2.0 | Referencia de la model card upstream para comparar paridad |

No se dispone de datos de benchmarks de tareas que permitan una comparación cuantitativa con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está alineado para seguir instrucciones ni para diálogo directo; la model card upstream indica que su uso previsto es ajuste fino, aprendizaje en contexto e investigación, no interacción directa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; al no haber alineación, la probabilidad de generar contenido incorrecto o incoherente es mayor que en variantes instruct.
- Sesgos: no se documentan sesgos específicos en la información disponible; el modelo base puede reflejar sesgos presentes en sus datos de entrenamiento.
- Limitaciones de idioma: el repo etiqueta solo en y ko, aunque el modelo base declara 201 idiomas; la calidad por idioma no está verificada en esta ficha.
- Visión separada: el codificador de visión no está en el GGUF principal y requiere pasar el mmproj con `llama-mtmd-cli`; sin él, el modelo solo procesa texto.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base original y citar la release de Qwen3.5-4B-Base.
- Producción: las métricas de fidelidad de cuantización son del autor y se basan en WikiText-2; no sustituyen una evaluación en la tarea concreta antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Model card upstream (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF/blob/main/BENCHMARKS.md
