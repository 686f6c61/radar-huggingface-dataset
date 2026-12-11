# Valerois/Refraction-26B-A4B-Q4_0-GGUF

## Resumen

Refraction 26B-A4B-Q4_0-GGUF es una cuantización en formato GGUF del fine-tune Refraction 26B-A4B, publicada por el usuario Valerois. Se trata de una variante de mayor calidad pensada para GPUs de 24 GB de VRAM, en la que los expertos se cuantizan en Q4_0 mientras que las capas de atención y el MLP compartido se mantienen en Q8_0, lo que reduce la pérdida de precisión respecto a una cuantización uniforme. El modelo base declarado es Valerois/Refraction-26B-A4B-16G-GGUF, a su vez derivado de la familia Gemma 4 según la etiqueta `gemma4` de la model card.

El modelo cuenta con 25.233.142.046 parámetros totales según los pesos en safetensors del modelo de referencia, y la nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos por token, aunque este dato no se confirma de forma explícita en la información disponible. El repositorio ocupa 16,5 GB y el archivo Q4_0 principal pesa 15,3 GB según la model card.

La relevancia de esta publicación es práctica: ofrece un punto intermedio entre las cuantizaciones de 12,3 GB (IQ3_XXS) orientadas a GPUs de 16 GB y las versiones de mayor tamaño, permitiendo ejecutar un modelo de 26B con calidad mejorada en tarjetas de 24 GB. La licencia es Apache-2.0 y el modelo es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4 (inferido de la etiqueta `gemma4`; no confirmado en detalle) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | aproximadamente 4B (inferido de la nomenclatura A4B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (expertos) + Q8_0 (atencion y MLP compartido); en el repo principal tambien IQ3_XXS (12,3 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `gemma4` y de la nomenclatura "26B-A4B", que apunta a un modelo de mezcla de expertos con 26.000 millones de parámetros totales y alrededor de 4.000 millones activos por token. La model card indica que se trata del mismo fine-tune y los mismos datos que el modelo Refraction 26B-A4B-16G, del que esta versión es una cuantización, pero no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación es la estrategia de cuantización mixta: los expertos se cuantizan en Q4_0 mientras que las capas de atención y el MLP compartido se mantienen en Q8_0. Esta combinación busca preservar la precisión en los componentes que procesan cada token (atención y MLP compartido) mientras se comprime el grueso de los parámetros, que reside en los expertos. La model card menciona además el uso de imatrix (matrices de importancia) en el proceso de cuantización, según la etiqueta del repositorio.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` indica que el modelo está ajustado para diálogo multi-turno.
- Razonamiento y generación de texto general, heredados del fine-tune base (sin detalles publicados sobre tareas específicas).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de infraestructura de inferencia compatible con la API de Hugging Face.
- Ejecución local mediante llama.cpp y herramientas derivadas (GGUF).
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en una estación de trabajo con GPU de 24 GB, gracias a su formato GGUF y a la etiqueta `conversational`, sin depender de servicios en la nube.
- Prototipado de aplicaciones de chat en hardware de consumo: con 15,3 GB de pesos, cabe en GPUs como la RTX 3090 o la RTX 4090 y permite iterar sobre prompts y flujos conversacionales con latencia local.
- Evaluación de fine-tunes antes de desplegar: al ser una cuantización de mayor calidad que la versión IQ3_XXS, sirve para validar el comportamiento del fine-tune Refraction con una pérdida de precisión menor antes de invertir en infraestructura mayor.
- Despliegue en servidores con una sola GPU de 24 GB: mediante llama.cpp o servidores compatibles con GGUF, se puede exponer el modelo como endpoint de inferencia para cargas de trabajo moderadas.
- Generación de texto por lotes en local: para tareas de redacción, resumen o transformación de texto donde la privacidad de los datos impide usar APIs externas.
- Investigación sobre cuantización mixta: el esquema Q4_0 en expertos y Q8_0 en atención y MLP compartido permite estudiar el impacto de la cuantización selectiva en modelos MoE, comparándolo con la variante IQ3_XXS del mismo fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio principal (Valerois/Refraction-26B-A4B-16G-GGUF) para consultar los benchmarks y limitaciones, pero esos datos no forman parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,3 GB solo para los pesos en Q4_0/Q8_0; con contexto adicional se recomienda una GPU de 24 GB, tal como indica la model card.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 (24 GB) para uso cómodo; en GPUs de 16 GB el autor recomienda usar la variante IQ3_XXS de 12,3 GB del repositorio principal.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM; en 16 GB queda muy justo para el contexto.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, servidores derivados); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Refraction 26B-A4B-Q4_0 (este) | 25,2B totales, ~4B activos (inferido) | no disponible | GGUF Q4_0/Q8_0 mixto | Apache-2.0 | 15,3 GB, orientado a 24 GB de VRAM |
| Refraction 26B-A4B-16G | 25,2B totales (mismo fine-tune) | no disponible | GGUF | Apache-2.0 | Repositorio principal; incluye IQ3_XXS de 12,3 GB para 16 GB de VRAM |
| Alternativas de la familia Gemma 4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- La información sobre sesgos, alucinación y comportamiento en producción está delegada al repositorio principal y no se detalla en esta ficha.
- El modelo es solo texto; no se declaran capacidades multimodales.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del inglés sin validación previa.
- Longitud de contexto no disponible; con 15,3 GB de pesos en una GPU de 24 GB el margen para KV cache es limitado.
- En GPUs de 16 GB el autor desaconseja esta variante por falta de espacio para contexto; debe usarse la IQ3_XXS.
- La cuantización Q4_0 introduce pérdida de precisión respecto a los pesos originales, aunque el esquema mixto con Q8_0 en atención y MLP compartido la mitiga parcialmente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento del modelo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valerois/Refraction-26B-A4B-Q4_0-GGUF
- Modelo base (repositorio principal con model card, benchmarks y limitaciones): https://huggingface.co/Valerois/Refraction-26B-A4B-16G-GGUF
