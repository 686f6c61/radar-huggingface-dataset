# Rumiii/Muse-Glimmer-1.5-30B-Finance

## Resumen

Muse-Glimmer-1.5-30B-Finance es un ajuste fino (fine-tune) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario Rumiii bajo licencia Apache 2.0. El modelo está especializado en razonamiento financiero: responde preguntas sobre informes financieros, tablas y contextos largos, mostrando el proceso de cálculo paso a paso antes de dar la respuesta final. Mantiene el codificador de visión del modelo base, por lo que acepta entradas de texto e imagen y produce texto.

El ajuste se realizó con LoRA sobre un subconjunto de 2.000 ejemplos del split SFT del dataset TheFinAI/FinCoT, con 1 época y 125 pasos de entrenamiento. El adaptador se fusionó en los pesos finales, que se distribuyen en safetensors en precisión BF16. La particularidad principal es que respeta el formato de chat nativo del modelo base: el razonamiento se emite en el canal `assistant to=self` (terminado en `<|eom|>`) y la respuesta final en `assistant to=user` (terminado en `<|eot|>`), sin introducir etiquetas think inventadas.

Con 29,99B parámetros y un tamaño de repositorio de 59,6 GB, es un modelo orientado a despliegues con GPU de alta capacidad de memoria, pensado para aplicaciones de análisis financiero, respuesta a preguntas sobre documentos contables y razonamiento numérico sobre tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tipo muse_glimmer; el modelo base incluye codificador de visión |
| Parametros totales | 29,99B (29.99B según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; los ejemplos de entrenamiento se limitaron a 4.096 tokens (máximo 3.814) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, adaptador LoRA ya fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B, un modelo multimodal de 29,99B parámetros que procesa texto e imágenes y genera texto. El ajuste se aplicó únicamente a las capas de atención y MLP del modelo de lenguaje; el codificador de visión quedó congelado. El entrenamiento se realizó con LoRA (209,6M parámetros entrenables, un 0,70% del total), 1 época y 125 pasos, usando Unsloth, TRL `SFTTrainer` y PEFT sobre una única GPU NVIDIA RTX PRO 6000 Blackwell de 95 GB.

Los datos provienen del split SFT de TheFinAI/FinCoT: de 7.686 filas iniciales se eliminaron duplicados (7.451 restantes) y se filtraron ejemplos que superaran 4.096 tokens sin truncado (7.165 restantes), seleccionando finalmente 2.000 ejemplos de forma equilibrada entre cuartiles de longitud. La muestra final tiene una longitud mediana de 1.539 tokens, un total de 3.117.679 tokens y 847.279 tokens de asistente (27,2%), que son los únicos sobre los que se aplicó la pérdida; la pregunta y el contexto quedaron enmascarados. El formato de entrenamiento separa el razonamiento (`Reasoning_process`) en `assistant to=self` y la respuesta final (`Final_response`) en `assistant to=user`, usando el tokenizador nativo del modelo base (vocabulario de 200k) y su plantilla Jinja de chat.

## Capacidades

- Generación de texto con razonamiento encadenado (chain-of-thought) en dos canales: notas internas (`to=self`) y respuesta final (`to=user`).
- Respuesta a preguntas financieras sobre informes, estados contables y documentos estructurados.
- Razonamiento numérico y sobre tablas.
- Comprensión de imágenes (entrada image-text-to-text heredada del modelo base, con codificador de visión congelado durante el ajuste).
- Manejo de contextos largos dentro del límite de entrenamiento de 4.096 tokens por ejemplo.
- Conversación multi-turno en formato de chat nativo del modelo base.
- Capacidad multilingüe: limitada al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de pensamiento explícito: sí, mediante el canal `assistant to=self` con etiquetas `<|eom|>` y `<|eot|>`.

## Casos de uso

- Análisis de informes financieros: el modelo recibe el texto de un informe anual o trimestral y responde preguntas sobre márgenes, deuda o flujos de caja, mostrando el cálculo intermedio en el canal `to=self` y la conclusión en `to=user`, lo que facilita la auditoría de la respuesta.
- Extracción y razonamiento sobre tablas contables: dado un balance o cuenta de resultados en formato tabular, el modelo puede calcular ratios, variaciones interanuales y comparativas entre periodos dentro de su ventana de 4.096 tokens.
- Asistente de análisis para equipos de finanzas: integrado en un chat interno, responde consultas sobre documentos aportados por el usuario con un formato de dos partes que permite mostrar solo la respuesta final al usuario y conservar el razonamiento como traza.
- Verificación de cálculos financieros: el canal de razonamiento explícito permite revisar paso a paso cómo se ha llegado a una cifra, útil en flujos de control de calidad o revisión humana.
- Procesamiento de documentos escaneados: al conservar el codificador de visión del modelo base, puede recibir imágenes de páginas de informes o tablas y responder preguntas sobre su contenido.
- Generación de resúmenes explicativos de resultados: a partir del contexto financiero, produce una respuesta con explicación (campo `Final_response` del dataset de entrenamiento), adecuada para borradores de notas de análisis.
- Evaluación comparativa de modelos financieros: como fine-tune reproducible (job gestionado con `uv`, hiperparámetros publicados), sirve como referencia para experimentos de ajuste con LoRA sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 60 GB (29,99B parámetros a 2 bytes), por lo que se necesita una GPU con más de 60 GB de memoria para cargar el modelo completo en BF16.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (95 GB, usada en el entrenamiento), A100 80 GB, H100 80 GB. No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16.
- Opciones de despliegue: transformers (librería indicada en la model card) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Ajustes de muestreo recomendados por el autor: `temperature=1.0`, `top_p=0.95`, `top_k=64`.
- Formato de prompt recomendado: comenzar con "Please answer the given financial question based on the context. Context: ...", seguido del texto y tablas del informe, y terminar con la pregunta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Finance | 29,99B | no disponible (entrenado con ejemplos de hasta 4.096 tokens) | Sí (image-text-to-text) | Apache 2.0 | Hugging Face (85 descargas) |
| Muse-Glimmer-1.5-30B (base) | 29,99B | no disponible | Sí (image-text-to-text) | no disponible en la información proporcionada | Hugging Face (meta-models) |
| Otros modelos financieros de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base Muse-Glimmer-1.5-30B, del que hereda arquitectura, codificador de visión y formato de chat, y sobre el que añade la especialización financiera mediante LoRA. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 2.000 ejemplos y 125 pasos: la especialización financiera es acotada y puede degradar capacidades generales del modelo base fuera del dominio financiero.
- Idioma: solo inglés según la model card; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto de entrenamiento limitado a 4.096 tokens por ejemplo; no hay evidencia de rendimiento fiable más allá de esa longitud aunque el modelo base soporte contextos mayores.
- Riesgo de alucinación en cifras y cálculos financieros: el razonamiento paso a paso no garantiza exactitud numérica; se recomienda verificación humana en usos contables o de inversión.
- El canal `to=self` contiene notas internas del modelo; la model card recomienda mostrar solo la parte `to=user` a los usuarios finales.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución; las condiciones del modelo base deben verificarse por separado.
- El recuento de parámetros no está verificado según los metadatos de Hugging Face; el tamaño de pesos y los requisitos de VRAM deben confirmarse antes de planificar un despliegue.
- No se documentan cuantizaciones ni soporte en motores de inferencia de alto rendimiento (vLLM, llama.cpp, Ollama, TGI), lo que limita las opciones de despliegue en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Finance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/TheFinAI/FinCoT
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil del autor: https://huggingface.co/Rumiii
- Paper referenciado (arXiv 2502.08127): https://arxiv.org/abs/2502.08127
- Paper referenciado (arXiv 2109.00122): https://arxiv.org/abs/2109.00122
