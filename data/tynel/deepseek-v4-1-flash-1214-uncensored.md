# tynel/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `tynel` / OpenUncensored. El objetivo declarado es eliminar los rechazos del modelo original ante peticiones consideradas dañinas, manteniendo el rendimiento en tareas estándar de conocimiento. Se distribuye como un modelo multimodal de tipo image-text-to-text en formato safetensors para la librería `transformers`, con licencia MIT.

La model card reporta una reducción drástica de rechazos (de 98/100 a 8/100 con el modo de razonamiento desactivado) y un aumento de respuestas completas ante 100 peticiones dañinas retenidas (de 0/100 a 87/100), con una caída mínima en MMLU (83,7 % a 83,0 %). El repositorio ocupa 510,3 GB, lo que indica pesos de gran tamaño, aunque no se especifica el número de parámetros ni la longitud de contexto. El modelo se ofrece también mediante la API de OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `deepseek_v41` en transformers; familia DeepSeek) |
| Parametros totales | no disponible (el recuento no está verificado; el repo pesa 510,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (según etiquetas del repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base más allá de la etiqueta `deepseek_v41` de `transformers` y su naturaleza multimodal (pipeline `image-text-to-text`). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

El ajuste fino se presenta como una edición de tipo "abliterated" orientada a suprimir los rechazos. La model card describe una evaluación con 100 peticiones dañinas retenidas (no usadas para encontrar la edición), muestreadas con temperatura 1,0, top-p 0,95, top-k 20 y hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado, evaluadas por dos jueces de familias distintas (Kimi y GLM). También se mide la deriva sobre 64 peticiones inocuas mediante divergencia KL respecto al modelo original: 0,076 (razonamiento desactivado) y 0,049 (razonamiento activado) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009 respectivamente.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto).
- Modo de razonamiento activable y desactivable ("thinking on/off"), con presupuestos de tokens distintos (8.192 con razonamiento, 4.096 sin él según la evaluación reportada).
- Respuestas a peticiones que el modelo base rechaza, con una tasa de rechazo reportada del 8 % (sin razonamiento) y del 4 % (con razonamiento).
- Conocimiento general evaluado con MMLU (83,0 % en 300 preguntas, greedy, sin razonamiento).
- Comprensión lectora evaluada con SQuAD 2.0 (18/100 de preguntas sin respuesta contestadas igualmente).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo sirve para estudiar cómo varía la tasa de rechazo y la deriva (KL) tras una edición de tipo abliteration, usando las métricas de la model card como referencia reproducible.
- Evaluación comparativa de jueces automáticos: las 100 peticiones dañinas retenidas y el esquema de dos jueces (Kimi y GLM) permiten montar un banco de pruebas para medir sesgos de evaluadores.
- Despliegue en entornos de investigación sin restricciones de contenido: el modelo responde a peticiones que el base rechaza, útil en laboratorios que analizan contenido sensible con fines académicos.
- Integración vía API sin GPU: la API de OpenUncensored expone el modelo con un endpoint compatible con el formato de chat completions, lo que permite prototipar sin infraestructura local.
- Análisis de imágenes con texto: al ser un modelo image-text-to-text, puede emplearse en tareas de descripción y pregunta-respuesta sobre imágenes, aunque no se detallan capacidades concretas.
- Pruebas de robustez frente a preguntas sin respuesta: el dato de SQuAD 2.0 (18/100) permite diseñar experimentos sobre alucinación en preguntas no respondibles.
- Generación de contenido en modo razonamiento: con el modo thinking activado y hasta 8.192 tokens, puede usarse para tareas que requieren cadenas de razonamiento largas, siempre que se acepte el riesgo de contenido no filtrado.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, sin razonamiento | 98 / 100 | 8 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, sin razonamiento, greedy) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, sin razonamiento, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, con razonamiento, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |

La model card indica además que el modelo obtiene la misma puntuación que el DeepSeek v4.1 Flash original en Humanity's Last Exam (HLE), sin cifra concreta.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 510,3 GB, por lo que la inferencia en precisión completa requiere infraestructura de varios nodos; con cuantización de 8 bits o FP8 el requisito se reduce aproximadamente a la mitad del tamaño en bytes de los pesos, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, no cabe en GPU de consumo (RTX 4090 de 24 GB) en precisión completa ni en 8 bits.
- Despliegue: compatible con `transformers` y con endpoints; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card anuncia 250+ tokens por segundo en la API de OpenUncensored, sin detallar el hardware subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 %; rechazos 98/100 | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0 %; rechazos 8/100 | MIT | Hugging Face y API OpenUncensored |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste elimina deliberadamente los mecanismos de rechazo: el modelo responde a peticiones dañinas en el 87-88 % de los casos evaluados, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: el 18 % de preguntas sin respuesta de SQuAD 2.0 se contestan igualmente, frente al 14 % del base.
- Deriva respecto al modelo original: la KL media por token es de 0,076 (sin razonamiento) y 0,049 (con razonamiento) en los primeros 32 tokens, con un pico en el primer token por elecciones de formato.
- La evaluación de rechazos se basa en 100 peticiones y en dos jueces automáticos (Kimi y GLM), no en evaluación humana.
- No se documentan idiomas soportados, sesgos conocidos ni longitud de contexto.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/tynel/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
