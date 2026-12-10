# RicardoEstep/RPBizkitRemiX-v1-12B

## Resumen

RPBizkitRemiX-v1-12B es un modelo de lenguaje de 12.247.782.400 parámetros publicado por el usuario RicardoEstep en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusión (merge) de seis modelos previos del mismo autor, realizada con la técnica Model Stock mediante la herramienta Mergekit. El modelo base de la mezcla es RPBizkit-v6-12B y los modelos fusionados son AngelSlayerKrix-12B, RPBizkit-v2-12B, RPBizkit-v4-12B, RPBizkit-v4-12B_Lorablated, RPBizkit-v5-12B-Lorablated y RPBizkit-v6-12B.

La arquitectura subyacente es Mistral, con un tokenizador y embeddings de 131072 entradas, lo que sitúa el vocabulario en el rango de 128K tokens. El autor indica que el modelo es estable de forma comparable a la versión v6, pero advierte de que se degrada si se aplica cualquier plantilla de chat, por lo que recomienda usar la plantilla Alpaca con entradas en crudo y unos ficheros de configuración ya ajustados para no aplicar plantilla alguna.

El modelo tiene un interés limitado para producción: apenas 12 descargas y 1 like en el momento de la consulta, licencia no declarada, idiomas no especificados y la etiqueta not-for-all-audiences, que sugiere contenido para adultos. Su relevancia es principalmente experimental, como ejemplo de fusión de modelos con Model Stock y de los compromisos que implica mezclar checkpoints con historiales de ajuste distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, segun tags y model card) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131072 tokens en configuracion; 8192 recomendados por el autor |
| Tipos de cuantizacion | GGUF disponible en repo separado (RPBizkitRemiX-v1-12B-GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo principal); GGUF en repo secundario |

## Arquitectura y entrenamiento

El modelo es una fusión de checkpoints, no un entrenamiento nuevo. Se construyó con Mergekit aplicando el método Model Stock (paper arXiv:2403.19522), que combina los pesos de varios modelos ponderando su similitud para aproximar un punto central del espacio de parámetros. El autor señala que la fusión se realizó con 32 GB de RAM y que intentó mezclar todos los modelos por igual, dando la misma importancia a los datos de cada uno. El checkpoint base de la mezcla es RPBizkit-v6-12B.

La arquitectura declarada es Mistral, con tokenizador y embeddings limpios de 131072 entradas. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los modelos de origen. La model card indica que los ficheros de configuración están ajustados para no aplicar ninguna plantilla de chat, y que el uso de plantillas provoca deriva del modelo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva estándar, heredada de los checkpoints Mistral de origen.
- No hay evidencia documentada de soporte de tool calling o function calling.
- No hay evidencia documentada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües no declaradas; los idiomas soportados figuran como no disponibles.
- No se documentan modos de pensamiento, visión ni audio.
- El autor advierte de que el modelo deriva si se usa cualquier plantilla de chat; la única plantilla recomendada es Alpaca con entradas en crudo.

## Casos de uso

- Experimentación con técnicas de fusión de modelos: sirve para estudiar cómo se comporta Model Stock al combinar seis checkpoints con historiales de ajuste distintos, comparando la deriva observada con la de cada modelo de origen.
- Generación de texto en bruto sin plantilla: al estar configurado para no aplicar chat template, encaja en pipelines que construyen el prompt manualmente y controlan el formato de entrada.
- Pruebas de estabilidad de tokenizador: con un vocabulario de 131072 entradas, es útil para validar flujos de tokenización y embeddings en herramientas de inferencia antes de desplegar modelos Mistral de mayor tamaño.
- Evaluación comparativa de merges: dado que el autor publica versiones sucesivas (v2, v4, v5, v6 y este RemiX), puede usarse como punto de comparación en estudios internos sobre degradación por mezcla.
- Prototipado de bajo presupuesto en local: al ser un modelo de 12B con cuantizaciones GGUF disponibles, permite probar generación de texto en una GPU de consumo sin infraestructura dedicada.
- Investigación sobre contenido para adultos: la etiqueta not-for-all-audiences sugiere que los modelos de origen incorporan este tipo de datos, lo que lo hace relevante solo para estudios controlados de sesgos y filtrado, nunca para despliegues públicos sin moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 24,5 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU de 40 GB o superior (A100 40GB, A100 80GB, H100).
- VRAM estimada en cuantización de 8 bits: en torno a 13-14 GB, viable en RTX 4090 (24 GB) y RTX 3090 (24 GB).
- VRAM estimada en cuantización de 4 bits: en torno a 7-8 GB, viable en RTX 4070 Ti, RTX 4080 y GPUs de 12 GB o más.
- Despliegue: compatible con transformers y text-generation-inference segun los tags; el repo GGUF permite llama.cpp y Ollama. No se documenta soporte explícito de vLLM.
- Contexto: el autor recomienda limitar a 8192 tokens pese a la configuración de 131072, lo que reduce el coste de caché KV en producción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RPBizkitRemiX-v1-12B | 12,25B | 131072 (8192 recomendado) | no disponible | Hugging Face, 12 descargas | Merge Model Stock de 6 checkpoints propios |
| Mistral Nemo 12B | 12B | 128K | Apache 2.0 | Amplia, ecosistema maduro | Modelo base entrenado, soporte de tool calling |
| Mistral 7B Instruct | 7,2B | 32K | Apache 2.0 | Muy amplia | Menor tamaño, plantilla de chat estable |

La comparación con Mistral Nemo es la más directa por tamaño, pero las diferencias en licencia, soporte de plantillas y documentación hacen que el modelo de RicardoEstep no sea un sustituto en producción.

## Limitaciones y advertencias

- Deriva del modelo si se aplica cualquier plantilla de chat; el autor solo recomienda Alpaca con entradas en crudo.
- Contexto efectivo recomendado de 8192 tokens, muy por debajo de los 131072 configurados, por una limitación atribuida a LLaMA 3.
- Licencia no declarada: no hay base legal clara para uso comercial.
- Etiqueta not-for-all-audiences: probable presencia de contenido para adultos en los datos de origen.
- Sin información sobre sesgos, idiomas o evaluación de alucinación.
- Procede de una fusión de seis checkpoints sin evaluación publicada; el riesgo de comportamientos inconsistentes es alto.
- Comunidad y mantenimiento mínimos (12 descargas, 1 like), lo que reduce la probabilidad de correcciones o soporte.
- Existe una versión posterior (RPBizkitRemiX-v2-12B) que el autor marca como new_version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RicardoEstep/RPBizkitRemiX-v1-12B
- Versión GGUF: https://huggingface.co/RicardoEstep/RPBizkitRemiX-v1-12B-GGUF
- Modelo base de la mezcla: https://huggingface.co/RicardoEstep/RPBizkit-v6-12B
- Modelo fusionado: https://huggingface.co/RicardoEstep/AngelSlayerKrix-12B
- Modelo fusionado: https://huggingface.co/RicardoEstep/RPBizkit-v2-12B
- Modelo fusionado: https://huggingface.co/RicardoEstep/RPBizkit-v4-12B
- Modelo fusionado: https://huggingface.co/RicardoEstep/RPBizkit-v4-12B_Lorablated
- Modelo fusionado: https://huggingface.co/RicardoEstep/RPBizkit-v5-12B-Lorablated
- Versión posterior: https://huggingface.co/RicardoEstep/RPBizkitRemiX-v2-12B
- Paper Model Stock: https://arxiv.org/abs/2403.19522
- Repositorio Mergekit: https://github.com/cg123/mergekit
