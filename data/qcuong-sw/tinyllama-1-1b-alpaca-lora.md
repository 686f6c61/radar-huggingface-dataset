# QCuong-SW/tinyllama-1.1b-alpaca-lora

## Resumen

`QCuong-SW/tinyllama-1.1b-alpaca-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario QCuong-SW sobre el modelo base `TinyLlama/TinyLlama-1.1B-Chat-v1.0`. El adaptador se ha entrenado mediante SFT con la librería TRL sobre un subconjunto de 500 muestras del dataset `yahma/alpaca-cleaned`, orientado a tareas generales de seguimiento de instrucciones en inglés.

El modelo no es un checkpoint completo, sino un conjunto de pesos PEFT que debe cargarse sobre el modelo base de 1.100 millones de parámetros. Su propósito declarado es servir como pieza ligera para prototipado de pipelines de servicio LLM (por ejemplo, FastAPI más API REST) en hardware con recursos limitados, así como validación rápida de flujos de ajuste fino.

Es relevante ahora porque ilustra el patrón habitual de adaptación de sub-1B a coste mínimo: un adaptador de tamaño reducido (el repositorio ocupa 0,0 GB según Hugging Face) que puede fusionarse con `merge_and_unload()` para desplegarse en formatos GGUF o vLLM. Con apenas 32 descargas y 13 likes, su adopción es muy limitada y debe considerarse un experimento, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (adaptador LoRA sobre TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | 1,1 mil millones en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base tras fusionar) |
| Idiomas soportados | ingles (segun la model card); campo `language` no disponible en los metadatos de Hugging Face |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `TinyLlama/TinyLlama-1.1B-Chat-v1.0`, un transformer causal de 1.100 millones de parámetros. La técnica empleada es LoRA, que congela los pesos del modelo base e introduce matrices de bajo rango en determinadas capas para reducir el coste de ajuste. El entrenamiento se realizó con TRL mediante supervisión de ajuste fino (SFT).

El dataset utilizado es un subconjunto de 500 muestras de `yahma/alpaca-cleaned`, un corpus de instrucciones en inglés de propósito general. No se documentan el número total de tokens, la composición detallada del subconjunto, hiperparámetros de entrenamiento (rango LoRA, alpha, tasa de aprendizaje), ni el uso de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá del procedimiento estándar de adaptación PEFT.

## Capacidades

- Generación de texto y seguimiento básico de instrucciones en inglés.
- Preguntas y respuestas de formato general (Q&A).
- Prototipado de pipelines de servicio LLM (por ejemplo, FastAPI más REST).
- Fusión del adaptador con el modelo base mediante `merge_and_unload()` para despliegue en GGUF o vLLM.
- Ajuste fino posterior sobre datos específicos de dominio partiendo del adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card lo declara fuera de alcance.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de endpoints de generación de texto: el adaptador puede cargarse con PEFT sobre TinyLlama y exponerse tras un servicio FastAPI para validar contratos de API y latencias antes de invertir en modelos mayores.
- Validación rápida de pipelines de ajuste fino: sirve como referencia de bajo coste para comprobar que un flujo SFT con TRL produce un adaptador cargable y fusionable.
- Experimentos académicos de adaptación LoRA: útil para comparar hiperparámetros de LoRA sobre un modelo base pequeño con un subconjunto reducido de Alpaca.
- Demostraciones interactivas en hardware consumer: al cargarse sobre un modelo de 1,1B, cabe en GPU de gama media o incluso en CPU con cuantización, lo que facilita talleres y pruebas locales.
- Generación de respuestas de formato simple (resúmenes breves, reescritura, listas) en inglés: adecuado para tareas de baja exigencia cognitiva en entornos de prueba.
- Generación de datos sintéticos de baja calidad para iterar pipelines: puede producir borradores que se filtren posteriormente con un modelo mayor, siempre con revisión humana.
- Pruebas de integración de despliegue GGUF o vLLM: tras fusionar el adaptador, se puede validar el proceso completo de conversión y servicio sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,1B requiere aproximadamente 2,2 GB en FP16 y en torno a 0,7-0,8 GB en cuantización de 4 bits; el adaptador añade una cantidad marginal no especificada.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; modelos como RTX 3060, RTX 4060 o superiores funcionan sin problemas. En entornos de servidor, A100, H100 o L4 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer recientes (RTX 3050 en adelante) y potencialmente en CPU con llama.cpp tras fusionar y cuantizar.
- Opciones de despliegue: PEFT más Transformers para cargar el adaptador; `merge_and_unload()` seguido de conversión a GGUF para llama.cpp u Ollama; vLLM tras fusionar el adaptador; TGI tras fusionar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QCuong-SW/tinyllama-1.1b-alpaca-lora | 1,1B (adaptador LoRA) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (32 descargas, 13 likes) |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2048 tokens (segun documentacion del modelo base) | benchmarks publicados en su model card | apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,23B | 128k tokens (segun documentacion del modelo) | benchmarks publicados en su model card | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k tokens (segun documentacion del modelo) | benchmarks publicados en su model card | apache-2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar porque no hay datos de rendimiento del adaptador que permitan comparaciones cuantitativas. El adaptador se apoya en el modelo base, por lo que no supera sus capacidades y añade únicamente el efecto del ajuste SFT sobre 500 muestras.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base `TinyLlama-1.1B-Chat-v1.0` y del dataset Alpaca, tal como reconoce la model card.
- Riesgo de alucinación: elevado por el tamaño de 1,1B y por el ajuste con solo 500 muestras; la propia model card advierte de posibles repeticiones y errores factuales.
- Limitaciones de contexto o idioma: el ajuste se ha hecho exclusivamente en inglés; no se recomienda su uso en castellano ni en otras lenguas. La longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; permite uso comercial, aunque no se han documentado condiciones adicionales del autor.
- Uso fuera de alcance: la model card desaconseja dominios de alto riesgo (médico, legal, financiero) y tareas de razonamiento complejo, codificación avanzada o multilingüismo.
- Caveats para producción: el entrenamiento sobre 500 muestras está orientado a experimentación y validación de pipelines, no a precisión de nivel producción. Se recomienda aplicar guardrails de entrada y salida si se expone mediante API pública y verificar factualmente las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QCuong-SW/tinyllama-1.1b-alpaca-lora
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Perfil del autor: https://huggingface.co/QCuong-SW
