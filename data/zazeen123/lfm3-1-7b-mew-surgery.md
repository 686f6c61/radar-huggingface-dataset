# zazeen123/LFM3-1.7B-Mew-Surgery

## Resumen

LFM3-1.7B-Mew-Surgery es una variante derivada de LiquidAI/LFM3-1.7B en la que el autor, zazeen123, ha reducido el vocabulario del modelo para conservar únicamente tailandés e inglés. La edición es completamente "training-free": se eliminan los tokens que solo pueden generar otros sistemas de escritura, se renumeran el tokenizer y la capa de embeddings, y el resto de los pesos queda intacto. El resultado es un modelo un 3,9% más pequeño (unos 130 MB menos en BF16) con un vocabulario que pasa de 128.000 a 94.816 tokens.

El modelo conserva la arquitectura LFM3 de LiquidAI, con 1.700 millones de parámetros, y se distribuye en múltiples formatos: safetensors en BF16 para transformers, GGUF de 4 bits con matriz de importancia (imatrix) para llama.cpp y tres variantes ONNX (q4f16, q4 y fp16) pensadas para transformers.js y despliegue en navegador. Su relevancia radica en que demuestra que es posible recortar el vocabulario de un LLM sin reentrenar y sin degradar las predicciones en los idiomas conservados, además de ofrecer una cuantización Q4_K_M calibrada específicamente para tailandés que reduce drásticamente la pérdida de calidad en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, código custom incluido en el repo) |
| Parametros totales | 1,7B (según el modelo base; el recorte de vocabulario reduce el total un 3,9%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | BF16 (safetensors), Q4_K_M con imatrix (GGUF), ONNX q4f16, ONNX q4, ONNX fp16 |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | lfm1.0 (otra, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de LiquidAI/LFM3-1.7B, un transformer de 1,7B de parámetros. No ha habido entrenamiento adicional: la "cirugía" consiste en eliminar del vocabulario los tokens que solo pueden formar texto en sistemas de escritura distintos del tailandés y el inglés, renumerar el tokenizer y la matriz de embeddings, y dejar el resto de los pesos sin tocar. El autor indica que la edición se realizó y verificó con una herramienta local llamada model-surgery, que mide cada cambio frente al modelo original.

En cuanto a los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), no se proporciona información en la model card; se remite al modelo base LiquidAI/LFM3-1.7B. La innovación técnica destacable es la propia metodología de recorte de vocabulario sin reentrenamiento, junto con la cuantización Q4_K_M con matriz de importancia calculada sobre texto tailandés e inglés, que reduce la pérdida de perplejidad en tailandés del +11,8% (cuantización estándar) al +1,3%.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Razonamiento matemático con modo de pensamiento (etiquetas think) activado; en las pruebas se usan hasta 4.096 tokens de generación.
- Resolución de problemas matemáticos escritos: GSM8K y MGSM-Thai evaluados con respuestas redactadas.
- Tool calling / function calling en inglés y tailandés (15/15 y 12/15 en las pruebas del autor).
- Razonamiento multi-paso mediante el modo de pensamiento.
- Capacidades multilingües limitadas a tailandés e inglés; otros sistemas de escritura (japonés, chino, coreano, árabe, cirílico, hindi, etc.) no están soportados.
- Despliegue en navegador mediante ONNX y transformers.js (WebGPU y wasm).
- No dispone de visión ni audio.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno en tailandés con el mismo comportamiento que el original, y su tamaño reducido (994 MB en Q4_K_M) permite desplegarlo en servidores modestos para chats de soporte.
- Asistente de matemáticas educativas en tailandés: con el modo de pensamiento activado y un presupuesto de 3.840 tokens antes de cerrar el razonamiento, alcanza un 85% en MGSM-Thai, adecuado para tutores de problemas escolares.
- Agentes con tool calling en inglés y tailandés: las pruebas muestran 15/15 y 12/15 llamadas correctas, por lo que puede integrarse en pipelines de agentes que invoquen APIs en esos dos idiomas.
- Despliegue en navegador sin backend: las variantes ONNX q4f16 (952 MB) y q4 (1,85 GB) permiten ejecutar el modelo en el cliente con transformers.js, útil para aplicaciones web de privacidad donde el texto no sale del dispositivo.
- Edición y generación de contenido en tailandés en local: el GGUF Q4_K_M con imatrix (994 MB) cabe en equipos de consumo y conserva la calidad en tailandés con solo un +1,3% de perplejidad frente a BF16.
- Evaluación e investigación sobre recorte de vocabulario: el modelo sirve como caso de estudio reproducible de cirugía de modelos sin entrenamiento, con métricas publicadas de equivalencia de tokenización, estados ocultos y perplejidad.
- Generación de código y matemáticas en inglés: GSM8K con un 93% en respuestas escritas (frente al 92% del original), adecuado para asistentes técnicos en inglés con razonamiento paso a paso.

## Benchmarks y rendimiento

Resultados publicados por el autor (comparación frente al modelo original, ambos en GGUF Q8_0, mismas preguntas y ajustes):

| Prueba | Este modelo | Original | +R / −W | Lectura |
|---|---|---|---|---|
| 2.000 preguntas tipo test en tailandés (MMLU-ProX dev, azar 10%) | 24,1% | 24,2% | +8 / −10, p 0,81 | sin diferencia fiable |
| GSM8K, 200 respuestas matemáticas escritas | 93% | 92% | +3 / −1 | sin diferencia fiable |
| MGSM-Thai, 100 respuestas matemáticas escritas | 78% | 81% | +2 / −5 | sin diferencia fiable |
| Tool calls, inglés / tailandés | 15/15, 12/15 | 15/15, 12/15 | +0 / −0 | igual |
| Tool calls, japonés | 2/15 | 14/15 | +1 / −13 | peor (escritura eliminada) |

Calidad de cuantización GGUF (perplejidad en tailandés frente a BF16 y MMLU-ProX dev con 2.000 preguntas):

| GGUF | Tamano | Perplejidad tailandés vs BF16 | 2.000 preguntas tailandés vs BF16 |
|---|---|---|---|
| Q4_K_M estándar | 994 MB | +11,8% | peor: +62 / −103, p 0,0018 |
| Q4_K_M + imatrix (este archivo) | 994 MB | +1,3% | sin diferencia fiable: +63 / −74, p 0,39 |
| BF16 GGUF vs transformers | 3,2 GB | +0,3% | 21 de 2.000 respuestas difieren (+13 / −8) |

Otros datos medidos: con 4.096 tokens de pensamiento frente a 2.048 se obtiene +21 / −3; cerrar el pensamiento a 3.840 tokens en lugar de cortar a 4.096 mejora MGSM-Thai del 79% al 85% y GSM8K del 94% al 95% (+14 / −2, p 0,034 tras corrección). La tokenización de texto tailandés e inglés es idéntica al original (diferencia máxima en estados ocultos de 0,0; perplejidad coincidente a 1e-6).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,4 GB en BF16 (pesos de 3,2 GB más overhead), aproximadamente 1,2 GB en GGUF Q4_K_M (994 MB de pesos) y entre 1 y 3,5 GB para las variantes ONNX según el formato.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; para Q4_K_M basta con GPUs de consumo de 2 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada suficiente, usando el GGUF Q4_K_M o las variantes ONNX.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp / llama-server (requiere una build reciente que conozca la arquitectura `lfm3`), transformers.js con ONNX (WebGPU o wasm).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de configuración: el GGUF tiene `add_bos_token = false`; la plantilla de chat escribe el token BOS por sí misma, por lo que el chat funciona correctamente, pero la generación sin plantilla predice tailandés mucho peor (perplejidad en llama.cpp de 158,8 sin BOS frente a 32,6 con BOS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Mew-Surgery (este) | ~1,7B (3,9% menos que el base) | no disponible | th, en | lfm1.0 | Hugging Face, GGUF, ONNX |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | multilingüe (incluye th, en y otros) | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-ONNX | 1,7B | no disponible | multilingüe | lfm1.0 | Hugging Face |

Frente al modelo base, la diferencia principal es el vocabulario reducido (94.816 frente a 128.000 tokens), el menor tamaño (130 MB menos en BF16) y la pérdida total de soporte para sistemas de escritura distintos del tailandés y el inglés. El rendimiento en tailandés e inglés es estadísticamente equivalente al original según las pruebas del autor. La variante ONNX de LiquidAI ofrece el mismo grafo en fp32 sin el recorte de vocabulario. No se dispone de comparaciones con otros modelos de 1,7B en la información proporcionada.

## Limitaciones y advertencias

- Solo tailandés e inglés: el texto en sistemas de escritura eliminados cae a bytes crudos que el modelo rara vez vio; en las pruebas de tool calling en japonés respondió 12 de 15 veces que el mensaje "parece corrupto". Para otros idiomas debe usarse el modelo original.
- El texto en inglés que contiene nombres en escrituras eliminadas empeora aproximadamente un 1,6% por carácter.
- El modelo piensa en inglés incluso cuando se le pregunta en tailandés, y algunas respuestas matemáticas largas entran en bucle sin terminar.
- Riesgo de alucinación: no se han publicado tasas específicas; al ser un modelo de 1,7B debe validarse en producción.
- Sesgos conocidos: no se documentan en la información disponible.
- Restricciones de licencia: licencia lfm1.0 (categoría "other"); deben revisarse los términos del archivo LICENSE del repo antes de uso comercial.
- Caveat de producción: el GGUF tiene `add_bos_token = false`, por lo que la generación sin plantilla de chat degrada gravemente el tailandés (perplejidad 158,8 frente a 32,6 con BOS).
- En el cómputo global de pruebas, incluyendo japonés, el modelo rinde peor que el original (+6 / −19, p 0,015), diferencia atribuible íntegramente a las 15 peticiones en japonés.
- Los system prompts probados no cambiaron la precisión de forma fiable (p ≥ 0,30).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zazeen123/LFM3-1.7B-Mew-Surgery
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante ONNX de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- Licencia: archivo LICENSE dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
